"""스토어 검색 목록 파싱, 오프셋 경계 탐색 공용 함수."""
import re, json, html, datetime
from common import get
FMT = ["%b %d, %Y", "%b %Y", "%Y"]
def pdate(s):
    s = (s or "").strip()
    for f in FMT:
        try: return datetime.datetime.strptime(s, f).date()
        except ValueError: pass
    return None
def search_url(tags, start, count, term=None):
    u = (f"https://store.steampowered.com/search/results/?query&start={start}&count={count}"
         f"&tags={tags}&category1=998&sort_by=Released_DESC&infinite=1&cc=us&l=english&ndl=1")
    return u
def parse_rows(h):
    rows = []
    for c in h.split('<a href="https://store.steampowered.com/app/')[1:]:
        m = re.search(r'data-ds-appid="(\d+)"', c)
        if not m: continue
        name = html.unescape(re.search(r'class="title">(.*?)</span>', c, re.S).group(1))
        rel = re.search(r'search_released[^>]*>\s*(.*?)\s*</div>', c, re.S).group(1).strip()
        rd = pdate(rel) if rel else None
        fin = re.search(r'data-price-final="(\d+)"', c); fin = int(fin.group(1)) if fin else None
        disc = re.search(r'data-discount="(\d+)"', c); disc = int(disc.group(1)) if disc else 0
        orig = re.search(r'discount_original_price">\$([\d,.]+)', c)
        orig = int(round(float(orig.group(1).replace(",", "")) * 100)) if orig else fin
        rv = re.search(r'(\d+)% of the ([\d,]+) user reviews', html.unescape(c))
        pos, n = (int(rv.group(1)), int(rv.group(2).replace(",", ""))) if rv else (None, 0)
        tg = re.search(r'data-ds-tagids="\[([\d,]*)\]"', c)
        rows.append(dict(appid=int(m.group(1)), name=name, release_text=rel, release_date=rd.isoformat() if rd else "",
                         price_now_cents=fin, price_list_cents=orig, discount_pct=disc, review_count=n, positive_pct=pos,
                         top_tagids=tg.group(1).replace(",", ";") if tg else ""))
    return rows
def page(slug, tags, start, count=100):
    d = json.loads(get(search_url(tags, start, count), f"search_{slug}_{start}.json" if count == 100 else None))
    return d.get("total_count"), parse_rows(d["results_html"])
def total_count(slug, tags):
    d = json.loads(get(search_url(tags, 0, 1), f"tc_{slug}.json")); return d.get("total_count", 0)
_pg = {}
PAGE = 25   # 스토어 검색의 start 값은 25의 배수로 내림 처리됨 [사실: 2026-12-18 실험]
def pg_rows(slug, tags, i, total):
    """i번째 25건 페이지의 행 목록."""
    if i * PAGE >= total: return []
    k = (slug, i)
    if k not in _pg:
        d = json.loads(get(search_url(tags, i * PAGE, PAGE), f"probe_{slug}_p{i}.json"))
        _pg[k] = parse_rows(d["results_html"])
    return _pg[k]
def first_date(slug, tags, i, total):
    ds = [r["release_date"] for r in pg_rows(slug, tags, i, total) if r["release_date"]]
    return datetime.date.fromisoformat(ds[0]) if ds else datetime.date.min
def boundary(slug, tags, total, d, lo=0, hi=None):
    """release_date >= d 인 항목 수. 25건 페이지 단위 이분 탐색 후 경계 페이지를 직접 세어 정확히 계산.
    lo/hi 는 항목 오프셋(힌트): lo 이하에서는 모두 >=d 라고 가정."""
    npages = -(-total // PAGE)
    lo_p = lo // PAGE; hi_p = npages if hi is None else min(npages, -(-hi // PAGE))
    # 불변식: 페이지 lo_p 이전 페이지의 첫 항목은 >= d, 페이지 hi_p 첫 항목은 < d (또는 hi_p==npages)
    while lo_p < hi_p:
        mid = (lo_p + hi_p) // 2
        if first_date(slug, tags, mid, total) < d: hi_p = mid
        else: lo_p = mid + 1
    i = lo_p            # 첫 항목이 d 미만인 최초 페이지(없으면 npages)
    if i == 0: return 0
    rows = pg_rows(slug, tags, i - 1, total)
    cnt = sum(1 for r in rows if r["release_date"] and datetime.date.fromisoformat(r["release_date"]) >= d)
    return (i - 1) * PAGE + cnt
def gallop_boundary(slug, tags, total, d, start_off):
    step, lo = 200, start_off
    hi = lo + step
    while hi < total and first_date(slug, tags, hi // PAGE, total) >= d:
        lo = hi; hi = lo + step; step *= 2
    return boundary(slug, tags, total, d, lo, min(hi, total))
