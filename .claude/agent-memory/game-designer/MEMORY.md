# MEMORY — 게임 기획자 (Employee 002)

> 이 파일은 `game-designer` 에이전트의 지속 메모리 색인이다. 200줄 이내로 유지한다.
> 긴 내용은 이 폴더의 주제별 파일로 분리하고 아래에 링크한다.
> 비밀정보를 적지 않는다. 회사 결정의 공식 근거는 `company/decisions.md`다.

## 회사 현황 (마지막 확인: 2026-12-18)
- 회사 운영 기반 구축 완료, 직원 2명(technical-lead, game-designer) 등록.
- 미확정: 회사명, 장르, 엔진, 플랫폼, 출시 일정, 수익 모델 (Q-001~006). 임의로 확정하지 않는다.
- 게임 기획·개발은 아직 시작하지 않음. 대표 지시 전 착수 금지.

## 대표 선호 및 피드백
- (`company/ceo-feedback.md` 비어 있음 / 2026-12-18 확인)
- 대표는 본업 병행 1인. 시간이 가장 큰 병목. RPG·세계관·스토리 선호하나 조사 결과를 기울이지 말라는 명시 지시(지시서 2장). 대표 관심사는 Phase 3 가중치 10%로만.
- 결정 이력: D-003(조사 계획 승인, 호스트 (가) 허용), D-004(CSV 커밋, Reddit 미사용).

## 진행 중인 작업 맥락 — Project 001 (시장조사)
- **Project 001 완료(2026-12-18), 00·05·06 v1.1 "최종(대표 보고용)", 검토 흐름 종료.** 대표 결정 12개 대기(00 요약 7장). 결과·교훈: [p001-phase3-results.md](p001-phase3-results.md).
- 참고 TOP 3 = G / F / B(횟수 G8 F7 B5 C2 A1 D1, 합산 6개가 0.27점 안, 확정 아님). **G 1위는 제작 축 40% 한정(35%면 F 1위), F는 모든 시험 조건 1~2위.** 잔존 이견은 U1(A-lite 실현 2.0 vs 2.5) 하나, 선택지 a/b/c. 최종 장르·콘셉트·엔진·플랫폼 미확정.
- 다음 단계 후보(대표 결정 후): 대표 직접 플레이 → 후보 2개 → 콘셉트 카드(재미 가설 X→Y→Z) + 2주 기술 스파이크(개발팀장). 외부 호출은 R4-b 90호출 우선, R3-b는 약관 미확인이라 단계 0만.
- 추가 집계 R1~R8 수령 완료(additional-tables.md). 4주 후 재수집(R3, 2027-01-15 이후)·AI 공개 필드(R3-b)·R5 203건 보강은 미수행(대표 승인 대기). "2026 급증 = 실제 vs 소급"은 결론 보류.
- 상세 데이터 해석 교훈: [p001-data-lessons.md](p001-data-lessons.md). 도구 제약: [research-tools-p001.md](research-tools-p001.md). 제1회 운영 회의: [meeting-01-first-ops.md](meeting-01-first-ops.md).

- **v2 모바일(D-006, 2026-12-18)**: 조사 기준이 모바일로 변경, Steam 00~08은 참고본(수정 금지), 산출물 m00~m07. 계획 **v1.0(개발팀장 확인 반영, 대표 승인 대기, 결정 11개, 의견 차이 12장)** = `research-plan-mobile.md`. 차트 호스트는 rss.marketingtools.apple.com, 호출 상한 2,000, Google Play 자동수집 기본 제외, 약관 전부 미확인. (이전 표기: v0.9), 도구 점검 = `research/tool-check-mobile-game-designer.md`. 개발팀장 접근 확인 대기 → v1.0 확정 → 대표 승인(결정 8개, 계획 10장). 차단: itunes/apps.apple/play.google/support.google/appmagic/sensortower/mobileindex/pocketgamer/mobilegamer/kocca/gamedevreports.substack. 가능: developer.apple.com, WebSearch. 모바일 교훈: 다운로드·매출은 업체 추정뿐(Sensor Tower vs AppMagic 2025 방향 충돌) → 병기, 평점 수는 대리지표.

- **D-007(2026-12-20) 모바일 계획 v1.0 승인 + 결정 11건 추천대로**: 3개국(US·KR·JP), Android 정량 없음, 호스트 7곳(itunes, rss.marketingtools, play, sensortower, appmagic, kocca, support.google), 호출 상한 2,000, 수익 모델 3개, 모바일 단독, 후보 17→6~8.
- **단계 1 완료(2026-12-20)**: 산출물 `research/mobile-stage1-{store-policy,market-overview,framework}.md`, 로그 `work-logs/game-designer/2026-12-20-mobile-stage1.md`. **7개 호스트는 이 세션에서 전부 차단(ENOTFOUND)**이었고 developer.apple.com·developer.android.com만 열림. 업체 수치는 전부 [미검증 2차]. 장르 17개 키워드 규칙·검수 기준(정밀도 80%)은 framework 3장, 개발팀장 단계 2 소량 검증 후 수정 예정. 13 하이브리드 캐주얼은 정량 분류 불가(서술 전용). 상세: [mobile-stage1-notes.md](mobile-stage1-notes.md).

## 교훈 / 반복하지 말 것
- 공식 페이지가 열리면 검색 요약보다 원문 우선(루트박스 등급 9+ vs 요약 16+ 사례). 검색 질의에 미확인 수치를 넣지 않는다.
- 대표 시간은 "입력값"만이 아니라 **승인 게이트 설계 항목**이다.
- 후보 선정 기준에 발견 가능성(타깃·도달)을 넣는다. 만드는 쪽 제약만 보지 않는다.
- 엔진 평가에서 개발 편의가 플레이 경험을 이기지 않도록 콘셉트 적합도를 탈락 게이트로 둔다.
- 대표 1인 플레이테스트는 재미 합격 근거로 약하다. 외부 인원은 대표 승인 필요.
- **표의 0이 무엇을 뜻하는지 먼저 점검한다**: Steam 스토어 검색의 리뷰 수는 10건 미만을 0으로 표시(≥1 비율 = ≥10 비율로 확인).
- 장르 점수를 하나로 합성하지 말고 축을 분리해 보여준다. 장르 간 ≥100 비율 비교는 코호트 기간(L2)·태그 폭(L3)에 먼저 주의.
- 충돌하는 외부 수치는 합치지 않고 병기. 리뷰×계수 시나리오(20/30/60)로 신뢰도를 교차 점검.
- 설계 결론은 근거 수준을 표기: Reddit·리뷰 본문 없이 쓴 03 문서는 전부 [가설].
- 주관 점수는 루브릭(하위 지표)부터 만들고 계산한다. 0.125점 미만 차이는 동점. 한 묶음(제작 축 40%)이 순위를 지배하면 축을 분리해 보여준다.
- 같은 연령 비교는 R1 2026H1 열. 집계 표의 후보 매핑은 상위 게임 이름을 직접 읽어 검증한다(비타깃 혼입 발견).
- 대표 선호 축은 중립화 시나리오를 병기해 왜곡 없음을 증명한다. 소형 RPG 같은 선호 겹침 시나리오는 조건부로만 제시한다.
- Bash가 없으므로 손계산 점수는 개발팀장 재검산을 요청한다.
- 상대 표현("한 단계")은 단위를 먼저 확인한다(T5 불일치 사례). 가중치 재정규화 민감도는 관심사 등 다른 항목의 실효 가중도 키운다. 상대가 말하지 않은 추천은 "표명 없음"으로 쓴다.

## 주제별 메모 파일
- [meeting-01-first-ops.md](meeting-01-first-ops.md) — 제1회 운영 회의 합의/쟁점 요약
- [research-tools-p001.md](research-tools-p001.md) — 조사 도구 제약, 조사 계획 맥락
- [p001-data-lessons.md](p001-data-lessons.md) — Project 001 수집 데이터 해석 교훈, 핵심 수치 위치
- [p001-phase3-results.md](p001-phase3-results.md) — Phase 3 평가 결과, 방법 교훈, 미합의, 대표 결정 대기
