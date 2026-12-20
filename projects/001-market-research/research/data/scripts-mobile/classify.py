"""장르 후처리 자리. 규칙은 기획자가 genre_rules.json에 확정한다(미확정이면 'unclassified').
규칙 형식:
 {"version":"v1","genres":{"09_puzzle":{"include_any":["puzzle","퍼즐"],"exclude_any":[],"apple_genres_any":["Puzzle"]}}}
매칭 대상: trackName + description 앞 300자(소문자). apple_genres_any가 있으면 Apple genres와도 OR.
분류 오류율은 소표본 수동 검수로 별도 보고한다(이 코드는 오류율을 계산하지 못한다)."""
import json, pathlib
RULES = pathlib.Path(__file__).resolve().parent / "genre_rules.json"

def load_rules(path=RULES):
    r = json.loads(pathlib.Path(path).read_text(encoding="utf-8"))
    return r if r.get("genres") else None

def classify(app, rules):
    if not rules: return ["unclassified"]
    text = ((app.get("trackName") or "") + " " + (app.get("description") or "")[:300]).lower()
    ag = set(app.get("genres") or [])
    out = []
    for label, r in rules["genres"].items():
        if any(x.lower() in text for x in r.get("exclude_any", [])): continue
        hit = any(x.lower() in text for x in r.get("include_any", [])) or bool(ag & set(r.get("apple_genres_any", [])))
        if hit: out.append(label)
    return out or ["unclassified"]
