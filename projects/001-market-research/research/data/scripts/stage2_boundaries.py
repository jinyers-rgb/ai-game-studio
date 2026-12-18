"""2단계: 오프셋 이분 탐색으로 연도 경계 계산 -> year_counts.csv (게임 타입 전체, 무료 포함, 수집일 기준).
B(d)=release_date>=d 인 항목 수. 연도 Y 건수 = B(Y-01-01) - B(Y+1-01-01). 2026 은 B(2026-01-01) - B(내일)."""
import json, pathlib, datetime, csv
from queries import Q
from lib_steam import boundary, gallop_boundary, total_count
DATA = pathlib.Path(__file__).resolve().parent.parent
meta = json.loads((DATA/"meta_lists.json").read_text())
D = datetime.date; today = D.today(); tomorrow = today + datetime.timedelta(days=1)
out = []
for slug, tags, g, desc, prim in Q:
    m = meta[slug]; total = total_count(slug, tags)
    need = m["capped"] or prim or slug in ("g03_roguelike_deckbuilder","ctl_platformer","ctl_metroidvania")
    if not need: continue
    B = {}
    B[tomorrow] = boundary(slug, tags, total, tomorrow)
    prev = B[tomorrow]
    for y in (2026, 2025, 2024, 2023):
        d = D(y, 1, 1); B[d] = boundary(slug, tags, total, d, lo=prev); prev = B[d]
    if prim or slug.startswith("ctl") or slug == "g03_roguelike_deckbuilder":
        for y in (2022, 2021):
            d = D(y, 1, 1); B[d] = gallop_boundary(slug, tags, total, d, prev); prev = B[d]
    ys = {}
    ds = sorted(B)
    for i, d in enumerate(ds):
        if d == tomorrow: continue
        nxt = ds[i+1] if i+1 < len(ds) else None  # 정렬 오름차순: 다음은 더 늦은 날짜
    # 연도별 건수
    row = dict(slug=slug, tags=tags, total_count=total, future_dated=B[tomorrow])
    for y in range(2021, 2027):
        d = D(y, 1, 1)
        if d not in B: continue
        later = B[D(y+1, 1, 1)] if y < 2026 else B[tomorrow]
        row[f"y{y}"] = B[d] - later
    # 2026 동일기간(1/1~오늘의 월일) 비교: 전년 같은 기간은 별도 경계가 필요해 생략하고 월일 기준은 목록 CSV에서 계산
    out.append(row); print(row, flush=True)
keys = ["slug","tags","total_count","future_dated"] + [f"y{y}" for y in range(2021, 2027)]
with open(DATA/"year_counts_boundary.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=keys); w.writeheader(); w.writerows(out)
