"""집계 (네트워크 0). 입력: raw-mobile 캐시 + manifest. 출력: data/mobile/*.csv (집계만 커밋 대상).
  python3 aggregate_mobile.py apps     -> chart_concentration.csv, ratingcount_distribution.csv, aggregate_checks.json
  python3 aggregate_mobile.py reviews  -> reviews_summary.csv (본문 없음)
설계 주의(Steam 때 교훈): userRatingCount 필드 누락은 0으로 취급하되 n_missing_count로 따로 센다.
집계 후 값 분포의 최솟값/누락 수를 aggregate_checks.json에 기록한다. 다운로드·매출이 아니라 '평점 수' 지표다."""
import sys, json, math
import numpy as np, pandas as pd
import mcommon as m, config as C, classify as K

def _load(path): return json.loads((m.raw_dir() / path).read_text(encoding="utf-8"))

def is_game(row):
    g = row.get("genreIds") or []
    return str(C.GAMES_GENRE_ID) in [str(x) for x in g] or row.get("primaryGenreName") == "Games"

def load_apps(manifest=None):
    manifest = manifest if manifest is not None else m.load_manifest()
    rows = {}   # (cc, appid) -> dict ; lookup이 search보다 우선
    labels = {}  # (cc, appid) -> set(search genre labels)
    for rec in manifest:
        if rec.get("stage") not in ("lookup", "search"): continue
        p = m.raw_dir() / rec["cache"]
        if not p.exists(): continue
        for r in _load(rec["cache"]).get("results", []):
            if r.get("kind", "software") not in ("software", "mac-software") and "trackId" not in r: continue
            key = (rec["country"], str(r.get("trackId")))
            if rec["stage"] == "lookup" or key not in rows: rows[key] = dict(r, _country=rec["country"])
            if rec["stage"] == "search": labels.setdefault(key, set()).add(rec.get("genre_label"))
    return rows, labels

def to_df(rows, labels, rules):
    recs = []
    for (cc, aid), r in rows.items():
        cnt = r.get("userRatingCount")
        recs.append({"country": cc, "appid": aid, "name": r.get("trackName"), "seller": r.get("sellerName") or r.get("artistName"),
                     "price": r.get("price"), "avg_rating": r.get("averageUserRating"),
                     "rating_count": 0 if cnt is None else int(cnt), "count_missing": cnt is None,
                     "release": (r.get("releaseDate") or "")[:10], "is_game": is_game(r),
                     "apple_genres": [g for g in (r.get("genres") or []) if g not in ("Games",)],
                     "search_labels": sorted(labels.get((cc, aid), [])), "rule_labels": K.classify(r, rules)})
    return pd.DataFrame(recs)

def gini(x):
    x = np.sort(np.asarray(x, float)); n = len(x)
    if n == 0 or x.sum() == 0: return float("nan")
    return float((2 * np.arange(1, n + 1) - n - 1).dot(x) / (n * x.sum()))

def conc_rows(manifest, df):
    out = []
    for rec in manifest:
        if rec.get("stage") != "charts": continue
        data = _load(rec["cache"]); items = data.get("feed", {}).get("results", [])
        ids = [str(i.get("id")) for i in items]
        sub = df[(df.country == rec["country"]) & (df.appid.isin(ids)) & df.is_game] if len(df) else df
        n_unmatched = len(set(ids) - set(df[df.country == rec["country"]].appid)) if len(df) else len(ids)
        cnt = np.sort(sub.rating_count.values)[::-1] if len(sub) else np.array([])
        tot = cnt.sum()
        sh = (cnt / tot) if tot > 0 else cnt
        sellers = sub.seller.value_counts() if len(sub) else pd.Series(dtype=int)
        out.append({"country": rec["country"], "feed": rec["label"], "chart_n": len(ids), "unmatched_in_lookup": n_unmatched,
                    "games_n": len(sub), "ratings_sum": int(tot),
                    "top1_share": round(float(sh[:1].sum()), 4), "top5_share": round(float(sh[:5].sum()), 4), "top10_share": round(float(sh[:10].sum()), 4),
                    "hhi": round(float((sh ** 2).sum()), 4) if len(sh) else None, "gini": round(gini(cnt), 4) if len(cnt) else None,
                    "distinct_sellers": int(len(sellers)), "sellers_with_2plus_titles": int((sellers >= 2).sum()),
                    "note": "평점 수 기준(다운로드 아님). 차트 상위 100 한정 = 생존자 편향."})
    return pd.DataFrame(out)

def dist_row(source, cc, group, s, miss):
    v = s.values
    r = {"source": source, "country": cc, "group": group, "n": len(v), "n_missing_count": int(miss),
         "min": int(v.min()), "p25": float(np.percentile(v, 25)), "median": float(np.median(v)),
         "p75": float(np.percentile(v, 75)), "p90": float(np.percentile(v, 90)), "max": int(v.max())}
    for t in C.RATING_THRESHOLDS: r[f"share_ge_{t}"] = round(float((v >= t).mean()), 4)
    return r

def dist_rows(manifest, df):
    out = []
    g = df[df.is_game] if len(df) else df
    for cc, d in g.groupby("country"):
        out.append(dist_row("all_games_collected", cc, "all", d.rating_count, d.count_missing.sum()))
        for lab, dd in d.explode("search_labels").dropna(subset=["search_labels"]).groupby("search_labels"):
            out.append(dist_row("search_seed_label(PROVISIONAL)", cc, lab, dd.rating_count, dd.count_missing.sum()))
        for lab, dd in d.explode("apple_genres").dropna(subset=["apple_genres"]).groupby("apple_genres"):
            out.append(dist_row("apple_subgenre", cc, lab, dd.rating_count, dd.count_missing.sum()))
        for lab, dd in d.explode("rule_labels").groupby("rule_labels"):
            out.append(dist_row("classified_rules", cc, lab, dd.rating_count, dd.count_missing.sum()))
    return pd.DataFrame(out)

def run_apps():
    manifest = m.load_manifest(); rules = K.load_rules()
    rows, labels = load_apps(manifest); df = to_df(rows, labels, rules)
    m.out_dir().mkdir(parents=True, exist_ok=True)
    conc = conc_rows(manifest, df); dist = dist_rows(manifest, df)
    conc.to_csv(m.out_dir() / "chart_concentration.csv", index=False); dist.to_csv(m.out_dir() / "ratingcount_distribution.csv", index=False)
    checks = {"apps_total": len(df), "games": int(df.is_game.sum()) if len(df) else 0,
              "count_missing_total": int(df.count_missing.sum()) if len(df) else 0,
              "min_rating_count_nonmissing": int(df[~df.count_missing].rating_count.min()) if len(df) and (~df.count_missing).any() else None,
              "rules_version": (rules or {}).get("version", "UNSET"),
              "calls_used": m.total_calls() if m.state_dir().exists() else 0}
    (m.out_dir() / "aggregate_checks.json").write_text(json.dumps(checks, indent=1))
    print(json.dumps(checks))

def parse_review_entries(text):
    d = json.loads(text); ent = d.get("feed", {}).get("entry", []) if isinstance(d, dict) else []
    if isinstance(ent, dict): ent = [ent]
    out = []
    for e in ent:
        if "im:rating" not in e: continue       # 구형 피드의 첫 항목이 앱 메타일 수 있음
        out.append({"rating": int(e["im:rating"]["label"]), "date": (e.get("updated", {}).get("label") or "")[:10],
                    "len": len(e.get("content", {}).get("label", "")) + len(e.get("title", {}).get("label", ""))})
    return out

def run_reviews():
    per = {}
    for rec in m.load_manifest():
        if rec.get("stage") != "reviews": continue
        p = m.raw_dir() / rec["cache"]
        if p.exists():
            aid = rec["label"].split(":")[0]; per.setdefault(aid, []).extend(parse_review_entries(p.read_text(encoding="utf-8")))
    rows = []
    for aid, rs in per.items():
        if not rs: continue
        h = [sum(1 for r in rs if r["rating"] == k) for k in range(1, 6)]
        rows.append({"appid": aid, "n_reviews": len(rs), "r1": h[0], "r2": h[1], "r3": h[2], "r4": h[3], "r5": h[4],
                     "date_min": min(r["date"] for r in rs), "date_max": max(r["date"] for r in rs), "mean_text_len": round(sum(r["len"] for r in rs) / len(rs), 1)})
    m.out_dir().mkdir(parents=True, exist_ok=True)
    pd.DataFrame(rows).to_csv(m.out_dir() / "reviews_summary.csv", index=False); print("reviews apps:", len(rows))

if __name__ == "__main__":
    {"apps": run_apps, "reviews": run_reviews}[sys.argv[1]]()
