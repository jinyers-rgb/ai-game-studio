"""단계 2: API별 소량 검증(하드 상한). 기본은 계획 출력만. 네트워크는 --execute일 때만.

API별 상한(하드코딩, 합 <= 26): chart 8 / lookup 5 / search 5 / review 5 (+ 상한 초과 시 중단).
확인 대상: (1) Lookup 응답 필드·일괄 조회 한도 (2) 차트 RSS의 게임 필터 가능 여부 (3) 리뷰 RSS 생존.
결과: raw-mobile/_state/stage2-summary.json, stage2_result.json(이후 단계의 설정). 리뷰 본문은 요약에 넣지 않는다.
"""
import sys, json, collections
import mcommon as m, config as C

CAPS = {"chart": 8, "lookup": 5, "search": 5, "review": 5}
used = collections.Counter()
summary = {"probes": []}

def probe(api, url, label, meta_extra=None, keep=True):
    if used[api] >= CAPS[api]:
        raise m.CapReached(f"stage2 cap for {api}: {CAPS[api]}")
    used[api] += 1
    text, cached = m.fetch(url, subdir="stage2", meta=dict(stage="stage2", api=api, label=label, **(meta_extra or {})),
                           keep=keep, purpose="stage2:" + label)
    try: data = json.loads(text)
    except Exception: data = None
    rec = {"api": api, "label": label, "url": url, "cached": cached, "json": data is not None}
    if isinstance(data, dict) and "_http_status" in data: rec["http_status"] = data["_http_status"]
    summary["probes"].append(rec)
    return data, rec

def plan():
    print("[stage2 plan] 네트워크 호출 없음. --execute 시 최대 호출:", CAPS, "합", sum(CAPS.values()))
    print("누적 호출 카운터:", m.total_calls(), "/", m.HARD_CAP, "| HALT:", m.is_halted())

def run():
    tpl = C.DEFAULT_CHART_TEMPLATE
    # --- 차트 (8) ---
    d, r = probe("chart", tpl.format(cc="us", feed="top-free", n=100), "us top-free 100")
    results = (d or {}).get("feed", {}).get("results", []) if isinstance(d, dict) else []
    r["n_results"] = len(results); r["item_keys"] = sorted(results[0].keys()) if results else []
    r["has_genres_field"] = bool(results and "genres" in results[0])
    chart_ids = [x.get("id") for x in results if x.get("id")]
    probe("chart", tpl.format(cc="kr", feed="top-free", n=100), "kr top-free 100")
    probe("chart", tpl.format(cc="jp", feed="top-paid", n=100), "jp top-paid 100")
    probe("chart", tpl.format(cc="us", feed="top-grossing", n=10), "us top-grossing 10 (존재 여부)")
    d2, r2 = probe("chart", "https://rss.marketingtools.apple.com/api/v2/us/apps/top-free/10/apps.json?genre=%d" % C.GAMES_GENRE_ID, "us top-free 10 genre 쿼리")
    d3, r3 = probe("chart", "https://rss.marketingtools.apple.com/api/v2/us/games/top-free/10/games.json", "us games 경로 추정")
    d4, r4 = probe("chart", "https://itunes.apple.com/us/rss/topfreeapplications/limit=10/genre=%d/json" % C.GAMES_GENRE_ID, "구형 RSS genre=6014")
    # --- Lookup (5) ---
    fields = collections.Counter(); genres = collections.Counter(); batch_ok = {}
    def lk(ids, cc, label):
        d, r = probe("lookup", C.LOOKUP_URL.format(ids=",".join(map(str, ids)), cc=cc), label, {"country": cc, "ids": ids})
        res = (d or {}).get("results", []) if isinstance(d, dict) else []
        r["sent"] = len(ids); r["returned"] = len(res)
        return res, r
    res, r = lk(chart_ids[:1], "us", "lookup 1 id")
    for x in res:
        fields.update(x.keys()); genres[x.get("primaryGenreName")] += 1
    res, r = lk(chart_ids[:25], "us", "lookup 25 ids"); batch_ok[25] = r["returned"]
    for x in res: fields.update(x.keys()); genres[x.get("primaryGenreName")] += 1
    res, r = lk(chart_ids[:100], "us", "lookup 100 ids"); batch_ok[100] = r["returned"]
    for x in res: fields.update(x.keys()); genres[x.get("primaryGenreName")] += 1
    kr_ids = chart_ids[:25]
    res, r = lk(kr_ids, "kr", "lookup 25 ids country=kr(스토어프론트 차이)")
    # (lookup 5번째 호출 여유분: 100 성공 시 200 시도)
    if batch_ok.get(100, 0) >= 90:
        res, r = lk((chart_ids * 2)[:200] if len(chart_ids) >= 100 else chart_ids, "us", "lookup 200 ids(상한 탐색)")
        batch_ok[200] = r["returned"]
    summary["lookup_fields"] = dict(fields); summary["lookup_primary_genres_in_us_top_free"] = dict(genres)
    # --- Search (5) ---
    def srch(term, cc, label, extra=""):
        d, r = probe("search", C.SEARCH_URL.format(term=term, cc=cc) + extra, label, {"country": cc, "term": term})
        res = (d or {}).get("results", []) if isinstance(d, dict) else []
        r["returned"] = len(res); return res, r
    s1, _ = srch("puzzle", "us", "search puzzle us")
    s2, _ = srch("puzzle", "us", "search puzzle us genreId=6014", "&genreId=%d" % C.GAMES_GENRE_ID)
    srch("%ED%8D%BC%EC%A6%90", "kr", "search 퍼즐 kr")
    srch("%E3%83%91%E3%82%BA%E3%83%AB", "jp", "search パズル jp")
    s5, _ = srch("puzzle", "us", "search puzzle us offset=200", "&offset=200")
    # --- 리뷰 RSS (5): 본문은 요약에 저장하지 않는다 ---
    rid = chart_ids[0] if chart_ids else None
    rev = {}
    if rid:
        for label, cc, page in [("review us p1", "us", 1), ("review us p2", "us", 2), ("review us p10", "us", 10), ("review kr p1", "kr", 1)]:
            d, r = probe("review", C.REVIEW_URL.format(cc=cc, page=page, id=rid), label)
            entries = (d or {}).get("feed", {}).get("entry", []) if isinstance(d, dict) else []
            if isinstance(entries, dict): entries = [entries]
            r["entries"] = len(entries)
            r["entry_keys"] = sorted(entries[0].keys()) if entries else []
            rev[label] = len(entries)
    summary["review_entries"] = rev
    # --- 파생 설정(사람이 검토 후 사용) ---
    ok = [p for p in summary["probes"]]
    def find(label): return next((p for p in ok if p["label"] == label), {})
    games_path = find("us games 경로 추정"); genre_q = find("us top-free 10 genre 쿼리")
    batch = max([k for k, v in batch_ok.items() if v >= k * 0.9] or [1])
    result = {
        "chart_template": tpl,
        "chart_games_filter": "NEEDS_HUMAN_REVIEW",
        "chart_games_candidates": {"games_path_http": games_path.get("http_status", 200), "genre_query_http": genre_q.get("http_status", 200)},
        "lookup_batch": batch,
        "search_offset_supported": "NEEDS_HUMAN_REVIEW",
        "reviews_ok": any(v > 0 for v in rev.values()),
        "reviews_kept": False,
        "note": "자동 판정은 보수적. chart_games_filter/search_offset은 stage2-summary.json을 보고 사람이 true/false로 채운 뒤 stage 3 실행.",
    }
    m.state_dir().mkdir(parents=True, exist_ok=True)
    (m.state_dir() / "stage2-summary.json").write_text(json.dumps(summary, ensure_ascii=False, indent=1))
    (m.state_dir() / "stage2_result.json").write_text(json.dumps(result, ensure_ascii=False, indent=1))
    print("stage2 done. calls used by api:", dict(used), "| cumulative:", m.total_calls())
    print(json.dumps(result, ensure_ascii=False, indent=1))

if __name__ == "__main__":
    if "--execute" not in sys.argv:
        plan(); sys.exit(0)
    m.RUN_CAP = sum(CAPS.values())
    try: run()
    except (m.Halt, m.CapReached) as e:
        print("STOPPED:", e, "| cumulative:", m.total_calls()); sys.exit(2)
