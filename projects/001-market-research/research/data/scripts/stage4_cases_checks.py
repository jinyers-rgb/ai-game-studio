"""4단계: 표 G(사례 확인: 이름 검색 -> 정확 일치만 채택, 아니면 후보만 기록) + 목록 대조 검수(임의 10개 appdetails 비교)."""
import json, pathlib, random, re, urllib.parse
import pandas as pd
from common import get
from lib_steam import parse_rows
DATA = pathlib.Path(__file__).resolve().parent.parent
NAMES = ["The Operator","Gambonanza","Minami Lane","Queen's Domain","Tangy TD","Magic Research","Tiny Terraces","Idle Pixel Fantasy",
         "Danchi Days","Mythscroll","The Curse of Grimsey Island","Dungeons of Edera","Cabin Crew Life Simulator","Deep Pixel Melancholy","V-Hunter Puzzler DX"]
norm = lambda s: re.sub(r"[^a-z0-9]", "", s.lower())
res = []
for n in NAMES:
    q = urllib.parse.quote(n)
    d = json.loads(get(f"https://store.steampowered.com/search/results/?term={q}&category1=998&infinite=1&start=0&count=10&cc=us&l=english", f"name_{norm(n)}.json"))
    rows = parse_rows(d["results_html"]); ex = [r for r in rows if norm(r["name"]) == norm(n)]
    cands = "; ".join(f'{r["name"]}({r["appid"]},{r["release_date"]})' for r in rows[:5])
    if len(ex) == 1:
        a = ex[0]["appid"]
        st = json.loads(get(f"https://store.steampowered.com/api/appdetails?appids={a}&cc=us&l=en", f"store_{a}.json"))[str(a)].get("data") or {}
        sp = json.loads(get(f"https://steamspy.com/api.php?request=appdetails&appid={a}", f"spy_{a}.json"))
        tg = list(sp.get("tags") or {})[:8] if isinstance(sp.get("tags"), dict) else []
        res.append(dict(query=n, match="exact", appid=a, name=ex[0]["name"], release=(st.get("release_date") or {}).get("date"),
                        list_price_usd=(st.get("price_overview") or {}).get("initial", ex[0]["price_list_cents"])/100 if (st.get("price_overview") or ex[0]["price_list_cents"] is not None) else None,
                        is_free=st.get("is_free"), review_count_store=ex[0]["review_count"], positive_pct_store=ex[0]["positive_pct"],
                        developers=";".join(st.get("developers", [])), publishers=";".join(st.get("publishers", [])),
                        steamspy_owners_range=sp.get("owners"), steamspy_tags=";".join(tg), candidates=""))
    else:
        res.append(dict(query=n, match="none" if not ex else f"ambiguous({len(ex)})", candidates=cands))
pd.DataFrame(res).to_csv(DATA/"table_G_cases.csv", index=False)
print(pd.DataFrame(res)[["query","match","appid","release","review_count_store"]].to_string())
# 목록 대조 검수: 서로 다른 목록에서 임의 10개
rnd = random.Random(42); pool = []
for f in sorted(DATA.glob("list_*.csv")):
    d = pd.read_csv(f); d = d[d.release_date >= "2023-01-01"]
    pool += [(f.stem, r) for r in d.sample(min(2, len(d)), random_state=42).to_dict("records")]
rnd.shuffle(pool); chk = []
for stem, r in pool[:10]:
    a = r["appid"]; st = json.loads(get(f"https://store.steampowered.com/api/appdetails?appids={a}&cc=us&l=en", f"store_{a}.json"))[str(a)].get("data") or {}
    chk.append(dict(list=stem, appid=a, name=r["name"], list_release=r["release_date"], store_release=(st.get("release_date") or {}).get("date"),
                    type=st.get("type"), list_price_cents=r["price_list_cents"], store_initial_cents=(st.get("price_overview") or {}).get("initial", 0 if st.get("is_free") else None)))
pd.DataFrame(chk).to_csv(DATA/"check_list_vs_appdetails.csv", index=False)
print(pd.DataFrame(chk).to_string())
