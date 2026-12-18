"""3단계: 장르(primary 질의)별 층화 표본 100 + 저성과 무작위 30(표 E). SteamSpy appdetails 사용(개발사·퍼블리셔 포함)."""
import json, pathlib, datetime, random, csv
import pandas as pd
from queries import Q
from common import get
DATA = pathlib.Path(__file__).resolve().parent.parent
today = datetime.date.today().isoformat(); SEED = 42
def spy(a):
    j = json.loads(get(f"https://steamspy.com/api.php?request=appdetails&appid={a}", f"spy_{a}.json"))
    tg = j.get("tags") if isinstance(j.get("tags"), dict) else {}
    return dict(appid=a, owners_range=j.get("owners"), spy_positive=j.get("positive"), spy_negative=j.get("negative"),
                developer=j.get("developer"), publisher=j.get("publisher"), average_forever_min=j.get("average_forever"),
                median_forever_min=j.get("median_forever"), spy_tags=";".join(list(tg)[:10]))
for slug, tags, g, desc, prim in Q:
    if not prim: continue
    d = pd.read_csv(DATA/f"list_{slug}.csv")
    d = d[(d.release_date >= "2023-01-01") & (d.release_date <= today)].drop_duplicates("appid")
    rng = random.Random(SEED)
    def pick(df, n):
        ids = sorted(df.appid.tolist()); rng.shuffle(ids); return ids[:n]
    r = d.review_count
    s_hi = pick(d[r >= 1000], 30); s_mid = pick(d[(r >= 100) & (r < 1000)], 30); s_lo = pick(d[r < 100], 40)
    strata = {**{a: "ge1000" for a in s_hi}, **{a: "100-999" for a in s_mid}, **{a: "lt100" for a in s_lo}}
    paid = d[d.price_list_cents > 0]; p10, p50 = paid.review_count.quantile(.10), paid.review_count.quantile(.50)
    e_ids = pick(paid[(paid.review_count >= p10) & (paid.review_count <= p50)], 30)
    rows = []
    for a in list(strata) + [x for x in e_ids if x not in strata]:
        row = spy(a); row["stratum"] = strata.get(a, ""); row["in_table_E"] = a in e_ids; rows.append(row)
    for a in e_ids:
        if a in strata:
            [x for x in rows if x["appid"] == a][0]["in_table_E"] = True
    out = pd.DataFrame(rows).merge(d[["appid","name","release_date","price_list_cents","review_count","positive_pct","top_tagids"]], on="appid", how="left")
    out.to_csv(DATA/f"sample_{slug}.csv", index=False)
    print(slug, "strata", {k: list(strata.values()).count(k) for k in ("ge1000","100-999","lt100")}, "E", len(e_ids), "P10/P50", p10, p50, flush=True)
