"""모바일 수집 공통: 하드 상한 카운터, 레이트 리미터, 403 즉시 중단, 캐시, 호출 로그.

원칙 (D-007 4·5):
  - Apple 공개 API만. 분당 20회 이하(기본 최소 간격 3.2초 + 60초 창 20회 검사).
  - 403/429 응답 즉시 중단(HALT 파일). 우회·재시도 금지. 사람이 확인 후 HALT 삭제해야 재개.
  - 누적 호출 상한 2,000(하드코딩). 모든 실제 요청(재시도 포함)이 카운트된다. 캐시 적중은 카운트 안 됨.
  - 네트워크는 execute 플래그가 있을 때만. 기본은 계획 출력만.
테스트에서는 TRANSPORT/_now/_sleep을 교체한다. MOBILE_OFFLINE=1이면 기본 transport가 즉시 예외를 던진다.
"""
import json, os, time, hashlib, pathlib, datetime, urllib.request, urllib.error, collections

HARD_CAP = 2000          # 누적 하드 상한 (D-007 5). 바꾸려면 대표 승인.
MIN_INTERVAL = 3.2       # 초. 60/3.2 = 18.75회/분
WINDOW_MAX = 20          # 60초 창 최대 호출
UA = "Mozilla/5.0 (compatible; market-research-script/1.0)"

_SCRIPTS = pathlib.Path(__file__).resolve().parent
ROOT = _SCRIPTS.parent                    # research/data
if os.environ.get("MOBILE_DATA_DIR"):
    ROOT = pathlib.Path(os.environ["MOBILE_DATA_DIR"])

def raw_dir():   return ROOT / "raw-mobile"        # .gitignore 대상
def state_dir(): return raw_dir() / "_state"
def out_dir():   return ROOT / "mobile"            # 집계 CSV (커밋 대상)

class Halt(Exception): """403/429 등으로 중단. 재개는 사람이 한다."""
class CapReached(Exception): """누적 상한 또는 실행 상한 도달."""
class OfflineError(Exception): """오프라인 모드에서 네트워크 시도."""

_now = time.time
_sleep = time.sleep
_window = collections.deque(maxlen=WINDOW_MAX)
_last_start = 0.0
RUN_CALLS = 0
RUN_CAP = None   # 이번 실행 상한(없으면 HARD_CAP만)

def default_transport(url, timeout=60):
    if os.environ.get("MOBILE_OFFLINE") == "1":
        raise OfflineError("MOBILE_OFFLINE=1: network disabled: " + url)
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return r.status, r.read().decode("utf-8", "replace")
    except urllib.error.HTTPError as e:
        return e.code, ""
TRANSPORT = default_transport

# ---- 상태 ----
def _state_path(): return state_dir() / "calls.json"
def load_state():
    p = _state_path()
    if p.exists():
        return json.loads(p.read_text())
    return {"count": 0, "snapshot_date": None, "halted": False}
def save_state(s):
    state_dir().mkdir(parents=True, exist_ok=True)
    _state_path().write_text(json.dumps(s, indent=1))
def halt_path(): return state_dir() / "HALT"
def is_halted(): return halt_path().exists()
def total_calls(): return load_state()["count"]
def snapshot_date():
    s = load_state()
    if not s.get("snapshot_date"):
        s["snapshot_date"] = datetime.date.today().isoformat(); save_state(s)
    return s["snapshot_date"]

def _log(rec):
    state_dir().mkdir(parents=True, exist_ok=True)
    with open(state_dir() / "calls.jsonl", "a", encoding="utf-8") as f:
        f.write(json.dumps(rec, ensure_ascii=False) + "\n")

def _manifest_add(rec):
    state_dir().mkdir(parents=True, exist_ok=True)
    with open(state_dir() / "manifest.jsonl", "a", encoding="utf-8") as f:
        f.write(json.dumps(rec, ensure_ascii=False) + "\n")
def load_manifest():
    p = state_dir() / "manifest.jsonl"
    if not p.exists(): return []
    return [json.loads(l) for l in p.read_text(encoding="utf-8").splitlines() if l.strip()]

def cache_name(url): return hashlib.sha1(url.encode()).hexdigest()[:16] + ".json"

def _throttle():
    global _last_start
    wait = MIN_INTERVAL - (_now() - _last_start)
    if wait > 0: _sleep(wait)
    if len(_window) == WINDOW_MAX:
        w = 60.0 - (_now() - _window[0])
        if w > 0: _sleep(w)
    _last_start = _now(); _window.append(_last_start)

def fetch(url, *, subdir, meta=None, keep=True, purpose=""):
    """GET url -> (text, from_cache). 캐시(raw-mobile/<subdir>/)가 있으면 호출하지 않는다.
    meta: manifest에 기록할 dict(stage, country 등). keep=False면 디스크에 저장하지 않는다(리뷰 본문 등)."""
    global RUN_CALLS
    d = raw_dir() / subdir
    p = d / cache_name(url)
    if p.exists():
        return p.read_text(encoding="utf-8"), True
    if is_halted():
        raise Halt("HALT file present: " + str(halt_path()))
    st = load_state()
    if st["count"] >= HARD_CAP:
        raise CapReached(f"hard cap {HARD_CAP} reached (count={st['count']})")
    if RUN_CAP is not None and RUN_CALLS >= RUN_CAP:
        raise CapReached(f"run cap {RUN_CAP} reached")
    for attempt in range(2):                     # 최초 1회 + 5xx/네트워크 오류 시 1회만
        st = load_state()
        if st["count"] >= HARD_CAP:
            raise CapReached(f"hard cap {HARD_CAP} reached")
        _throttle()
        st["count"] += 1; save_state(st); RUN_CALLS += 1   # 전송 전에 카운트(보수적)
        try:
            status, text = TRANSPORT(url)
        except OfflineError:
            raise
        except Exception as e:
            _log({"t": _now(), "url": url, "status": "EXC", "err": type(e).__name__, "n": st["count"]})
            if attempt == 0: _sleep(10); continue
            raise
        _log({"t": _now(), "url": url, "status": status, "bytes": len(text), "n": st["count"], "purpose": purpose})
        if status in (403, 429):
            state_dir().mkdir(parents=True, exist_ok=True)
            halt_path().write_text(f"{status} at {url} (call #{st['count']})\n")
            raise Halt(f"HTTP {status} -> stop immediately: {url}")
        if status == 200:
            if keep:
                d.mkdir(parents=True, exist_ok=True); p.write_text(text, encoding="utf-8")
            if meta is not None:
                _manifest_add(dict(meta, url=url, cache=f"{subdir}/{p.name}", kept=keep))
            return text, False
        if status >= 500 and attempt == 0:
            _sleep(30); continue
        # 404 등: 기록만 하고 호출자에게 알림(캐시 안 함)
        return json.dumps({"_http_status": status}), False
    raise RuntimeError("unreachable")

def reset_runtime():
    """테스트용: 모듈 전역 초기화."""
    global _last_start, RUN_CALLS, RUN_CAP
    _window.clear(); _last_start = 0.0; RUN_CALLS = 0; RUN_CAP = None
