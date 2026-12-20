"""수집 설정. 장르 확정 아님: search_terms.json은 기획자 확정 전 임시 시드."""
import json, pathlib
from mcommon import state_dir

COUNTRIES = ["us", "kr", "jp"]               # D-007 1
FEEDS = ["top-free", "top-paid"]              # top-grossing은 [미검증]이라 기본 제외(소량 검증에서 확인)
CHART_SIZE = 100
DEFAULT_CHART_TEMPLATE = "https://rss.marketingtools.apple.com/api/v2/{cc}/apps/{feed}/{n}/apps.json"
SEARCH_URL = "https://itunes.apple.com/search?term={term}&country={cc}&media=software&entity=software&limit=200"
LOOKUP_URL = "https://itunes.apple.com/lookup?id={ids}&country={cc}&entity=software"
REVIEW_URL = "https://itunes.apple.com/{cc}/rss/customerreviews/page={page}/id={id}/sortby=mostrecent/json"
GAMES_GENRE_ID = 6014                         # App Store "Games" 장르 ID [추정, 소량 검증에서 확인]
REVIEW_MAX_APPS = 30
REVIEW_MAX_PAGES = 10
RATING_THRESHOLDS = [1, 10, 100, 1000, 10000]  # 보고용 다중 임계값. M2의 N은 데이터 열람 전 기획자가 고정.

SCRIPTS = pathlib.Path(__file__).resolve().parent

def stage2_result():
    p = state_dir() / "stage2_result.json"
    if not p.exists():
        raise SystemExit("stage2_result.json 없음: 먼저 verify_stage2.py --execute (소량 검증)를 실행하고 결과를 검토하세요.")
    return json.loads(p.read_text())

def search_terms():
    return json.loads((SCRIPTS / "search_terms.json").read_text(encoding="utf-8"))
