# 추가 집계 표 (기획자 요청 R1~R8, 자동 생성, 기준일 2026-12-18)

- 작성: technical-lead / 요청: `01-market-analysis.md` 10장 R1~R8 / 호출: **외부 네트워크 요청 0회**(`research/data/list_*.csv`, `sample_*.csv`, `raw/` 캐시 읽기만).
- 재현: `cd research/data/scripts && python3 additional_tables.py` (표준 라이브러리 + pandas + numpy, 기준일 고정, 시드 42).
- 장르 평가·추천 없음. 수치 해석은 기획자 몫. 리뷰 수는 스토어 표기 값 [사실: 수집], 소유자·SteamSpy 리뷰 합계는 [외부 추정].
- 미수행: R3(4주 후 재수집), R3-b(AI 공개 필드 확인 호출) — 대표 결정 대기. R5의 일부는 호출 필요(본문 참조).
- 공통 한계: 태그는 수집 시점 상태(소급 부여 가능), 리뷰 표기는 10건 미만을 0으로 기록(0장), 정가는 수집 시점 정가, 상한 도달 질의는 코호트 기간이 짧음.

## 0. 리뷰 표기 정의 확인 (표 B '리뷰≥1' = '≥10' 문제)

**결론 [사실]**: 스토어 검색 결과 JSON은 리뷰 10건 미만 게임의 리뷰 요약(`search_review_summary`)을 제공하지 않아, 파서가 이를 `review_count=0`으로 기록했다. 따라서 `review_count=0`은 "리뷰 0건"이 아니라 "리뷰 0~9건"이다. 목록 전체에서 1~9 값은 한 건도 없다(아래 표).

| 항목 | 값 |
|---|---|
| 전 질의 합집합 게임 수(2023-01-01 이후) | 54,672 |
| 리뷰 표기 0건 | 27,985 |
| 리뷰 표기 1~9건 | 0 |
| 리뷰 표기 10건 이상 | 26,687 |
| 표기된 값 중 최솟값(1건 이상) | 10 |

교차 확인(SteamSpy appdetails의 positive+negative, 층화 표본·표 E CSV 내 목록 표기 0건 게임):

| 목록 표기 0건 표본 수 | SteamSpy 합계 0 | SteamSpy 합계 1~9 | SteamSpy 합계 10 이상 |
|---|---|---|---|
| 760 | 557 | 186 | 17 |

- 즉 목록 표기 0건 760건 중 SteamSpy 합계가 1~9인 게임이 186건(24.5%) 존재 [사실: 표본, 외부 추정치와의 비교]. SteamSpy 합계 0이 "실제 0건"이라는 뜻은 아니다: SteamSpy는 신작 데이터 갱신이 늦거나 스토어와 합계가 다를 수 있다. 리뷰 10~29건 표기 게임(n=143)에서 SteamSpy 합계 − 스토어 표기의 중앙값은 -11로, **SteamSpy가 스토어보다 작게 잡히는 경향**이 있다. 따라서 "실제로 1~9건인 비율"은 표본에서 본 24%가 하한에 가깝고 정확한 값은 알 수 없다 [추정]. 이 표본은 층화(리뷰 100 미만 층 40건/질의)와 표 E 추출이라 모집단 비율이 아니다.

출시 연도별(표본 내 목록 표기 0건 게임, 연도별 n이 작을 수 있음):

| 출시연도 | 표본 수 | SteamSpy 1~9 | SteamSpy 0 | 1~9 비율(표본 내) |
|---|---|---|---|---|
| 2023 | 41 | 22 | 12 | 53.7% |
| 2024 | 76 | 53 | 16 | 69.7% |
| 2025 | 143 | 41 | 99 | 28.7% |
| 2026 | 500 | 70 | 430 | 14.0% |

**영향 범위**

- `tables_full.md` 표 B의 `리뷰≥1` 열은 정의상 `≥10`과 같다(열 이름이 잘못됨). `≥1건만의 중앙값` 열은 실제로는 "리뷰 10건 이상 표기된 게임만의 중앙값"이다. 두 열의 수치 자체는 지우지 않고 유지하되 위 의미로 읽어야 한다. `리뷰<10 비율`(검증 3 등) = `1 − ≥10`은 유효하다(0건과 1~9건의 합).

- 표 E(저성과 무작위 표본): P10~P50 구간 선택이 "리뷰 0건 게임"이 아니라 **"표기 0건(=0~9건) 게임"**에서 추출된 것이다. 이전 보고의 "리뷰 0건 게임" 표현은 "리뷰 10건 미만 게임"으로 읽어야 한다. 리뷰 1~9건 게임이 섞여 있음이 위 교차 확인으로 확인되며, 실제 0건과 1~9건의 구분은 목록 데이터로는 불가능하다. 표 E는 "리뷰 10건 미만 하위층의 무작위 표본"으로 해석하는 것이 정확하다. 표 E의 해석(예: "전부 리뷰 0건")에 쓰인 결론은 "전부 10건 미만"으로 약화된다.

- 표 B'의 `lt100` 층(리뷰 100 미만)에는 0~9건 다수와 10~99건이 섞여 있다. 층 내 구성은 `review_count==0`(표기 0, 0~9건)과 10~99로만 나눌 수 있다.

- 표 D(긍정 비율)는 리뷰 10건 이상만 계산하므로 영향 없음. 표 C(가격)·표 A(건수)도 영향 없음.

- 해결 방법: 0~9건 구간을 쪼개려면 게임별 appreviews API가 필요하지만 이 환경에서 302로 불가(MEMORY, collection-report). SteamSpy 합계는 하한 참고용 [외부 추정]일 뿐이다. 새 호출 필요 없음(정의 정정만).


## R1. 출시 연도별 코호트 표 (유료 게임, 호출 0)

정의: 출시일(`release_date`)이 해당 연도인 유료(정가>0) 게임. 리뷰는 스토어 표기 값. `≥10`은 0~9건을 구분 못 하는 표기 하한 때문에 "10건 이상 비율"이며(0장), 리뷰≥1과 같다. 2023~2025는 수집일 기준 모두 출시 후 6개월 이상(성숙). 추가로 2026 상반기(1/1~6/18, 성숙 기준 컷오프)를 별도 행으로 둔다. 2026 하반기 출시분은 미성숙이라 제외.

상한 도달 질의(Roguelike, Management, Simulation, Mystery, Story Rich∩Adventure, Puzzle, Psychological Horror, Platformer)는 목록이 최근 구간만 포함하므로, 구간 시작일 이후 31일 이내에 목록이 시작되면 "부분"으로 표기해 포함하고 그보다 늦으면 행을 생략한다. 따라서 해당 질의는 일부 연도 행이 없다. 전체 질의(37개) 결과는 `r1_cohort_by_year.csv`.

연도별 n이 작은 질의(n<30)는 비율이 불안정하다. 아래 표에서 `유료 n`을 확인할 것. 비율은 연도 간 직접 비교가 가능하지만 연도별 "공급 증가"에 따른 도달 확률 변화와 "태그 소급 부여"(L3 계열)는 분리되지 않는다.

| 질의 | 출시 구간 | 구간 전체 게임 수 | 유료 n | 리뷰≥10 | ≥100 | ≥1000 | P90 | 비고 |
|---|---|---|---|---|---|---|---|---|
| RPG ∩ Story Rich | 2023 | 748 | 632 | 65.5% | 35.4% | 10.4% | 1,012.9 |  |
| RPG ∩ Story Rich | 2024 | 916 | 767 | 63.5% | 35.2% | 10.7% | 1,110.4 |  |
| RPG ∩ Story Rich | 2025 | 1,026 | 877 | 63.7% | 32.5% | 11.2% | 1,128.6 |  |
| RPG ∩ Story Rich | 2026H1(1/1~6/18) | 576 | 509 | 57.0% | 29.3% | 8.3% | 760 |  |
| RPG ∩ Turn-Based Combat | 2023 | 442 | 375 | 62.7% | 30.4% | 9.1% | 866.0 |  |
| RPG ∩ Turn-Based Combat | 2024 | 508 | 424 | 57.3% | 24.8% | 7.1% | 572.5 |  |
| RPG ∩ Turn-Based Combat | 2025 | 600 | 530 | 53.8% | 22.5% | 5.1% | 391.4 |  |
| RPG ∩ Turn-Based Combat | 2026H1(1/1~6/18) | 337 | 305 | 51.1% | 23.0% | 5.6% | 591.4 |  |
| Deckbuilding | 2023 | 292 | 225 | 66.2% | 31.6% | 9.3% | 764.8 |  |
| Deckbuilding | 2024 | 464 | 382 | 61.8% | 25.4% | 6.3% | 637.5 |  |
| Deckbuilding | 2025 | 664 | 582 | 55.7% | 23.5% | 6.0% | 440.7 |  |
| Deckbuilding | 2026H1(1/1~6/18) | 472 | 412 | 48.5% | 18.9% | 3.6% | 352 |  |
| Roguelike Deckbuilder | 2023 | 83 | 75 | 80.0% | 42.7% | 12.0% | 1,113.0 |  |
| Roguelike Deckbuilder | 2024 | 141 | 128 | 76.6% | 35.2% | 9.4% | 930.9 |  |
| Roguelike Deckbuilder | 2025 | 225 | 209 | 78.0% | 36.4% | 5.7% | 535.6 |  |
| Roguelike Deckbuilder | 2026H1(1/1~6/18) | 172 | 160 | 63.1% | 28.7% | 8.1% | 697.9 |  |
| Roguelike | 2025 | 1,871 | 1,682 | 52.0% | 20.4% | 4.5% | 397.9 |  |
| Roguelike | 2026H1(1/1~6/18) | 1,168 | 1,078 | 45.4% | 16.9% | 4.1% | 273.8 |  |
| Roguelike ∩ Deckbuilding | 2023 | 158 | 134 | 74.6% | 35.1% | 10.4% | 1,002.3 |  |
| Roguelike ∩ Deckbuilding | 2024 | 266 | 230 | 68.3% | 28.3% | 7.4% | 808.6 |  |
| Roguelike ∩ Deckbuilding | 2025 | 410 | 382 | 62.6% | 27.0% | 5.0% | 402.4 |  |
| Roguelike ∩ Deckbuilding | 2026H1(1/1~6/18) | 299 | 279 | 52.7% | 20.4% | 4.7% | 400.6 |  |
| Management | 2024 | 911 | 760 | 64.2% | 31.7% | 10.0% | 996.6 | 부분(목록 시작 2024-01-08) |
| Management | 2025 | 1,449 | 1,304 | 60.9% | 29.0% | 8.1% | 791.7 |  |
| Management | 2026H1(1/1~6/18) | 949 | 872 | 62.8% | 28.6% | 6.3% | 621.8 |  |
| Management ∩ Cozy | 2023 | 17 | 15 | 80.0% | 66.7% | 33.3% | 2,228.6 |  |
| Management ∩ Cozy | 2024 | 54 | 49 | 83.7% | 49.0% | 14.3% | 1,394.0 |  |
| Management ∩ Cozy | 2025 | 124 | 120 | 75.0% | 40.0% | 11.7% | 1,184.3 |  |
| Management ∩ Cozy | 2026H1(1/1~6/18) | 83 | 83 | 79.5% | 34.9% | 8.4% | 820.4 |  |
| Detective | 2023 | 413 | 364 | 54.4% | 20.1% | 3.6% | 267.4 |  |
| Detective | 2024 | 538 | 480 | 54.4% | 20.4% | 4.8% | 434.9 |  |
| Detective | 2025 | 566 | 504 | 52.8% | 20.0% | 4.4% | 461.3 |  |
| Detective | 2026H1(1/1~6/18) | 312 | 294 | 50.3% | 17.0% | 2.7% | 263.4 |  |
| Detective ∩ Mystery | 2023 | 262 | 233 | 54.5% | 22.7% | 4.3% | 402.4 |  |
| Detective ∩ Mystery | 2024 | 311 | 273 | 57.9% | 24.2% | 4.4% | 463.6 |  |
| Detective ∩ Mystery | 2025 | 350 | 314 | 57.6% | 25.8% | 5.4% | 639.1 |  |
| Detective ∩ Mystery | 2026H1(1/1~6/18) | 190 | 182 | 53.8% | 18.7% | 3.3% | 265.8 |  |
| Narrative | 2023 | 101 | 80 | 81.2% | 32.5% | 15.0% | 1,809.7 |  |
| Narrative | 2024 | 134 | 111 | 73.9% | 41.4% | 14.4% | 1,230 |  |
| Narrative | 2025 | 202 | 172 | 71.5% | 31.4% | 6.4% | 583.1 |  |
| Narrative | 2026H1(1/1~6/18) | 128 | 113 | 66.4% | 27.4% | 11.5% | 1,184.4 |  |
| Story Rich ∩ Adventure | 2025 | 2,310 | 1,994 | 59.9% | 24.0% | 6.5% | 592.3 |  |
| Story Rich ∩ Adventure | 2026H1(1/1~6/18) | 1,124 | 1,001 | 58.1% | 24.4% | 6.2% | 555 |  |
| Visual Novel | 2023 | 958 | 775 | 67.1% | 25.2% | 5.2% | 472.2 |  |
| Visual Novel | 2024 | 1,213 | 952 | 62.1% | 27.2% | 4.1% | 478.7 |  |
| Visual Novel | 2025 | 1,450 | 1,200 | 61.3% | 23.0% | 4.8% | 403.1 |  |
| Visual Novel | 2026H1(1/1~6/18) | 819 | 693 | 49.9% | 18.0% | 3.5% | 281.4 |  |
| Visual Novel ∩ Mystery | 2023 | 238 | 195 | 72.3% | 27.7% | 6.7% | 572.8 |  |
| Visual Novel ∩ Mystery | 2024 | 282 | 222 | 62.2% | 29.3% | 5.4% | 564.6 |  |
| Visual Novel ∩ Mystery | 2025 | 377 | 317 | 61.8% | 25.2% | 3.2% | 375.8 |  |
| Visual Novel ∩ Mystery | 2026H1(1/1~6/18) | 210 | 188 | 51.1% | 21.8% | 3.7% | 335.4 |  |
| Puzzle | 2026H1(1/1~6/18) | 1,950 | 1,708 | 41.2% | 10.9% | 1.9% | 108.3 |  |
| Puzzle ∩ Story Rich | 2023 | 578 | 489 | 71.0% | 27.6% | 8.0% | 668.8 |  |
| Puzzle ∩ Story Rich | 2024 | 763 | 638 | 62.7% | 27.3% | 6.9% | 555.5 |  |
| Puzzle ∩ Story Rich | 2025 | 931 | 801 | 57.7% | 22.2% | 4.1% | 359 |  |
| Puzzle ∩ Story Rich | 2026H1(1/1~6/18) | 467 | 413 | 59.1% | 23.7% | 3.6% | 369 |  |
| Idler | 2023 | 323 | 265 | 57.0% | 15.1% | 3.0% | 265 |  |
| Idler | 2024 | 563 | 390 | 55.6% | 21.3% | 4.1% | 431 |  |
| Idler | 2025 | 940 | 778 | 53.1% | 21.0% | 5.7% | 539 |  |
| Idler | 2026H1(1/1~6/18) | 722 | 630 | 49.0% | 17.0% | 2.9% | 293 |  |
| Incremental | 2023 | 439 | 354 | 54.5% | 14.4% | 2.3% | 177.6 |  |
| Incremental | 2024 | 869 | 590 | 46.9% | 13.1% | 2.9% | 139.3 |  |
| Incremental | 2025 | 1,079 | 889 | 44.1% | 15.3% | 3.8% | 262.6 |  |
| Incremental | 2026H1(1/1~6/18) | 773 | 681 | 47.3% | 15.1% | 3.2% | 230 |  |
| Idler ∩ Roguelite | 2023 | 18 | 17 | 64.7% | 23.5% | 11.8% | 1,220.8 |  |
| Idler ∩ Roguelite | 2024 | 32 | 28 | 60.7% | 28.6% | 3.6% | 485.0 |  |
| Idler ∩ Roguelite | 2025 | 53 | 49 | 57.1% | 28.6% | 6.1% | 614.2 |  |
| Idler ∩ Roguelite | 2026H1(1/1~6/18) | 56 | 55 | 56.4% | 25.5% | 7.3% | 472.0 |  |
| Bullet Heaven | 2023 | 51 | 48 | 95.8% | 62.5% | 27.1% | 2,706.4 |  |
| Bullet Heaven | 2024 | 81 | 79 | 89.9% | 40.5% | 15.2% | 1,362.4 |  |
| Bullet Heaven | 2025 | 117 | 115 | 76.5% | 41.7% | 9.6% | 829.4 |  |
| Bullet Heaven | 2026H1(1/1~6/18) | 110 | 109 | 64.2% | 27.5% | 6.4% | 575.0 |  |
| Bullet Heaven ∩ Roguelite | 2023 | 45 | 42 | 95.2% | 59.5% | 26.2% | 2,262.6 |  |
| Bullet Heaven ∩ Roguelite | 2024 | 70 | 68 | 92.6% | 41.2% | 14.7% | 1,328.6 |  |
| Bullet Heaven ∩ Roguelite | 2025 | 86 | 85 | 75.3% | 45.9% | 11.8% | 1,371.6 |  |
| Bullet Heaven ∩ Roguelite | 2026H1(1/1~6/18) | 84 | 83 | 67.5% | 30.1% | 8.4% | 673.4 |  |
| Cozy | 2023 | 197 | 171 | 64.9% | 33.9% | 9.9% | 921 |  |
| Cozy | 2024 | 426 | 350 | 72.9% | 31.7% | 7.7% | 689.8 |  |
| Cozy | 2025 | 689 | 642 | 70.1% | 27.6% | 7.3% | 710.4 |  |
| Cozy | 2026H1(1/1~6/18) | 431 | 409 | 66.0% | 22.0% | 6.6% | 611 |  |
| Life Sim | 2023 | 413 | 361 | 66.2% | 29.4% | 7.8% | 708 |  |
| Life Sim | 2024 | 609 | 494 | 67.6% | 33.2% | 7.7% | 787.9 |  |
| Life Sim | 2025 | 907 | 782 | 65.1% | 31.2% | 9.3% | 898.2 |  |
| Life Sim | 2026H1(1/1~6/18) | 527 | 470 | 60.6% | 27.2% | 6.4% | 492.9 |  |
| Cozy ∩ Farming Sim | 2023 | 15 | 13 | 92.3% | 69.2% | 30.8% | 1,787.6 |  |
| Cozy ∩ Farming Sim | 2024 | 29 | 26 | 96.2% | 61.5% | 15.4% | 1,612 |  |
| Cozy ∩ Farming Sim | 2025 | 62 | 60 | 85.0% | 50.0% | 18.3% | 1,745.2 |  |
| Cozy ∩ Farming Sim | 2026H1(1/1~6/18) | 40 | 39 | 79.5% | 30.8% | 7.7% | 610.4 |  |
| Tower Defense | 2023 | 336 | 285 | 44.6% | 14.7% | 4.6% | 287.4 |  |
| Tower Defense | 2024 | 527 | 456 | 43.2% | 15.4% | 3.9% | 214 |  |
| Tower Defense | 2025 | 547 | 492 | 39.0% | 14.2% | 4.5% | 243 |  |
| Tower Defense | 2026H1(1/1~6/18) | 330 | 303 | 43.9% | 14.2% | 2.0% | 218.4 |  |
| Psychological Horror | 2025 | 2,099 | 1,878 | 60.0% | 19.6% | 4.4% | 305.9 |  |
| Psychological Horror | 2026H1(1/1~6/18) | 1,025 | 923 | 52.2% | 17.4% | 4.0% | 266.4 |  |
| Automation | 2023 | 170 | 140 | 60.7% | 23.6% | 7.1% | 650.6 |  |
| Automation | 2024 | 294 | 227 | 59.9% | 30.0% | 8.8% | 714.4 |  |
| Automation | 2025 | 443 | 379 | 57.3% | 26.4% | 6.3% | 685.8 |  |
| Automation | 2026H1(1/1~6/18) | 363 | 326 | 59.8% | 26.4% | 8.0% | 713.5 |  |


## R2. 가격대별 게임 수(n) 병기 (표 C 보강, 호출 0)

정가는 수집 시점의 할인 전 가격(초기 출시가 아님). 구간은 [하한, 상한), USD. 각 칸은 `n=구간 내 유료 게임 수, ≥100 비율`. `†`는 n<20으로 비율이 불안정함. 상한 도달 질의는 목록 범위가 최근 구간으로 한정됨(`meta_lists.json`).

### 성숙 코호트(출시 후 6개월 경과, ~2026-06-18) 기준

| 질의 | 유료 n | $0-5 | 5-10 | 10-15 | 15-20 | 20+ |
|---|---|---|---|---|---|---|
| RPG ∩ Story Rich | 2,785 | n=813, ≥100 10% | n=801, ≥100 25% | n=422, ≥100 40% | n=367, ≥100 53% | n=382, ≥100 74% |
| RPG ∩ Turn-Based Combat | 1,634 | n=448, ≥100 6% | n=489, ≥100 12% | n=288, ≥100 33% | n=227, ≥100 44% | n=182, ≥100 70% |
| Deckbuilding | 1,601 | n=573, ≥100 7% | n=539, ≥100 20% | n=299, ≥100 38% | n=134, ≥100 60% | n=56, ≥100 75% |
| Roguelike Deckbuilder | 572 | n=135, ≥100 8% | n=199, ≥100 29% | n=153, ≥100 50% | n=68, ≥100 63% | n=17, ≥100 71%† |
| Roguelike | 3,087 | n=1388, ≥100 5% | n=1025, ≥100 19% | n=422, ≥100 36% | n=177, ≥100 61% | n=75, ≥100 67% |
| Roguelike ∩ Deckbuilding | 1,025 | n=344, ≥100 8% | n=365, ≥100 23% | n=208, ≥100 42% | n=89, ≥100 63% | n=19, ≥100 84%† |
| Management | 2,936 | n=998, ≥100 10% | n=937, ≥100 25% | n=533, ≥100 40% | n=253, ≥100 59% | n=215, ≥100 82% |
| Management ∩ Cozy | 267 | n=83, ≥100 16% | n=95, ≥100 43% | n=52, ≥100 52% | n=25, ≥100 72% | n=12, ≥100 100%† |
| Detective | 1,642 | n=658, ≥100 8% | n=557, ≥100 15% | n=188, ≥100 36% | n=164, ≥100 43% | n=75, ≥100 65% |
| Detective ∩ Mystery | 1,002 | n=344, ≥100 8% | n=365, ≥100 18% | n=137, ≥100 40% | n=107, ≥100 50% | n=49, ≥100 69% |
| Narrative | 476 | n=133, ≥100 9% | n=131, ≥100 18% | n=93, ≥100 41% | n=69, ≥100 65% | n=50, ≥100 78% |
| Story Rich ∩ Adventure | 3,493 | n=1268, ≥100 10% | n=1047, ≥100 17% | n=483, ≥100 35% | n=402, ≥100 45% | n=293, ≥100 71% |
| Visual Novel | 3,620 | n=1388, ≥100 11% | n=1017, ≥100 23% | n=535, ≥100 34% | n=358, ≥100 41% | n=322, ≥100 45% |
| Visual Novel ∩ Mystery | 922 | n=333, ≥100 9% | n=297, ≥100 25% | n=142, ≥100 37% | n=81, ≥100 57% | n=69, ≥100 55% |
| Puzzle | 1,798 | n=1009, ≥100 3% | n=484, ≥100 12% | n=183, ≥100 30% | n=89, ≥100 39% | n=33, ≥100 45% |
| Puzzle ∩ Story Rich | 2,341 | n=811, ≥100 10% | n=790, ≥100 19% | n=353, ≥100 38% | n=269, ≥100 48% | n=118, ≥100 76% |
| Idler | 2,063 | n=1474, ≥100 11% | n=483, ≥100 36% | n=65, ≥100 58% | n=18, ≥100 28%† | n=23, ≥100 26% |
| Incremental | 2,514 | n=1847, ≥100 9% | n=518, ≥100 31% | n=85, ≥100 32% | n=18, ≥100 11%† | n=46, ≥100 9% |
| Idler ∩ Roguelite | 149 | n=90, ≥100 20% | n=51, ≥100 37% | n=4, ≥100 75%† | n=3, ≥100 0%† | n=1, ≥100 0%† |
| Bullet Heaven | 351 | n=157, ≥100 25% | n=144, ≥100 50% | n=41, ≥100 59% | n=4, ≥100 75%† | n=5, ≥100 40%† |
| Bullet Heaven ∩ Roguelite | 278 | n=123, ≥100 25% | n=119, ≥100 53% | n=31, ≥100 65% | n=2, ≥100 50%† | n=3, ≥100 67%† |
| Cozy | 1,572 | n=849, ≥100 12% | n=359, ≥100 32% | n=186, ≥100 48% | n=108, ≥100 70% | n=70, ≥100 74% |
| Life Sim | 2,107 | n=815, ≥100 11% | n=603, ≥100 30% | n=351, ≥100 49% | n=198, ≥100 61% | n=140, ≥100 60% |
| Cozy ∩ Farming Sim | 138 | n=28, ≥100 14% | n=37, ≥100 41% | n=27, ≥100 44% | n=28, ≥100 68% | n=18, ≥100 94%† |
| Tower Defense | 1,536 | n=762, ≥100 4% | n=457, ≥100 17% | n=183, ≥100 26% | n=80, ≥100 64% | n=54, ≥100 37% |
| Psychological Horror | 3,715 | n=2155, ≥100 11% | n=1078, ≥100 25% | n=274, ≥100 40% | n=120, ≥100 56% | n=88, ≥100 68% |
| Automation | 1,072 | n=490, ≥100 7% | n=301, ≥100 31% | n=144, ≥100 42% | n=84, ≥100 77% | n=53, ≥100 68% |

### 전체 코호트(2023-01-01~수집일, 참고)

| 질의 | 유료 n | $0-5 | 5-10 | 10-15 | 15-20 | 20+ |
|---|---|---|---|---|---|---|
| RPG ∩ Story Rich | 3,536 | n=1013, ≥100 9% | n=1091, ≥100 22% | n=546, ≥100 36% | n=448, ≥100 51% | n=438, ≥100 73% |
| RPG ∩ Turn-Based Combat | 2,228 | n=607, ≥100 5% | n=725, ≥100 10% | n=395, ≥100 28% | n=287, ≥100 42% | n=214, ≥100 69% |
| Deckbuilding | 2,636 | n=926, ≥100 5% | n=977, ≥100 14% | n=477, ≥100 32% | n=188, ≥100 49% | n=68, ≥100 68% |
| Roguelike Deckbuilder | 1,044 | n=263, ≥100 5% | n=402, ≥100 17% | n=262, ≥100 39% | n=95, ≥100 53% | n=22, ≥100 55% |
| Roguelike | 5,541 | n=2386, ≥100 4% | n=2029, ≥100 13% | n=737, ≥100 31% | n=289, ≥100 53% | n=100, ≥100 62% |
| Roguelike ∩ Deckbuilding | 1,712 | n=557, ≥100 6% | n=676, ≥100 15% | n=331, ≥100 37% | n=124, ≥100 51% | n=24, ≥100 67% |
| Management | 5,481 | n=1827, ≥100 7% | n=1945, ≥100 17% | n=954, ≥100 31% | n=441, ≥100 48% | n=314, ≥100 72% |
| Management ∩ Cozy | 714 | n=249, ≥100 9% | n=288, ≥100 24% | n=114, ≥100 38% | n=42, ≥100 60% | n=21, ≥100 81% |
| Detective | 2,173 | n=880, ≥100 7% | n=749, ≥100 15% | n=248, ≥100 31% | n=201, ≥100 41% | n=95, ≥100 61% |
| Detective ∩ Mystery | 1,325 | n=464, ≥100 7% | n=485, ≥100 18% | n=180, ≥100 34% | n=133, ≥100 48% | n=63, ≥100 68% |
| Narrative | 808 | n=264, ≥100 6% | n=251, ≥100 14% | n=138, ≥100 34% | n=98, ≥100 53% | n=57, ≥100 74% |
| Story Rich ∩ Adventure | 5,266 | n=1913, ≥100 8% | n=1658, ≥100 15% | n=734, ≥100 29% | n=564, ≥100 42% | n=397, ≥100 67% |
| Visual Novel | 4,631 | n=1803, ≥100 10% | n=1327, ≥100 20% | n=681, ≥100 31% | n=437, ≥100 39% | n=383, ≥100 42% |
| Visual Novel ∩ Mystery | 1,245 | n=465, ≥100 7% | n=402, ≥100 22% | n=192, ≥100 31% | n=102, ≥100 57% | n=84, ≥100 54% |
| Puzzle | 5,450 | n=2928, ≥100 3% | n=1736, ≥100 9% | n=487, ≥100 20% | n=222, ≥100 32% | n=77, ≥100 42% |
| Puzzle ∩ Story Rich | 2,990 | n=1031, ≥100 9% | n=1039, ≥100 18% | n=455, ≥100 34% | n=331, ≥100 46% | n=134, ≥100 76% |
| Idler | 3,936 | n=2674, ≥100 9% | n=1080, ≥100 25% | n=127, ≥100 42% | n=27, ≥100 30% | n=28, ≥100 25% |
| Incremental | 4,743 | n=3205, ≥100 8% | n=1306, ≥100 23% | n=153, ≥100 29% | n=26, ≥100 15% | n=53, ≥100 8% |
| Idler ∩ Roguelite | 314 | n=174, ≥100 14% | n=125, ≥100 30% | n=10, ≥100 40%† | n=3, ≥100 0%† | n=2, ≥100 0%† |
| Bullet Heaven | 962 | n=487, ≥100 10% | n=370, ≥100 26% | n=91, ≥100 48% | n=8, ≥100 62%† | n=6, ≥100 33%† |
| Bullet Heaven ∩ Roguelite | 705 | n=342, ≥100 11% | n=287, ≥100 29% | n=67, ≥100 52% | n=6, ≥100 50%† | n=3, ≥100 67%† |
| Cozy | 3,871 | n=1998, ≥100 8% | n=1208, ≥100 18% | n=392, ≥100 33% | n=174, ≥100 60% | n=99, ≥100 62% |
| Life Sim | 3,213 | n=1248, ≥100 9% | n=985, ≥100 22% | n=538, ≥100 42% | n=264, ≥100 59% | n=178, ≥100 60% |
| Cozy ∩ Farming Sim | 303 | n=91, ≥100 9% | n=100, ≥100 22% | n=54, ≥100 39% | n=38, ≥100 63% | n=20, ≥100 95% |
| Tower Defense | 2,338 | n=1099, ≥100 4% | n=813, ≥100 14% | n=267, ≥100 23% | n=98, ≥100 58% | n=61, ≥100 33% |
| Psychological Horror | 5,381 | n=2981, ≥100 9% | n=1706, ≥100 20% | n=398, ≥100 35% | n=179, ≥100 54% | n=117, ≥100 65% |
| Automation | 2,222 | n=1032, ≥100 6% | n=730, ≥100 20% | n=262, ≥100 34% | n=123, ≥100 64% | n=75, ≥100 65% |

읽는 법 주의: 가격이 높은 구간의 ≥100 비율이 높게 보여도 "가격이 높아서 팔린다"가 아니라 "리뷰가 많은 게임이 가격도 높다"일 수 있다(인과 방향 미분리). 비율이 아닌 n이 구간 해석의 기준이다.


## R4. 후보 장르 리뷰 ≥1,000 층 개발사·퍼블리셔 목록 (호출 0)

출처: `sample_<slug>.csv`의 `stratum=ge1000` 행(시드 42 무작위 최대 30건, 층 모집단 내 비례 추출이 아닌 층 내 균등 추출). 개발사·퍼블리셔는 SteamSpy appdetails 필드 [외부 데이터]. 전체 목록(표본 아님)이 아니라 **층에서 뽑은 30건**이며, 층 모집단 크기는 아래 표. 후보 코드↔질의 매핑은 아래와 같이 개발팀장이 정했다(기획자의 11.2 포함 질의와 완전히 같지 않음: D는 Cozy 질의, E는 Detective 질의로 대리; D'·E'·A'는 보조 질의).

전체 파일: `r4_ge1000_developers.csv` (열: 후보, 질의, appid, name, release_date, price_list_cents, review_count, positive_pct, developer, publisher, tier, owners_range). 규칙 `tier`는 collection-report 5장과 동일하며 "자체 배급=소규모"가 아님.

| 후보 | 표본 | 자체배급 | 외부퍼블리셔 | 중견인디 | 비인디 | 층 모집단(≥1000) |
|---|---|---|---|---|---|---|
| A 스토리 RPG | 30 | 11 | 11 | 0 | 8 | 373 |
| A' 턴제 RPG(RPG∩Turn-Based Combat) | 30 | 8 | 13 | 5 | 4 | 137 |
| B 덱빌더 | 30 | 13 | 14 | 2 | 1 | 124 |
| C 서바이버라이크(Bullet Heaven) | 30 | 20 | 9 | 1 | 0 | 57 |
| D 코지·경영(Cozy) | 30 | 18 | 11 | 1 | 0 | 191 |
| D' 경영(Management, 상한 도달 2024-01-08~) | 30 | 11 | 13 | 3 | 3 | 329 |
| E 추리(Detective) | 30 | 15 | 11 | 2 | 2 | 97 |
| E' 내러티브(Narrative) | 30 | 7 | 17 | 6 | 0 | 61 |
| F 비주얼 노벨 | 30 | 13 | 14 | 2 | 1 | 230 |
| G 방치형(Idler) | 30 | 24 | 6 | 0 | 0 | 141 |

### A 스토리 RPG — RPG ∩ Story Rich

| 게임 | 출시 | 리뷰 | 긍정% | 개발사 | 퍼블리셔 | 구분(규칙) |
|---|---|---|---|---|---|---|
| Starfield | 2023-09-05 | 86,442 | 57 | Bethesda Game Studios | Bethesda Softworks | 비인디(목록) |
| ELDEN RING NIGHTREIGN | 2025-05-29 | 75,830 | 87 | FromSoftware, Inc. | FromSoftware, Inc., Bandai Namco Entertainment | 비인디(목록) |
| Blue Archive | 2025-07-03 | 12,519 | 62 | NEXON Games | NEXON Korea | 비인디(목록) |
| DYNASTY WARRIORS: ORIGINS | 2025-01-16 | 4,348 | 91 | KOEI TECMO GAMES CO., LTD. | KOEI TECMO GAMES CO., LTD. | 비인디(목록) |
| The Sims™ 2 Legacy Collection | 2025-01-31 | 3,095 | 72 | MAXIS | Electronic Arts | 비인디(목록) |
| Teenage Mutant Ninja Turtles: Splintered Fate | 2024-11-06 | 2,626 | 85 | Super Evil Megacorp | Super Evil Megacorp | 자체 배급 |
| Noctuary | 2023-11-28 | 2,404 | 94 | Gratesca | Serenity Forge, Gratesca | 외부 퍼블리셔 |
| Promise Mascot Agency | 2025-04-10 | 2,030 | 96 | Kaizen Game Works | Kaizen Game Works | 자체 배급 |
| SWORD OF JUSTICE | 2025-11-05 | 1,921 | 54 | ZhuRong Studio | ZhuRong Studio | 자체 배급 |
| Small Saga | 2023-11-16 | 1,878 | 95 | Darya Noghani | Darya Noghani | 자체 배급 |
| KINGDOM HEARTS III + Re Mind (DLC) | 2024-06-13 | 1,874 | 89 | Square Enix | Square Enix | 비인디(목록) |
| 我只是想让她们都幸福 | 2025-11-08 | 1,838 | 97 | 心宿影视 | 心宿影视 | 자체 배급 |
| Heartbeat in Thailand | 2025-09-18 | 1,765 | 97 | RainbowGame | RainbowGame | 자체 배급 |
| Wagotabi: A Japanese Journey | 2025-08-13 | 1,725 | 98 | Wagotabi Limited | Wagotabi Limited | 자체 배급 |
| Crown and Adventure | 2025-10-22 | 1,715 | 61 | C3D Games | Luckycalf | 외부 퍼블리셔 |
| Eternal Strands | 2025-01-28 | 1,711 | 87 | Yellow Brick Games | Yellow Brick Games | 자체 배급 |
| Fretless - The Wrath of Riffson | 2025-07-17 | 1,486 | 98 | Ritual Studios | Klei Publishing | 외부 퍼블리셔 |
| Dungeons & Dragons Neverwinter Nights 2: Enhanced Edition | 2025-07-15 | 1,429 | 48 | Aspyr Media | Aspyr Media | 자체 배급 |
| Duet Night Abyss | 2026-01-19 | 1,376 | 57 | Pan Studio | Hero Games | 외부 퍼블리셔 |
| Sultan's Game | 2025-03-30 | 1,373 | 93 | Double Cross | 2P Games | 외부 퍼블리셔 |
| DRAGON QUEST MONSTERS: The Dark Prince | 2024-09-11 | 1,323 | 70 | Square Enix | Square Enix | 비인디(목록) |
| NORSE: Oath of Blood | 2026-02-17 | 1,204 | 63 | Arctic Hazard | Tripwire Presents | 외부 퍼블리셔 |
| Pathologic 3 | 2026-01-09 | 1,192 | 85 | Ice-Pick Lodge | HypeTrain Digital | 외부 퍼블리셔 |
| The Legend of Heroes: Trails into Reverie | 2023-07-07 | 1,175 | 94 | Nihon Falcom, PH3 GmbH | NIS America, Inc. | 외부 퍼블리셔 |
| FATAL FRAME II: Crimson Butterfly REMAKE | 2026-03-11 | 1,141 | 89 | KOEI TECMO GAMES CO., LTD. | KOEI TECMO GAMES CO., LTD. | 비인디(목록) |
| Incantation | 2024-11-17 | 1,135 | 74 | SOFTSTAR ENTERTAINMENT | SOFTSTAR ENTERTAINMENT | 자체 배급 |
| Trails in the Sky 2nd Chapter | 2026-09-16 | 1,120 | 98 | Nihon Falcom | Nihon Falcom, GungHo Online Entertainment America, Inc., Clouded Leopard Entertainment | 외부 퍼블리셔 |
| GreedFall: The Dying World | 2026-03-10 | 1,086 | 61 | Spiders | Nacon | 외부 퍼블리셔 |
| Stiff Neck | 2026-04-02 | 1,065 | 80 | 伤官制作组 Team Uranian | Tailtone Games | 외부 퍼블리셔 |
| 反转21克 | 2024-02-01 | 1,024 | 72 | 想象颗粒 | 想象颗粒 | 자체 배급 |

### B 덱빌더 — Deckbuilding

| 게임 | 출시 | 리뷰 | 긍정% | 개발사 | 퍼블리셔 | 구분(규칙) |
|---|---|---|---|---|---|---|
| 9 Kings | 2026-11-12 | 11,777 | 92 | Sad Socket | Hooded Horse, Sidekick Publishing | 중견 인디 퍼블리셔(목록) |
| Broken Arrow | 2025-06-19 | 10,762 | 59 | Steel Balalaika | Slitherine Ltd. | 외부 퍼블리셔 |
| Vampire Crawlers: The Turbo Wildcard from Vampire Survivors | 2026-04-21 | 10,168 | 95 | poncle, Nosebleed Interactive | poncle | 외부 퍼블리셔 |
| Kabuto Park | 2025-05-28 | 3,256 | 99 | Doot | Doot Tiny Games | 외부 퍼블리셔 |
| BOOK OF HOURS | 2023-08-17 | 2,754 | 89 | Weather Factory | Weather Factory | 자체 배급 |
| Rebellion GODSOUL: Awakening | 2025-05-01 | 2,519 | 85 | U-Secret Studio | U-Secret Studio | 자체 배급 |
| Sol Cesto | 2026-04-10 | 2,505 | 89 | Tambouille, Géraud Zucchini, Chariospirale | Goblinz Publishing, Maple Whispering Limited | 외부 퍼블리셔 |
| Dune: Imperium | 2024-03-13 | 2,390 | 94 | Dire Wolf | Dire Wolf | 자체 배급 |
| Morimens | 2024-08-01 | 2,244 | 85 | B.I.A.V. Studio | B.I.A.V. Studio | 자체 배급 |
| Die in the Dungeon | 2026-05-01 | 2,127 | 93 | ATICO | HypeTrain Digital, Sidekick Publishing | 외부 퍼블리셔 |
| Yao-Guai Hunter | 2025-04-17 | 2,115 | 82 | MyACG Studio | MyACG Studio | 자체 배급 |
| Oaken Tower | 2026-04-28 | 2,016 | 92 | Bocary Studios | Alibi Games | 외부 퍼블리셔 |
| Shroom and Gloom | 2026-09-10 | 1,986 | 95 | Team Lazerbeam | Devolver Digital | 중견 인디 퍼블리셔(목록) |
| This Ain’t Even Poker, Ya Joker | 2025-12-11 | 1,925 | 86 | Mash | Oro Interactive, Drillhounds | 외부 퍼블리셔 |
| Heretic's Fork | 2023-09-13 | 1,881 | 85 | 9FingerGames | Ravenage Games | 외부 퍼블리셔 |
| Hadean Tactics | 2023-08-24 | 1,744 | 89 | Emberfish Games | Emberfish Games | 자체 배급 |
| UNLIGHT:Revive | 2024-12-06 | 1,718 | 54 | UNLIGHT LLC | UNLIGHT LLC | 자체 배급 |
| Fretless - The Wrath of Riffson | 2025-07-17 | 1,486 | 98 | Ritual Studios | Klei Publishing | 외부 퍼블리셔 |
| Death Howl | 2025-12-09 | 1,447 | 92 | The Outer Zone | 11 bit studios | 외부 퍼블리셔 |
| URBO: Dream One | 2023-08-31 | 1,380 | 96 | Door 407 | Door 407 | 자체 배급 |
| Idle Cave Miner | 2023-12-07 | 1,298 | 80 | Cold Hours | Cold Hours | 자체 배급 |
| Moonbreaker | 2024-02-01 | 1,290 | 84 | Unknown Worlds Entertainment | KRAFTON, Inc. | 비인디(목록) |
| A Gentlemen's Dispute | 2025-09-19 | 1,286 | 93 | Blast Furnace Games | Blast Furnace Games | 자체 배급 |
| Wolvesville | 2023-09-01 | 1,262 | 79 | Wolvesville GmbH & Co. KG |  Wolvesville GmbH & Co. KG  | 자체 배급 |
| Hell Maiden | 2026-07-16 | 1,254 | 96 | AstralShift | AstralShift, XD | 외부 퍼블리셔 |
| Rana Card | 2025-09-15 | 1,198 | 88 | VisionRana | IndieArk | 외부 퍼블리셔 |
| Dice Gambit | 2025-08-14 | 1,132 | 87 | Chromatic Ink | Spelkollektivet, WhisperGames | 외부 퍼블리셔 |
| .Forty-Five | 2024-03-24 | 1,026 | 94 | Microwave Studios | Microwave Studios | 자체 배급 |
| Black Jacket | 2026-05-12 | 1,014 | 93 | Mi'pu'mi Games GmbH | Skystone Games | 외부 퍼블리셔 |
| Deathless. The Hero Quest | 2024-12-12 | 1,007 | 87 | FOR-GAMES CR LTD | FOR-GAMES CR LTD | 자체 배급 |

### C 서바이버라이크(Bullet Heaven) — Bullet Heaven

| 게임 | 출시 | 리뷰 | 긍정% | 개발사 | 퍼블리셔 | 구분(규칙) |
|---|---|---|---|---|---|---|
| Megabonk | 2025-09-18 | 59,280 | 93 | vedinad | vedinad | 자체 배급 |
| HoloCure - Save the Fans! | 2023-08-16 | 26,726 | 99 | KayAnimate | KayAnimate | 자체 배급 |
| Deep Rock Galactic: Survivor | 2025-09-17 | 24,412 | 87 | Funday Games | Ghost Ship Publishing | 외부 퍼블리셔 |
| Halls of Torment | 2024-09-24 | 21,555 | 95 | Chasing Carrots | Chasing Carrots | 자체 배급 |
| BALL x PIT | 2025-10-15 | 16,314 | 95 | Kenny Sun and Friends | Devolver Digital | 중견 인디 퍼블리셔(목록) |
| Death Must Die | 2023-11-14 | 14,104 | 90 | Realm Archive | Realm Archive | 자체 배급 |
| Soulstone Survivors | 2025-06-17 | 12,413 | 91 | Game Smithing Limited | Game Smithing Limited | 자체 배급 |
| Nova Drift | 2024-08-12 | 9,194 | 96 | Chimeric | Pixeljam | 외부 퍼블리셔 |
| Yet Another Zombie Survivors | 2026-08-20 | 6,299 | 94 | Awesome Games Studio | Awesome Games Studio | 자체 배급 |
| The Spell Brigade | 2026-04-29 | 5,794 | 87 | Bolt Blaster Games | Bolt Blaster Games | 자체 배급 |
| Pathogenic | 2026-07-16 | 4,305 | 95 | Aberrant Labs | Slug Disco | 외부 퍼블리셔 |
| Warhammer Survivors | 2026-11-10 | 4,131 | 81 | Auroch Digital | Auroch Digital | 자체 배급 |
| God Of Weapons | 2023-09-12 | 2,305 | 84 | Archmage Games Studio | Archmage Games Studio | 자체 배급 |
| Conquest Dark | 2025-04-30 | 1,992 | 90 | Eldritch Sword Games | Mad Mushroom | 외부 퍼블리셔 |
| KILL KNIGHT | 2024-10-02 | 1,839 | 93 | PlaySide | PlaySide | 자체 배급 |
| Spirit Hunters: Infinite Horde | 2023-06-20 | 1,538 | 78 | Creature Cauldron | Creature Cauldron | 자체 배급 |
| Tower of Babel: Survivors of Chaos | 2026-05-26 | 1,496 | 78 | NANOO | NANOO | 자체 배급 |
| Cat Bait | 2024-08-27 | 1,479 | 96 | Mayni prod. | Mayni prod. | 자체 배급 |
| Grind Survivors | 2026-03-16 | 1,450 | 70 | Pushka Studios | Assemble Entertainment | 외부 퍼블리셔 |
| Army of Ruin | 2023-06-08 | 1,373 | 88 | Milkstone Studios | Milkstone Studios | 자체 배급 |
| Desktop Survivors 98 | 2025-05-20 | 1,358 | 94 | Brandon Hesslau | Brandon Hesslau | 자체 배급 |
| Project Lazarus | 2023-06-08 | 1,346 | 80 | Terapoly | Terapoly | 자체 배급 |
| Necrosmith 2 | 2024-03-27 | 1,337 | 77 | Alawar | Alawar | 자체 배급 |
| Vampire Hunters | 2024-10-30 | 1,325 | 90 | Gamecraft Studios | Gamecraft Studios | 자체 배급 |
| Sineus Arena Survivors | 2026-06-22 | 1,298 | 77 | Sineus Games | Sineus Games | 자체 배급 |
| TerraTech Legion | 2026-04-30 | 1,257 | 85 | Payload Studios | Mythwright | 외부 퍼블리셔 |
| Hell Maiden | 2026-07-16 | 1,255 | 96 | AstralShift | AstralShift, XD | 외부 퍼블리셔 |
| KORRIDOR | 2026-11-18 | 1,112 | 82 | TinyToad | TARK | 외부 퍼블리셔 |
| Twilight Survivors | 2024-04-01 | 1,091 | 89 | DORIDORI STUDIO | DORIDORI STUDIO | 자체 배급 |
| Deadly Days: Roadtrip | 2026-10-29 | 1,037 | 90 | Pixelsplit | Sidekick Publishing | 외부 퍼블리셔 |

### D 코지·경영(Cozy) — Cozy

| 게임 | 출시 | 리뷰 | 긍정% | 개발사 | 퍼블리셔 | 구분(규칙) |
|---|---|---|---|---|---|---|
| Paralives | 2026-05-25 | 15,601 | 90 | Alex Massé and team | Paralives Studio | 외부 퍼블리셔 |
| Creature Kitchen | 2026-02-06 | 8,867 | 99 | The Rat Zone | The Rat Zone | 자체 배급 |
| Hello Kitty Island Adventure | 2025-01-30 | 6,615 | 93 | Sunblink | Sunblink | 자체 배급 |
| Duck Detective: The Secret Salami | 2024-05-23 | 4,898 | 94 | Happy Broccoli Games | Happy Broccoli Games | 자체 배급 |
| Leaf it Alone | 2025-10-30 | 4,686 | 95 | Eternity | Eternity | 자체 배급 |
| SHRED A BILLION | 2026-11-24 | 3,610 | 95 | ImSoTiredStudio | LightTriadGames | 외부 퍼블리셔 |
| Good Pizza, Great Pizza - Cozy Cooking Simulator | 2023-01-06 | 2,425 | 85 | TapBlaze | TapBlaze | 자체 배급 |
| I Am Future: Cozy Apocalypse Survival | 2024-11-13 | 2,103 | 82 | Mandragora | tinyBuild | 중견 인디 퍼블리셔(목록) |
| Towers of Aghasba | 2024-11-19 | 1,920 | 67 | Dreamlit inc. | Dreamlit inc. | 자체 배급 |
| Cats and Seek: Osaka | 2023-11-27 | 1,885 | 98 | Noobzilla | Noobzilla | 자체 배급 |
| Leafy Corner | 2026-07-30 | 1,817 | 96 | Fireline Games | Fireline Games | 자체 배급 |
| Outpath | 2023-10-16 | 1,701 | 93 | David Moralejo Sánchez | GrabTheGames, UpgradePoint | 외부 퍼블리셔 |
| Above Snakes | 2023-05-25 | 1,595 | 73 | Square Glade Games | Crytivo | 외부 퍼블리셔 |
| memories | 2023-02-02 | 1,567 | 93 | guiyyu | Spookulele Games | 외부 퍼블리셔 |
| MyVoiceZoo | 2025-09-26 | 1,549 | 92 | TRUSO | TRUSO | 자체 배급 |
| Cellar Keeper | 2026-08-06 | 1,452 | 91 | EgoTrampoline | EgoTrampoline | 자체 배급 |
| Dwarf Eats Mountain | 2026-05-18 | 1,447 | 82 | Green Wizard | Green Wizard | 자체 배급 |
| A Webbing Journey | 2025-05-19 | 1,377 | 98 | Fire Totem Games | Future Friends Games, Fire Totem Games | 외부 퍼블리셔 |
| A Tower Full of Cats | 2024-05-20 | 1,360 | 99 | Devcats | Devcats | 자체 배급 |
| We Were Here Tomorrow | 2026-10-20 | 1,325 | 46 | Total Mayhem Games | Total Mayhem Games | 자체 배급 |
| Harold Halibut | 2024-04-16 | 1,254 | 81 | Slow Bros. | Slow Bros. | 자체 배급 |
| gogh: Focus with Your Avatar | 2025-04-30 | 1,250 | 94 | ambr | ambr | 자체 배급 |
| Our Life: Now & Forever | 2026-11-27 | 1,237 | 98 | GB Patch Games | GB Patch Games | 자체 배급 |
| QuestAway | 2026-10-23 | 1,195 | 48 | ART X GAMES | ART X GAMES | 자체 배급 |
| Ship, Inc. | 2025-06-23 | 1,182 | 83 | Rogue Duck Interactive | Rogue Duck Interactive, Gamersky Games | 외부 퍼블리셔 |
| Abyssal Lapidary | 2026-12-09 | 1,149 | 86 | Light Worm | XD | 외부 퍼블리셔 |
| Farm & Feast | 2026-11-11 | 1,149 | 93 | dummy dino | dummy dino, Gamersky Games | 외부 퍼블리셔 |
| Moldwasher | 2026-06-23 | 1,143 | 92 | Rubel Games | Anshar Publishing | 외부 퍼블리셔 |
| Outbound | 2026-05-11 | 1,122 | 77 | Square Glade Games | Square Glade Games | 자체 배급 |
| Deleted Wiki: Clean Up the Lost Files | 2026-09-30 | 1,054 | 97 | Clique Games | Clique Games, Shared Games | 외부 퍼블리셔 |

### E 추리(Detective) — Detective

| 게임 | 출시 | 리뷰 | 긍정% | 개발사 | 퍼블리셔 | 구분(규칙) |
|---|---|---|---|---|---|---|
| Contraband Police | 2023-03-08 | 10,824 | 95 | Crazy Rocks | PlayWay S.A. | 외부 퍼블리셔 |
| GeoGuessr Steam Edition | 2025-05-08 | 10,043 | 62 | GeoGuessr | GeoGuessr | 자체 배급 |
| Buy a Croquette! | 2024-04-27 | 9,121 | 98 | 越青 | Eternal Dream | 외부 퍼블리셔 |
| Threefold Recital | 2025-01-13 | 5,188 | 98 | Everscape Games | indienova | 외부 퍼블리셔 |
| The Death Game Report | 2026-09-01 | 2,856 | 96 | shu3 | shu3 | 자체 배급 |
| of the Devil | 2025-02-06 | 2,629 | 99 | nth Circle Studios | nth Circle Studios | 자체 배급 |
| Strange Antiquities | 2025-09-17 | 2,464 | 95 | Bad Viking | Iceberg Interactive | 외부 퍼블리셔 |
| Ghost Trick: Phantom Detective | 2023-06-29 | 2,175 | 97 | CAPCOM Co., Ltd. | CAPCOM Co., Ltd. | 비인디(목록) |
| Duck Detective: The Ghost of Glamping | 2025-05-22 | 1,990 | 97 | Happy Broccoli Games | Happy Broccoli Games | 자체 배급 |
| ギルド探求団へようこそ！ | 2026-02-05 | 1,967 | 97 | ぱるそに工房 | ぱるそに工房 | 자체 배급 |
| Anonymous Hacker Simulator: Prologue | 2023-08-28 | 1,908 | 90 | Sicarius | G-DEVS.com | 외부 퍼블리셔 |
| The Sinking City 2 | 2026-08-18 | 1,896 | 82 | Frogwares | Frogwares | 자체 배급 |
| Trainee Death Simulator | 2024-11-12 | 1,794 | 92 | Bone Nail | Bone Nail | 자체 배급 |
| Tyrion Cuthbert: Attorney of the Arcane | 2023-06-23 | 1,786 | 96 | Diamondhenge Entertainment | Diamondhenge Entertainment | 자체 배급 |
| Life Makeover | 2023-11-15 | 1,660 | 82 | Archosaur Games | Archosaur Games | 자체 배급 |
| Oh Deer | 2024-06-27 | 1,650 | 84 | Cozy Cabin Studios | Cozy Cabin Studios | 자체 배급 |
| The Test: Secrets of the Soul | 2023-02-20 | 1,571 | 97 | Randumb Studios | Randumb Studios | 자체 배급 |
| West Hunt | 2023-03-23 | 1,530 | 84 | NewGen | Wandering Wizard | 외부 퍼블리셔 |
| Crushed In Time | 2026-06-10 | 1,511 | 90 | Draw Me A Pixel | Draw Me A Pixel | 자체 배급 |
| Great God Grove | 2024-11-15 | 1,414 | 98 | LimboLane | LimboLane, Fellow Traveller | 중견 인디 퍼블리셔(목록) |
| Trials of Innocence | 2025-03-25 | 1,384 | 91 | 猫龙游戏 | Right Mind | 외부 퍼블리셔 |
| The Shell Part I: Inferno | 2023-07-27 | 1,367 | 90 | Innocent Grey | Shiravune | 외부 퍼블리셔 |
| Police Chief Simulator | 2026-09-17 | 1,315 | 75 | Perfect Circle Team S.A. | Perfect Circle Team S.A. | 자체 배급 |
| Kathy Rain 2: Soothsayer | 2025-05-20 | 1,310 | 95 | Clifftop Games | Raw Fury | 중견 인디 퍼블리셔(목록) |
| Funeral for the Sun | 2026-11-09 | 1,218 | 99 | Nicolás G. Cid Delgado | Nicolás G. Cid Delgado | 자체 배급 |
| Misty Judgment | 2025-09-12 | 1,167 | 92 | 次元边界 | 次元边界 | 자체 배급 |
| Murders on the Yangtze River | 2024-01-30 | 1,094 | 96 | OMEGAMES STUDIO | OMEGAMES STUDIO, NPC Entertainment | 외부 퍼블리셔 |
| Hymer 2000 | 2025-11-12 | 1,054 | 89 | doBell | indienova | 외부 퍼블리셔 |
| TEST TEST TEST | 2024-01-17 | 1,038 | 91 | Mojiken | Toge Productions | 외부 퍼블리셔 |
| Ace Attorney Investigations Collection | 2024-09-05 | 1,038 | 98 | CAPCOM Co., Ltd. | CAPCOM Co., Ltd. | 비인디(목록) |

### F 비주얼 노벨 — Visual Novel

| 게임 | 출시 | 리뷰 | 긍정% | 개발사 | 퍼블리셔 | 구분(규칙) |
|---|---|---|---|---|---|---|
| Chill with You : Lo-Fi Story | 2025-11-16 | 14,045 | 98 | Nestopi Inc. | Nestopi Inc. | 자체 배급 |
| KinitoPET | 2024-01-09 | 9,348 | 93 | troy_en | troy_en, veil | 외부 퍼블리셔 |
| Esoteric Ebb | 2026-03-03 | 8,482 | 95 | Christoffer Bodegård | Raw Fury | 중견 인디 퍼블리셔(목록) |
| The Incident at Galley House | 2026-07-14 | 3,310 | 97 | William Rous, Evil Trout Inc. | Evil Trout Inc. | 외부 퍼블리셔 |
| Homicipher | 2024-11-01 | 3,123 | 98 | 八名木Games | Gamirror Games | 외부 퍼블리셔 |
| Persona 3 Portable | 2023-01-18 | 3,043 | 80 | ATLUS | SEGA | 비인디(목록) |
| 再见断刀 | 2025-02-24 | 2,705 | 92 | 非侠游戏 | LoveStoryProject | 외부 퍼블리셔 |
| 恋爱单选题 | 2024-07-18 | 2,427 | 81 | 无忧传媒 | 无忧传媒, 指间宇宙 | 자체 배급 |
| S4U: CITYPUNK 2011 AND LOVE PUNCH | 2025-01-08 | 2,361 | 90 | U0U Games | GCORES PUBLISHING | 외부 퍼블리셔 |
| Banebush | 2024-12-25 | 2,242 | 94 | Hinterland Mood | Hinterland Mood | 자체 배급 |
| D1AL-ogue | 2026-02-04 | 2,156 | 96 | CherryPicker | Jungle Game Lab | 외부 퍼블리셔 |
| No Case Should Remain Unsolved | 2024-01-17 | 1,891 | 97 | Somi | Somi | 자체 배급 |
| Love is All Around: Echoes of Yesterday | 2024-10-22 | 1,861 | 81 | intiny | intiny | 자체 배급 |
| The NOexistenceN of Morphean Paradox : The Forest of Silver Shallots | 2026-01-18 | 1,844 | 73 | 0x0Real Studio |  Nino Games | 외부 퍼블리셔 |
| 我只是想让她们都幸福 | 2025-11-08 | 1,838 | 97 | 心宿影视 | 心宿影视 | 자체 배급 |
| Fate/stay night REMASTERED | 2024-08-07 | 1,829 | 96 | TYPE-MOON, fuzz Inc. | Aniplex Inc. | 외부 퍼블리셔 |
| Kemono Teatime | 2025-09-03 | 1,745 | 94 | Studio Lalala, Kotoneiro, WHO YOU | Studio Lalala, FURYU CORPORATION | 외부 퍼블리셔 |
| Capsule Lover | 2026-06-11 | 1,670 | 98 | 橘子班 | NVLMaker | 외부 퍼블리셔 |
| The Test: Secrets of the Soul | 2023-02-20 | 1,571 | 97 | Randumb Studios | Randumb Studios | 자체 배급 |
| Cabernet | 2025-02-20 | 1,516 | 94 | Party for Introverts | Akupara Games | 중견 인디 퍼블리셔(목록) |
| Miss Neko: Pirates | 2024-03-22 | 1,421 | 83 | Orangeee | Toffee Cafe | 외부 퍼블리셔 |
| FLAM EVAW | 2025-10-17 | 1,376 | 94 | 北京万合瑞晟文化传媒有限公司 | 北京万合瑞晟文化传媒有限公司, 喜瑞互娱工作室 | 자체 배급 |
| 错过的暑假可以放第二次吗？ | 2026-02-13 | 1,341 | 99 | 麻溜完结制作组 | 麻溜完结制作组 | 자체 배급 |
| 暴杀残雨之夜 | 2026-05-29 | 1,339 | 98 | 茶斩刀制作组 | 无 | 자체 배급 |
| Harold Halibut | 2024-04-16 | 1,254 | 81 | Slow Bros. | Slow Bros. | 자체 배급 |
| Sengoku Rance | 2026-10-01 | 1,238 | 95 | Alicesoft | Kagura Games, MangaGamer | 외부 퍼블리셔 |
| Magical Princess | 2026-04-27 | 1,228 | 97 | Neotro Inc., MAGI Inc. | MAGI Inc. | 외부 퍼블리셔 |
| Kugayama Shiori's Death Diary | 2026-04-29 | 1,163 | 94 | Laplacian | Laplacian | 자체 배급 |
| Tiny Bunny | 2025-12-05 | 1,075 | 82 | Saikono, Sokar | Saikono | 외부 퍼블리셔 |
| Kimi to Kanojo no LILYVAGANZA | 2024-09-14 | 1,073 | 71 | 赤月めう | 赤月めう | 자체 배급 |

### G 방치형(Idler) — Idler

| 게임 | 출시 | 리뷰 | 긍정% | 개발사 | 퍼블리셔 | 구분(규칙) |
|---|---|---|---|---|---|---|
| Bills Must Be Paid | 2026-07-29 | 7,801 | 96 | Rike Games | Rike Games | 자체 배급 |
| Rusty's Retirement | 2024-04-26 | 6,653 | 97 | Mister Morris Games | Mister Morris Games | 자체 배급 |
| Magic Archery | 2024-10-04 | 6,490 | 98 | Barribob | Barribob | 자체 배급 |
| Silly Linguine Cat Simulator Deluxe Online | 2026-03-27 | 5,876 | 98 | Brody Seyranian | Brody Seyranian | 자체 배급 |
| To The Core | 2023-08-10 | 3,657 | 92 | SomethingExtra | SomethingExtra | 자체 배급 |
| Sir, We Have an Orc Problem | 2026-07-28 | 3,286 | 85 | Mumpitz Games | Mumpitz Games | 자체 배급 |
| Fortune Mill | 2026-06-02 | 2,642 | 83 | Lavaflame2 | Lavaflame2 | 자체 배급 |
| Tiny Aquarium: Social Fishkeeping | 2025-06-23 | 2,593 | 97 | Lunheim Studios | Future Friends Games, Gamersky Games | 외부 퍼블리셔 |
| Melvor Idle 2: A RuneScape Adventure | 2026-11-17 | 2,225 | 95 | Games by Malcs | Jagex | 외부 퍼블리셔 |
| Farm Together 2 | 2025-05-30 | 2,070 | 94 | Milkstone Studios | Milkstone Studios | 자체 배급 |
| Horripilant | 2026-02-20 | 2,069 | 91 | Alexandre Declos , Pas Game Studio | Black Lantern Collective | 외부 퍼블리셔 |
| Orb of Creation | 2026-06-23 | 2,023 | 84 | MarpleGames | MarpleGames | 자체 배급 |
| Incredicer | 2025-11-27 | 1,948 | 84 | pochi | pochi | 자체 배급 |
| 拖拖拉拉小菲镇 | 2025-08-29 | 1,798 | 97 | LuzhangGames | LuzhangGames | 자체 배급 |
| Idle Clans | 2023-04-07 | 1,762 | 74 | Isam Games | Isam Games | 자체 배급 |
| Forage Wizard | 2026-05-05 | 1,755 | 87 | Lost Maxim | Lost Maxim | 자체 배급 |
| Screen Cat | 2025-01-06 | 1,711 | 92 | Vorh Games | Vorh Games | 자체 배급 |
| Chef Knight | 2026-06-01 | 1,695 | 95 | Clover Bite | Clover Bite | 자체 배급 |
| PANOPTYCA : Idle RPG Manager | 2025-11-27 | 1,575 | 67 | Tesseract Studio, Nugem Studio | Tesseract Studio, Nugem Studio | 자체 배급 |
| Idle Hero TD - Tower Defense RPG | 2024-05-03 | 1,512 | 83 | Swell Games LLC | Swell Games LLC | 자체 배급 |
| Tingus Goose | 2025-12-01 | 1,415 | 90 | SweatyChair | Playsaurus, UltraPlayers | 외부 퍼블리셔 |
| Underworld Idle | 2023-02-02 | 1,387 | 70 | Aleksandr Golovkin | Aleksandr Golovkin | 자체 배급 |
| Ragnarok: The New World | 2026-07-26 | 1,364 | 34 | Gravity Game Vision Limited | Gravity Game Vision Limited | 자체 배급 |
| Idle Cave Miner | 2023-12-07 | 1,298 | 80 | Cold Hours | Cold Hours | 자체 배급 |
| Galaxy Idle Clicker | 2025-08-06 | 1,239 | 74 | Soehnle | TimeLost Gaming | 외부 퍼블리셔 |
| Plantera 2: Golden Acorn | 2023-04-12 | 1,207 | 93 | VaragtP | VaragtP | 자체 배급 |
| QuestAway | 2026-10-23 | 1,195 | 48 | ART X GAMES | ART X GAMES | 자체 배급 |
| Far Fishing | 2025-06-26 | 1,171 | 97 | LostVolBytes | LostVolBytes | 자체 배급 |
| Sludgineers | 2026-08-25 | 1,146 | 91 | Snickerdoodle Games, Funk Games | Funk Games, Gamersky Games | 외부 퍼블리셔 |
| Alice's Gaze | 2026-08-27 | 1,106 | 91 | Starmoon Cat | Starmoon Cat | 자체 배급 |

### D' 경영(Management, 상한 도달 2024-01-08~) — Management

| 게임 | 출시 | 리뷰 | 긍정% | 개발사 | 퍼블리셔 | 구분(규칙) |
|---|---|---|---|---|---|---|
| Umamusume: Pretty Derby | 2025-06-24 | 44,077 | 93 | Cygames, Inc. | Cygames, Inc. | 자체 배급 |
| NBA 2K26 | 2025-09-04 | 14,197 | 72 | Visual Concepts | 2K | 비인디(목록) |
| Rusty's Retirement | 2024-04-26 | 6,653 | 97 | Mister Morris Games | Mister Morris Games | 자체 배급 |
| The Universim | 2024-01-22 | 5,201 | 79 | Crytivo | Crytivo | 자체 배급 |
| The Sims™ 2 Legacy Collection | 2025-01-31 | 3,095 | 72 | MAXIS | Electronic Arts | 비인디(목록) |
| Horsey Game | 2026-02-18 | 3,004 | 97 | Captain Games | Captain Games | 자체 배급 |
| Drug Dealer Simulator 2 | 2024-06-20 | 2,887 | 66 | Byterunners | Movie Games S.A. | 외부 퍼블리셔 |
| Cataclismo | 2025-03-20 | 2,359 | 88 | Digital Sun | Hooded Horse | 중견 인디 퍼블리셔(목록) |
| Whiskerwood | 2025-11-06 | 2,005 | 93 | Minakata Dynamics | Hooded Horse | 중견 인디 퍼블리셔(목록) |
| Echoes of the Plum Grove | 2024-04-29 | 1,965 | 89 | Unwound Games | indie.io | 외부 퍼블리셔 |
| Starminer | 2026-05-27 | 1,931 | 72 | CoolAndGoodGames | CoolAndGoodGames | 자체 배급 |
| Cat God Ranch | 2024-09-12 | 1,852 | 92 | CrazyPotato Studio | CrazyPotato Studio | 자체 배급 |
| KuloNiku: Bowl Up! | 2026-04-07 | 1,838 | 96 | Gambir Studio | Raw Fury | 중견 인디 퍼블리셔(목록) |
| One Way Tickets | 2026-10-22 | 1,820 | 85 | Future Tech. | Future Tech. | 자체 배급 |
| Ale & Tale Tavern: First Pints | 2024-06-20 | 1,776 | 93 | Scienart Games | GrabTheGames, UpgradePoint | 외부 퍼블리셔 |
| My Wife Threw Out My Card Collection (So I Bought a Dump to Find Them All) ⭐ | 2025-11-25 | 1,676 | 63 | Polnoch | Polden Publishing | 외부 퍼블리셔 |
| The Sims™ Legacy Collection | 2025-01-31 | 1,581 | 73 | MAXIS | Electronic Arts | 비인디(목록) |
| Taxi Life: A City Driving Simulator | 2024-03-07 | 1,578 | 64 | Simteract | Nacon | 외부 퍼블리셔 |
| Yes, Your Grace 2: Snowfall | 2025-05-08 | 1,556 | 77 | Brave At Night | Brave At Night | 자체 배급 |
| Microcivilization | 2026-01-22 | 1,464 | 78 | Ondrej Homola | Ondrej Homola | 자체 배급 |
| DIVE or DIE - Children of Rain | 2026-07-21 | 1,463 | 91 | Drop Rate Studio | Dear Villagers | 외부 퍼블리셔 |
| Deconstruction Simulator | 2025-09-23 | 1,434 | 73 | Games Incubator, Hypnotic Ants | Games Incubator, PlayWay S.A. | 외부 퍼블리셔 |
| Car Manufacture | 2024-08-01 | 1,415 | 66 | STEREO GAMES S.A. | PlayWay S.A. | 외부 퍼블리셔 |
| Tingus Goose | 2025-12-01 | 1,415 | 90 | SweatyChair | Playsaurus, UltraPlayers | 외부 퍼블리셔 |
| Galaxy Burger | 2024-08-23 | 1,385 | 96 | Galactic Workshop | Galactic Workshop | 자체 배급 |
| Lyca | 2025-04-07 | 1,365 | 81 | Syphono4 | Syphono4, Pretty Soon | 외부 퍼블리셔 |
| Tavern Manager Simulator 🍻 | 2024-08-13 | 1,346 | 89 | One More Time | One More Time,  Polnoch | 외부 퍼블리셔 |
| Uncle Chop's Rocket Shop | 2024-12-05 | 1,127 | 84 | Beard Envy | Kasedo Games | 외부 퍼블리셔 |
| Recycling Center Simulator | 2024-10-02 | 1,021 | 79 | Balas Games | PlayWay S.A. | 외부 퍼블리셔 |
| Staffer Reborn | 2024-04-26 | 1,002 | 95 | Team Tetrapod | Team Tetrapod | 자체 배급 |

### E' 내러티브(Narrative) — Narrative

| 게임 | 출시 | 리뷰 | 긍정% | 개발사 | 퍼블리셔 | 구분(규칙) |
|---|---|---|---|---|---|---|
| Mouthwashing | 2024-09-26 | 25,338 | 95 | Wrong Organ | CRITICAL REFLEX | 외부 퍼블리셔 |
| Esoteric Ebb | 2026-03-03 | 8,481 | 95 | Christoffer Bodegård | Raw Fury | 중견 인디 퍼블리셔(목록) |
| Still Wakes the Deep | 2024-06-18 | 7,727 | 88 | The Chinese Room | Secret Mode | 외부 퍼블리셔 |
| I Am Your Beast | 2024-09-10 | 4,695 | 97 | Strange Scaffold | Strange Scaffold, Frosty Pop | 외부 퍼블리셔 |
| Metal Garden | 2025-03-21 | 3,889 | 96 | Tinerasoft | Tinerasoft | 자체 배급 |
| The Operator | 2024-07-22 | 3,757 | 89 | Bureau 81 | Bureau 81, indienova | 외부 퍼블리셔 |
| Copycat | 2024-09-19 | 2,598 | 87 | Spoonful Of Wonder | Neverland Entertainment, CriticalLeap, Spoonful Of Wonder | 외부 퍼블리셔 |
| The Rise of the Golden Idol | 2024-11-12 | 2,589 | 94 | Color Gray Games | Playstack | 중견 인디 퍼블리셔(목록) |
| Wanderstop | 2025-03-11 | 2,457 | 92 | Ivy Road | Annapurna Interactive | 중견 인디 퍼블리셔(목록) |
| Promise Mascot Agency | 2025-04-10 | 2,030 | 96 | Kaizen Game Works | Kaizen Game Works | 자체 배급 |
| OXENFREE II: Lost Signals | 2023-07-12 | 1,990 | 87 | Night School Studio | Netflix | 외부 퍼블리셔 |
| The Pale Beyond | 2023-02-24 | 1,965 | 90 | Saltstone Studios | Fellow Traveller | 중견 인디 퍼블리셔(목록) |
| SEASON: A letter to the future | 2023-01-31 | 1,861 | 93 | Scavengers Studio | Scavengers Studio | 자체 배급 |
| KuloNiku: Bowl Up! | 2026-04-07 | 1,838 | 96 | Gambir Studio | Raw Fury | 중견 인디 퍼블리셔(목록) |
| Under The Waves | 2023-08-28 | 1,804 | 76 | Parallel Studio | Spotlight by Quantic Dream | 외부 퍼블리셔 |
| memories | 2023-02-02 | 1,567 | 93 | guiyyu | Spookulele Games | 외부 퍼블리셔 |
| Layers of Fear | 2023-06-15 | 1,475 | 79 | Anshar Studios, Bloober Team | Bloober Team SA | 외부 퍼블리셔 |
| Goodnight Universe | 2025-11-11 | 1,472 | 96 | Nice Dream | Skybound Games | 외부 퍼블리셔 |
| Titanium Court | 2026-04-23 | 1,356 | 94 | AP Thomson | Fellow Traveller | 중견 인디 퍼블리셔(목록) |
| TR-49 | 2026-01-21 | 1,288 | 93 | inkle Ltd | inkle Ltd | 자체 배급 |
| Eriksholm: The Stolen Dream | 2025-07-15 | 1,273 | 95 | River End Games | Nordcurrent Labs | 외부 퍼블리셔 |
| Fort Solis | 2023-08-22 | 1,261 | 67 | Fallen Leaf, Black Drakkar Games | Dear Villagers | 외부 퍼블리셔 |
| Travellin Cats in Maple Hollow 🍂 | 2023-11-14 | 1,256 | 97 | Travellin Cats | Travellin Cats | 자체 배급 |
| OPUS: Prism Peak | 2026-04-15 | 1,256 | 92 | SIGONO INC. | SHUEISHA GAMES | 외부 퍼블리셔 |
| Hell Maiden | 2026-07-16 | 1,255 | 96 | AstralShift | AstralShift, XD | 외부 퍼블리셔 |
| inKONBINI: One Store. Many Stories | 2026-04-30 | 1,239 | 88 | Nagai Industries | Nagai Industries, Beep Japan, Serenity Forge, Smilegate | 외부 퍼블리셔 |
| Screamer | 2026-03-26 | 1,218 | 80 | Milestone S.r.l. | Milestone S.r.l. | 자체 배급 |
| Big Dig | 2026-10-19 | 1,105 | 96 | Dan Schumacher, Hjalte Tagmose | Dan Schumacher, Hjalte Tagmose, Bird Gang, Gamersky Games | 외부 퍼블리셔 |
| Travellin Cats in China | 2024-04-25 | 1,065 | 98 | Travellin Cats | Travellin Cats | 자체 배급 |
| Luna Abyss | 2026-05-21 | 1,050 | 87 | Kwalee Labs | Kwalee | 외부 퍼블리셔 |

### A' 턴제 RPG(RPG∩Turn-Based Combat) — RPG ∩ Turn-Based Combat

| 게임 | 출시 | 리뷰 | 긍정% | 개발사 | 퍼블리셔 | 구분(규칙) |
|---|---|---|---|---|---|---|
| Clair Obscur: Expedition 33 | 2025-04-24 | 105,098 | 96 | Sandfall Interactive | Kepler Interactive | 중견 인디 퍼블리셔(목록) |
| Darkest Dungeon® II | 2023-05-08 | 12,302 | 75 | Red Hook Studios | Red Hook Studios | 자체 배급 |
| 9 Kings | 2026-11-12 | 11,777 | 92 | Sad Socket | Hooded Horse, Sidekick Publishing | 중견 인디 퍼블리셔(목록) |
| 龙胤立志传 | 2026-03-12 | 7,575 | 78 | TPP Studio | 噪点游戏 SERICA GAMES | 외부 퍼블리셔 |
| Heroes of Might and Magic: Olden Era | 2026-04-30 | 7,437 | 86 | Unfrozen | Hooded Horse | 중견 인디 퍼블리셔(목록) |
| Sea of Stars: Sunset Edition | 2023-08-28 | 6,823 | 88 | Sabotage Studio | Sabotage Studio | 자체 배급 |
| Silly Linguine Cat Simulator Deluxe Online | 2026-03-27 | 5,876 | 98 | Brody Seyranian | Brody Seyranian | 자체 배급 |
| Jagged Alliance 3 | 2023-07-14 | 5,593 | 87 | Haemimont Games | THQ Nordic | 비인디(목록) |
| The World of Kungfu: Dragon and Eagle | 2024-10-23 | 4,623 | 67 | ChillyRoom | ChillyRoom | 자체 배급 |
| FINAL FANTASY TACTICS - The Ivalice Chronicles | 2025-09-30 | 4,483 | 91 | Square Enix | Square Enix | 비인디(목록) |
| Reverse: 1999 | 2024-10-08 | 3,863 | 93 | BLUEPOCH GAMES CO., LIMITED | BLUEPOCH GAMES CO., LIMITED | 자체 배급 |
| He is Coming | 2025-07-17 | 2,624 | 87 | Chronocle | Hooded Horse | 중견 인디 퍼블리셔(목록) |
| Shroom and Gloom | 2026-09-10 | 1,986 | 95 | Team Lazerbeam | Devolver Digital | 중견 인디 퍼블리셔(목록) |
| ZEPHON | 2024-11-08 | 1,966 | 83 | Proxy Studios | Proxy Studios | 자체 배급 |
| Small Saga | 2023-11-16 | 1,878 | 95 | Darya Noghani | Darya Noghani | 자체 배급 |
| The NOexistenceN of Morphean Paradox : The Forest of Silver Shallots | 2026-01-18 | 1,844 | 73 | 0x0Real Studio |  Nino Games | 외부 퍼블리셔 |
| The Thaumaturge | 2024-03-04 | 1,733 | 82 | Fool's Theory | 11 bit studios | 외부 퍼블리셔 |
| Stellar Tactics | 2026-03-30 | 1,706 | 77 | Don Wilkins | Maverick Games | 외부 퍼블리셔 |
| Fretless - The Wrath of Riffson | 2025-07-17 | 1,486 | 98 | Ritual Studios | Klei Publishing | 외부 퍼블리셔 |
| Suikoden I&II HD Remaster Gate Rune and Dunan Unification Wars | 2025-03-06 | 1,481 | 96 | KONAMI | KONAMI | 비인디(목록) |
| Dice & Fold | 2024-06-24 | 1,359 | 81 | Tinymice Entertainment | Rogue Duck Interactive, Gamersky Games | 외부 퍼블리셔 |
| DRAGON QUEST MONSTERS: The Dark Prince | 2024-09-11 | 1,323 | 70 | Square Enix | Square Enix | 비인디(목록) |
| Back to the Dawn | 2025-07-17 | 1,297 | 95 | Metal Head Games | Spiral Up Games | 외부 퍼블리셔 |
| Taimanin Squad | 2026-03-04 | 1,231 | 47 | LiLith | Gremory Games inc. | 외부 퍼블리셔 |
| NORSE: Oath of Blood | 2026-02-17 | 1,204 | 63 | Arctic Hazard | Tripwire Presents | 외부 퍼블리셔 |
| The Legend of Heroes: Trails through Daybreak | 2023-03-01 | 1,200 | 91 | Nihon Falcom, PH3 GmbH | NIS America, Inc. | 외부 퍼블리셔 |
| Frosthaven | 2026-10-15 | 1,179 | 69 | Snapshot Games Inc. | Arc Games | 외부 퍼블리셔 |
| The Legend of Heroes: Trails into Reverie | 2023-07-07 | 1,175 | 94 | Nihon Falcom, PH3 GmbH | NIS America, Inc. | 외부 퍼블리셔 |
| The Walking Dead: No Man's Land | 2024-07-30 | 1,148 | 73 | Deca Games | Deca Games | 자체 배급 |
| The Legend of Heroes: Trails to Azure | 2023-03-14 | 1,028 | 98 | Nihon Falcom, PH3 GmbH | NIS America, Inc. | 외부 퍼블리셔 |


## R5. 리뷰 10~99건 구간 무작위 표본 (후보 7개 × 30건, 시드 42)

추출: 각 후보 질의 목록(2023-01-01 이후, 유·무료 모두)에서 `review_count` 10~99인 게임의 `appid`를 정렬 후 `random.Random(42).shuffle`로 섞어 앞 30개. 표본 CSV는 `r5_midtier_sample.csv`(개발사·퍼블리셔·소유자는 SteamSpy 캐시에 있는 경우만 채움). 성숙 열은 출시 6개월 경과 여부(미성숙 포함, 요청 정의대로 코호트 제한 없음).

**개발사·퍼블리셔 확보 현황 [사실]**: 표본 210건 중 SteamSpy 캐시(`raw/spy_<appid>.json`)에 있는 것은 7건, 없는 것은 203건이다. 없는 203건의 개발사·퍼블리셔·소유자 구간을 채우려면 **SteamSpy appdetails 호출 203회**가 필요하다(요청 간격 1.2초 이상이면 약 4분). 이번 업무는 호출 예산 0이므로 실행하지 않았다. 호출 승인 시 `scripts/` 에 보강 스크립트를 추가하면 CSV의 빈 칸이 채워진다.

| 후보 | 층 모집단(리뷰 10~99, 2023~) | 표본 수 | 개발사·퍼블리셔 캐시 보유 | 호출 필요 | 유료 비율 | 정가 중앙값 $(유료) | 리뷰 중앙값 | 성숙 비율(출시 6개월+) | 긍정% 중앙값 |
|---|---|---|---|---|---|---|---|---|---|
| A 스토리 RPG | 1,339 | 30 | 0 | 30 | 80.0% | 10.0 | 26 | 73.3% | 85 |
| B 덱빌더 | 969 | 30 | 0 | 30 | 80.0% | 7.5 | 27.5 | 80.0% | 89 |
| C 서바이버라이크(Bullet Heaven) | 283 | 30 | 3 | 27 | 100.0% | 5.0 | 20 | 50.0% | 87 |
| D 코지·경영(Cozy) | 1,364 | 30 | 0 | 30 | 83.3% | 5.0 | 15.5 | 50.0% | 93 |
| E 추리(Detective) | 816 | 30 | 3 | 27 | 83.3% | 6.0 | 19.5 | 80.0% | 84.5 |
| F 비주얼 노벨 | 2,211 | 30 | 1 | 29 | 80.0% | 9.0 | 19 | 80.0% | 86.5 |
| G 방치형(Idler) | 1,641 | 30 | 0 | 30 | 73.3% | 6.0 | 31.5 | 56.7% | 83 |

한계: (1) 목록 표기 10~99건은 "무반응(<10)과 도달(≥100) 사이"의 중간층이다. (2) 질의 목록 내 층 모집단 대비 균등 추출이라 층 안 비중은 모집단과 같다. (3) 유·무료 혼합. (4) 후보 매핑(D=Cozy, E=Detective 등)은 개발팀장이 정했으므로 다른 질의(예: Management∩Cozy)로 바꾸려면 알려달라. 본 표는 소유자·판매 추정을 포함하지 않는다.


## R6. 태그 폭 효과(L3) 점검 (호출 0)

L3 가설: 좁은(교집합) 태그일수록 ≥100 비율이 높게 나온다. 점검 3가지를 한다. 인과("좁은 태그가 좋다")와 선택 효과("좋은 게임에만 좁은 태그가 붙는다")는 이 데이터로 분리할 수 없다.

### R6-a. 질의 크기 대 ≥100 비율 (상한 도달 질의 제외, 성숙 유료)

- 질의 28개. 성숙 유료 n과 ≥100 비율의 스피어만 순위상관: **-0.63** (전체 total_count 기준 -0.59; 성숙 유료 n≥500인 질의 22개만: -0.35). 질의들은 서로 중첩(교집합은 부모의 부분집합)이라 독립 표본이 아니며 유의성 검정은 하지 않는다. 상관의 부호·크기만 참고.

| 질의 | 성숙 유료 n | ≥100 비율 | P90 | 전체 total_count |
|---|---|---|---|---|
| Visual Novel | 3,620 | 23.6% | 409.1 | 9,327 |
| Walking Simulator (참고) | 2,894 | 16.3% | 203 | 6,155 |
| Bullet Hell (참고) | 2,894 | 12.9% | 159.8 | 6,319 |
| RPG ∩ Story Rich | 2,785 | 33.3% | 1,027.6 | 6,770 |
| Incremental | 2,514 | 14.6% | 214.9 | 6,831 |
| Puzzle ∩ Story Rich | 2,341 | 25.0% | 486 | 5,870 |
| Life Sim | 2,107 | 30.5% | 767.8 | 4,605 |
| Idler | 2,063 | 19.0% | 379.4 | 5,404 |
| Detective | 1,642 | 19.6% | 367.7 | 3,614 |
| RPG ∩ Turn-Based Combat | 1,634 | 25.0% | 599.7 | 3,981 |
| Deckbuilding | 1,601 | 23.9% | 539 | 3,528 |
| Cozy | 1,572 | 27.7% | 703.6 | 4,502 |
| Tower Defense | 1,536 | 14.6% | 242 | 3,726 |
| JRPG (참고) | 1,531 | 27.3% | 691 | 3,854 |
| Roguelite ∩ Bullet Hell | 1,210 | 20.2% | 382.7 | 2,163 |
| Automation | 1,072 | 26.8% | 706.1 | 2,867 |
| Roguelike ∩ Deckbuilding | 1,025 | 26.5% | 547.2 | 2,048 |
| Detective ∩ Mystery | 1,002 | 23.4% | 464 | 2,228 |
| Visual Novel ∩ Mystery | 922 | 26.0% | 464 | 2,180 |
| Auto Battler | 870 | 22.2% | 493.4 | 2,118 |
| 대조: Metroidvania | 808 | 25.7% | 578.6 | 1,909 |
| Roguelike Deckbuilder | 572 | 34.8% | 831.1 | 1,246 |
| Narrative | 476 | 33.0% | 1,103 | 1,192 |
| Bullet Heaven | 351 | 39.9% | 1,325 | 1,025 |
| Bullet Heaven ∩ Roguelite | 278 | 42.1% | 1,392.2 | 740 |
| Management ∩ Cozy | 267 | 41.6% | 1,225.0 | 771 |
| Idler ∩ Roguelite | 149 | 26.8% | 598.0 | 371 |
| Cozy ∩ Farming Sim | 138 | 48.6% | 1,548.9 | 341 |

### R6-b. 부모 태그 대 자식(교집합) 태그, 같은 크기 임의 부분집합 대조 (성숙 유료)

방법: 자식 질의 게임 중 부모 질의 목록(같은 출시 창)에 있는 것을 자식 집합으로 하고, 부모 집합에서 같은 크기를 2,000번 무작위 비복원 추출(`numpy.default_rng(42)`)한 ≥100 비율의 95% 구간(2.5~97.5백분위)과 비교한다. 임의 추출은 "태그와 무관하게 크기만 같은 부분집합"의 귀무 분포다. 자식이 구간 밖이면 교집합 태그가 크기 효과·표본 변동으로는 설명되지 않는 선택을 하고 있다는 뜻이며, 그 선택이 "전용 게임만 모음"인지 "좋은 게임에 태그가 붙음"인지는 이 자료로 구분되지 않는다.

창 시작은 두 질의 중 더 늦은 상한 도달 시작일(없으면 2023-01-01). 부모가 상한 도달이면 창이 짧아 코호트가 제한됨(Roguelike 2024-10-22~, Mystery 2024-06-28~, Puzzle 2025-12-18~ 등).

| 부모 | 자식 | 창 시작 | 부모 n | 자식 n(부모 안) | 자식 중 부모 목록 안 비율 | 부모 ≥100 | 자식 ≥100 | 부모−자식 나머지 ≥100 | 같은 n 임의 부분집합 평균 | 95% 구간 | 자식이 구간 밖 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Deckbuilding | Roguelike ∩ Deckbuilding | 2023-01-01 | 1,601 | 1,025 | 100.0% | 23.9% | 26.5% | 19.3% | 23.9% | 22.3%~25.5% | 예(위) |
| Roguelike | Roguelike ∩ Deckbuilding | 2024-10-22 | 3,087 | 732 | 99.7% | 18.9% | 24.2% | 17.2% | 18.8% | 16.4%~21.4% | 예(위) |
| Management | Management ∩ Cozy | 2024-01-08 | 2,936 | 252 | 100.0% | 29.6% | 40.1% | 28.6% | 29.5% | 24.2%~34.9% | 예(위) |
| Cozy | Management ∩ Cozy | 2023-01-01 | 1,572 | 267 | 100.0% | 27.7% | 41.6% | 24.9% | 27.7% | 22.8%~32.6% | 예(위) |
| Cozy | Cozy ∩ Farming Sim | 2023-01-01 | 1,572 | 138 | 100.0% | 27.7% | 48.6% | 25.7% | 27.8% | 20.3%~34.8% | 예(위) |
| Idler | Idler ∩ Roguelite | 2023-01-01 | 2,063 | 149 | 100.0% | 19.0% | 26.8% | 18.4% | 19.0% | 12.8%~25.5% | 예(위) |
| Bullet Heaven | Bullet Heaven ∩ Roguelite | 2023-01-01 | 351 | 278 | 100.0% | 39.9% | 42.1% | 31.5% | 39.9% | 37.4%~42.4% | 아니오 |
| Roguelite | Roguelite ∩ Bullet Hell | 2024-11-04 | 2,841 | 711 | 100.0% | 19.6% | 17.4% | 20.3% | 19.6% | 17.2%~22.2% | 아니오 |
| Roguelite | Idler ∩ Roguelite | 2024-11-04 | 2,841 | 108 | 99.1% | 19.6% | 27.8% | 19.3% | 19.6% | 13.0%~26.9% | 예(위) |
| Bullet Hell (참고) | Roguelite ∩ Bullet Hell | 2023-01-01 | 2,894 | 1,210 | 100.0% | 12.9% | 20.2% | 7.6% | 12.9% | 11.4%~14.3% | 예(위) |
| Detective | Detective ∩ Mystery | 2023-01-01 | 1,642 | 1,002 | 100.0% | 19.6% | 23.4% | 13.8% | 19.6% | 18.2%~21.1% | 예(위) |
| Mystery | Detective ∩ Mystery | 2024-06-28 | 3,561 | 629 | 100.0% | 17.4% | 24.3% | 15.9% | 17.4% | 14.9%~20.0% | 예(위) |
| Visual Novel | Visual Novel ∩ Mystery | 2023-01-01 | 3,620 | 919 | 99.7% | 23.6% | 26.0% | 22.8% | 23.6% | 21.3%~26.0% | 아니오 |
| Mystery | Visual Novel ∩ Mystery | 2024-06-28 | 3,561 | 604 | 100.0% | 17.4% | 24.8% | 15.8% | 17.3% | 14.7%~20.2% | 예(위) |
| Puzzle | Puzzle ∩ Story Rich | 2025-12-18 | 1,798 | 432 | 100.0% | 10.7% | 23.4% | 6.7% | 10.7% | 8.1%~13.2% | 예(위) |

- 자식 비율이 임의 부분집합 구간 **위**에 있는 쌍: 12개 / 평가한 쌍 15개.

### R6-c. 태그 순위(상위 7개 태그 중 위치)와 ≥100 비율 (성숙 유료, 각 칸: n, ≥100 비율, †=n<20)

교집합 질의는 두 태그의 위치 중 낮은 쪽(큰 숫자)을 쓴다. 위치는 스토어가 표시한 태그 순서(유저 투표 순)이며, 투표가 쌓이려면 플레이어 수가 필요하므로 **인기 게임일수록 특정 태그가 상위로 올라가는 역방향 효과**를 배제하지 못한다. "상위 7 밖"은 태그가 존재하나 7위 밖인 경우다.

| 질의 | 성숙 유료 n | 상위 1~3위 | 4~7위 | 상위7 밖 |
|---|---|---|---|---|
| RPG ∩ Story Rich | 2,785 | n=82, 44% | n=486, 30% | n=2217, 34% |
| RPG ∩ Turn-Based Combat | 1,634 | n=85, 19% | n=341, 25% | n=1208, 25% |
| Deckbuilding | 1,601 | n=360, 25% | n=488, 23% | n=753, 24% |
| Roguelike | 3,087 | n=726, 17% | n=1188, 16% | n=1173, 23% |
| Management | 2,936 | n=353, 37% | n=775, 32% | n=1808, 27% |
| Detective | 1,642 | n=266, 31% | n=422, 15% | n=954, 19% |
| Narrative | 476 | n=44, 27% | n=96, 29% | n=336, 35% |
| Visual Novel | 3,620 | n=1863, 21% | n=1011, 23% | n=746, 32% |
| Puzzle | 1,798 | n=754, 8% | n=610, 10% | n=434, 17% |
| Idler | 2,063 | n=929, 20% | n=655, 17% | n=479, 20% |
| Bullet Heaven | 351 | n=196, 38% | n=64, 34% | n=91, 47% |
| Cozy | 1,572 | n=330, 32% | n=485, 24% | n=757, 28% |
| Tower Defense | 1,536 | n=926, 14% | n=387, 14% | n=223, 19% |
| Psychological Horror | 3,715 | n=1214, 19% | n=920, 19% | n=1581, 21% |
| Automation | 1,072 | n=188, 39% | n=263, 27% | n=621, 23% |

**R6 종합 [사실 범위 내 서술]**: (1) 질의 크기와 ≥100 비율의 순위상관, (2) 쌍별 임의 부분집합 대조, (3) 태그 순위별 비율이 위에 있다. 세 점검은 모두 "좁은/상위 태그일수록 도달률이 높게 나오는 경향이 있는가"의 기술 통계이며, **태그 소급 부여·선택 효과를 배제하려면 4주 후 재수집(R3, 대표 결정 대기) 또는 태그가 출시 시점에 부여되었는지의 정보가 필요**하다. 판정(가설 채택/기각)은 기획자 몫이다.


## R7. 집중도 60% 이상 질의의 상위 N개 제외 재계산 (성숙 유료, 호출 0)

집중도 = 상위 1% 게임이 가진 리뷰 수 점유율(`tables_full.md` 표 B 성숙·유료 행과 동일 정의, 리뷰 수는 스토어 표기). 아래 집합은 이 정의로 다시 계산해 60% 이상인 질의 전부이다(기획자 01 문서 4.2의 목록과 비교하면 01에 없는 항목은 Roguelite∩Bullet Hell(62.0%)이고, 01의 "로그라이트 60.2"는 상한 도달 질의). 마지막 행 Deckbuilding(60% 미만)은 요청에서 STS2를 지목했기 때문에 추가한 비교 행이다.

| 질의 | n | 상위1% 점유 | 상한 도달 |
|---|---|---|---|
| 대조: Platformer | 3,845 | 72.0% | 도달 |
| RPG ∩ Turn-Based Combat | 1,634 | 69.5% |  |
| Automation | 1,072 | 68.8% |  |
| Bullet Hell (참고) | 2,894 | 64.8% |  |
| 대조: Metroidvania | 808 | 62.0% |  |
| RPG ∩ Story Rich | 2,785 | 62.0% |  |
| Roguelite ∩ Bullet Hell | 1,210 | 62.0% |  |
| Roguelike Deckbuilder | 572 | 60.8% |  |
| Story Rich ∩ Adventure | 3,493 | 60.4% | 도달 |
| Roguelite | 2,841 | 60.2% | 도달 |

각 질의에서 리뷰 수 상위 N개(N=1,3,5,10)를 제외하고 지표를 다시 계산한다. `상위N 리뷰 점유` = 제외된 N개의 리뷰 합 / 전체 리뷰 합. 상위 N개 제외는 "흥행작 영향 제거" 감도 분석이며, 제외가 "정당하다"는 판단은 아니다. ≥100 비율은 N이 작으면 거의 변하지 않는다(N개를 빼도 모집단이 수백~수천이므로 비율 변화는 최대 N/n). 리뷰 합계 점유와 P90·중앙값 변화가 더 정보가 크다.

| 질의 | 제외 N | n | 상위N 리뷰 점유 | ≥100 | ≥1000 | 중앙값 | P90 | 상위1% 점유(제외 후) |
|---|---|---|---|---|---|---|---|---|
| 대조: Platformer | 0 | 3,845 |  | 10.2% | 2.5% | 0 | 102 | 72.0% |
| 대조: Platformer | 1 | 3,844 | 20.8% | 10.2% | 2.5% | 0 | 102 | 64.9% |
| 대조: Platformer | 3 | 3,842 | 44.6% | 10.2% | 2.4% | 0 | 101 | 50.7% |
| 대조: Platformer | 5 | 3,840 | 50.2% | 10.1% | 2.4% | 0 | 101 | 46.0% |
| 대조: Platformer | 10 | 3,835 | 57.2% | 10.0% | 2.2% | 0 | 99.6 | 39.8% |
| RPG ∩ Turn-Based Combat | 0 | 1,634 |  | 25.0% | 6.6% | 15 | 599.7 | 69.5% |
| RPG ∩ Turn-Based Combat | 1 | 1,633 | 41.3% | 24.9% | 6.6% | 15 | 598.0 | 49.1% |
| RPG ∩ Turn-Based Combat | 3 | 1,631 | 54.1% | 24.8% | 6.4% | 15 | 593 | 37.7% |
| RPG ∩ Turn-Based Combat | 5 | 1,629 | 58.2% | 24.7% | 6.3% | 15 | 588.2 | 34.3% |
| RPG ∩ Turn-Based Combat | 10 | 1,624 | 63.9% | 24.5% | 6.0% | 14 | 566.2 | 30.3% |
| Automation | 0 | 1,072 |  | 26.8% | 7.5% | 17 | 706.1 | 68.8% |
| Automation | 1 | 1,071 | 30.1% | 26.7% | 7.4% | 17 | 680 | 56.6% |
| Automation | 3 | 1,069 | 56.2% | 26.6% | 7.2% | 17 | 672.8 | 33.6% |
| Automation | 5 | 1,067 | 61.8% | 26.4% | 7.0% | 17 | 664.2 | 26.8% |
| Automation | 10 | 1,062 | 67.8% | 26.1% | 6.6% | 16.5 | 617.9 | 19.1% |
| Bullet Hell (참고) | 0 | 2,894 |  | 12.9% | 2.7% | 0 | 159.8 | 64.8% |
| Bullet Hell (참고) | 1 | 2,893 | 10.6% | 12.9% | 2.7% | 0 | 156.8 | 61.0% |
| Bullet Hell (참고) | 3 | 2,891 | 26.6% | 12.8% | 2.6% | 0 | 155 | 53.4% |
| Bullet Hell (참고) | 5 | 2,889 | 35.2% | 12.7% | 2.6% | 0 | 155 | 48.3% |
| Bullet Hell (참고) | 10 | 2,884 | 49.3% | 12.6% | 2.4% | 0 | 149.7 | 36.9% |
| 대조: Metroidvania | 0 | 808 |  | 25.7% | 6.3% | 17 | 578.6 | 62.0% |
| 대조: Metroidvania | 1 | 807 | 41.3% | 25.7% | 6.2% | 17 | 576.8 | 37.2% |
| 대조: Metroidvania | 3 | 805 | 50.8% | 25.5% | 6.0% | 17 | 567.6 | 29.3% |
| 대조: Metroidvania | 5 | 803 | 56.5% | 25.3% | 5.7% | 17 | 555.0 | 23.6% |
| 대조: Metroidvania | 10 | 798 | 63.2% | 24.8% | 5.1% | 16 | 506.2 | 16.1% |
| RPG ∩ Story Rich | 0 | 2,785 |  | 33.3% | 10.3% | 24 | 1,027.6 | 62.0% |
| RPG ∩ Story Rich | 1 | 2,784 | 16.0% | 33.3% | 10.3% | 24 | 1,027 | 55.5% |
| RPG ∩ Story Rich | 3 | 2,782 | 24.8% | 33.2% | 10.2% | 23.5 | 1,023.3 | 51.7% |
| RPG ∩ Story Rich | 5 | 2,780 | 30.5% | 33.2% | 10.2% | 23 | 1,013.4 | 49.2% |
| RPG ∩ Story Rich | 10 | 2,775 | 42.2% | 33.1% | 10.0% | 23 | 1,002.6 | 42.6% |
| Roguelite ∩ Bullet Hell | 0 | 1,210 |  | 20.2% | 4.8% | 13 | 382.7 | 62.0% |
| Roguelite ∩ Bullet Hell | 1 | 1,209 | 14.3% | 20.2% | 4.7% | 13 | 382 | 57.0% |
| Roguelite ∩ Bullet Hell | 3 | 1,207 | 28.4% | 20.0% | 4.6% | 13 | 377.4 | 51.3% |
| Roguelite ∩ Bullet Hell | 5 | 1,205 | 39.3% | 19.9% | 4.4% | 13 | 367.2 | 45.2% |
| Roguelite ∩ Bullet Hell | 10 | 1,200 | 56.2% | 19.6% | 4.0% | 13 | 337.6 | 29.0% |
| Roguelike Deckbuilder | 0 | 572 |  | 34.8% | 8.0% | 33.5 | 831.1 | 60.8% |
| Roguelike Deckbuilder | 1 | 571 | 29.5% | 34.7% | 7.9% | 33 | 805 | 46.4% |
| Roguelike Deckbuilder | 3 | 569 | 56.2% | 34.4% | 7.6% | 33 | 758.2 | 18.6% |
| Roguelike Deckbuilder | 5 | 567 | 59.3% | 34.2% | 7.2% | 33 | 722.2 | 17.1% |
| Roguelike Deckbuilder | 10 | 562 | 65.3% | 33.6% | 6.4% | 31 | 666.9 | 13.6% |
| Story Rich ∩ Adventure | 0 | 3,493 |  | 24.6% | 6.5% | 17 | 591.4 | 60.4% |
| Story Rich ∩ Adventure | 1 | 3,492 | 9.1% | 24.6% | 6.4% | 17 | 588.7 | 56.9% |
| Story Rich ∩ Adventure | 3 | 3,490 | 21.8% | 24.5% | 6.4% | 17 | 585.1 | 50.9% |
| Story Rich ∩ Adventure | 5 | 3,488 | 30.0% | 24.5% | 6.3% | 17 | 584 | 46.3% |
| Story Rich ∩ Adventure | 10 | 3,483 | 40.6% | 24.4% | 6.2% | 17 | 570.0 | 39.4% |
| Roguelite | 0 | 2,841 |  | 19.6% | 4.9% | 10 | 399 | 60.2% |
| Roguelite | 1 | 2,840 | 9.4% | 19.6% | 4.9% | 10 | 398.1 | 56.5% |
| Roguelite | 3 | 2,838 | 24.9% | 19.5% | 4.8% | 10 | 397.3 | 48.5% |
| Roguelite | 5 | 2,836 | 35.2% | 19.5% | 4.7% | 10 | 392.5 | 41.5% |
| Roguelite | 10 | 2,831 | 44.6% | 19.3% | 4.6% | 10 | 382 | 34.4% |
| Deckbuilding | 0 | 1,601 |  | 23.9% | 5.9% | 15 | 539 | 53.5% |
| Deckbuilding | 1 | 1,600 | 19.6% | 23.9% | 5.9% | 15 | 526.4 | 42.1% |
| Deckbuilding | 3 | 1,598 | 38.7% | 23.8% | 5.8% | 15 | 522.3 | 26.0% |
| Deckbuilding | 5 | 1,596 | 42.6% | 23.7% | 5.6% | 15 | 506 | 22.9% |
| Deckbuilding | 10 | 1,591 | 48.5% | 23.4% | 5.3% | 15 | 486 | 18.8% |

### 상위 5개 게임 (리뷰 수 기준, 목록 표기 값)

이름·출시일·리뷰 수·정가는 목록 값 [사실]. 개발사·퍼블리셔는 목록에 없어 확인하지 않음(필요 시 호출).

**대조: Platformer**

| 게임 | 출시 | 리뷰 | 정가$ | 긍정% |
|---|---|---|---|---|
| Hollow Knight: Silksong | 2025-09-04 | 154,168 | 20.0 | 93 |
| PEAK | 2025-06-16 | 152,165 | 8.0 | 95 |
| Split Fiction | 2025-03-06 | 24,503 | 50.0 | 96 |
| Nine Sols | 2024-05-28 | 21,107 | 30.0 | 95 |
| Chained Together | 2024-06-19 | 20,887 | 5.0 | 90 |

**RPG ∩ Turn-Based Combat**

| 게임 | 출시 | 리뷰 | 정가$ | 긍정% |
|---|---|---|---|---|
| Baldur's Gate 3 | 2023-08-03 | 456,686 | 60.0 | 96 |
| Clair Obscur: Expedition 33 | 2025-04-24 | 105,098 | 50.0 | 96 |
| Mewgenics | 2026-02-10 | 35,275 | 30.0 | 92 |
| Persona 3 Reload | 2024-02-01 | 25,014 | 60.0 | 96 |
| Warhammer 40,000: Rogue Trader | 2023-12-07 | 20,423 | 50.0 | 86 |

**Automation**

| 게임 | 출시 | 리뷰 | 정가$ | 긍정% |
|---|---|---|---|---|
| Schedule I | 2025-03-24 | 206,621 | 20.0 | 97 |
| Satisfactory | 2024-09-10 | 140,594 | 40.0 | 97 |
| The Planet Crafter | 2024-04-10 | 38,899 | 24.0 | 95 |
| Timberborn | 2026-03-12 | 25,376 | 35.0 | 96 |
| Necesse | 2025-10-16 | 12,835 | 15.0 | 94 |

**Bullet Hell (참고)**

| 게임 | 출시 | 리뷰 | 정가$ | 긍정% |
|---|---|---|---|---|
| Megabonk | 2025-09-18 | 59,280 | 10.0 | 93 |
| DELTARUNE | 2025-06-04 | 55,613 | 25.0 | 98 |
| Brotato | 2023-06-23 | 33,931 | 5.0 | 96 |
| Deep Rock Galactic: Survivor | 2025-09-17 | 24,412 | 13.0 | 87 |
| Crab Champions | 2023-04-01 | 23,491 | 10.0 | 97 |

**대조: Metroidvania**

| 게임 | 출시 | 리뷰 | 정가$ | 긍정% |
|---|---|---|---|---|
| Hollow Knight: Silksong | 2025-09-04 | 154,168 | 20.0 | 93 |
| Nine Sols | 2024-05-28 | 21,107 | 30.0 | 95 |
| Pseudoregalia | 2023-07-28 | 14,320 | 6.0 | 97 |
| ANIMAL WELL | 2024-05-09 | 13,225 | 25.0 | 95 |
| Lunacid | 2023-10-30 | 8,102 | 14.0 | 89 |

**RPG ∩ Story Rich**

| 게임 | 출시 | 리뷰 | 정가$ | 긍정% |
|---|---|---|---|---|
| Baldur's Gate 3 | 2023-08-03 | 456,686 | 60.0 | 96 |
| Hogwarts Legacy | 2023-02-10 | 145,956 | 60.0 | 91 |
| Clair Obscur: Expedition 33 | 2025-04-24 | 105,098 | 50.0 | 96 |
| Starfield | 2023-09-05 | 86,442 | 50.0 | 57 |
| ELDEN RING NIGHTREIGN | 2025-05-29 | 75,830 | 40.0 | 87 |

**Roguelite ∩ Bullet Hell**

| 게임 | 출시 | 리뷰 | 정가$ | 긍정% |
|---|---|---|---|---|
| Megabonk | 2025-09-18 | 59,280 | 10.0 | 93 |
| Brotato | 2023-06-23 | 33,931 | 5.0 | 96 |
| Deep Rock Galactic: Survivor | 2025-09-17 | 24,412 | 13.0 | 87 |
| Crab Champions | 2023-04-01 | 23,491 | 10.0 | 97 |
| Halls of Torment | 2024-09-24 | 21,555 | 6.7 | 95 |

**Roguelike Deckbuilder**

| 게임 | 출시 | 리뷰 | 정가$ | 긍정% |
|---|---|---|---|---|
| Balatro | 2024-02-20 | 106,534 | 15.0 | 98 |
| Slay the Spire 2 | 2026-03-05 | 86,346 | 25.0 | 93 |
| Vampire Crawlers: The Turbo Wildcard from Vampire Survivors | 2026-04-21 | 10,168 | 10.0 | 95 |
| Backpack Battles | 2025-06-13 | 5,687 | 15.0 | 92 |
| Wildfrost | 2023-04-12 | 5,384 | 20.0 | 91 |

**Story Rich ∩ Adventure**

| 게임 | 출시 | 리뷰 | 정가$ | 긍정% |
|---|---|---|---|---|
| Hollow Knight: Silksong | 2025-09-04 | 154,168 | 20.0 | 93 |
| Dispatch | 2025-10-22 | 110,744 | 30.0 | 97 |
| Clair Obscur: Expedition 33 | 2025-04-24 | 105,098 | 50.0 | 96 |
| Kingdom Come: Deliverance II | 2025-02-04 | 70,373 | 60.0 | 92 |
| Crimson Desert Enhanced | 2026-03-19 | 69,118 | 70.0 | 87 |

**Roguelite**

| 게임 | 출시 | 리뷰 | 정가$ | 긍정% |
|---|---|---|---|---|
| Slay the Spire 2 | 2026-03-05 | 86,346 | 25.0 | 93 |
| ELDEN RING NIGHTREIGN | 2025-05-29 | 75,830 | 40.0 | 87 |
| Hades II | 2025-09-25 | 67,088 | 30.0 | 96 |
| Megabonk | 2025-09-18 | 59,280 | 10.0 | 93 |
| Mewgenics | 2026-02-10 | 35,275 | 30.0 | 92 |

**Deckbuilding**

| 게임 | 출시 | 리뷰 | 정가$ | 긍정% |
|---|---|---|---|---|
| Balatro | 2024-02-20 | 106,534 | 15.0 | 98 |
| Slay the Spire 2 | 2026-03-05 | 86,346 | 25.0 | 93 |
| Nubby's Number Factory | 2025-03-07 | 17,294 | 5.0 | 97 |
| Broken Arrow | 2025-06-19 | 10,762 | 50.0 | 59 |
| Peglin | 2024-08-27 | 10,437 | 20.0 | 88 |


## R8. RPG ∩ Story Rich ∩ Turn-Based Combat 3중 교집합 (호출 0)

방법: 두 목록 `list_g01_rpg_x_storyrich.csv`(RPG∩Story Rich)와 `list_g02_rpg_x_turnbasedcombat.csv`(RPG∩Turn-Based Combat)에서 2023-01-01 이후 출시분의 `appid` 교집합. 두 목록 모두 상한에 도달하지 않았고(`capped=false`, 각각 oldest 2022-10-21, 2022-11-09) 2023-01-01 이후 구간을 전부 포함하므로, 이 교집합은 상위 7개 태그 제한과 무관하게 **"세 태그를 모두 가진 게임"의 2023-01-01 이후 전수**이다 [사실: 목록 메타 확인, 수집 시점 태그 기준]. 요청의 "상위 7개 태그로 계산 가능한 범위" 한계보다 정확한 계산이 가능했다. 상위 7개 태그 규칙으로만 계산하면 하한 475건(두 목록의 합집합)이고 목록 교집합은 931건이어서, 상위 7개 방식은 456건을 놓친다 [사실: 직접 비교].

| 집합 | 전체 n | 유료 n | 성숙 유료 n | 성숙 ≥10 | 성숙 ≥100 | 성숙 ≥1000 | 성숙 P90 | 성숙 중앙값 | 성숙 상위1% 점유 | 정가 중앙값 $(유료) |
|---|---|---|---|---|---|---|---|---|---|---|
| RPG∩Story Rich∩Turn-Based Combat (목록 교집합) | 931 | 818 | 631 | 62.1% | 32.2% | 10.1% | 1,005 | 21 | 74.8% | 12.0 |
| RPG∩Story Rich 전체 | 4,137 | 3,536 | 2,785 | 62.8% | 33.3% | 10.3% | 1,027.6 | 24 | 62.0% | 10.0 |
| RPG∩Story Rich 중 위 3중 제외 | 3,206 | 2,718 | 2,154 | 63.0% | 33.7% | 10.4% | 1,034.2 | 24 | 56.6% | 9.0 |
| RPG∩Turn-Based Combat 전체 | 2,537 | 2,228 | 1,634 | 56.2% | 25.0% | 6.6% | 599.7 | 15 | 69.5% | 10.0 |
| RPG∩TBC 중 위 3중 제외 | 1,606 | 1,410 | 1,003 | 52.5% | 20.4% | 4.4% | 328.8 | 12 | 47.3% | 9.0 |

출시 연도별 건수:

| 출시연도 | 전체 | 유료 |
|---|---|---|
| 2023 | 187 | 163 |
| 2024 | 194 | 165 |
| 2025 | 212 | 186 |
| 2026 | 338 | 304 |

출시 연도별 성과(유료, 2026은 미성숙 포함이라 제외):

| 출시연도 | 유료 n | ≥100 | P90 |
|---|---|---|---|
| 2023 | 163 | 37.4% | 1,463.2 |
| 2024 | 165 | 34.5% | 973.0 |
| 2025 | 186 | 25.8% | 840.5 |

한계: 태그는 수집 시점(2026-12-18) 상태이며 부여가 소급될 수 있다. 3중 교집합은 부모(RPG∩Story Rich)의 부분집합이므로 R6의 선택 효과 점검이 해당된다. 개발사 규모는 확인 불가. 목록 CSV: `r8_rpg_storyrich_turnbased.csv`. 성과 해석(소형 범위 판단)은 기획자 몫.


## R3-b. AI 사용 공개 필드의 raw 캐시 존재 여부 (호출 0)

확인: `raw/store_<appid>.json`(Steam appdetails 85건)의 최상위 키 전체를 집계했고 `content_descriptors.notes`(25건 비어 있지 않음)·`legal_notice`(19건)를 검색했다. 키 목록에 AI 사용 공개 관련 필드는 **없다**(`type, name, steam_appid, required_age, is_free, detailed_description, about_the_game, short_description, supported_languages, header_image, ... , content_descriptors, ratings, demos, legal_notice, metacritic` 등). notes·legal_notice에서 AI 공개 문구는 발견되지 않았다. SteamSpy appdetails(1,986건)에는 해당 필드가 없다(키 확인: appid, name, developer, publisher, score_rank, positive, negative, userscore, owners, average/median 플레이타임, price, ccu, languages, genre, tags 등). 따라서 [사실] **캐시된 두 API 응답으로는 AI 공개 정보를 읽을 수 없다.** AI 공개는 스토어 페이지 HTML에 표시되는 것으로 알려져 있으나(2차 정보), 이 환경에서 스토어 페이지 HTML을 가져오는 것이 허용·동작하는지는 미확인이며 확인에는 호출이 필요하다(필요 호출 수: 가능 여부 확인 1~2회 + 표본). 대표 결정(R3-b) 대기이므로 실행하지 않았다.

## R4-b. D·E 후보 질의 재추출: 리뷰 ≥1,000 전수와 개발사·퍼블리셔 (호출 0, 2026-12-18 개발팀장 2/2회차)

출처: `list_g05_management_x_cozy.csv`, `list_g06_detective_x_mystery.csv`, `list_g07_narrative.csv`(출시 2023-01-01~2026-12-18, appid 중복 제거) 중 리뷰 표기 ≥1,000 **전수**(표본 아님). 개발사·퍼블리셔는 `raw/spy_<appid>.json`과 `sample_*.csv`의 기존 캐시에서만 읽었다. 캐시에 없는 게임은 **'미확인'**이며 추정으로 채우지 않았다. tier 규칙은 R4와 동일(`major_publishers.json`, 자체 배급=개발사·퍼블리셔 이름 동일). 전체 행: `r4b_ge1000_full_DE.csv`. 스크립트는 이 절 작성 시 1회성 실행(스크래치)이며 입력은 캐시뿐이다.

| 질의 | 목록 n(2023~) | ≥1,000 전수 | 캐시 있음(확인) | 자체 배급 | 외부 퍼블리셔 | 중견 인디 | 비인디 | 미확인 | 확인분 중 자체 배급 비율 |
|---|---|---|---|---|---|---|---|---|---|
| D: Management∩Cozy (≥1,000) | 742 | 49 | 17 | 6 | 8 | 3 | 0 | 32 | 6/17 = 35% |
| E1: Detective∩Mystery (≥1,000) | 1,468 | 66 | 32 | 14 | 14 | 2 | 2 | 34 | 14/32 = 44% |
| E2: Narrative (≥1,000) | 949 | 61 | 34 | 9 | 19 | 6 | 0 | 27 | 9/34 = 26% |

- E1과 E2의 ≥1,000 중복은 7건이다. 합집합 120건.
- **해석 한계 [사실-산술]**: 확인된 비율의 분모가 D 17건/E1 32건/E2 34건뿐이고 D는 전수의 65%(32/49)가 미확인이다. 캐시는 R4 30건 표본과 일부 선택 호출의 부산물이라 **확인된 행이 무작위 부분집합이라는 보장이 없다**(리뷰 수 상위가 우선 호출되었을 수 있음 [가설]). 따라서 D·E의 S3(자체 배급 비율) 점수에 이 값을 대입하는 것은 권장하지 않는다.
- **사실에 가까운 신호**: Narrative는 확인분에서 외부·중견 퍼블리셔 25/34(74%), 자체 배급 9/34(26%)로 기존 R4(자체 배급 7/30)와 같은 방향이다. Detective∩Mystery는 확인분에서 자체 배급 14/32(44%)로 기존 Detective 대리 질의(50%)와 유사하다. Management∩Cozy는 확인분 6/17(35%)로 Cozy 대리(60%)보다 낮게 나왔으나 n이 작아 구간 폭이 넓다(±약 23%p).
- **캐시 누락 보강에 필요한 호출 수(실행하지 않음)**: SteamSpy appdetails 1건=1호출. D 32 + E1 34 + E2 27 = 93호출, E1·E2 중복 제거 시 90호출 (D까지 포함한 고유 appid 수). 1.2초 간격 약 1.8분. 대표 승인 대기.

### 확인된 행(캐시 있음) — Management∩Cozy 전수 중 확인분

| 게임 | 출시 | 리뷰 | 긍정% | 개발사 | 퍼블리셔 | 구분 |
|---|---|---|---|---|---|---|
| Minami Lane | 2024-02-28 | 4,556 | 97 | Blibloop, Doot | Doot Tiny Games, Wholesome Games Presents | 외부 퍼블리셔 |
| Wanderstop | 2025-03-11 | 2,457 | 92 | Ivy Road | Annapurna Interactive | 중견 인디 퍼블리셔(목록) |
| Good Pizza, Great Pizza - Cozy Cooking Simulator | 2023-01-06 | 2,425 | 85 | TapBlaze | TapBlaze | 자체 배급 |
| Hozy | 2026-03-30 | 2,238 | 79 | Come On Studio | tinyBuild | 중견 인디 퍼블리셔(목록) |
| Echoes of the Plum Grove | 2024-04-29 | 1,965 | 89 | Unwound Games | indie.io | 외부 퍼블리셔 |
| KuloNiku: Bowl Up! | 2026-04-07 | 1,838 | 96 | Gambir Studio | Raw Fury | 중견 인디 퍼블리셔(목록) |
| Leafy Corner | 2026-07-30 | 1,817 | 96 | Fireline Games | Fireline Games | 자체 배급 |
| Outpath | 2023-10-16 | 1,701 | 93 | David Moralejo Sánchez | GrabTheGames, UpgradePoint | 외부 퍼블리셔 |
| Dwarf Eats Mountain | 2026-05-18 | 1,447 | 82 | Green Wizard | Green Wizard | 자체 배급 |
| Galaxy Burger | 2024-08-23 | 1,385 | 96 | Galactic Workshop | Galactic Workshop | 자체 배급 |
| Tavern Manager Simulator 🍻 | 2024-08-13 | 1,346 | 89 | One More Time | One More Time,  Polnoch | 외부 퍼블리셔 |
| Ship, Inc. | 2025-06-23 | 1,182 | 83 | Rogue Duck Interactive | Rogue Duck Interactive, Gamersky Games | 외부 퍼블리셔 |
| Farm & Feast | 2026-11-11 | 1,149 | 93 | dummy dino | dummy dino, Gamersky Games | 외부 퍼블리셔 |
| Sludgineers | 2026-08-25 | 1,146 | 91 | Snickerdoodle Games, Funk Games | Funk Games, Gamersky Games | 외부 퍼블리셔 |
| Deleted Wiki: Clean Up the Lost Files | 2026-09-30 | 1,054 | 97 | Clique Games | Clique Games, Shared Games | 외부 퍼블리셔 |
| Tiny Terraces | 2025-07-31 | 1,048 | 92 | VuVuu | VuVuu | 자체 배급 |
| Brick by Brick: Tidy Up the Small Town! | 2026-10-15 | 1,037 | 88 | PaperPixel Games | PaperPixel Games | 자체 배급 |

- E1·E2의 확인된 행 전체는 `r4b_ge1000_full_DE.csv` 참조.

