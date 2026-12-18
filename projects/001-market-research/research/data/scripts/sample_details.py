"""태그 목록에서 시드 고정 무작위 표본을 뽑아 SteamSpy appdetails(소유자 추정 등)와 Steam appdetails(타입·개발사 등) 수집.
사용: python3 sample_details.py <slug> [n_spy=60] [n_store=30] [seed=42]
대상: 2023-01-01 ~ 오늘 출시, 정가>0. 요청 간격 1.2초 이상(common.py)."""
import sys, json, csv, random, pathlib, datetime
import pandas as pd
from common import get
DATA = pathlib.Path(__file__).resolve().parent.parent
slug = sys.argv[1]; n_spy = int(sys.argv[2]) if len(sys.argv)>2 else 60
n_store = int(sys.argv[3]) if len(sys.argv)>3 else 30; seed = int(sys.argv[4]) if len(sys.argv)>4 else 42
d = pd.read_csv(DATA/f"list_{slug}.csv")
d = d[(d.release_date>="2023-01-01")&(d.release_date<=datetime.date.today().isoformat())&(d.price_list_cents>0)]
ids = sorted(d.appid.tolist()); random.Random(seed).shuffle(ids); ids = ids[:max(n_spy,n_store)]
spy, store = [], []
for i, a in enumerate(ids):
    if i < n_spy:
        j = json.loads(get(f"https://steamspy.com/api.php?request=appdetails&appid={a}", f"spy_{a}.json"))
        spy.append(dict(appid=a, owners_range=j.get("owners"), spy_positive=j.get("positive"), spy_negative=j.get("negative"),
                        developer=j.get("developer"), publisher=j.get("publisher"), average_forever_min=j.get("average_forever"),
                        median_forever_min=j.get("median_forever"), spy_tags=";".join(list((j.get("tags") or {}))[:10]) if isinstance(j.get("tags"),dict) else ""))
    if i < n_store:
        j = json.loads(get(f"https://store.steampowered.com/api/appdetails?appids={a}&cc=us&l=en", f"store_{a}.json"))[str(a)]
        x = j.get("data") or {}
        store.append(dict(appid=a, success=j.get("success"), type=x.get("type"), is_free=x.get("is_free"),
                          release=(x.get("release_date") or {}).get("date"), developers=";".join(x.get("developers",[])),
                          publishers=";".join(x.get("publishers",[])), initial_usd_cents=(x.get("price_overview") or {}).get("initial"),
                          recommendations=(x.get("recommendations") or {}).get("total"),
                          genres=";".join(g["description"] for g in x.get("genres",[]))))
pd.DataFrame(spy).to_csv(DATA/f"sample_spy_{slug}.csv", index=False)
pd.DataFrame(store).to_csv(DATA/f"sample_store_{slug}.csv", index=False)
print(slug, "spy", len(spy), "store", len(store))
