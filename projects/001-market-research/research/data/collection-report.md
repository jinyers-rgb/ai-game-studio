# 전체 수집 보고서 (개발팀장 → 기획자)

- 수집일: 2026-12-18 / 작성: technical-lead / 사양: `../data-spec-final.md` v1.0
- 장르 평가·추천 없음. 수치의 해석은 기획자 문서에서 한다.
- 집계 표: `tables_full.md`, 덱빌딩 검증: `deckbuilding_verification.md`, 사례 표 G: `table_G_cases.csv`, 저성과 표본 표 E: `table_E_lowperf.csv`, 검수: `check_list_vs_appdetails.csv`.

## 1. 요약 (사실)
- 호스트: store.steampowered.com(검색 JSON, appdetails), steamspy.com(appdetails). Reddit·api.steampowered.com·steamdb는 사용하지 않았다.
- 목록 수집 37개 질의(단일 태그 + 교집합 + 대조 태그), 층화 표본 15개 장르(질의), 사례 15건, 검수 10건.
- 총 호출 약 4,450회(목록 1,254 + 연도 경계 탐색 1,069 + SteamSpy 1,986 + 스토어 appdetails 85 + 이름 검색 15 + total_count 37). 사양 추정(약 2,500호출)의 약 1.8배. 사전 보고 없이 진행했다(진행 중 1.4배로 추정했고, 연도 경계 탐색과 SteamSpy 표본에서 초과). 오류: 429/503 0건, 중단 0건. 요청 간격 1.2초 이상.
- 장르 평가·해석 없음.

## 2. 태그 이름·id 확정과 사양 수정 (사실: populartags 및 검색 total_count 대조)
| 사양 장르 | 확정 태그 (id) | 비고 |
|---|---|---|
| 1 스토리 중심 RPG | RPG(122) ∩ Story Rich(1742) | 교집합 질의 동작 확인 |
| 2 턴제 RPG | RPG(122) ∩ Turn-Based Combat(4325), 참고 JRPG(4434) | |
| 3 덱빌딩 | Deckbuilding(32322), Roguelike Deckbuilder(1091588) | |
| 4 로그라이크 | Roguelike(1716), Roguelite(3959), Roguelike ∩ Deckbuilding, Roguelite ∩ Bullet Hell(4885) | |
| 5 시뮬·경영 | Management(12472), Simulation(599, 참고), Management ∩ Cozy(97376) | |
| 6 추리·미스터리 | Detective(5613), Mystery(5716), Detective ∩ Mystery | |
| 7 내러티브 어드벤처 | Narrative(7702), Story Rich(1742) ∩ Adventure(21), Walking Simulator(5900, 참고) | Narrative 태그 존재 |
| 8 비주얼 노벨 | Visual Novel(3799), VN ∩ Mystery | |
| 9 퍼즐 | Puzzle(1664), Puzzle ∩ Story Rich | |
| 10 방치형 | Idler(615955), Incremental(560542), Idler ∩ Roguelite | **Clicker 태그는 존재 확인 실패**: id 379975 검색 결과 0건. Idler/Incremental로 대체 |
| 11 서바이버라이크 | **Bullet Heaven(723991)** (populartags에 존재), Bullet Hell(4885, 참고), Bullet Heaven ∩ Roguelite | "Survivors-like" 태그는 확인되지 않음. 대체 근거: Vampire Survivors 앱 페이지 태그 목록에는 Bullet Hell이 있고 Bullet Heaven은 상위 20개 안에 없음(1건 확인) |
| 12 코지·라이프 | Cozy(97376), Life Sim(10235), Cozy ∩ Farming Sim(87918) | |
| 13 타워디펜스·오토배틀러 | Tower Defense(1645), Auto Battler(1084988) | |
| 14 심리 공포 | Psychological Horror(1721) | |
| 15 자동화·팩토리 | Automation(255534) | **Factory Building 태그 확인 실패**(Factorio·Satisfactory 앱 페이지 태그에 없음). Automation 단독 |
- 교집합(`tags=A,B`)은 동작하며 AND로 작동(예: 122,1742 = 6,770 < RPG 단독). 사양대로 상한 문제 완화에 사용.
- 대조 태그: Platformer(1625), Metroidvania(1628).

## 3. 연도 경계 탐색 (사양 §2-3)
- 결과: **가능, 정확히 적용했다.** 검색의 `start`는 25의 배수로 내림 처리됨(실험으로 확인). 따라서 25건 페이지 단위로 이분 탐색한 뒤 경계 페이지를 직접 세어 연도별 건수를 정확히 산출한다(상한과 무관). 최초 구현(항목 단위 탐색)은 이 내림 때문에 ±25~50 오차가 있어 폐기하고 교체했다.
- 검증 [사실]: Deckbuilding 경계탐색 2023~2026 = 293/464/664/1,613, 목록 집계 292/464/664/1,612(차이 1건: 중복 제거).
- 적용 범위: 상한 도달 질의 + 15개 primary + 일부 대조 질의에 2023~2026 (primary는 2021~2022 추가). 경계탐색 건수는 유료·무료 합계이며 무료 분리는 목록 수집 범위에서만 가능.

## 4. 표본·정의
- 대상: 타입 game(category1=998), 2023-01-01 ~ 2026-12-18 출시. 미출시(미래 날짜)는 0건 관측, 제외 규칙은 포함.
- 목록: 최신순으로 2023-01-01 이전이 나올 때까지 또는 6,000건(60호출)까지. 사양 5,000에서 Visual Novel 전수(5,688건)를 보존하기 위해 6,000으로 상향.
- **상한 도달 질의(목록 범위가 최근으로 한정, 연도 비교에서 제외)**: Roguelike(2024-10-22~), Roguelite(2024-11-04~), Management(2024-01-08~), Simulation(2026-07-29~), Mystery(2024-06-28~), Story Rich ∩ Adventure(2024-10-10~), Puzzle(2025-12-18~), Psychological Horror(2024-06-17~), Platformer(2024-01-09~). 이들의 분포 지표는 해당 범위 코호트 기준이다. 층화 표본도 같은 범위에서 뽑으므로 **Puzzle 표본은 최근 1년 코호트(미성숙 다수)** 이며 Roguelike·Management·Psychological Horror 표본은 약 2년 범위다.
- total_count 대비 수집: 상한에 안 걸린 질의는 목록에 2023년 이전 일부(마지막 페이지)가 섞여 있다(표에서는 2023-01-01 이후만 사용). 질의별 total_count, 수집 건수, 가장 오래된 날짜는 `meta_lists.json`.
- 층화 표본(시드 42, 장르 질의별 `sample_<slug>.csv`): 리뷰 ≥1,000 최대 30, 100~999 최대 30, 100 미만 40. **모집단 비례가 아니므로 층별로 보고**하고, 모집단 가중 합산은 참고용. 15개 장르 모두 층 30/30/40 확보(stage3.log).
- 표 E: P10~P50 리뷰 구간 유료 게임 30건(시드 42). **여러 장르에서 P10=P50=0이어서 "리뷰 0건" 게임에서 뽑힘**(stage3.log의 P10/P50 참조).
- 사양 대비 변경: 층화 표본의 개발사·퍼블리셔는 Steam appdetails 대신 **SteamSpy appdetails의 developer/publisher**로 대체(호출 절반으로 감소, 같은 필드). Steam appdetails는 사례 G 15건과 검수 10건에만 사용.
- 시범 표본 파일은 `pilot/`으로 이동(대체됨). `pilot-report.md`의 표본 정의는 이 보고서로 **대체됨**.

## 5. 인디 후보 규칙 (정의와 한계)
- 비인디: 개발사 또는 퍼블리셔 이름이 `major_publishers.json`의 `major`(AAA·플랫폼·대기업 약 42개 이름, 부분 문자열 일치)에 포함.
- 중견 인디 퍼블리셔: 퍼블리셔가 `mid_indie_publisher` 목록(Annapurna, Devolver Digital, Team17, tinyBuild, Raw Fury, Humble, 505, Hooded Horse 등)에 포함. 인디 후보에는 포함하되 별도 열.
- 자체 배급: 개발사 = 퍼블리셔(공백·기호 무시 비교) 또는 퍼블리셔 공란.
- 외부 퍼블리셔(대형 아님): 나머지.
- 한계 [사실/의견]: 목록은 내가 임의로 정한 것이며 완전하지 않다. 부분 문자열 일치라 오분류 가능(예: 이름이 짧은 퍼블리셔). 개발사 규모(인원)는 확인 불가. 자회사·레이블 관계는 반영하지 못한다. "인디 후보"는 참고 라벨이다.

## 6. 데이터 품질·검수 (사실)
| 항목 | 결과 |
|---|---|
| 목록 vs appdetails 임의 10건 (서로 다른 목록에서 추출) | 출시일·타입·정가 **불일치 0/10** (`check_list_vs_appdetails.csv`) |
| 사례 G 15건 | 15건 모두 이름 정확 일치 1건으로 확정. 동명 게임 가능성은 개발사·퍼블리셔를 표에서 확인해야 함. 일부는 출시일이 2022년 이전(Dungeons of Edera: Jun 16, 2022) 또는 수집일 이후/직전(Deep Pixel Melancholy: Jan 19, 2027, 리뷰 0) |
| 리뷰 수 | 스토어 목록 표기 값(전 언어 합). 0건은 긍정%가 없음. SteamSpy의 긍정+부정과는 다를 수 있음 |
| 정가 | 수집 시점의 할인 전 가격. 초기 출시가 아님. USD |
| 태그 | 목록은 현재 태그 상태 기준. 상위 7개 태그만 보유. 소급 부여를 직접 측정하려면 4주 후 재수집이 필요(미수행) |
| 소유자 | SteamSpy 구간 [외부 추정]. 최저 구간 `0 .. 20,000`이 층 `100 미만`에서 대부분 |
| 삭제된 게임 | Valve가 삭제한 게임은 빠질 수 있음(생존 편향 가능) |
| 사례 G의 SteamSpy 태그 | 일부 게임은 비어 있음(데이터 없음) |

## 7. 덱빌딩 급증 검증 결과 (사실, 해석 없음) — 상세 `deckbuilding_verification.md`
- 검증 1 (태그 위치): 연도별로 Deckbuilding이 상위 7개 중 몇 번째인지 분포는 2023~2026에 큰 차이 없이 비슷하다(상위 7 밖 약 48~53% 등). 표 참조.
- 검증 2 (대조): 경계탐색 건수 2025→2026: Deckbuilding 664→1,613, Roguelike Deckbuilder 225→666, Platformer 1,938→2,271, Metroidvania 289→319. 다른 대형 태그도 2026 증가폭이 큼(예: Simulation 4,439→9,509, Management 1,452→3,636). 2026은 연중(수집일까지).
- 검증 3 (리뷰·가격): 2026 출시작의 리뷰 중앙값 0, 리뷰<10 비율 61.7%(2025는 40.5%). 정가 중앙값은 $8로 연도 불변, $5 미만 비율은 2023 42%→2026 34%.
- 검증 4(4주 후 재수집): 미수행. 검증 5(외부 교차): 기획자 몫.
- 결론 표현 보류: 태그 소급 부여 여부는 이 자료만으로 결정하지 않는다.

## 8. 재실행 방법
`README.md` 참조. 요약: `cd scripts; python3 stage1_lists.py; python3 stage2_boundaries.py; python3 stage3_samples.py; python3 stage4_cases_checks.py; python3 aggregate_full.py`. 응답은 `raw/`에 캐시(약 340MB, .gitignore 제외, 삭제 후 재수집 가능). 전체 재수집 약 90분. 같은 날 재실행하면 캐시로 동일 결과가 재현된다.

## 9. 저장소 용량 (사실)
- `raw/` 제외 약 14MB(목록 CSV 약 12MB). 대표 결정(D-004: CSV 커밋)의 예상 8~10MB를 약간 초과.

## 10. 기획자 확인 질문
1. Clicker·Factory Building·Survivors-like 태그가 없어 Idler/Incremental, Automation, Bullet Heaven으로 대체했다. 괜찮은가?
2. 상한 도달 장르(Roguelike, Management, Puzzle, Psychological Horror 등)는 최근 1~2년 코호트 지표만 비교 가능하다. 연도 추세는 경계탐색 건수만 쓴다. 이 범위로 충분한가, 상한을 늘려 더 수집할까(호출 증가)?
3. 인디 후보 규칙과 퍼블리셔 목록을 검토해 수정할 부분이 있는가?
4. 표 E가 리뷰 0건 게임 위주인 장르에서는 층(리뷰 1 이상) 별도 표본이 더 필요한가?

---

## 11. 정정 주석 (2026-12-18, technical-lead, 기존 문장은 변경하지 않음)

- 4장 "표 E ... 여러 장르에서 P10=P50=0이어서 '리뷰 0건' 게임에서 뽑힘"의 정확한 의미는 **리뷰 표기 0건 = 리뷰 0~9건**이다. 스토어 검색 결과가 리뷰 10건 미만 게임의 리뷰 요약을 제공하지 않아 파서가 0으로 기록했다 [사실: 목록 54,672건 중 1~9건 0개, `additional-tables.md` 0장].
- 6장 데이터 품질 표의 "리뷰 수: 0건은 긍정%가 없음"은 "리뷰 10건 미만은 긍정%가 없음"으로 정정한다.
- `tables_full.md` 표 B의 `리뷰≥1` 열은 `≥10`과 같고(열 이름 오류), `≥1건만의 중앙값`은 "10건 이상 표기된 게임만의 중앙값"이다. 상세 표는 `tables_full.md` 말미의 정정 주석 참조.
- 1장 요약의 호출 수(약 4,450회, 사양 추정의 1.8배)와 별개로, 이후 추가 집계(`additional-tables.md`)는 외부 호출 0회로 수행했다.
