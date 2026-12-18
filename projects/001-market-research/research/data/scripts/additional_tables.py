"""기획자 추가 집계 요청 R1, R2, R4, R5, R6, R7, R8 + 리뷰 표기 정의 확인. 네트워크 호출 0회.
입력: ../list_*.csv, ../sample_*.csv, ../raw/spy_*.json(캐시 읽기만). 출력: ../additional-tables.md, ../r*.csv
기준일은 수집일로 고정(재실행해도 동일 결과). 장르 평가·추천 없음.
"""
import json, pathlib, random, datetime
import numpy as np, pandas as pd
from queries import Q

DATA = pathlib.Path(__file__).resolve().parent.parent
ASOF = "2026-12-18"                       # 수집일 (고정)
MATURE = "2026-06-18"                     # 수집일 -183일 (표 B 정의와 동일)
SEED = 42
meta = json.loads((DATA / "meta_lists.json").read_text())
DESC = {s: d for s, _, _, d, _ in Q}
PRIM = [s for s, _, _, _, p in Q if p]

def load(slug):
    d = pd.read_csv(DATA / f"list_{slug}.csv")
    d = d[(d.release_date >= "2023-01-01") & (d.release_date <= ASOF)].drop_duplicates("appid").copy()
    d["year"] = d.release_date.str[:4]
    return d
L = {s: load(s) for s, *_ in Q}
pc = lambda x: "" if pd.isna(x) else f"{x:.1%}"
def md(df):
    def f(v):
        if v is None or (isinstance(v, float) and np.isnan(v)): return ""
        if isinstance(v, (float, np.floating)): return f"{v:,.1f}" if v != int(v) else f"{int(v):,}"
        if isinstance(v, (int, np.integer)): return f"{v:,}"
        return str(v)
    out = ["| " + " | ".join(map(str, df.columns)) + " |", "|" + "---|" * len(df.columns)]
    out += ["| " + " | ".join(f(v) for v in r) + " |" for r in df.itertuples(index=False)]
    return "\n".join(out)
def share(s, p):
    s = s.sort_values(ascending=False); k = max(1, int(np.ceil(len(s) * p))); t = s.sum()
    return s.iloc[:k].sum() / t if t else np.nan
O = []   # 출력 줄

# ============ 0. 리뷰 표기 정의 확인 ============
allr = pd.concat([L[s][["appid", "review_count"]] for s in L]).drop_duplicates("appid")
vc = allr.review_count
rows0 = [{"항목": "전 질의 합집합 게임 수(2023-01-01 이후)", "값": len(allr)},
         {"항목": "리뷰 표기 0건", "값": int((vc == 0).sum())},
         {"항목": "리뷰 표기 1~9건", "값": int(vc.between(1, 9).sum())},
         {"항목": "리뷰 표기 10건 이상", "값": int((vc >= 10).sum())},
         {"항목": "표기된 값 중 최솟값(1건 이상)", "값": int(vc[vc > 0].min())}]
# SteamSpy 합계로 교차(표본 CSV에 있는 게임 중 목록 표기 0건)
S = pd.concat([pd.read_csv(f) for f in DATA.glob("sample_*.csv")]).drop_duplicates("appid")
S["spy_tot"] = S.spy_positive.fillna(0) + S.spy_negative.fillna(0)
z = S[S.review_count == 0].copy(); z["year"] = z.release_date.astype(str).str[:4]
cross = pd.DataFrame({"목록 표기 0건 표본 수": [len(z)], "SteamSpy 합계 0": [int((z.spy_tot == 0).sum())],
                      "SteamSpy 합계 1~9": [int(z.spy_tot.between(1, 9).sum())], "SteamSpy 합계 10 이상": [int((z.spy_tot >= 10).sum())]})
zy = z.groupby("year").agg(n=("appid", "size"), spy_1_9=("spy_tot", lambda s: int(s.between(1, 9).sum())), spy_0=("spy_tot", lambda s: int((s == 0).sum()))).reset_index()
zy["1~9 비율(표본 내)"] = (zy.spy_1_9 / zy.n).map(pc)
nz = S[(S.review_count >= 10) & (S.review_count < 30)]
diff = (nz.spy_tot - nz.review_count)
O += ["## 0. 리뷰 표기 정의 확인 (표 B '리뷰≥1' = '≥10' 문제)\n",
      "**결론 [사실]**: 스토어 검색 결과 JSON은 리뷰 10건 미만 게임의 리뷰 요약(`search_review_summary`)을 제공하지 않아, 파서가 이를 `review_count=0`으로 기록했다. 따라서 `review_count=0`은 \"리뷰 0건\"이 아니라 \"리뷰 0~9건\"이다. 목록 전체에서 1~9 값은 한 건도 없다(아래 표).\n",
      md(pd.DataFrame(rows0)) + "\n",
      "교차 확인(SteamSpy appdetails의 positive+negative, 층화 표본·표 E CSV 내 목록 표기 0건 게임):\n", md(cross) + "\n",
      f"- 즉 목록 표기 0건 {len(z)}건 중 SteamSpy 합계가 1~9인 게임이 {int(z.spy_tot.between(1, 9).sum())}건({z.spy_tot.between(1, 9).mean():.1%}) 존재 [사실: 표본, 외부 추정치와의 비교]. SteamSpy 합계 0이 \"실제 0건\"이라는 뜻은 아니다: SteamSpy는 신작 데이터 갱신이 늦거나 스토어와 합계가 다를 수 있다. 리뷰 10~29건 표기 게임(n={len(nz)})에서 SteamSpy 합계 − 스토어 표기의 중앙값은 {diff.median():.0f}로, **SteamSpy가 스토어보다 작게 잡히는 경향**이 있다. 따라서 \"실제로 1~9건인 비율\"은 표본에서 본 {z.spy_tot.between(1, 9).mean():.0%}가 하한에 가깝고 정확한 값은 알 수 없다 [추정]. 이 표본은 층화(리뷰 100 미만 층 40건/질의)와 표 E 추출이라 모집단 비율이 아니다.\n",
      "출시 연도별(표본 내 목록 표기 0건 게임, 연도별 n이 작을 수 있음):\n", md(zy[["year", "n", "spy_1_9", "spy_0", "1~9 비율(표본 내)"]].rename(columns={"year": "출시연도", "n": "표본 수", "spy_1_9": "SteamSpy 1~9", "spy_0": "SteamSpy 0"})) + "\n",
      "**영향 범위**\n",
      "- `tables_full.md` 표 B의 `리뷰≥1` 열은 정의상 `≥10`과 같다(열 이름이 잘못됨). `≥1건만의 중앙값` 열은 실제로는 \"리뷰 10건 이상 표기된 게임만의 중앙값\"이다. 두 열의 수치 자체는 지우지 않고 유지하되 위 의미로 읽어야 한다. `리뷰<10 비율`(검증 3 등) = `1 − ≥10`은 유효하다(0건과 1~9건의 합).\n",
      "- 표 E(저성과 무작위 표본): P10~P50 구간 선택이 \"리뷰 0건 게임\"이 아니라 **\"표기 0건(=0~9건) 게임\"**에서 추출된 것이다. 이전 보고의 \"리뷰 0건 게임\" 표현은 \"리뷰 10건 미만 게임\"으로 읽어야 한다. 리뷰 1~9건 게임이 섞여 있음이 위 교차 확인으로 확인되며, 실제 0건과 1~9건의 구분은 목록 데이터로는 불가능하다. 표 E는 \"리뷰 10건 미만 하위층의 무작위 표본\"으로 해석하는 것이 정확하다. 표 E의 해석(예: \"전부 리뷰 0건\")에 쓰인 결론은 \"전부 10건 미만\"으로 약화된다.\n",
      "- 표 B'의 `lt100` 층(리뷰 100 미만)에는 0~9건 다수와 10~99건이 섞여 있다. 층 내 구성은 `review_count==0`(표기 0, 0~9건)과 10~99로만 나눌 수 있다.\n",
      "- 표 D(긍정 비율)는 리뷰 10건 이상만 계산하므로 영향 없음. 표 C(가격)·표 A(건수)도 영향 없음.\n",
      "- 해결 방법: 0~9건 구간을 쪼개려면 게임별 appreviews API가 필요하지만 이 환경에서 302로 불가(MEMORY, collection-report). SteamSpy 합계는 하한 참고용 [외부 추정]일 뿐이다. 새 호출 필요 없음(정의 정정만).\n"]

# ============ R1 연도별 출시 코호트 ============
def cohort_rows():
    rows = []
    for slug, tags, g, desc, prim in Q:
        d = L[slug]; cap = meta[slug]["capped"]; old = meta[slug]["oldest_date"]
        spans = [("2023", "2023-01-01", "2023-12-31"), ("2024", "2024-01-01", "2024-12-31"), ("2025", "2025-01-01", "2025-12-31"), ("2026H1(1/1~6/18)", "2026-01-01", MATURE)]
        for lab, a, b in spans:
            if cap and old > a:
                # 상한 도달 질의: 목록 시작일이 구간 시작보다 늦음. 시작 후 31일 이내면 부분 포함으로 표기, 아니면 제외
                if old <= (datetime.date.fromisoformat(a) + datetime.timedelta(days=31)).isoformat(): flag = f"부분(목록 시작 {old})"
                else: continue
            else: flag = ""
            x = d[(d.release_date >= a) & (d.release_date <= b)]
            p = x[x.price_list_cents > 0]
            if len(p) == 0: continue
            r = p.review_count
            rows.append({"질의": desc, "slug": slug, "출시 구간": lab, "구간 전체 게임 수": len(x), "유료 n": len(p), "리뷰≥10": (r >= 10).mean(), "≥100": (r >= 100).mean(),
                         "≥1000": (r >= 1000).mean(), "P90": r.quantile(.9), "비고": flag})
    return pd.DataFrame(rows)
R1 = cohort_rows()
R1.to_csv(DATA / "r1_cohort_by_year.csv", index=False)
sel1 = set(PRIM) | {"g03_roguelike_deckbuilder", "g05_management_x_cozy", "g06_detective_x_mystery", "g10_idler_x_roguelite", "g11_bulletheaven_x_roguelite", "g12_life_sim",
                    "g12_cozy_x_farming", "g04_roguelike_x_deckbuilding", "g07_storyrich_x_adventure", "g09_puzzle_x_storyrich", "g08_vn_x_mystery", "g10_incremental"}
R1m = R1[R1.slug.isin(sel1)].copy()
for c in ("리뷰≥10", "≥100", "≥1000"): R1m[c] = R1m[c].map(pc)
O += ["\n## R1. 출시 연도별 코호트 표 (유료 게임, 호출 0)\n",
      "정의: 출시일(`release_date`)이 해당 연도인 유료(정가>0) 게임. 리뷰는 스토어 표기 값. `≥10`은 0~9건을 구분 못 하는 표기 하한 때문에 \"10건 이상 비율\"이며(0장), 리뷰≥1과 같다. 2023~2025는 수집일 기준 모두 출시 후 6개월 이상(성숙). 추가로 2026 상반기(1/1~6/18, 성숙 기준 컷오프)를 별도 행으로 둔다. 2026 하반기 출시분은 미성숙이라 제외.\n",
      "상한 도달 질의(Roguelike, Management, Simulation, Mystery, Story Rich∩Adventure, Puzzle, Psychological Horror, Platformer)는 목록이 최근 구간만 포함하므로, 구간 시작일 이후 31일 이내에 목록이 시작되면 \"부분\"으로 표기해 포함하고 그보다 늦으면 행을 생략한다. 따라서 해당 질의는 일부 연도 행이 없다. 전체 질의(37개) 결과는 `r1_cohort_by_year.csv`.\n",
      "연도별 n이 작은 질의(n<30)는 비율이 불안정하다. 아래 표에서 `유료 n`을 확인할 것. 비율은 연도 간 직접 비교가 가능하지만 연도별 \"공급 증가\"에 따른 도달 확률 변화와 \"태그 소급 부여\"(L3 계열)는 분리되지 않는다.\n",
      md(R1m.drop(columns=["slug"])) + "\n"]

# ============ R2 가격대별 n ============
bins = [0, 500, 1000, 1500, 2000, 10**9]; labs = ["$0-5", "5-10", "10-15", "15-20", "20+"]
def price_table(mature):
    rows = []
    for slug, tags, g, desc, prim in Q:
        if not (prim or slug in sel1): continue
        d = L[slug]; d = d[d.price_list_cents > 0]
        if mature: d = d[d.release_date <= MATURE]
        b = pd.cut(d.price_list_cents, bins, right=False, labels=labs)
        r = {"질의": desc, "유료 n": len(d)}
        for k in labs:
            x = d[b == k]; n = len(x)
            r[k] = "" if n == 0 else f"n={n}, ≥100 {(x.review_count >= 100).mean():.0%}" + ("†" if n < 20 else "")
        rows.append(r)
    return pd.DataFrame(rows)
P_m, P_all = price_table(True), price_table(False)
pd.concat([P_m.assign(코호트="성숙"), P_all.assign(코호트="전체")]).to_csv(DATA / "r2_price_bins.csv", index=False)
O += ["\n## R2. 가격대별 게임 수(n) 병기 (표 C 보강, 호출 0)\n",
      "정가는 수집 시점의 할인 전 가격(초기 출시가 아님). 구간은 [하한, 상한), USD. 각 칸은 `n=구간 내 유료 게임 수, ≥100 비율`. `†`는 n<20으로 비율이 불안정함. 상한 도달 질의는 목록 범위가 최근 구간으로 한정됨(`meta_lists.json`).\n",
      "### 성숙 코호트(출시 후 6개월 경과, ~2026-06-18) 기준\n", md(P_m) + "\n", "### 전체 코호트(2023-01-01~수집일, 참고)\n", md(P_all) + "\n",
      "읽는 법 주의: 가격이 높은 구간의 ≥100 비율이 높게 보여도 \"가격이 높아서 팔린다\"가 아니라 \"리뷰가 많은 게임이 가격도 높다\"일 수 있다(인과 방향 미분리). 비율이 아닌 n이 구간 해석의 기준이다.\n"]

# ============ 후보 매핑 ============
CAND = {"A 스토리 RPG": "g01_rpg_x_storyrich", "B 덱빌더": "deckbuilding", "C 서바이버라이크(Bullet Heaven)": "g11_bullet_heaven", "D 코지·경영(Cozy)": "g12_cozy",
        "E 추리(Detective)": "g06_detective", "F 비주얼 노벨": "visual_novel", "G 방치형(Idler)": "g10_idler"}
EXTRA = {"D' 경영(Management, 상한 도달 2024-01-08~)": "g05_management", "E' 내러티브(Narrative)": "g07_narrative", "A' 턴제 RPG(RPG∩Turn-Based Combat)": "g02_rpg_x_turnbasedcombat"}

# 스파이 캐시
def spy_cache(a):
    f = DATA / "raw" / f"spy_{a}.json"
    if not f.exists(): return None
    try: j = json.loads(f.read_text())
    except Exception: return None
    return {"developer": j.get("developer"), "publisher": j.get("publisher"), "owners_range": j.get("owners")}

# 개발자 규칙(기존 규칙 재사용)
import re
pubs = json.loads((DATA / "major_publishers.json").read_text())
nm = lambda s: re.sub(r"[^a-z0-9]", "", str(s).lower())
major = [nm(x) for x in pubs["major"]]; mid = [nm(x) for x in pubs["mid_indie_publisher"]]
def tier(dev, pub):
    if any(m and (m in nm(dev) or m in nm(pub)) for m in major): return "비인디(목록)"
    if any(m in nm(pub) for m in mid): return "중견 인디 퍼블리셔(목록)"
    if nm(dev) == nm(pub) or not str(pub).strip() or str(pub) == "nan": return "자체 배급"
    return "외부 퍼블리셔"

# ============ R4 ============
r4 = []
for lab, slug in {**CAND, **EXTRA}.items():
    s = pd.read_csv(DATA / f"sample_{slug}.csv"); s = s[s.stratum == "ge1000"].copy()
    s["후보"] = lab; s["질의"] = DESC[slug]; s["tier"] = [tier(a, b) for a, b in zip(s.developer, s.publisher)]
    r4.append(s[["후보", "질의", "appid", "name", "release_date", "price_list_cents", "review_count", "positive_pct", "developer", "publisher", "tier", "owners_range"]])
R4 = pd.concat(r4).sort_values(["후보", "review_count"], ascending=[True, False])
R4.to_csv(DATA / "r4_ge1000_developers.csv", index=False)
O += ["\n## R4. 후보 장르 리뷰 ≥1,000 층 개발사·퍼블리셔 목록 (호출 0)\n",
      "출처: `sample_<slug>.csv`의 `stratum=ge1000` 행(시드 42 무작위 최대 30건, 층 모집단 내 비례 추출이 아닌 층 내 균등 추출). 개발사·퍼블리셔는 SteamSpy appdetails 필드 [외부 데이터]. 전체 목록(표본 아님)이 아니라 **층에서 뽑은 30건**이며, 층 모집단 크기는 아래 표. 후보 코드↔질의 매핑은 아래와 같이 개발팀장이 정했다(기획자의 11.2 포함 질의와 완전히 같지 않음: D는 Cozy 질의, E는 Detective 질의로 대리; D'·E'·A'는 보조 질의).\n",
      "전체 파일: `r4_ge1000_developers.csv` (열: 후보, 질의, appid, name, release_date, price_list_cents, review_count, positive_pct, developer, publisher, tier, owners_range). 규칙 `tier`는 collection-report 5장과 동일하며 \"자체 배급=소규모\"가 아님.\n"]
cnt = R4.groupby("후보").agg(표본=("appid", "size"), 자체배급=("tier", lambda s: int((s == "자체 배급").sum())), 외부퍼블리셔=("tier", lambda s: int((s == "외부 퍼블리셔").sum())), 중견인디=("tier", lambda s: int(s.str.startswith("중견").sum())), 비인디=("tier", lambda s: int((s == "비인디(목록)").sum()))).reset_index()
pop = {lab: int((L[slug].review_count >= 1000).sum()) for lab, slug in {**CAND, **EXTRA}.items()}
cnt["층 모집단(≥1000)"] = cnt["후보"].map(pop)
O += [md(cnt) + "\n"]
for lab in {**CAND, **EXTRA}:
    x = R4[R4.후보 == lab]
    t = x[["name", "release_date", "review_count", "positive_pct", "developer", "publisher", "tier"]].rename(columns={"name": "게임", "release_date": "출시", "review_count": "리뷰", "positive_pct": "긍정%", "developer": "개발사", "publisher": "퍼블리셔", "tier": "구분(규칙)"})
    O += [f"### {lab} — {DESC[{**CAND, **EXTRA}[lab]]}\n", md(t) + "\n"]

# ============ R5 ============
r5 = []; need = {}
for lab, slug in CAND.items():
    d = L[slug]; mid_ = d[(d.review_count >= 10) & (d.review_count <= 99)]
    ids = sorted(mid_.appid.tolist()); rng = random.Random(SEED); rng.shuffle(ids); pick = ids[:30]
    sub = mid_[mid_.appid.isin(pick)].copy(); sub["order"] = sub.appid.map({a: i for i, a in enumerate(pick)}); sub = sub.sort_values("order")
    ci = [spy_cache(a) for a in sub.appid]
    sub["developer"] = [c["developer"] if c else None for c in ci]; sub["publisher"] = [c["publisher"] if c else None for c in ci]; sub["owners_range"] = [c["owners_range"] if c else None for c in ci]
    sub["cache_hit"] = [c is not None for c in ci]; sub["mature"] = sub.release_date <= MATURE
    sub.insert(0, "후보", lab); sub.insert(1, "질의", DESC[slug]); sub["층 모집단(10~99)"] = len(mid_)
    r5.append(sub.drop(columns=["order", "release_text", "price_now_cents", "discount_pct"]))
    need[lab] = (len(mid_), len(sub), int(sub.cache_hit.sum()))
R5 = pd.concat(r5); R5.to_csv(DATA / "r5_midtier_sample.csv", index=False)
n_miss = int((~R5.cache_hit).sum())
rows5 = []
for lab in CAND:
    x = R5[R5.후보 == lab]; mp, ns, nh = need[lab]
    rows5.append({"후보": lab, "층 모집단(리뷰 10~99, 2023~)": mp, "표본 수": ns, "개발사·퍼블리셔 캐시 보유": nh, "호출 필요": ns - nh, "유료 비율": pc((x.price_list_cents > 0).mean()), "정가 중앙값 $(유료)": x[x.price_list_cents > 0].price_list_cents.median() / 100,
                  "리뷰 중앙값": x.review_count.median(), "성숙 비율(출시 6개월+)": pc(x.mature.mean()), "긍정% 중앙값": x.positive_pct.median()})
O += ["\n## R5. 리뷰 10~99건 구간 무작위 표본 (후보 7개 × 30건, 시드 42)\n",
      "추출: 각 후보 질의 목록(2023-01-01 이후, 유·무료 모두)에서 `review_count` 10~99인 게임의 `appid`를 정렬 후 `random.Random(42).shuffle`로 섞어 앞 30개. 표본 CSV는 `r5_midtier_sample.csv`(개발사·퍼블리셔·소유자는 SteamSpy 캐시에 있는 경우만 채움). 성숙 열은 출시 6개월 경과 여부(미성숙 포함, 요청 정의대로 코호트 제한 없음).\n",
      "**개발사·퍼블리셔 확보 현황 [사실]**: 표본 210건 중 SteamSpy 캐시(`raw/spy_<appid>.json`)에 있는 것은 " + f"{210 - n_miss}건, 없는 것은 {n_miss}건이다. 없는 {n_miss}건의 개발사·퍼블리셔·소유자 구간을 채우려면 **SteamSpy appdetails 호출 {n_miss}회**가 필요하다(요청 간격 1.2초 이상이면 약 {n_miss * 1.2 / 60:.0f}분). 이번 업무는 호출 예산 0이므로 실행하지 않았다. 호출 승인 시 `scripts/` 에 보강 스크립트를 추가하면 CSV의 빈 칸이 채워진다.\n",
      md(pd.DataFrame(rows5)) + "\n",
      "한계: (1) 목록 표기 10~99건은 \"무반응(<10)과 도달(≥100) 사이\"의 중간층이다. (2) 질의 목록 내 층 모집단 대비 균등 추출이라 층 안 비중은 모집단과 같다. (3) 유·무료 혼합. (4) 후보 매핑(D=Cozy, E=Detective 등)은 개발팀장이 정했으므로 다른 질의(예: Management∩Cozy)로 바꾸려면 알려달라. 본 표는 소유자·판매 추정을 포함하지 않는다.\n"]

# ============ R6 태그 폭 ============
nc = [s for s, *_ in Q if not meta[s]["capped"]]
rows6a = []
for s in nc:
    d = L[s]; d = d[(d.price_list_cents > 0) & (d.release_date <= MATURE)]
    rows6a.append({"질의": DESC[s], "slug": s, "성숙 유료 n": len(d), "≥100 비율": (d.review_count >= 100).mean(), "P90": d.review_count.quantile(.9), "전체 total_count": meta[s]["total_count"]})
A6 = pd.DataFrame(rows6a)
spear = lambda a, b: a.rank().corr(b.rank())   # 스피어만 = 순위의 피어슨 (scipy 없음)
rho_n = spear(A6["성숙 유료 n"], A6["≥100 비율"]); rho_t = spear(A6["전체 total_count"], A6["≥100 비율"])
big = A6[A6["성숙 유료 n"] >= 500]; rho_b = spear(big["성숙 유료 n"], big["≥100 비율"])
A6o = A6.sort_values("성숙 유료 n", ascending=False).copy(); A6o["≥100 비율"] = A6o["≥100 비율"].map(pc)
O += ["\n## R6. 태그 폭 효과(L3) 점검 (호출 0)\n",
      "L3 가설: 좁은(교집합) 태그일수록 ≥100 비율이 높게 나온다. 점검 3가지를 한다. 인과(\"좁은 태그가 좋다\")와 선택 효과(\"좋은 게임에만 좁은 태그가 붙는다\")는 이 데이터로 분리할 수 없다.\n",
      "### R6-a. 질의 크기 대 ≥100 비율 (상한 도달 질의 제외, 성숙 유료)\n",
      f"- 질의 {len(A6)}개. 성숙 유료 n과 ≥100 비율의 스피어만 순위상관: **{rho_n:.2f}** (전체 total_count 기준 {rho_t:.2f}; 성숙 유료 n≥500인 질의 {len(big)}개만: {rho_b:.2f}). 질의들은 서로 중첩(교집합은 부모의 부분집합)이라 독립 표본이 아니며 유의성 검정은 하지 않는다. 상관의 부호·크기만 참고.\n", md(A6o.drop(columns=["slug"])) + "\n"]
# R6-b 부모-자식, 같은 크기 임의 하위집합 대조
pairs = [("deckbuilding", "g04_roguelike_x_deckbuilding"), ("g04_roguelike", "g04_roguelike_x_deckbuilding"), ("g05_management", "g05_management_x_cozy"), ("g12_cozy", "g05_management_x_cozy"), ("g12_cozy", "g12_cozy_x_farming"),
         ("g10_idler", "g10_idler_x_roguelite"), ("g11_bullet_heaven", "g11_bulletheaven_x_roguelite"), ("g04_roguelite", "g04_roguelite_x_bullethell"), ("g04_roguelite", "g10_idler_x_roguelite"),
         ("g11_bullet_hell", "g04_roguelite_x_bullethell"), ("g06_detective", "g06_detective_x_mystery"), ("g06_mystery", "g06_detective_x_mystery"), ("visual_novel", "g08_vn_x_mystery"), ("g06_mystery", "g08_vn_x_mystery"),
         ("g09_puzzle", "g09_puzzle_x_storyrich")]
rng = np.random.default_rng(SEED); rows6b = []
for ps, cs in pairs:
    lo = max(meta[ps]["oldest_date"] if meta[ps]["capped"] else "2023-01-01", meta[cs]["oldest_date"] if meta[cs]["capped"] else "2023-01-01", "2023-01-01")
    P = L[ps]; C = L[cs]
    P = P[(P.price_list_cents > 0) & (P.release_date <= MATURE) & (P.release_date >= lo)]; C = C[(C.price_list_cents > 0) & (C.release_date <= MATURE) & (C.release_date >= lo)]
    inside = C.appid.isin(set(P.appid)); Cs = C[inside]
    if len(Cs) < 20 or len(P) <= len(Cs): rows6b.append({"부모": DESC[ps], "자식": DESC[cs], "비고": f"자식 n={len(Cs)} (n<20 또는 부모 안에 없음), 생략"}); continue
    pr = (P.review_count >= 100).to_numpy(); k = len(Cs)
    draws = np.array([pr[rng.choice(len(pr), k, replace=False)].mean() for _ in range(2000)])
    obs = (Cs.review_count >= 100).mean(); rest = P[~P.appid.isin(set(Cs.appid))]
    lo_, hi_ = np.percentile(draws, [2.5, 97.5])
    rows6b.append({"부모": DESC[ps], "자식": DESC[cs], "창 시작": lo, "부모 n": len(P), "자식 n(부모 안)": k, "자식 중 부모 목록 안 비율": pc(inside.mean()), "부모 ≥100": pc(pr.mean()), "자식 ≥100": pc(obs),
                   "부모−자식 나머지 ≥100": pc((rest.review_count >= 100).mean()), "같은 n 임의 부분집합 평균": pc(draws.mean()), "95% 구간": f"{lo_:.1%}~{hi_:.1%}", "자식이 구간 밖": "예(위)" if obs > hi_ else ("예(아래)" if obs < lo_ else "아니오")})
B6 = pd.DataFrame(rows6b)
nd = (B6["자식이 구간 밖"] == "예(위)").sum() if "자식이 구간 밖" in B6 else 0
O += ["### R6-b. 부모 태그 대 자식(교집합) 태그, 같은 크기 임의 부분집합 대조 (성숙 유료)\n",
      "방법: 자식 질의 게임 중 부모 질의 목록(같은 출시 창)에 있는 것을 자식 집합으로 하고, 부모 집합에서 같은 크기를 2,000번 무작위 비복원 추출(`numpy.default_rng(42)`)한 ≥100 비율의 95% 구간(2.5~97.5백분위)과 비교한다. 임의 추출은 \"태그와 무관하게 크기만 같은 부분집합\"의 귀무 분포다. 자식이 구간 밖이면 교집합 태그가 크기 효과·표본 변동으로는 설명되지 않는 선택을 하고 있다는 뜻이며, 그 선택이 \"전용 게임만 모음\"인지 \"좋은 게임에 태그가 붙음\"인지는 이 자료로 구분되지 않는다.\n",
      "창 시작은 두 질의 중 더 늦은 상한 도달 시작일(없으면 2023-01-01). 부모가 상한 도달이면 창이 짧아 코호트가 제한됨(Roguelike 2024-10-22~, Mystery 2024-06-28~, Puzzle 2025-12-18~ 등).\n", md(B6.fillna("")) + "\n",
      f"- 자식 비율이 임의 부분집합 구간 **위**에 있는 쌍: {int(nd)}개 / 평가한 쌍 {int(B6['자식이 구간 밖'].notna().sum()) if '자식이 구간 밖' in B6 else 0}개.\n"]
# R6-c 태그 위치(부모 태그가 게임의 상위 7개 태그 중 몇 번째인가)와 ≥100
def posof(top, tagids):
    ids = str(top).split(";")
    ps = [ids.index(str(t)) + 1 for t in tagids if str(t) in ids]
    return max(ps) if len(ps) == len(tagids) else 8
rows6c = []
for slug, tags, g, desc, prim in Q:
    if not prim: continue
    d = L[slug]; d = d[(d.price_list_cents > 0) & (d.release_date <= MATURE)].copy()
    tg = tags.split(",")
    d["pos"] = [posof(t, tg) for t in d.top_tagids]
    g_ = pd.cut(d.pos, [0, 3, 7, 8], labels=["상위 1~3위", "4~7위", "상위7 밖"])
    r = {"질의": desc, "성숙 유료 n": len(d)}
    for k in ["상위 1~3위", "4~7위", "상위7 밖"]:
        x = d[g_ == k]; r[k] = "" if len(x) == 0 else f"n={len(x)}, {(x.review_count >= 100).mean():.0%}" + ("†" if len(x) < 20 else "")
    rows6c.append(r)
O += ["### R6-c. 태그 순위(상위 7개 태그 중 위치)와 ≥100 비율 (성숙 유료, 각 칸: n, ≥100 비율, †=n<20)\n",
      "교집합 질의는 두 태그의 위치 중 낮은 쪽(큰 숫자)을 쓴다. 위치는 스토어가 표시한 태그 순서(유저 투표 순)이며, 투표가 쌓이려면 플레이어 수가 필요하므로 **인기 게임일수록 특정 태그가 상위로 올라가는 역방향 효과**를 배제하지 못한다. \"상위 7 밖\"은 태그가 존재하나 7위 밖인 경우다.\n", md(pd.DataFrame(rows6c)) + "\n",
      "**R6 종합 [사실 범위 내 서술]**: (1) 질의 크기와 ≥100 비율의 순위상관, (2) 쌍별 임의 부분집합 대조, (3) 태그 순위별 비율이 위에 있다. 세 점검은 모두 \"좁은/상위 태그일수록 도달률이 높게 나오는 경향이 있는가\"의 기술 통계이며, **태그 소급 부여·선택 효과를 배제하려면 4주 후 재수집(R3, 대표 결정 대기) 또는 태그가 출시 시점에 부여되었는지의 정보가 필요**하다. 판정(가설 채택/기각)은 기획자 몫이다.\n"]

# ============ R7 집중도 ============
sh = []
for slug, tags, g, desc, prim in Q:
    d = L[slug]; d = d[(d.price_list_cents > 0) & (d.release_date <= MATURE)]
    if len(d) >= 20: sh.append({"slug": slug, "질의": desc, "n": len(d), "상위1% 점유": share(d.review_count, .01), "capped": meta[slug]["capped"]})
SH = pd.DataFrame(sh)
hi = SH[SH["상위1% 점유"] >= 0.60].sort_values("상위1% 점유", ascending=False)
O += ["\n## R7. 집중도 60% 이상 질의의 상위 N개 제외 재계산 (성숙 유료, 호출 0)\n",
      "집중도 = 상위 1% 게임이 가진 리뷰 수 점유율(`tables_full.md` 표 B 성숙·유료 행과 동일 정의, 리뷰 수는 스토어 표기). 아래 집합은 이 정의로 다시 계산해 60% 이상인 질의 전부이다(기획자 01 문서 4.2의 목록과 비교하면 01에 없는 항목은 Roguelite∩Bullet Hell(62.0%)이고, 01의 \"로그라이트 60.2\"는 상한 도달 질의). 마지막 행 Deckbuilding(60% 미만)은 요청에서 STS2를 지목했기 때문에 추가한 비교 행이다.\n",
      md(hi.assign(**{"상위1% 점유": hi["상위1% 점유"].map(pc), "상한 도달": hi.capped.map(lambda v: "도달" if v else "")}).drop(columns=["slug", "capped"])) + "\n",
      "각 질의에서 리뷰 수 상위 N개(N=1,3,5,10)를 제외하고 지표를 다시 계산한다. `상위N 리뷰 점유` = 제외된 N개의 리뷰 합 / 전체 리뷰 합. 상위 N개 제외는 \"흥행작 영향 제거\" 감도 분석이며, 제외가 \"정당하다\"는 판단은 아니다. ≥100 비율은 N이 작으면 거의 변하지 않는다(N개를 빼도 모집단이 수백~수천이므로 비율 변화는 최대 N/n). 리뷰 합계 점유와 P90·중앙값 변화가 더 정보가 크다.\n"]
hi = pd.concat([hi, SH[SH.slug == "deckbuilding"]])   # 60% 미만이지만 요청에서 STS2를 지목한 Deckbuilding을 추가
rows7 = []
for _, h in hi.iterrows():
    slug = h.slug; d = L[slug]; d = d[(d.price_list_cents > 0) & (d.release_date <= MATURE)].sort_values("review_count", ascending=False)
    tot = d.review_count.sum()
    for N in (0, 1, 3, 5, 10):
        x = d.iloc[N:]; r = x.review_count
        rows7.append({"질의": h.질의, "제외 N": N, "n": len(x), "상위N 리뷰 점유": pc(d.review_count.iloc[:N].sum() / tot) if N else "", "≥100": pc((r >= 100).mean()), "≥1000": pc((r >= 1000).mean()), "중앙값": r.median(), "P90": r.quantile(.9), "상위1% 점유(제외 후)": pc(share(r, .01))})
O += [md(pd.DataFrame(rows7)) + "\n"]
O += ["### 상위 5개 게임 (리뷰 수 기준, 목록 표기 값)\n", "이름·출시일·리뷰 수·정가는 목록 값 [사실]. 개발사·퍼블리셔는 목록에 없어 확인하지 않음(필요 시 호출).\n"]
for _, h in hi.iterrows():
    d = L[h.slug]; d = d[(d.price_list_cents > 0) & (d.release_date <= MATURE)].sort_values("review_count", ascending=False).head(5)
    t = d[["name", "release_date", "review_count", "price_list_cents", "positive_pct"]].assign(price_list_cents=lambda x: x.price_list_cents / 100).rename(columns={"name": "게임", "release_date": "출시", "review_count": "리뷰", "price_list_cents": "정가$", "positive_pct": "긍정%"})
    O += [f"**{h.질의}**\n", md(t) + "\n"]

# ============ R8 3중 교집합 ============
g1, g2 = L["g01_rpg_x_storyrich"], L["g02_rpg_x_turnbasedcombat"]
ids = set(g1.appid) & set(g2.appid)
T = g1[g1.appid.isin(ids)].copy()
T.to_csv(DATA / "r8_rpg_storyrich_turnbased.csv", index=False)
def stat(d, lab):
    p = d[d.price_list_cents > 0]; m = p[p.release_date <= MATURE]
    return {"집합": lab, "전체 n": len(d), "유료 n": len(p), "성숙 유료 n": len(m), "성숙 ≥10": pc((m.review_count >= 10).mean()), "성숙 ≥100": pc((m.review_count >= 100).mean()), "성숙 ≥1000": pc((m.review_count >= 1000).mean()),
            "성숙 P90": m.review_count.quantile(.9) if len(m) else np.nan, "성숙 중앙값": m.review_count.median() if len(m) else np.nan, "성숙 상위1% 점유": pc(share(m.review_count, .01)) if len(m) >= 20 else "",
            "정가 중앙값 $(유료)": p.price_list_cents.median() / 100 if len(p) else np.nan}
oth1 = g1[~g1.appid.isin(ids)]; oth2 = g2[~g2.appid.isin(ids)]
rows8 = [stat(T, "RPG∩Story Rich∩Turn-Based Combat (목록 교집합)"), stat(g1, "RPG∩Story Rich 전체"), stat(oth1, "RPG∩Story Rich 중 위 3중 제외"), stat(g2, "RPG∩Turn-Based Combat 전체"), stat(oth2, "RPG∩TBC 중 위 3중 제외")]
t7 = g1.top_tagids.astype(str).str.split(";"); lowb1 = set(g1.appid[t7.apply(lambda x: "4325" in x)])
t7b = g2.top_tagids.astype(str).str.split(";"); lowb2 = set(g2.appid[t7b.apply(lambda x: "1742" in x)])
lb = lowb1 | lowb2
yr = T.groupby("year").agg(전체=("appid", "size"), 유료=("price_list_cents", lambda s: int((s > 0).sum()))).reset_index().rename(columns={"year": "출시연도"})
yp = T[(T.price_list_cents > 0) & (T.year != "2026")].groupby("year").apply(lambda x: pd.Series({"유료 n": len(x), "≥100": pc((x.review_count >= 100).mean()), "P90": x.review_count.quantile(.9)}), include_groups=False).reset_index().rename(columns={"year": "출시연도"})
O += ["\n## R8. RPG ∩ Story Rich ∩ Turn-Based Combat 3중 교집합 (호출 0)\n",
      "방법: 두 목록 `list_g01_rpg_x_storyrich.csv`(RPG∩Story Rich)와 `list_g02_rpg_x_turnbasedcombat.csv`(RPG∩Turn-Based Combat)에서 2023-01-01 이후 출시분의 `appid` 교집합. 두 목록 모두 상한에 도달하지 않았고(`capped=false`, 각각 oldest 2022-10-21, 2022-11-09) 2023-01-01 이후 구간을 전부 포함하므로, 이 교집합은 상위 7개 태그 제한과 무관하게 **\"세 태그를 모두 가진 게임\"의 2023-01-01 이후 전수**이다 [사실: 목록 메타 확인, 수집 시점 태그 기준]. 요청의 \"상위 7개 태그로 계산 가능한 범위\" 한계보다 정확한 계산이 가능했다. 상위 7개 태그 규칙으로만 계산하면 하한 " + f"{len(lb)}건(두 목록의 합집합)이고 목록 교집합은 {len(ids)}건이어서, 상위 7개 방식은 {len(ids) - len(lb)}건을 놓친다 [사실: 직접 비교].\n",
      md(pd.DataFrame(rows8).fillna("")) + "\n", "출시 연도별 건수:\n", md(yr) + "\n", "출시 연도별 성과(유료, 2026은 미성숙 포함이라 제외):\n", md(yp) + "\n",
      "한계: 태그는 수집 시점(2026-12-18) 상태이며 부여가 소급될 수 있다. 3중 교집합은 부모(RPG∩Story Rich)의 부분집합이므로 R6의 선택 효과 점검이 해당된다. 개발사 규모는 확인 불가. 목록 CSV: `r8_rpg_storyrich_turnbased.csv`. 성과 해석(소형 범위 판단)은 기획자 몫.\n"]

# ============ R3-b 캐시 확인 ============
O += ["\n## R3-b. AI 사용 공개 필드의 raw 캐시 존재 여부 (호출 0)\n",
      "확인: `raw/store_<appid>.json`(Steam appdetails 85건)의 최상위 키 전체를 집계했고 `content_descriptors.notes`(25건 비어 있지 않음)·`legal_notice`(19건)를 검색했다. 키 목록에 AI 사용 공개 관련 필드는 **없다**(`type, name, steam_appid, required_age, is_free, detailed_description, about_the_game, short_description, supported_languages, header_image, ... , content_descriptors, ratings, demos, legal_notice, metacritic` 등). notes·legal_notice에서 AI 공개 문구는 발견되지 않았다. SteamSpy appdetails(1,986건)에는 해당 필드가 없다(키 확인: appid, name, developer, publisher, score_rank, positive, negative, userscore, owners, average/median 플레이타임, price, ccu, languages, genre, tags 등). 따라서 [사실] **캐시된 두 API 응답으로는 AI 공개 정보를 읽을 수 없다.** AI 공개는 스토어 페이지 HTML에 표시되는 것으로 알려져 있으나(2차 정보), 이 환경에서 스토어 페이지 HTML을 가져오는 것이 허용·동작하는지는 미확인이며 확인에는 호출이 필요하다(필요 호출 수: 가능 여부 확인 1~2회 + 표본). 대표 결정(R3-b) 대기이므로 실행하지 않았다.\n"]

# ============ 헤더 ============
hdr = [f"# 추가 집계 표 (기획자 요청 R1~R8, 자동 생성, 기준일 {ASOF})\n",
       "- 작성: technical-lead / 요청: `01-market-analysis.md` 10장 R1~R8 / 호출: **외부 네트워크 요청 0회**(`research/data/list_*.csv`, `sample_*.csv`, `raw/` 캐시 읽기만).",
       "- 재현: `cd research/data/scripts && python3 additional_tables.py` (표준 라이브러리 + pandas + numpy, 기준일 고정, 시드 42).",
       "- 장르 평가·추천 없음. 수치 해석은 기획자 몫. 리뷰 수는 스토어 표기 값 [사실: 수집], 소유자·SteamSpy 리뷰 합계는 [외부 추정].",
       "- 미수행: R3(4주 후 재수집), R3-b(AI 공개 필드 확인 호출) — 대표 결정 대기. R5의 일부는 호출 필요(본문 참조).",
       "- 공통 한계: 태그는 수집 시점 상태(소급 부여 가능), 리뷰 표기는 10건 미만을 0으로 기록(0장), 정가는 수집 시점 정가, 상한 도달 질의는 코호트 기간이 짧음.\n"]
(DATA / "additional-tables.md").write_text("\n".join(hdr + O), encoding="utf-8")
print("ok", len(O), "R5 miss", n_miss, "triple", len(ids), "lb", len(lb), "rho", rho_n)
print(hi[["질의", "상위1% 점유"]])
