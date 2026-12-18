"""공통: 보수적 HTTP 호출(최소 1.2초 간격, 재시도 제한, 원본 캐시)."""
import json, time, urllib.request, urllib.error, pathlib, hashlib
UA = "Mozilla/5.0 (compatible; market-research-script/1.0)"
MIN_INTERVAL = 1.2
RAW = pathlib.Path(__file__).resolve().parent.parent / "raw"
_last = 0.0

def get(url, cache_key=None, timeout=60):
    """GET url -> text. cache_key 있으면 raw/ 에 저장·재사용(재실행 시 재호출 안 함)."""
    global _last
    RAW.mkdir(exist_ok=True)
    if cache_key:
        p = RAW / cache_key
        if p.exists():
            return p.read_text(encoding="utf-8")
    for attempt in range(3):
        wait = MIN_INTERVAL - (time.time() - _last)
        if wait > 0:
            time.sleep(wait)
        _last = time.time()
        try:
            req = urllib.request.Request(url, headers={"User-Agent": UA})
            with urllib.request.urlopen(req, timeout=timeout) as r:
                txt = r.read().decode("utf-8", "replace")
            if cache_key:
                (RAW / cache_key).write_text(txt, encoding="utf-8")
            return txt
        except urllib.error.HTTPError as e:
            if e.code in (429, 503):
                time.sleep(30 * (attempt + 1))  # 백오프
                continue
            raise
        except Exception:
            time.sleep(5)
    raise RuntimeError("failed: " + url)
