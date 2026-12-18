"""전체 집계 -> ../tables_full.md, ../deckbuilding_verification.md
정의: 대상=타입 game, 2023-01-01~수집일 출시. 유료=정가>0, 무료=정가0(별도 행). 성숙 코호트=수집일 -183일 이전 출시.
리뷰 수=스토어 표기 [사실]; 소유자=SteamSpy 구간 [외부 추정]."""
import json, pathlib, datetime, re
import pandas as pd, numpy as np
from queries import Q
DATA = pathlib.Path(__file__).resolve().parent.parent
today = datetime.date.today(); TODAY = today.isoformat(); MATURE = (today - datetime.timedelta(days=183)).isoformat()
meta = json.loads((DATA/"meta_lists.json").read_text())
bnd = pd.read_csv(DATA/"year_counts_boundary.csv").set_index("slug") if (DATA/"year_counts_boundary.csv").exists() else pd.DataFrame()
def fmt(df):
    def f(v):
        if v is None or (isinstance(v, float) and np.isnan(v)): return ""
        if isinstance(v, (float, np.floating)): return f"{v:,.1f}" if v != int(v) else f"{int(v):,}"
        if isinstance(v, (int, np.integer)): return f"{v:,}"
        return str(v)
    L = ["| " + " | ".join(map(str, df.columns)) + " |", "|" + "---|" * len(df.columns)]
    L += ["| " + " | ".join(f(v) for v in r) + " |" for r in df.itertuples(index=False)]
    return "\n".join(L)
def share(s, p):
    s = s.sort_values(ascending=False); k = max(1, int(np.ceil(len(s) * p))); t = s.sum()
    return s.iloc[:k].sum() / t if t else np.nan
pc = lambda x: "" if pd.isna(x) else f"{x:.1%}"
L = {}; 
for slug, tags, g, desc, prim in Q:
    d = pd.read_csv(DATA/f"list_{slug}.csv"); d = d[(d.release_date >= "2023-01-01") & (d.release_date <= TODAY)].drop_duplicates("appid"); d["year"] = d.release_date.str[:4]
    L[slug] = d
foot = f"\n*수집일 {TODAY}, 호스트 store.steampowered.com(검색 JSON)/steamspy.com. 스토어 태그 기준 목록이며 태그 부여 소급 가능성이 있음. 전부 [사실: 스토어 표기값] 외 SteamSpy 열은 [외부 추정].*\n"
out = [f"# 전체 수집 집계 표 (자동 생성, 기준일 {TODAY})\n", "정의·한계는 collection-report.md 참조. 장르 평가·추천 없음.\n"]
# ---- 표 A
rowsA = []
for slug, tags, g, desc, prim in Q:
    m = meta[slug]; d = L[slug]; cap = m["capped"]
    r = {"질의": desc, "slug": slug, "전체 total_count(전 기간)": m["total_count"], "상한": "도달" if cap else ""}
    if not cap:
        for y in "2023 2024 2025 2026".split():
            r[f"{y} 유료"] = int(((d.year == y) & (d.price_list_cents > 0)).sum()); r[f"{y} 무료"] = int(((d.year == y) & (d.price_list_cents == 0)).sum())
        md = today.strftime("%m-%d"); same = lambda y: int(((d.release_date >= f"{y}-01-01") & (d.release_date <= f"{y}-{md}") & (d.price_list_cents > 0)).sum())
        r["유료 1/1~오늘: 2024"] = same(2024); r["2025"] = same(2025); r["2026"] = same(2026)
        r["동일기간 증가율 25→26"] = pc(same(2026) / same(2025) - 1) if same(2025) else ""
    else:
        r["목록 범위"] = f"{m['oldest_date']} ~ {TODAY} (연도 비교 제외)"
    if slug in bnd.index:
        b = bnd.loc[slug]
        for y in range(2021, 2027):
            if f"y{y}" in b and not pd.isna(b[f"y{y}"]): r[f"경계탐색 {y}(유·무료 합)"] = int(b[f"y{y}"])
    rowsA.append(r)
A = pd.DataFrame(rowsA)
out += ["\n## 표 A. 질의×연도 출시 수\n", "'유료/무료'는 수집 목록 기준(상한 도달 질의는 공란). '경계탐색'은 오프셋 이분 탐색으로 구한 해당 연도 출시 수(유료+무료, 타입 game)이며 상한 영향이 없다. 2026은 연중(수집일까지).\n"]
for chunk in (A.columns[:16], ):
    pass
out.append(fmt(A.fillna("")) + "\n" + foot)
# ---- 표 B
def metrics(r):
    return {"게임 수": len(r), "리뷰≥1": pc((r >= 1).mean()), "≥10": pc((r >= 10).mean()), "≥100": pc((r >= 100).mean()), "≥1000": pc((r >= 1000).mean()),
            "중앙값": r.median(), "P75": r.quantile(.75), "P90": r.quantile(.90), "P95": r.quantile(.95), "≥1건만의 중앙값": r[r >= 1].median() if (r >= 1).any() else np.nan,
            "상위1% 점유": pc(share(r, .01)), "상위5%": pc(share(r, .05)), "상위10%": pc(share(r, .10)), "대형작(상위5%) 제외 중앙값": r[r < r.quantile(.95)].median() if len(r) > 20 else np.nan}
rowsB = []
for slug, tags, g, desc, prim in Q:
    d = L[slug]; cap = meta[slug]["capped"]; note = f"상한 도달·{meta[slug]['oldest_date']} 이후 목록" if cap else ""
    for lab, dd in [("전체", d), ("성숙", d[d.release_date <= MATURE])]:
        for kind, k in [("유료", dd[dd.price_list_cents > 0]), ("무료", dd[dd.price_list_cents == 0])]:
            if len(k) >= 5: rowsB.append({"질의": desc, "코호트": lab, "구분": kind, **metrics(k.review_count), "비고": note})
out += ["\n## 표 B. 성과 분포 (스토어 리뷰 수) — 1차 지표: ≥100 비율, P90\n", "성숙=출시 후 6개월 경과(~%s). 5건 미만 구분은 생략.\n" % MATURE, fmt(pd.DataFrame(rowsB)) + "\n" + foot]
# ---- 표 C
rowsC = []
for slug, tags, g, desc, prim in Q:
    d = L[slug]; d = d[d.price_list_cents > 0]; p = d.price_list_cents / 100
    bins = pd.cut(p, [0, 5, 10, 15, 20, 1e9], right=False, labels=["$0-5", "5-10", "10-15", "15-20", "20+"])
    r = {"질의": desc, "유료 수": len(d), "정가 중앙값": p.median(), "P25": p.quantile(.25), "P75": p.quantile(.75)}
    for k, v in bins.value_counts(normalize=True).sort_index().items(): r[f"비중 {k}"] = pc(v)
    g100 = (d.review_count >= 100).groupby(bins, observed=False).mean()
    for k, v in g100.items(): r[f"≥100 비율 {k}"] = pc(v)
    rowsC.append(r)
out += ["\n## 표 C. 가격 분포 (유료, 수집 시점 정가·초기 출시가 아님, USD)\n", fmt(pd.DataFrame(rowsC)) + "\n" + foot]
# ---- 표 D
rowsD = []
for slug, tags, g, desc, prim in Q:
    d = L[slug]
    for lab, th in [("리뷰≥10", 10), ("리뷰≥100", 100)]:
        e = d[d.review_count >= th]
        if len(e) >= 5: rowsD.append({"질의": desc, "대상": lab, "게임 수": len(e), "긍정% P25": e.positive_pct.quantile(.25), "중앙값": e.positive_pct.median(), "P75": e.positive_pct.quantile(.75), "P90": e.positive_pct.quantile(.9)})
out += ["\n## 표 D. 긍정 비율 분포 (스토어 표기, 유·무료 포함)\n", fmt(pd.DataFrame(rowsD)) + "\n" + foot]
# ---- 표 B' (표본)
OWN = lambda s: s if s in ("0 .. 20,000",) else "20,000 이상"
NAMEMAP = {}
rowsO, rowsI = [], []
pubs = json.loads((DATA/"major_publishers.json").read_text()); indie_major = pubs["major"]; mid_pubs = pubs["mid_indie_publisher"]
nm = lambda s: re.sub(r"[^a-z0-9]", "", str(s).lower())
major = [nm(x) for x in indie_major]; mid = [nm(x) for x in mid_pubs]
def tier(dev, pub):
    if any(m and (m in nm(dev) or m in nm(pub)) for m in major): return "비인디(대형 퍼블리셔 목록)"
    if any(m in nm(pub) for m in mid): return "중견 인디 퍼블리셔(목록)"
    if nm(dev) == nm(pub) or not str(pub).strip() or str(pub) == "nan": return "자체 배급(개발사=퍼블리셔)"
    return "외부 퍼블리셔(대형 아님)"
for slug, tags, g, desc, prim in Q:
    f = DATA/f"sample_{slug}.csv"
    if not f.exists(): continue
    s = pd.read_csv(f); d = L[slug]; pop = {"ge1000": (d.review_count >= 1000).sum(), "100-999": ((d.review_count >= 100) & (d.review_count < 1000)).sum(), "lt100": (d.review_count < 100).sum()}
    s_ = s[s.stratum.notna() & (s.stratum != "")]
    s_ = s_.assign(low=(s_.owners_range == "0 .. 20,000"), tier=[tier(a, b) for a, b in zip(s_.developer, s_.publisher)])
    w = {k: pop[k] / max(1, (s_.stratum == k).sum()) for k in pop}
    s_["w"] = s_.stratum.map(w)
    for k in ("ge1000", "100-999", "lt100"):
        x = s_[s_.stratum == k]
        if len(x): rowsO.append({"질의": desc, "층": k, "층 모집단": int(pop[k]), "표본": len(x), "소유자 0~20K 구간 비율": pc(x.low.mean()), "20K 이상 구간 비율": pc(1 - x.low.mean()), "플레이타임 중앙값(분, 평균 아님·외부 추정)": x.median_forever_min.median(), "자체 배급 비율": pc((x.tier == "자체 배급(개발사=퍼블리셔)").mean()), "외부 퍼블리셔": pc((x.tier == "외부 퍼블리셔(대형 아님)").mean()), "중견 인디 퍼블리셔": pc((x.tier.str.startswith("중견")).mean()), "비인디(목록)": pc((x.tier.str.startswith("비인디")).mean())})
    if len(s_):
        rowsO.append({"질의": desc, "층": "가중 합산(모집단 비례)", "층 모집단": int(sum(pop.values())), "표본": len(s_), "소유자 0~20K 구간 비율": pc(np.average(s_.low, weights=s_.w)), "20K 이상 구간 비율": pc(1 - np.average(s_.low, weights=s_.w)),
                      "자체 배급 비율": pc(np.average(s_.tier == "자체 배급(개발사=퍼블리셔)", weights=s_.w)), "외부 퍼블리셔": pc(np.average(s_.tier == "외부 퍼블리셔(대형 아님)", weights=s_.w)), "중견 인디 퍼블리셔": pc(np.average(s_.tier.str.startswith("중견"), weights=s_.w)), "비인디(목록)": pc(np.average(s_.tier.str.startswith("비인디"), weights=s_.w))})
out += ["\n## 표 B'. 소유자 구간·플레이타임·인디 후보 (층화 표본)\n",
        "층화 표본은 모집단 비례가 아니므로 층별 값을 우선 보고, '가중 합산'은 층 모집단 비율로 보정한 참고치(표본 작아 오차 큼, 10개 층 미만 가능). 소유자는 SteamSpy 구간 [외부 추정]; 구간 `0 .. 20,000`이 최저 구간. 인디 후보 규칙은 collection-report.md 참조.\n",
        fmt(pd.DataFrame(rowsO).fillna("")) + "\n" + foot]
# ---- 표 E
E = []
for slug, tags, g, desc, prim in Q:
    f = DATA/f"sample_{slug}.csv"
    if not f.exists(): continue
    s = pd.read_csv(f); s = s[s.in_table_E == True]; s.insert(0, "genre_query", slug); E.append(s[["genre_query","appid","name","release_date","price_list_cents","review_count","positive_pct","developer","publisher","top_tagids"]])
if E: pd.concat(E).to_csv(DATA/"table_E_lowperf.csv", index=False)
out += ["\n## 표 E. 저성과 무작위 표본\n", "별도 파일 `table_E_lowperf.csv` (장르 질의당 최대 30건, P10~P50 리뷰 구간 유료 게임, 시드 42). top_tagids는 태그 id(이름은 collection-report의 매핑 참조).\n"]
# ---- 표 M
base = {"g01_rpg_x_storyrich": 1742, "g02_rpg_x_turnbasedcombat": 4325, "deckbuilding": 32322, "g04_roguelike": 1716, "g05_management": 12472, "g06_detective": 5613, "g07_narrative": 7702, "visual_novel": 3799,
        "g09_puzzle": 1664, "g10_idler": 615955, "g11_bullet_heaven": 723991, "g12_cozy": 97376, "g13_tower_defense": 1645, "g14_psychological_horror": 1721, "g15_automation": 255534}
rowsM = []
for slug in base:
    d = L[slug]; r = {"목록(행) \\ 상위7태그 포함(열)": slug, "게임 수": len(d)}
    ids = d.top_tagids.astype(str).str.split(";")
    for s2, t in base.items(): r[s2.replace("g0","").replace("g1","")[:12]] = pc(ids.apply(lambda x: str(t) in x).mean())
    rowsM.append(r)
out += ["\n## 표 M. 중복 매트릭스 (행 목록 중 상위 7개 태그에 열 태그가 포함된 비율)\n", "열 태그: " + ", ".join(f"{k}={v}" for k, v in base.items()) + ". 상위 7개 태그만 보유하므로 하한 성격.\n", fmt(pd.DataFrame(rowsM)) + "\n" + foot]
CORRECTION_NOTE = ""  # 정정 주석은 tables_full.md 말미에 수동 추가됨(재생성 시 additional_tables 0장 참조). 재생성하면 사라지므로 note를 다시 붙일 것.
(DATA/"tables_full.md").write_text("\n".join(out), encoding="utf-8")
# ---- 덱빌딩 검증
v = [f"# 덱빌딩 2026 급증 검증 (자동 생성, 기준일 {TODAY})\n", "사양 §4 검증 1~3 수행. 4(4주 후 재수집)는 미수행. 5(외부 교차)는 기획자 몫. 해석 없이 수치만.\n"]
d = L["deckbuilding"]; d["pos"] = d.top_tagids.astype(str).apply(lambda x: (x.split(";").index("32322") + 1) if "32322" in x.split(";") else 8)
t1 = d.groupby("year").pos.value_counts(normalize=True).unstack(fill_value=0).map(lambda x: f"{x:.1%}"); t1.columns = [f"{c}번째" if c < 8 else "상위7 밖" for c in t1.columns]
v += ["\n## 검증 1. 상위 7개 태그 중 Deckbuilding 위치 (연도별 비율)\n", fmt(t1.reset_index().rename(columns={"year": "연도"})) + "\n"]
d["month"] = d.release_date.str[:7]
rows2 = []
for s in ["deckbuilding", "g03_roguelike_deckbuilder", "g04_roguelike_x_deckbuilding", "ctl_platformer", "ctl_metroidvania", "visual_novel", "g04_roguelike"]:
    x = L[s]; r = {"질의": meta[s]["desc"], "상한": "도달" if meta[s]["capped"] else ""}
    if meta[s]["capped"]: rows2.append({**r, "비고": "상한 도달, 연도 비교 불가(경계탐색 열 사용)"}); continue
    for y in "2023 2024 2025 2026".split(): r[y] = int((x.year == y).sum())
    rows2.append(r)
v += ["\n## 검증 2. 대조 태그 연도별 건수 (목록 기준, 유·무료 합)\n", fmt(pd.DataFrame(rows2).fillna("")) + "\n"]
if "deckbuilding" in bnd.index: v.append(f"\n경계탐색(오프셋 이분 탐색) 연도별 Deckbuilding 건수: {bnd.loc['deckbuilding'].to_dict()}\n")
rows3 = []
for y, x in d.groupby("year"):
    p = x[x.price_list_cents > 0]
    rows3.append({"연도": y, "게임 수": len(x), "리뷰 중앙값": x.review_count.median(), "리뷰<10 비율": pc((x.review_count < 10).mean()), "리뷰≥100 비율": pc((x.review_count >= 100).mean()), "유료 정가 중앙값 $": p.price_list_cents.median() / 100, "정가 $5 미만 비율": pc((p.price_list_cents < 500).mean()), "무료 비율": pc((x.price_list_cents == 0).mean())})
v += ["\n## 검증 3. 연도별 리뷰·가격 (Deckbuilding, 2026은 대부분 미성숙)\n", fmt(pd.DataFrame(rows3)) + "\n"]
m26 = d[d.year == "2026"].groupby("month").agg(n=("appid", "size"), 리뷰중앙값=("review_count", "median"), 하위태그비율=("pos", lambda s: (s >= 5).mean()))
m26["하위태그비율"] = m26["하위태그비율"].map(pc)
v += ["\n### 2026 월별\n", fmt(m26.reset_index()) + "\n"]
(DATA/"deckbuilding_verification.md").write_text("\n".join(v), encoding="utf-8")
print("ok", len(out))
