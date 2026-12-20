# scripts-mobile — Project 001 v2 (모바일) 수집·집계 스크립트

상태: **작성만 완료, 실제 호출 0회** (2026-12-20). 근거: D-007(1·2·4·5). 상세 설명은 `../../mobile-collection-prep-technical-lead.md`.
Python 3.13 + pandas/numpy. 스크립트 실행은 이 폴더에서 (`python3 -I`는 쓰지 않는다: 같은 폴더 import가 막힌다).

## 안전장치 (mcommon.py)
- 누적 하드 상한 2,000 (코드 상수, 단계 2 호출 포함, 재시도 포함, 캐시 적중은 제외). 상한 도달 시 중단.
- 최소 간격 3.2초(약 18.75회/분) + 어떤 60초 창에도 20회 초과 금지.
- HTTP 403/429 즉시 중단, `raw-mobile/_state/HALT` 파일 생성. 사람이 원인 확인 후 삭제해야 재개. 우회·재시도 없음.
- 5xx/네트워크 오류는 1회만 재시도(그 호출도 카운트).
- `--execute` 없으면 계획만 출력. `--max-calls N` 필수(사전 보고한 호출 수).
- `MOBILE_OFFLINE=1`이면 네트워크 시도 즉시 예외.
- 원자료·캐시·호출 로그: `../raw-mobile/` (.gitignore). 집계 CSV: `../mobile/` (커밋 후보).

## 파일
| 파일 | 역할 |
|---|---|
| mcommon.py | 카운터, 레이트 리미터, 403 중단, 캐시, 호출 로그(calls.jsonl), manifest |
| config.py | 국가(us, kr, jp), 피드, URL 템플릿, 임계값. 단계 2 결과를 읽는다 |
| verify_stage2.py | 단계 2 소량 검증. API별 상한 chart 8 / lookup 5 / search 5 / review 5 |
| collect_mobile.py | 단계 3. `plan`, `run charts|lookup|search|reviews` |
| aggregate_mobile.py | `apps`: 차트 집중도, 평점 수 분포 / `reviews`: 리뷰 집계(본문 없음) |
| classify.py + genre_rules.json | 장르 키워드 후처리 자리. **규칙은 기획자 확정 전 비어 있음** → `unclassified` |
| search_terms.json | 검색 시드. **임시(PROVISIONAL)**, 장르 확정 아님. 기획자 확정 후 교체 |
| purge_reviews.py | 리뷰 본문 캐시 삭제 |
| tests/test_offline.py | 가짜 transport·가짜 시계 단위 테스트 (네트워크 0) |

## 실행 순서 (호스트 허용 확인 후)
```
export MOBILE_OFFLINE=0   # 또는 unset
python3 collect_mobile.py plan                 # 호출 수 산출(네트워크 0)
python3 verify_stage2.py --execute             # 단계 2 (최대 23회)
# stage2-summary.json을 읽고 stage2_result.json의 chart_games_filter / search_offset_supported를 true/false로 수정
python3 collect_mobile.py run charts  --execute --max-calls 6
python3 collect_mobile.py run lookup  --execute --max-calls <plan 값>
python3 collect_mobile.py run search  --execute --max-calls <plan 값>
python3 aggregate_mobile.py apps
# (선택) review_apps.txt 작성 후: run reviews -> aggregate_mobile.py reviews -> purge_reviews.py
```
테스트: `python3 -m unittest discover -s tests`
