# 업무 기록: Project 001 기획자 추가 집계(R1~R8) 처리

- 일자: 2026-12-18
- 작성자: technical-lead
- 지시자: 대표 (Main Claude 경유)
- 관련 프로젝트/문서: projects/001-market-research/01-market-analysis.md 10장, research/data/additional-tables.md
- 검토 단계: 기타(데이터 집계 지원)

## 1. 업무 목표
기획자의 추가 집계 요청 R1, R2, R4, R5, R6, R7, R8 처리, R3-b는 캐시 확인만. **외부 네트워크 호출 0회** 예산 준수. 표 B "리뷰≥1 = ≥10" 정의 문제 확인과 정정 주석.

## 2. 수행 내용 및 결과
- 정의 문제 확인: 사실. 스토어 검색 결과는 리뷰 10건 미만의 요약을 주지 않아 0으로 기록. 목록 54,672건 중 1~9건 0개. 표본 CSV의 표기 0건 760건 중 SteamSpy 합계 1~9가 186건(24.5%).
- R1/R2/R4/R5/R6/R7/R8 계산, R3-b 캐시 확인(AI 공개 필드 없음). R8은 두 목록(둘 다 상한 미도달) appid 교집합으로 3중 교집합 전수 931건 산출(상위 7태그 방식은 하한 475건).
- 산출물: research/data/additional-tables.md, r1_cohort_by_year.csv, r2_price_bins.csv, r4_ge1000_developers.csv, r5_midtier_sample.csv, r8_rpg_storyrich_turnbased.csv, scripts/additional_tables.py. tables_full.md, collection-report.md에 정정 주석 추가(기존 수치 유지). 01~04, 07 문서 미수정.

## 3. 의사결정과 근거
| 결정 | 근거 | 성격 |
|---|---|---|
| 후보 7개 → 질의 매핑(A g01, B deckbuilding, C bullet_heaven, D cozy, E detective, F VN, G idler) | R4가 개발사 이름 필요 → primary 표본 있는 질의로 한정. D, E는 대리라서 보조 질의(Management, Narrative, 턴제 RPG)를 R4에 추가 | [의견] 기획자 확인 필요 |
| R1에서 2026H1(1/1~6/18)을 추가 행으로 포함 | 성숙 컷오프 기준으로 성숙 | [의견] |
| R7에 Deckbuilding 추가 | 요청에서 STS2 지목, 집중도는 60% 미만 | [의견] |
| 스피어만을 순위 피어슨으로 계산 | scipy 없음 | [사실] |

## 4. 검증
- 실제로 확인: `python3 additional_tables.py` 실행 성공(약 1초). 집중도 60% 이상 목록이 01 문서 4.2 목록과 일치(추가로 Roguelite∩Bullet Hell). 호출 0회(raw 읽기만).
- 확인하지 못한 것: 스토어 페이지 HTML의 AI 공개 필드(호출 필요). R5 개발사·퍼블리셔 203건(호출 필요).

## 5. 실패·폐기한 시도와 교훈
- pandas spearman이 scipy를 요구해 실패 → 순위 변환으로 대체.
- 교훈: 파서가 결측을 0으로 기록한 것을 수집 단계에서 놓쳤다(최솟값 검증을 했어야 함). 수집 후 "값 분포의 최솟값·빈 구간" 점검을 표준 절차로.

## 6. 이견·리스크
- R6-b에서 12/15 쌍의 자식이 임의 부분집합 구간 위에 있다. 선택 효과와 인과는 구분 불가(R3 재수집 필요).
- aggregate_full.py 재실행 시 tables_full.md의 정정 주석이 사라진다(스크립트에 경고 주석만 추가).

## 7. 대표 승인/결정 요청 사항
- R5 완성에 SteamSpy 호출 203회(약 4분) 승인 여부.
- R3, R3-b 결정(R3-b는 호출 1~2회로 가능 여부부터 확인 가능).

## 8. 다음 할 일
- 기획자 회신(후보→질의 매핑 확인) 후 R5 보강 또는 대표 승인 대기.

## 9. 메모리 반영 여부
- [x] 개인 메모리 갱신
