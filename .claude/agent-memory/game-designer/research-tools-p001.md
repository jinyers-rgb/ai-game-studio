# 조사 도구 제약과 Project 001 맥락 (2026-12-18)

- WebSearch: 정상. 요약과 링크 반환, 최신 자료 포함. 일부 분석은 유료벽(GameDiscoverCo).
- WebFetch: store.steampowered.com, steamdb.info, steamspy.com, vginsights.com, howtomarketagame.com, newsletter.gamediscover.co 모두 ENOTFOUND(세션 허용 도메인 밖). old.reddit.com은 도구 차단. 개발팀장 Bash curl도 프록시 403.
- 교훈: 호스트 접근은 허용 목록 문제. 한 호스트가 DNS 실패하면 나머지 점검을 늘리지 말 것. 검색 스니펫 수치는 원문 검증 전까지 [미검증].
- 도구가 없으면 "시장조사 완료"로 보고하지 않고 "예비 조사"로 낮춘다(지시서 7장).
- Project 001: 조사 계획 `projects/001-market-research/research-plan.md` v1.0 대표 승인 대기. 허용 요청 우선순위: store.steampowered.com > steamspy.com > reddit > howtomarketagame/gamediscover > steamdb. 개발팀장이 Bash/pandas로 수집 가능(Main Claude 중계).
- Phase 1a 교훈: 출시 수는 출처별로 크게 다름(2025: 12.7K~20.4K) → 범위로 기록. 중앙 매출은 $249~$347(Gamalytic 계열 추정, 2차 인용)로 평균과 격차 큼. 검색 요약에서 같은 사례의 수치가 충돌하기도 함. 사례는 기사화 편향이 있어 저성과는 원자료 무작위 표본으로 보강해야 함. 공백 장르: 내러티브, 비주얼 노벨, 서바이버라이크, 공포, 팩토리.
- 시범 수집 교훈: 장르 중앙 리뷰 수가 0인 경우가 많아 ≥100 비율·P90을 1차 지표로. SteamSpy 소유자 표본의 약 90%가 0~20K 구간이라 매출 환산은 부적합. 태그 기반 연도 추세는 소급 태그 부여 가능성이 있어 검증 전 해석 금지. 리뷰 본문 없이 4-3은 정량 대리지표+WebSearch 정성으로 하고 모두 [가설] 등급. 요구 전 엔드포인트 가능 여부를 먼저 확인할 것.
- 장르 후보 15개(필수 10 + 서바이버라이크, 코지 시뮬, 타워디펜스·오토배틀러, 심리 공포, 자동화 하이브리드). 장르 추천 아직 없음.
