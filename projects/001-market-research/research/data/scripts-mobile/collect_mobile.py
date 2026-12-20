"""단계 3: 본 수집. 사용:
  python3 collect_mobile.py plan                       # 호출 수 산출만(네트워크 0)
  python3 collect_mobile.py run charts   --execute --max-calls N
  python3 collect_mobile.py run lookup   --execute --max-calls N
  python3 collect_mobile.py run search   --execute --max-calls N
  python3 collect_mobile.py run reviews  --execute --max-calls N   # review_apps.txt 필요, 리뷰 본문 비보관
--execute 없으면 해당 단계의 예정 호출만 출력한다. 모든 호출은 mcommon.fetch(캐시·상한·레이트·403 중단)를 거친다.
단계 순서: charts -> lookup -> search -> (reviews). 재시작하면 캐시된 URL은 호출하지 않는다.
"""
import sys, json, argparse, urllib.parse, math
import mcommon as m, config as C

def chart_urls(s2):
    tpl = s2.get("chart_template", C.DEFAULT_CHART_TEMPLATE)
    return [(cc, feed, tpl.format(cc=cc, feed=feed, n=C.CHART_SIZE)) for cc in C.COUNTRIES for feed in C.FEEDS]

def chart_ids_by_country():
    """캐시된 차트에서 국가별 앱 ID(순위 순, 중복 제거)."""
    out = {cc: [] for cc in C.COUNTRIES}
    for rec in m.load_manifest():
        if rec.get("stage") != "charts": continue
        p = m.raw_dir() / rec["cache"]
        if not p.exists(): continue
        data = json.loads(p.read_text(encoding="utf-8"))
        for it in data.get("feed", {}).get("results", []):
            i = str(it.get("id", ""))
            if i and i not in out[rec["country"]]: out[rec["country"]].append(i)
    return out

def lookup_urls(s2):
    batch = int(s2.get("lookup_batch", 1))
    urls = []
    for cc, ids in chart_ids_by_country().items():
        for k in range(0, len(ids), batch):
            chunk = ids[k:k + batch]
            urls.append((cc, chunk, C.LOOKUP_URL.format(ids=",".join(chunk), cc=cc)))
    return urls

def search_urls():
    terms = C.search_terms()["genres"]
    urls = []
    for label, per in terms.items():
        for cc in C.COUNTRIES:
            for t in per.get(cc, []):
                urls.append((cc, label, t, C.SEARCH_URL.format(term=urllib.parse.quote(t), cc=cc)))
    return urls

def review_apps():
    p = C.SCRIPTS / "review_apps.txt"
    if not p.exists(): return []
    ids = [l.split("#")[0].strip() for l in p.read_text().splitlines()]
    return [i for i in ids if i][:C.REVIEW_MAX_APPS]

def plan():
    s2 = None
    try: s2 = C.stage2_result()
    except SystemExit as e: print("[경고]", e)
    cu = chart_urls(s2 or {})
    n_chart = len(cu)
    ids = chart_ids_by_country()
    batch = int((s2 or {}).get("lookup_batch", 1))
    n_ids = {cc: len(v) for cc, v in ids.items()}
    est_ids = {cc: C.CHART_SIZE * len(C.FEEDS) for cc in C.COUNTRIES}   # 차트 캐시 없을 때 상한 추정
    base = n_ids if any(n_ids.values()) else est_ids
    n_lookup = sum(math.ceil(v / batch) for v in base.values())
    n_search = len(search_urls())
    n_rev = len(review_apps()) * C.REVIEW_MAX_PAGES
    cached = sum(1 for _ in (m.raw_dir()).glob("*/*.json")) if m.raw_dir().exists() else 0
    print("=== 호출 수 산출 (네트워크 0) ===")
    print(f"차트      = 국가 {len(C.COUNTRIES)} x 피드 {len(C.FEEDS)} = {n_chart}")
    print(f"Lookup    = sum_국가 ceil(차트 앱 수 / 배치 {batch}) = {n_lookup}  (앱 수 {base})")
    print(f"Search    = sum_장르 sum_국가 len(검색어) = {n_search}")
    print(f"리뷰 RSS  = 앱 {len(review_apps())} x 최대 {C.REVIEW_MAX_PAGES}p = {n_rev} (review_apps.txt 없으면 0)")
    tot = n_chart + n_lookup + n_search
    print(f"본 수집 합계(리뷰 제외) = {tot}, 리뷰 포함 최대 = {tot + n_rev}")
    print(f"누적 카운터 = {m.total_calls()} / {m.HARD_CAP} (단계 2 사용분 포함), HALT={m.is_halted()}, 캐시 파일 {cached}")
    print(f"예상 소요 = 합계 x {m.MIN_INTERVAL}s = 약 {(tot + n_rev) * m.MIN_INTERVAL / 60:.0f}분")

def run(stage, execute, max_calls):
    s2 = C.stage2_result()
    if not isinstance(s2.get("chart_games_filter"), bool):
        raise SystemExit("stage2_result.json의 chart_games_filter가 true/false로 확정되지 않았습니다(사람 검토 필요).")
    if stage == "charts":
        todo = [("charts", cc, feed, u) for cc, feed, u in chart_urls(s2)]
    elif stage == "lookup":
        todo = [("lookup", cc, ",".join(ch[:3]) + ("..." if len(ch) > 3 else ""), u) for cc, ch, u in lookup_urls(s2)]
    elif stage == "search":
        todo = [("search", cc, f"{label}:{t}", u) for cc, label, t, u in search_urls()]
    elif stage == "reviews":
        if not s2.get("reviews_ok"): raise SystemExit("소량 검증에서 리뷰 RSS 생존이 확인되지 않아 중단.")
        todo = [("reviews", "us", f"{i}:p{p}", C.REVIEW_URL.format(cc="us", page=p, id=i)) for i in review_apps() for p in range(1, C.REVIEW_MAX_PAGES + 1)]
    else:
        raise SystemExit("unknown stage")
    print(f"[{stage}] 예정 {len(todo)}건. 누적 {m.total_calls()}/{m.HARD_CAP}")
    if not execute:
        for t in todo[:5]: print("  ", t[3])
        print("  ... (실행하려면 --execute --max-calls N)"); return
    if max_calls is None: raise SystemExit("--max-calls N 필수(사전 보고한 호출 수)")
    m.RUN_CAP = max_calls; m.RUN_CALLS = 0
    done = 0; skip_app = set()
    for st, cc, label, url in todo:
        appid = None
        if st == "reviews":
            appid = label.split(":")[0]
            if appid in skip_app: continue
        try:
            sub = "reviews_tmp" if st == "reviews" else st
            meta = {"stage": st, "country": cc, "label": label}
            if st == "lookup": meta["ids"] = url.split("id=")[1].split("&")[0].split(",")
            if st == "search":
                meta["genre_label"], meta["term"] = label.split(":", 1)
            text, cached = m.fetch(url, subdir=sub, meta=meta, keep=True, purpose=stage)
        except (m.Halt, m.CapReached) as e:
            print(f"STOPPED after {done}건: {e} | 누적 {m.total_calls()}"); sys.exit(2)
        done += 1
        if st == "reviews":
            try: d = json.loads(text)
            except Exception: d = {}
            ent = d.get("feed", {}).get("entry", []) if isinstance(d, dict) else []
            if not ent: skip_app.add(appid)       # 빈 페이지면 해당 앱의 이후 페이지 생략
        if done % 20 == 0: print(f"  진행 {done}/{len(todo)} 누적 {m.total_calls()}/{m.HARD_CAP}", flush=True)
    print(f"[{stage}] 완료 {done}건 | 이번 실행 실호출 {m.RUN_CALLS} | 누적 {m.total_calls()}")

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("plan")
    r = sub.add_parser("run"); r.add_argument("stage", choices=["charts", "lookup", "search", "reviews"])
    r.add_argument("--execute", action="store_true"); r.add_argument("--max-calls", type=int)
    a = ap.parse_args()
    plan() if a.cmd == "plan" else run(a.stage, a.execute, a.max_calls)
