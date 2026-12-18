"""Steam 스토어 검색(태그 필터, 최신 출시순)에서 태그별 게임 목록을 수집해 CSV로 저장.
사용: python3 collect_search.py <tagid> <slug> [since=2023-01-01] [max_pages]
엔드포인트: store.steampowered.com/search/results/?tags=<id>&category1=998(게임만)&sort_by=Released_DESC&infinite=1
수집 필드: appid, 이름, 출시일, 현재가/정가(USD cent), 할인율, 리뷰 수/긍정%(스토어 표기), 상위 태그 id 최대 7개.
"""
import sys, re, json, html, csv, datetime, pathlib
from common import get
DATA = pathlib.Path(__file__).resolve().parent.parent
tag, slug = sys.argv[1], sys.argv[2]
since = datetime.date.fromisoformat(sys.argv[3]) if len(sys.argv) > 3 else datetime.date(2023, 1, 1)
max_pages = int(sys.argv[4]) if len(sys.argv) > 4 else 200
COUNT = 100
FMT = ["%b %d, %Y", "%b %Y", "%Y"]

def pdate(s):
    s = s.strip()
    for f in FMT:
        try: return datetime.datetime.strptime(s, f).date()
        except ValueError: pass
    return None

rows, stop, start, total = [], False, 0, None
for page in range(max_pages):
    url = (f"https://store.steampowered.com/search/results/?query&start={start}&count={COUNT}"
           f"&tags={tag}&category1=998&sort_by=Released_DESC&infinite=1&cc=us&l=english&ndl=1")
    d = json.loads(get(url, f"search_{slug}_{start}.json"))
    total = d.get("total_count")
    chunks = d["results_html"].split('<a href="https://store.steampowered.com/app/')[1:]
    if not chunks: break
    for c in chunks:
        m = re.search(r'data-ds-appid="(\d+)"', c)
        if not m: continue  # 번들 등
        appid = int(m.group(1))
        name = html.unescape(re.search(r'class="title">(.*?)</span>', c, re.S).group(1))
        rel = re.search(r'search_released[^>]*>\s*(.*?)\s*</div>', c, re.S).group(1).strip()
        rd = pdate(rel) if rel else None
        fin = re.search(r'data-price-final="(\d+)"', c); fin = int(fin.group(1)) if fin else None
        disc = re.search(r'data-discount="(\d+)"', c); disc = int(disc.group(1)) if disc else 0
        orig = re.search(r'discount_original_price">\$([\d,.]+)', c)
        orig = int(round(float(orig.group(1).replace(",", "")) * 100)) if orig else fin
        rv = re.search(r'data-tooltip-html="([^"]*?)(\d+)% of the ([\d,]+) user reviews', html.unescape(c))
        rv = re.search(r'(\d+)% of the ([\d,]+) user reviews', html.unescape(c))
        pos, n = (int(rv.group(1)), int(rv.group(2).replace(",", ""))) if rv else (None, 0)
        tags = re.search(r'data-ds-tagids="\[([\d,]*)\]"', c)
        rows.append(dict(appid=appid, name=name, release_text=rel, release_date=rd.isoformat() if rd else "",
                         price_now_cents=fin, price_list_cents=orig, discount_pct=disc,
                         review_count=n, positive_pct=pos, top_tagids=tags.group(1).replace(",", ";") if tags else ""))
        if rd and rd < since: stop = True
    start += COUNT
    if stop or start >= (total or 0): break
# 중복 제거, since 이전 제외는 집계 단계에서 수행(원본 목록은 그대로 저장)
seen, out = set(), []
for r in rows:
    if r["appid"] not in seen: seen.add(r["appid"]); out.append(r)
out_path = DATA / f"list_{slug}.csv"
with open(out_path, "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=list(out[0].keys())); w.writeheader(); w.writerows(out)
print(f"{slug}: tag={tag} total_count(all-time)={total} fetched={len(rows)} unique={len(out)} -> {out_path.name}")
