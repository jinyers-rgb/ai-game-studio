# Project 001 v2(모바일) 도구 점검 — 게임 기획자 (game-designer)

- 확인 일시: 2026-12-18
- 범위: WebSearch / WebFetch 실제 호출 결과만 기록. 시장 분석·장르 추천 없음. 차단 호스트를 우회하려 하지 않았다.
- 버전/상태: v1.0 / 점검 결과 (계획 수립 전). 개발팀장 점검(`tool-check-mobile-technical-lead.md`)은 아직 수령 전.

## 결과 표

| 도구 | 시도 내용 | 결과 | 오류·제약 | 본 조사 활용 가능성 |
|---|---|---|---|---|
| WebSearch | 모바일 게임 시장 2025 다운로드·매출·장르 (Sensor Tower/AppMagic) | 성공 | 링크 약 17건 + 요약. 원문 리포트는 유료·등록벽이라 2차 보도 요약 수준 | 높음(출처 발굴, 2차 수치). 수치는 [미검증] |
| WebFetch | developer.apple.com/app-store/small-business-program/ | 성공 | 본문 요약 수신 | 높음(정책·수수료 공식 확인) |
| WebFetch | gamedevreports.substack.com (AppMagic 리포트 요약글) | 실패 | `ENOTFOUND` (세션 허용 목록 밖) | 현재 불가. 검색 요약 경유만 가능 |
| WebSearch | Google Play 수수료 15%, 개발자 등록비, 신규 개인 계정 비공개 테스트 요건 | 성공 | support.google.com 링크와 요약 반환. 페이지 직접 열람은 차단 | 높음(요약 경유). 최종 확인은 원문 필요 |
| WebSearch | 2025 대한민국 게임백서 모바일 시장 규모 | 성공 | 전체 시장 수치만 확인. **모바일 부문 세부 수치는 검색에서 미확인** | 중간(원문 kocca.kr 필요) |
| WebSearch | 1인 모바일 개발자 포스트모템·수익 | 성공(품질 낮음) | 오래된 글·Steam 사례·벤더 게시 사례 혼재. 모바일 2025 정리본은 없음 | 낮음~중간. 사례는 개별 확인 필요 |

## 확인된 사실

- [사실] WebSearch는 2026-12-18 정상. 2026년 발행 자료(Sensor Tower State of Gaming 2026, AppMagic Mobile Market Landscape 2026 요약 등)를 반환했다.
- [사실] WebFetch는 developer.apple.com만 성공, 시험한 gamedevreports.substack.com은 ENOTFOUND. 앞선 Main Claude 확인대로 itunes/apps.apple.com/play.google.com/support.google.com 등은 차단 상태이며 나는 재시도·우회하지 않았다.
- [사실, 2차 요약, 미검증] 검색 요약이 전한 값: 2025 모바일 게임 IAP 매출 약 $82B(Sensor Tower), 성장 약 1%(AppMagic은 0.2%); 다운로드 추세는 두 업체의 방향이 다르다(Sensor Tower −7%, AppMagic +4.6%). 전략 장르가 성장 1위, 소트 퍼즐 +116%(AppMagic). 출처: pocketgamer.biz, outlookindia 등(조회 2026-12-18). **업체 간 수치 충돌 → 단일 값으로 쓰지 않고 병기해야 한다.**
- [사실] developer.apple.com: Small Business Program은 전년 정산금(proceeds) $1M 이하 개발자에게 유료 앱·인앱 수수료 15% 적용(조회 2026-12-18).
- [사실, 2차 요약] Google Play 15% 구간은 연 첫 $1M(등록 필요), 등록비 $25 1회, 2023-11-13 이후 개인 계정은 12명 테스터 14일 비공개 테스트 후 프로덕션 신청 가능(Google Help Center 요약 경유; 원문 미열람).

## 해석과 제약

- [추정] 본 조사의 1차 데이터(스토어 평점 수, 장르 목록, 차트)는 호스트 허용 없이는 불가. 허용 시 개발팀장 Bash 수집이 주 경로이며, 기획자의 WebFetch는 허용된 공식 문서·정책 페이지 열람과 산업 리포트 요약 확인용이다.
- [의견] Google Play는 다른 앱 데이터의 공식 API가 없으므로 약관 허용 범위를 개발팀장이 확인하기 전까지 수집하지 않는다(계획 3장).
- 주의: 이번 점검에서 이메일 등록·유료 가입은 하지 않았다.

## 개발팀장에게 확인 요청
- 위 차단 호스트의 Bash/curl 접근 여부, iTunes Search/Lookup API·RSS의 약관과 호출 한도, Google Play 페이지 수집의 약관 허용 여부(아래 계획 3-3 표).

## 대표 결정이 필요한 사항
- 호스트 허용 범위와 조사 계획 승인은 `research-plan-mobile.md` 10장 참고.
