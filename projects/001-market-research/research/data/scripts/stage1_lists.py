"""1단계: 모든 질의의 목록 수집(2023-01-01까지 또는 상한), list_<slug>.csv + meta_lists.json"""
import csv, json, pathlib, datetime, sys
from queries import Q, CAP_PAGES
from lib_steam import page
DATA = pathlib.Path(__file__).resolve().parent.parent
SINCE = "2023-01-01"; meta = {}
only = sys.argv[1:]
for slug, tags, g, desc, prim in Q:
    if only and slug not in only: continue
    rows, start, total, capped = [], 0, None, False
    while True:
        if start // 100 >= CAP_PAGES: capped = True; break
        total, r = page(slug, tags, start)
        if not r: break
        rows += r; start += 100
        if any(x["release_date"] and x["release_date"] < SINCE for x in r) or start >= total: break
    seen, out = set(), []
    for x in rows:
        if x["appid"] not in seen: seen.add(x["appid"]); out.append(x)
    if out:
        with open(DATA/f"list_{slug}.csv", "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=list(out[0].keys())); w.writeheader(); w.writerows(out)
    oldest = min((x["release_date"] for x in out if x["release_date"]), default="")
    meta[slug] = dict(tags=tags, genre=g, desc=desc, primary=prim, total_count=total, fetched=len(rows), unique=len(out), capped=capped, oldest_date=oldest, calls=start//100)
    print(slug, meta[slug], flush=True)
p = DATA/"meta_lists.json"
old = json.loads(p.read_text()) if p.exists() else {}
old.update(meta); p.write_text(json.dumps(old, ensure_ascii=False, indent=1))
