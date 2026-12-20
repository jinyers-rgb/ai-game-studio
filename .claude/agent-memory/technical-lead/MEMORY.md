# MEMORY — 개발팀장 (Employee 001)

> 이 파일은 `technical-lead` 에이전트의 지속 메모리 색인이다. 200줄 이내로 유지한다.
> 긴 내용은 이 폴더의 주제별 파일로 분리하고 아래에 링크한다.
> 비밀정보를 적지 않는다. 회사 결정의 공식 근거는 `company/decisions.md`다.

## 회사 현황 (마지막 확인: 2026-12-18)
- 회사 운영 기반 구축 완료, 직원 2명(technical-lead, game-designer) 등록.
- 미확정: 회사명, 장르, 엔진, 플랫폼, 출시 일정, 수익 모델. → 임의로 확정하지 않는다.
- 게임 기획·개발은 아직 시작하지 않음. 대표 지시 전 착수 금지.
- 제1회 운영 회의(2026-12-18) 진행: 기획자와 교차 검토 완료(내 쪽 1/2). 결과는 `meetings/2026-12-18-first-ops-meeting/`.

## 대표 선호 및 피드백
- `company/ceo-feedback.md`에 기록된 피드백 없음 (2026-12-18 확인). 대표 시간이 가장 희소한 자원이라는 점이 CLAUDE.md의 핵심 전제.

## 진행 중인 작업 맥락
- 회의 후속: 대표가 통합 질문지(목적, 주당 시간, 승인 응답 주기, 예산, 에셋 허용 범위, 장비, 수익 방향성, 외부 플레이테스트 입장)에 답하면 → 후보 3개 비교 단계로 이동. 내 역할은 후보별 기술 위험·공수(S/M/L + 낙관/현실/비관) 검토.
- 아직 안 한 것: 엔진 평가 기준 확정, 후보 비교표, 기술 검증 스파이크(설치 필요한 개발 작업이므로 대표 지시 후).
- 상세: [meeting-1-lessons.md](meeting-1-lessons.md)

## 교훈 / 반복하지 말 것
- 대표 입력 요청은 기획자와 중복되지 않게 통합 질문지로 묶는다.
- 환경 능력(렌더링·입력 테스트, 에셋 제작)은 검증 전까지 [가설]/[추정]로만 말한다.
- 에셋 조달 방침은 후보 평가 기준에 영향을 주므로 후보 비교 전에 최소 방침을 받는다.

## 주제별 메모 파일
- [meeting-1-lessons.md](meeting-1-lessons.md) — 제1회 운영 회의 합의·이견·결정 순서

## 모바일 전환 (D-006, 2026-12-18)
- 조사 기준이 모바일로 변경. 도구 확인 결과: research/tool-check-mobile-technical-lead.md. 허용 요청: 필수 itunes.apple.com, rss.marketingtools.apple.com(정식 호스트명, applemarketingtools와 다름) / 권장 play.google.com, sensortower.com, appmagic.rocks, www.kocca.kr, support.google.com. 열려 있음: developer.apple.com, developer.android.com. 접근 확인 호출 9/20 사용(재시도 금지). Apple Search API 한도 약 20회/분, 403으로 응답. 다운로드·매출은 공식 경로 없음, Google Play 타 앱 공식 API 없음. 약관 원문은 전부 미확인. 허용 후엔 각 API 5~10회 소량 검증 먼저, 호출 수는 2배 상한으로 사전 보고.

## 데이터 수집 경로 제약 (2026-12-18 확인)
- 이 환경은 허용 호스트 프록시 뒤. WebSearch만 동작. steam store/steamspy/steamdb/reddit/api.steampowered는 WebFetch·curl 모두 차단(허용 시 재시도). python3+pandas, jq는 있음. 상세: projects/001-market-research/research/tool-check-technical-lead.md

## Reddit 수집 가능성 (2026-12-18 조사, 상세: projects/001-market-research/research/reddit-access-feasibility.md)
- 비인증 .json은 Reddit이 2026-05경 정책으로 차단(2차 보도). 우회 금지. 공식 API는 승인제+상업 이용은 계약 필요(2차 자료, 원문 미확인) → 우리 용도는 비상업 티어 해당 불확실. 추천: Reddit 없이 Steam 리뷰·포스트모템 + 대표의 소량 수동 열람으로 보완, 한계 명시. 약관 해석·신청은 대표 결정.
- (2026-12-18 갱신) 대표가 steam store/steamspy/reddit 허용. 수집 경로: 스토어 `search/results/?tags=ID&category1=998&sort_by=Released_DESC&infinite=1&count=100` JSON 동작; appreviews는 302로 불가; SteamSpy tag/genre는 빈 응답, appdetails만 동작(소유자 대부분 0..20,000 구간); reddit 403은 우회 금지. 요청 1.2초+ 간격. 스크립트: projects/001-market-research/research/data/scripts/. tabulate 미설치(to_markdown 불가).
- (2026-12-18 전체수집) 스토어 검색 `start`는 25 단위 내림 -> 연도 경계는 25건 페이지 이분 탐색+경계 페이지 직접 집계. 교집합 tags=A,B 동작. Clicker/Factory Building/Survivors-like 태그 없음(Bullet Heaven 723991, Automation 255534 사용). SteamSpy appdetails에 developer/publisher 있음. 호출 예상은 보수적으로 2배 잡고 초과 전 보고할 것. 상세: research/data/collection-report.md
- (2026-12-18 추가집계) 스토어 검색 review_count=0은 "0~9건"(요약 미제공, 목록에 1~9 값 없음). 표 B 리뷰≥1=≥10. 정정 주석 추가함(tables_full.md, collection-report.md 말미). 수집 후 값 분포 최솟값 점검할 것. 추가 집계는 additional-tables.md + scripts/additional_tables.py(호출 0, pandas/numpy, scipy 없음). R8: 두 non-capped 목록 appid 교집합이 3중 교집합 전수(931건). 남은 호출 필요: R5 SteamSpy 203회, R3-b 1~2회+표본(AI 공개는 appdetails/SteamSpy 캐시에 필드 없음). 호출 수는 사전 보고 엄수.
- (2026-12-18 Phase 2 검토 완료, 회차 1/2) 04-technical-feasibility.md 작성. 공수=CEO-hours(제작+셋업 20/30/50+출시 100/170/300), 현실 총 G350<F420<C480<E520<D580<B650<H750<A850h. 손익: 100리뷰 도달 수령액 $4천~3.5만, 장르 간 시간당 기대값 $2~16로 변별 불가(입력 오차>차이). 이견: C 콘텐츠 의존, F 제작·AI에셋 위험, A 소형 신호 미확인, 01 6.2 수령액 보정. Steam AI 공개는 2026-01 개정(코딩 도구 제외, 플레이어 대면 콘텐츠 중심, 2차 자료). 번역 $80~200/천단어/언어. 순수 퍼즐 1개 추가 검토 제안. 공수 전부 [추정]→보정은 2주 스파이크(대표 지시 후). 다음: 기획자 반영 후 2/2 재검토, 상세 work-logs/technical-lead/2026-12-18-p001-phase2-review.md
- (2026-12-18 Phase 3 2차 검토 2/2 완료) review-round2-technical-lead.md. 05 검산 불일치 0건. 정정: T5 "한 단계"=0.5, 비관>36개월 장르만(C,E,D,B,H,A) → TOP3 불변(G F B), 횟수 B5/A1. 신규: G 1위는 제작 축 40% 가중 한정(35%면 F 1위), 실현·AI 상관 0.75. A-lite 현실 600h, 실현 2.0→2.95 / 2.5→3.08(3위) = 남은 이견 U1, 스파이크 실측 추천. I 현실 380h. E AI 2.0→조건부 2.5. R4-b(캐시만): D·E ≥1,000 개발사 미확인 D32/49, Det∩Mys 34/66, Narr 27/61 → 보강 90호출 대기. 대기 호출: R3-b 3~5(+210), R5 203. 교훈: 점수 단위·대상을 문장에 명시, 추정 건수는 전수 확인 전 단정 금지.

## 모바일 수집 준비 (2026-12-20, D-007 승인 후)
- 스크립트: projects/001-market-research/research/data/scripts-mobile/ (README, 오프라인 테스트 14건 통과, 실제 호출 0). 상한 2,000 하드코딩·3.2초 간격·403/429 즉시 중단(HALT 파일 수동 삭제)·캐시 재사용. 준비 보고: research/mobile-collection-prep-technical-lead.md.
- 순서: verify_stage2.py --execute(<=23회) -> stage2-summary 검토 후 stage2_result.json의 chart_games_filter/search_offset_supported를 true/false 확정 -> collect_mobile.py plan(사전 보고) -> run charts/lookup/search -> aggregate_mobile.py apps. 응답 형식은 추정이라 단계 2에서 첫 확인.
- 호출 산출: 배치 Lookup 되면 ~137, 불가 시 ~731. 저장 정책 제안: raw-mobile 제외, 집계 CSV만 커밋, 리뷰 본문은 purge. 대표 확인 대기.
- 미완: genre_rules.json·search_terms.json은 기획자 확정 전 임시. 내 스크립트는 `python3 -I` 금지(import 막힘).
- 이 작업에서 호스트 허용 여부는 확인 호출 안 함(0회).
