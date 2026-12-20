# 업무 기록: Project 001 v2(모바일) 단계 1 — 허용 전 진행 가능 작업

- 일자: 2026-12-20
- 작성자: game-designer
- 지시자: 대표 (Main Claude 경유)
- 관련 프로젝트/문서: `projects/001-market-research/research-plan-mobile.md` v1.0 8장, D-007
- 검토 단계: 초안 (단계 1 산출물, 검토 회차 해당 없음)

## 1. 업무 목표
계획 8장 단계 1: 스토어 정책 정리, 시장 개요, 업체 수치 비교표, Steam 비교 틀, 장르 17개 정의·키워드 규칙, 루브릭 구간표 틀. 7개 호스트 열람 결과 기록.

## 2. 수행 내용 및 결과
- 산출물
  - `projects/001-market-research/research/mobile-stage1-store-policy.md`
  - `projects/001-market-research/research/mobile-stage1-market-overview.md`
  - `projects/001-market-research/research/mobile-stage1-framework.md`
- **7개 호스트 열람 결과(2026-12-20, 호스트당 WebFetch 1회)**: itunes.apple.com, rss.marketingtools.apple.com, play.google.com, sensortower.com, appmagic.rocks, www.kocca.kr, support.google.com **전부 차단**(DNS 해석 실패 ENOTFOUND). 재시도·우회 없음. 참고로 developer.apple.com·developer.android.com은 열림, android-developers.googleblog.com은 차단.
- 사용량: WebSearch 22회, WebFetch 15회(호스트 시도 7 + 정책 문서 8, 이 중 실패 2: googleblog 차단, developer.android.com/distribute/play-policy 404).

## 3. 의사결정과 근거
| 결정 | 근거 | 성격 |
|---|---|---|
| 업체 수치는 전부 [미검증: 원문 미열람]으로 표기하고 병기 | sensortower·appmagic 차단, 검색 요약만 확보 | [사실] |
| 계획 v1.0의 Google 수수료 "15%"를 구 구조로 정정 표기(신규 서비스 10% + 결제 5%, 2026-06-30 미국·EEA·영국부터) | Android Developers Blog 검색 요약. 도움말은 나머지 지역에 15% 유지 서술. 한국 시점 미확인 | [2차] |
| Apple 루트박스 연령 등급은 도움말 표 원문(9+, 호주 16+)을 채택, 검색 요약의 16+는 기각 | 원문 직접 열람이 검색 요약보다 우선 | [사실] |
| Apple "AI 생성물 공개" 규정이 2.1에 있다는 블로그 주장은 반증 | 지침 2.1 본문에 해당 문구 없음 | [사실] |
| 장르 13(하이브리드 캐주얼)은 키워드 분류 불가, 서술 전용 | 설계·사업 속성이라 이름·설명 키워드로 안정 분류 불가 | [의견] |
| 장르 분류: 주 장르(우선순위)와 태그 포함 두 기준 병기, 정밀도 80% 기준, 340건 수동 검수 | Steam 교훈(태그 폭, 표 수치 점검), 호출 없이 CSV로 가능 | [의견] |
| 루브릭 경계는 전체 풀 분포에서 장르 열람 전 고정 | 특정 장르 맞춤 경계 방지 | [의견] |
| "Sensor Tower 전략 20.2B, 퍼즐 14.4B" 미사용 | 확인 불가 | [사실] |

## 4. 검증
- 실제로 확인한 것: developer.apple.com SBP 15%·100만 달러 기준, 심사 지침(2.1, 2.3, 3.1.1, 3.2.2, 4.2, 4.3, 5.1.1, 5.1.2, 5.3, 1.2, 1.3), 연령 등급 표(루트박스 9+), developer.android.com 목표 API(API 36, 2026-08-31).
- 확인하지 못한 것과 이유: Google Play 정책 전부(support.google.com 차단), 업체 리포트 원문 전부(차단), 한국 백서 모바일 비중(차단), 한국 등급분류 최신 절차(grac.or.kr 미허용), Apple 표준율 숫자(열람 페이지에 없음), Google 한국·일본 수수료 적용 시점.

## 5. 실패·폐기한 시도와 교훈
- 7개 호스트가 허용 전이라 열람 목적의 WebFetch 7회가 전부 실패. 허용 여부는 호스트 1회 시도로 충분했고 이후 시도를 늘리지 않았다.
- 검색 질의에 확인되지 않은 숫자(20.2B 등)를 넣으면 검색 결과가 확인해 주지 않는데도 사실처럼 보일 위험이 있어, 이후 질의에는 미확인 수치를 넣지 않는다.
- 검색 요약 간 충돌(루트박스 16+ vs 9+)은 원문 확인이 해결했다. 공식 페이지가 열리는 항목은 요약보다 원문을 우선한다.

## 6. 이견·리스크
- 계획 v1.0의 Google 수수료 서술(15%)이 2026-06 이후 구 구조일 가능성이 높다. 수익성 시나리오 가정을 재확인해야 한다.
- 업체 간 다운로드 방향 충돌(−7% vs +4.6%), 신규 출시 수 집계 범위 불일치(140만 vs 19만)는 원문 확인 전까지 해소 불가.
- 방치형·서바이버라이크는 업체 리포트에 정량이 없어 단계 3 차트 데이터가 유일한 정량 근거.

## 7. 대표 승인/결정 요청 사항
- 새로운 결정 요청 없음. 아래는 정보 공유.
  - 호스트 7곳이 아직 열리지 않음. 환경 설정 반영 또는 세션 재시작 확인 필요.
  - Android 출시를 고려하면 개인 개발자 계정은 비공개 테스트 12명 14일 요건(2차 정보)이 있고 외부 테스터는 대표 승인 사항이다. 현재 결정 불필요, 플랫폼 결정 전에 알려 둘 사실.

## 8. 다음 할 일
- 허용 확인 후 개발팀장 단계 2(소량 검증): Lookup 필드·평점 수 0의 의미·Apple 하위 장르 이름·Search 결과 상한 확인 → 기획자가 장르 규칙 수정.
- 허용 후 기획자: AppMagic/Sensor Tower 원문 대조, support.google.com 정책 원문 확인(문서의 [2차]를 승격).
- Phase 1 m01~m03 작성은 단계 3 데이터 이후.

## 9. 메모리 반영 여부
- [x] 개인 메모리(`.claude/agent-memory/game-designer/MEMORY.md`) 갱신
