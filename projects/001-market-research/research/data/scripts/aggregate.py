"""list_*.csv(+sample_*.csv) -> 표 A~D 및 소유자 추정 요약. 출력: tables_pilot.md
정의: 대상=2023-01-01~오늘 출시·정가>0(유료)·태그 목록 기준. 대형작=리뷰 수 상위 5%. 미성숙 코호트=최근 6개월 출시.
리뷰 수=스토어 표기(전 언어 합) [사실]; 소유자=SteamSpy 범위 [외부 추정]."""
import sys, datetime, pathlib
import pandas as pd, numpy as np
DATA = pathlib.Path(__file__).resolve().parent.parent
slugs = sys.argv[1:] or ["deckbuilding","visual_novel"]
today = datetime.date.today(); mature = (today - datetime.timedelta(days=183)).isoformat()
out = [f"# 파일럿 집계 표 (자동 생성, 기준일 {today})\n", "정의는 scripts/aggregate.py 상단 및 pilot-report.md 참조.\n"]
def share(s, p):
    s = s.sort_values(ascending=False); k = max(1, int(np.ceil(len(s)*p))); t = s.sum()
    return s.iloc[:k].sum()/t if t else float("nan")
A=[];B=[];C=[];D=[]
for sl in slugs:
    raw = pd.read_csv(DATA/f"list_{sl}.csv")
    raw = raw[(raw.release_date>="2023-01-01")&(raw.release_date<=today.isoformat())]
    free = raw[raw.price_list_cents==0]; d = raw[raw.price_list_cents>0].copy()
    d["year"] = d.release_date.str[:4]
    row = {"장르(태그)":sl}
    for y in ["2023","2024","2025","2026"]: row[y]=int((d.year==y).sum())
    row["2025→2026(연중, 비교주의)"]=f"{row['2026']/row['2025']-1:+.0%}"; row["제외(무료)"]=len(free); A.append(row)
    for label, dd in [("전체 유료 2023~", d), ("성숙 코호트(~%s)"%mature, d[d.release_date<=mature])]:
        r = dd.review_count; big = r >= r.quantile(.95)
        B.append({"장르":sl,"대상":label,"게임 수":len(dd),"리뷰 중앙값":r.median(),"P25":r.quantile(.25),"P75":r.quantile(.75),"P90":r.quantile(.90),
                  "리뷰≥1000 비율":f"{(r>=1000).mean():.1%}","리뷰≤10 비율":f"{(r<=10).mean():.1%}",
                  "상위1% 점유":f"{share(r,.01):.1%}","상위5%":f"{share(r,.05):.1%}","상위10%":f"{share(r,.10):.1%}","대형작(상위5%) 제외 중앙값":r[~big].median()})
    p = d.price_list_cents/100
    bins = pd.cut(p,[0,5,10,15,20,1e9],right=False,labels=["$0-5","5-10","10-15","15-20","20+"])
    C.append({"장르":sl,"정가 중앙값":p.median(),"P25":p.quantile(.25),"P75":p.quantile(.75),**{f"비중 {k}":f"{v:.0%}" for k,v in bins.value_counts(normalize=True).sort_index().items()},
              **{f"리뷰중앙값 {k}":v for k,v in d.groupby(bins,observed=True).review_count.median().items()}})
    e = d[d.review_count>=100]
    D.append({"장르":sl,"긍정% 중앙값(리뷰≥1)":d.positive_pct.median(),"리뷰≥100 게임 수":len(e),"≥100 긍정% P25":e.positive_pct.quantile(.25),"중앙값":e.positive_pct.median(),"P75":e.positive_pct.quantile(.75),"P90":e.positive_pct.quantile(.9)})
def fmt(df):
    f=lambda v: ("" if pd.isna(v) else (f"{v:,.1f}" if isinstance(v,float) and v!=int(v) else (f"{int(v):,}" if isinstance(v,(int,float,np.integer,np.floating)) else str(v))))
    L=["| "+" | ".join(map(str,df.columns))+" |","|"+"---|"*len(df.columns)]
    L+=["| "+" | ".join(f(v) for v in r)+" |" for r in df.itertuples(index=False)]
    return "\n".join(L)
for t, df in [("표 A. 장르×연도 출시 수 (유료, 태그 목록 기준 전수 수집)",A),("표 B. 성과 분포 (스토어 리뷰 수 기준) [사실: 리뷰 수]",B),("표 C. 가격 분포 (정가, USD)",C),("표 D. 긍정 비율 (스토어 표기)",D)]:
    out += [f"\n## {t}\n", fmt(pd.DataFrame(df)), "\n"]
# 소유자 추정 표본
out.append("\n## 표 B'. SteamSpy 소유자 추정 (표본, [외부 추정] 범위)\n")
for sl in slugs:
    f = DATA/f"sample_spy_{sl}.csv"
    if not f.exists(): continue
    s = pd.read_csv(f)
    lo = s.owners_range.str.split(" .. ").str[0].str.replace(",","").astype(float); hi = s.owners_range.str.split(" .. ").str[1].str.replace(",","").astype(float)
    l = pd.read_csv(DATA/f"list_{sl}.csv").set_index("appid")
    s["price_usd"] = s.appid.map(l.price_list_cents)/100; s["reviews"] = s.appid.map(l.review_count)
    out.append(f"### {sl} (n={len(s)}, 시드 42 무작위)\n")
    out.append(f"- 소유자 하한 중앙값 {lo.median():,.0f} / 상한 중앙값 {hi.median():,.0f}; 하한=0 비율 {(lo==0).mean():.0%}; 범위 폭 상한/하한(하한>0) 중앙값 {(hi/lo.replace(0,np.nan)).median():.1f}배\n")
    out.append(f"- 표본 내 [외부 추정 매출 범위, 정가×소유자, 할인·환불·수수료 미반영 총액 상한 성격] 중앙값: {(lo*s.price_usd).median():,.0f} ~ {(hi*s.price_usd).median():,.0f} USD\n")
    m = s[lo>0]; 
    if len(m): out.append(f"- 소유자 하한/스토어 리뷰 수 비(하한>0 표본 {len(m)}개) 중앙값: {(lo[lo>0]/m.reviews.replace(0,np.nan)).median():.0f} (리뷰 1건당 소유자 추정; Boxleiter 계수 비교용 [추정], 임의 적용 금지)\n")
(DATA/"tables_pilot.md").write_text("\n".join(out), encoding="utf-8"); print("\n".join(out))
