"""오프라인 단위 테스트. 가짜 transport/시계 사용, 실제 네트워크 0회.
가짜 응답의 형식은 '추정'이며 실제 Apple 응답과 같다는 보장이 없다 -> 단계 2에서 실제 형식을 확인해야 한다."""
import os, sys, json, tempfile, pathlib, unittest, re, urllib.parse
os.environ["MOBILE_OFFLINE"] = "1"
tmp = tempfile.mkdtemp(prefix="mobile_test_")
os.environ["MOBILE_DATA_DIR"] = tmp
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))
import mcommon as m, config as C, classify as K, aggregate_mobile as A, collect_mobile as CM

class Clock:
    def __init__(self): self.t = 1000.0; self.sleeps = []
    def now(self): return self.t
    def sleep(self, s): self.sleeps.append(s); self.t += s

def fresh(transport):
    import shutil; shutil.rmtree(m.raw_dir(), ignore_errors=True)
    m.reset_runtime(); clk = Clock(); m._now = clk.now; m._sleep = clk.sleep; m.TRANSPORT = transport
    return clk

class Counter:
    def __init__(self, status=200, body="{}"): self.n = 0; self.urls = []; self.status = status; self.body = body
    def __call__(self, url, timeout=60): self.n += 1; self.urls.append(url); return self.status, self.body

class TestMcommon(unittest.TestCase):
    def test_cache_and_persistence(self):
        t = Counter(body='{"a":1}'); fresh(t)
        m.fetch("http://x/1", subdir="s"); m.fetch("http://x/1", subdir="s")
        self.assertEqual(t.n, 1); self.assertEqual(m.total_calls(), 1)
        m.reset_runtime()   # 재시작 흉내: 상태는 디스크에서 로드
        m.fetch("http://x/1", subdir="s"); self.assertEqual(t.n, 1)
        m.fetch("http://x/2", subdir="s"); self.assertEqual(m.total_calls(), 2)

    def test_403_halts_and_blocks(self):
        t = Counter(status=403); fresh(t)
        with self.assertRaises(m.Halt): m.fetch("http://x/1", subdir="s")
        self.assertTrue(m.is_halted()); n = t.n
        with self.assertRaises(m.Halt): m.fetch("http://x/2", subdir="s")
        self.assertEqual(t.n, n)               # 중단 후 추가 호출 없음
        self.assertEqual(n, 1)                 # 재시도도 없음

    def test_hard_cap(self):
        t = Counter(); fresh(t)
        m.save_state({"count": m.HARD_CAP - 1, "snapshot_date": None, "halted": False})
        m.fetch("http://x/1", subdir="s")
        with self.assertRaises(m.CapReached): m.fetch("http://x/2", subdir="s")
        self.assertEqual(t.n, 1); self.assertEqual(m.total_calls(), m.HARD_CAP)

    def test_run_cap(self):
        t = Counter(); fresh(t); m.RUN_CAP = 3
        for i in range(3): m.fetch(f"http://x/{i}", subdir="s")
        with self.assertRaises(m.CapReached): m.fetch("http://x/9", subdir="s")

    def test_rate_limit(self):
        t = Counter(); clk = fresh(t); times = []
        orig = t.__call__
        def tr(url, timeout=60): times.append(clk.t); return orig(url)
        m.TRANSPORT = tr
        for i in range(45): m.fetch(f"http://x/{i}", subdir="s")
        gaps = [b - a for a, b in zip(times, times[1:])]
        self.assertGreaterEqual(min(gaps), m.MIN_INTERVAL - 1e-9)
        for i in range(len(times) - 20):
            self.assertGreaterEqual(times[i + 20] - times[i], 60.0 - 1e-9)   # 어떤 60초 창에도 20회 초과 없음
        per_min = 60.0 / min(gaps)
        self.assertLessEqual(per_min, 20)

    def test_5xx_retry_once_counts(self):
        t = Counter(status=503); fresh(t)
        out, _ = m.fetch("http://x/1", subdir="s")
        self.assertEqual(t.n, 2); self.assertEqual(m.total_calls(), 2); self.assertIn("_http_status", out)

    def test_offline_guard(self):
        fresh(m.default_transport)
        with self.assertRaises(m.OfflineError): m.fetch("http://x/1", subdir="s")

def app(i, genre="Puzzle", cnt=100, seller="S", gid=6014, name=None):
    r = {"trackId": i, "trackName": name or f"app{i}", "primaryGenreName": "Games", "genres": ["Games", genre], "genreIds": [str(gid), "7012"],
         "sellerName": seller, "price": 0.0, "averageUserRating": 4.5, "releaseDate": "2024-01-02T00:00:00Z", "kind": "software", "description": "a fun puzzle game"}
    if cnt is not None: r["userRatingCount"] = cnt
    return r

class TestAggregate(unittest.TestCase):
    def setUp(self):
        fresh(Counter())
        raw = m.raw_dir(); (raw / "charts").mkdir(parents=True); (raw / "lookup").mkdir(); (raw / "search").mkdir()
        chart = {"feed": {"results": [{"id": str(i)} for i in (1, 2, 3, 4, 99)]}}
        (raw / "charts/c.json").write_text(json.dumps(chart))
        look = {"resultCount": 5, "results": [app(1, cnt=1000, seller="A"), app(2, cnt=100, seller="A"), app(3, cnt=None, seller="B"),
                                                app(4, cnt=900, seller="C", gid=6000, name="notgame")]}
        look["results"][3]["primaryGenreName"] = "Business"; look["results"][3]["genres"] = ["Business"]
        (raw / "lookup/l.json").write_text(json.dumps(look))
        (raw / "search/s.json").write_text(json.dumps({"results": [app(2, cnt=100), app(7, cnt=5, genre="Role Playing")]}))
        for rec in [{"stage": "charts", "country": "us", "label": "top-free", "cache": "charts/c.json"},
                    {"stage": "lookup", "country": "us", "cache": "lookup/l.json"},
                    {"stage": "search", "country": "us", "genre_label": "09_puzzle", "term": "puzzle", "cache": "search/s.json"}]:
            m._manifest_add(rec)

    def test_concentration_and_checks(self):
        man = m.load_manifest(); rows, labels = A.load_apps(man); df = A.to_df(rows, labels, None)
        c = A.conc_rows(man, df).iloc[0]
        self.assertEqual(c.chart_n, 5); self.assertEqual(c.unmatched_in_lookup, 1)   # id 99는 lookup 없음
        self.assertEqual(c.games_n, 3)                                             # Business 앱 제외
        self.assertEqual(c.ratings_sum, 1100); self.assertAlmostEqual(c.top1_share, 1000 / 1100, places=3)
        self.assertEqual(c.sellers_with_2plus_titles, 1)
        d = A.dist_rows(man, df)
        allg = d[(d.source == "all_games_collected")].iloc[0]
        self.assertEqual(allg.n_missing_count, 1); self.assertEqual(allg["min"], 0)   # 누락은 0 취급 + 별도 집계
        self.assertEqual(allg.n, 4)   # 게임: appid 1,2,3,7 (Business 앱 4 제외)
    def test_label_and_subgenre_groups(self):
        man = m.load_manifest(); rows, labels = A.load_apps(man); df = A.to_df(rows, labels, None)
        d = A.dist_rows(man, df)
        self.assertIn("09_puzzle", set(d[d.source.str.startswith("search_seed")]["group"]))
        self.assertIn("Role Playing", set(d[d.source == "apple_subgenre"]["group"]))
        self.assertEqual(set(d[d.source == "classified_rules"]["group"]), {"unclassified"})

class TestReviewsAndClassify(unittest.TestCase):
    def test_review_parse(self):
        feed = {"feed": {"entry": [{"im:name": {"label": "app meta"}},
                                    {"im:rating": {"label": "5"}, "updated": {"label": "2026-12-01T00:00:00-07:00"}, "content": {"label": "secret body"}, "title": {"label": "t"}},
                                    {"im:rating": {"label": "1"}, "updated": {"label": "2026-11-01T00:00:00-07:00"}, "content": {"label": "x"}, "title": {"label": "y"}}]}}
        r = A.parse_review_entries(json.dumps(feed)); self.assertEqual([x["rating"] for x in r], [5, 1])
        self.assertNotIn("content", r[0]); self.assertNotIn("body", json.dumps(r))
        single = {"feed": {"entry": {"im:rating": {"label": "3"}}}}   # 항목 1개면 dict로 올 수 있음
        self.assertEqual(len(A.parse_review_entries(json.dumps(single))), 1)
    def test_classify(self):
        rules = {"version": "t", "genres": {"p": {"include_any": ["puzzle"], "exclude_any": ["casino"], "apple_genres_any": []},
                                             "r": {"include_any": [], "apple_genres_any": ["Role Playing"]}}}
        self.assertEqual(K.classify({"trackName": "A Puzzle"}, rules), ["p"])
        self.assertEqual(K.classify({"trackName": "Casino puzzle"}, rules), ["unclassified"])
        self.assertEqual(K.classify({"trackName": "x", "genres": ["Role Playing"]}, rules), ["r"])
        self.assertEqual(K.classify({"trackName": "x"}, None), ["unclassified"])
        self.assertIsNone(K.load_rules())   # 템플릿은 비어 있음

def fake_world(url, timeout=60):
    u = urllib.parse.urlparse(url); q = urllib.parse.parse_qs(u.query)
    if u.netloc.startswith("rss.marketingtools"):
        n = int(re.search(r"/(\d+)/apps.json", u.path).group(1)) if "apps.json" in u.path else 10
        return 200, json.dumps({"feed": {"results": [{"id": str(1000 + i), "name": f"a{i}"} for i in range(min(n, 100))]}})
    if u.path.startswith("/lookup"):
        ids = q["id"][0].split(",")
        return 200, json.dumps({"resultCount": len(ids), "results": [app(int(i), cnt=int(i) % 50) for i in ids]})
    if u.path.startswith("/search"):
        return 200, json.dumps({"results": [app(5000 + k) for k in range(3)]})
    if "customerreviews" in u.path:
        return 200, json.dumps({"feed": {"entry": [{"im:rating": {"label": "4"}, "updated": {"label": "2026-01-01"}, "content": {"label": "bb"}, "title": {"label": "t"}}]}})
    return 404, ""

class TestPipeline(unittest.TestCase):
    def test_stage2_caps(self):
        import verify_stage2 as V
        t = Counter(); fresh(fake_world); calls = []
        orig = fake_world
        m.TRANSPORT = lambda url, timeout=60: (calls.append(url), orig(url))[1]
        V.used.clear(); V.summary["probes"].clear(); m.RUN_CAP = sum(V.CAPS.values()); V.run()
        self.assertLessEqual(len(calls), sum(V.CAPS.values()))
        for api, cap in V.CAPS.items(): self.assertLessEqual(V.used[api], cap)
        res = json.loads((m.state_dir() / "stage2_result.json").read_text())
        self.assertEqual(res["lookup_batch"], 200)   # 가짜 응답은 항상 전부 반환
        self.assertIn("lookup_batch", res)
        # 리뷰 본문이 요약에 없는지
        self.assertNotIn("bb", (m.state_dir() / "stage2-summary.json").read_text())

    def test_collect_all_and_resume(self):
        calls = []
        fresh(lambda url, timeout=60: (calls.append(url), fake_world(url))[1])
        s2 = {"chart_template": C.DEFAULT_CHART_TEMPLATE, "chart_games_filter": True, "lookup_batch": 100, "reviews_ok": True}
        m.state_dir().mkdir(parents=True, exist_ok=True); (m.state_dir() / "stage2_result.json").write_text(json.dumps(s2))
        CM.run("charts", True, 50); n1 = len(calls); self.assertEqual(n1, 6)
        CM.run("lookup", True, 50); self.assertEqual(len(calls) - n1, 3)   # 국가별 100개 ids -> 1배치(ID 중복 제거로 100)
        n2 = len(calls)
        # 상한 중단: search를 max 4로 실행 -> 중단 후 재시작 시 이어서
        with self.assertRaises(SystemExit): CM.run("search", True, 4)
        n3 = len(calls); self.assertEqual(n3 - n2, 4)
        m.reset_runtime()
        with self.assertRaises(SystemExit): CM.run("search", True, 4)
        self.assertEqual(len(calls) - n3, 4)     # 이미 캐시된 4건은 재호출 없이 다음 4건
        # 집계 호출은 네트워크 0
        before = len(calls); A.run_apps(); self.assertEqual(len(calls), before)
        self.assertTrue((m.out_dir() / "chart_concentration.csv").exists())

    def test_requires_stage2_and_flag(self):
        fresh(Counter())
        with self.assertRaises(SystemExit): CM.run("charts", True, 5)         # stage2_result 없음
        m.state_dir().mkdir(parents=True, exist_ok=True)
        (m.state_dir() / "stage2_result.json").write_text(json.dumps({"chart_games_filter": "NEEDS_HUMAN_REVIEW"}))
        with self.assertRaises(SystemExit): CM.run("charts", True, 5)         # 미확정
        t = Counter(); m.TRANSPORT = t
        (m.state_dir() / "stage2_result.json").write_text(json.dumps({"chart_games_filter": True}))
        CM.run("charts", False, None); self.assertEqual(t.n, 0)                  # --execute 없으면 0호출
        with self.assertRaises(SystemExit): CM.run("charts", True, None)         # --max-calls 필수

if __name__ == "__main__":
    unittest.main(verbosity=2)
