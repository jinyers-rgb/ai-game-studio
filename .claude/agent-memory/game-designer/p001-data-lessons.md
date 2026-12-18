# Project 001 수집 데이터 해석 교훈 (2026-12-18)

## 데이터 위치
- 집계 표 `projects/001-market-research/research/data/tables_full.md`, 보고서 `collection-report.md`, 덱빌딩 검증, 사례 `table_G_cases.csv`, 저성과 `table_E_lowperf.csv`, 층화 표본 `sample_*.csv`.
- 산출 문서: 01 시장 분석(후보 선정 11장), 02 사례, 03 플레이어 니즈, 07 출처 v2.0. 업무 기록 `work-logs/game-designer/2026-12-18-p001-phase1-final.md`.

## 해석 규칙 (재사용)
1. 리뷰 0 = 10건 미만(스토어 검색 표기). 0~9 구분 불가. 표 E도 이 구간.
2. 장르 비교 1차 지표: 성숙 코호트 유료 ≥100 비율, P90, 상위 1%/5% 점유. 중앙값은 대부분 0이라 참고.
3. 코호트 불일치(L2): 상한 도달 질의(Roguelike, Roguelite, Management, Mystery, SR∩Adventure, Puzzle, Simulation, Psych Horror, Platformer)는 최근 1~2년만. 직접 비교 금지.
4. 태그 폭 효과(L3 [가설]): 좁은 교집합 태그가 ≥100 비율이 일관되게 높음(Platformer 10.2 vs Metroidvania 25.7).
5. SteamSpy 소유자는 신작에서 결측 수준(Megabonk 리뷰 59K인데 0..20K). 판매 비교에 쓰지 않음.
6. Automation 태그는 팩토리가 아니라 방치·경영 혼합(41.7%가 Idler 태그). Bullet Heaven 태그는 신생·부분집합.
7. 리뷰→판매 환산: 20/30/60 시나리오만(NB number 2020 설문 중앙 58, 2020 출시 중앙 38). 리뷰 100개 ≈ 2천~6천 장 ≈ 총매출 $1.4~4.2만(실현가 $7 가정), Steam 30% 차감 전.
8. 순/총 비율 사례: Tiny Terraces 64.8%.

## 핵심 관찰 (결론 아님)
- 롱테일: 상위 5%가 리뷰의 61~86%(대표 행), 중앙 게임은 거의 무반응.
- 2026 출시 수: Cozy 4.2배, Idler 3.0배, Automation 3.6배, Bullet Heaven 6.3배, Deckbuilding 2.4배. 대조 Platformer 1.17, Metroidvania 1.10. 외부: Steam 전체 +29~43%, 증가의 60~90%가 AI 공개 게임(Haro). RLDB 과거 연도 건수는 SPA 9월 스냅샷과 12월 수집이 거의 동일 → 소급 부여 근거 약함. 결론은 4주 후 재수집 전까지 보류.
- 덱빌딩 월별: 2026 증가의 약 40%가 10월 이후. STS2(2026-03 EA, 574K 동접)와 시간 순서 부합하나 Cozy·Idler는 설명 못함.
- 가격 천장: Idler/Incremental/Bullet Heaven $15+ 1~2%, RPG·내러티브·Metroidvania 19~25%.
- 사례: 성공 6건 중 최소 4건이 사전 노출 자산(스트리머·위시리스트·퍼블리셔) 보유. 사전 노출 계획을 Phase 3 보조 축으로 제안 예정.
- AI 공개 게임은 리뷰 수 약 53% 적고 긍정 중앙 84.6 vs 88.3 (단일 분석). Phase 2에서 AI 활용 계획과 함께 평가 요청.

## 제한 (기억)
- WebFetch 도메인 제한: store.steampowered.com, steampageanalyzer.com 등 ENOTFOUND. 외부 수치는 전부 [인용-미검증].
- Reddit 미사용(D-004). 리뷰 본문 불가.
- 개발팀장에게 요청한 집계 R1~R8 (01 문서 10장).
