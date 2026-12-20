# 업무 기록: 모바일 수집 준비 (단계 2·3)

- 일자: 2026-12-20
- 작성자: technical-lead
- 지시자: 대표 (Main Claude 경유)
- 관련: D-007, `projects/001-market-research/research-plan-mobile.md` v1.0, `research/mobile-collection-prep-technical-lead.md`
- 검토 단계: 수집 준비(해당 없음)

## 1. 업무 목표
호스트 허용 즉시 단계 2(소량 검증)·3(본 수집)을 안전하게 실행할 수 있도록 스크립트·집계 골격·저장 정책·호출 산출식 준비. 네트워크 호출 0.

## 2. 수행 내용 및 결과
- 산출물: `research/data/scripts-mobile/` (mcommon, config, verify_stage2, collect_mobile, aggregate_mobile, classify, purge_reviews, search_terms.json(임시), genre_rules.json(빈 템플릿), README, tests/test_offline.py), `research/mobile-collection-prep-technical-lead.md`, `.gitignore`에 raw-mobile·pycache 추가.
- 호출 산출: 배치 지원 시 약 137(리뷰 제외), 배치 불가 시 약 731. 상한 2,000.

## 3. 의사결정과 근거
| 결정 | 근거 | 성격 |
|---|---|---|
| 단계 2 결과 파일(stage2_result.json)에 사람 확정 항목을 두어 단계 3 게이트로 사용 | 응답 형식 미검증, Steam 때 파서 오류 교훈 | [의견] |
| 카운트는 전송 전에, 재시도 포함 | 상한 초과 방지(Steam 때 1.8배 초과 교훈) | [의견] |
| 403 뿐 아니라 429도 즉시 중단 | 보수적 해석 | [의견] |
| 앱별 행 CSV는 만들지 않고 집계만 커밋 제안 | 약관 미확인 | [의견] |
| 리뷰는 기본 제외, 임시 캐시 후 purge | D-007 4 | [사실: 결정 근거] |

## 4. 검증
- 실제로 확인한 것: `python3 -m unittest discover -s tests` 14건 통과(가짜 transport·시계). py_compile, `plan` 출력(MOBILE_OFFLINE=1, 호출 0). 테스트는 임시 폴더(MOBILE_DATA_DIR)에서만 쓰고 실제 data 폴더에 raw-mobile이 생기지 않음을 확인.
- 확인하지 못한 것: 실제 Apple 응답 형식·한도·게임 필터·리뷰 RSS 생존(허용 및 단계 2 필요). 호스트 허용 상태(확인 호출 금지라 미확인).

## 5. 실패·폐기한 시도와 교훈
- 최초 테스트 2건 실패: 테스트 기대값 오류(게임 수 4), 실행당 호출 카운터가 단계 간 누적되던 문제(run 시작 시 RUN_CALLS 초기화로 수정). 실제 CLI는 단계마다 별도 프로세스라 영향 없었으나 수정함.
- `python3 -I`는 같은 폴더 import를 막아 스크립트 실행에는 부적합(py_compile에만 사용).

## 6. 이견·리스크
준비 보고 5장 참조(형식 미검증, 생존자 편향, 임시 검색 시드, 프록시 403과 Apple 403 구분 어려움).

## 7. 대표 승인/결정 요청 사항
- 저장 정책: 집계 CSV만 커밋, 앱별 행 CSV 제외, 리뷰 본문 집계 후 삭제 (기본으로 진행 예정).

## 8. 다음 할 일
허용 확인 → 단계 2 실행·검토 → plan 사전 보고 → 단계 3. 기획자: 키워드 규칙·검색 시드 확정.

## 9. 메모리 반영 여부
- [x] 개인 메모리 갱신
