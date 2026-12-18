# Project 001 도구 점검 — 게임 기획자 (game-designer)

- 확인 일시: 2026-12-18
- 범위: WebSearch / WebFetch 실제 호출 결과만 기록. 시장 분석·장르 추천 없음.
- 버전/상태: v1.0 / 점검 결과 (조사 계획 수립 전)

## 결과 표

| 도구/출처 | 시도 내용 | 결과 | 오류·제약 | 본 조사 활용 가능성 |
|---|---|---|---|---|
| WebSearch | "Steam indie game releases by genre 2025" | 성공 | 요약문+링크 약 18건 반환. 장르별 완전표는 없음 | 높음(출처 탐색·2차 요약). 수치는 원문 확인 필요 |
| WebSearch | "GameDiscoverCo newsletter Steam genre sales 2025" | 성공 | 뉴스레터 URL 다수 반환. 요약은 "분석 본문 일부 유료(paywall)"라고 명시 | 높음(2차 인용 경로), 원문 직접 열람은 불가 |
| WebSearch | "SteamDB tags statistics" | 성공 | SteamDB 태그 페이지 링크는 나오나 내용은 미수신 | 중간(링크 발굴용) |
| WebFetch | store.steampowered.com/tag/browse/ | 실패 | `getaddrinfo ENOTFOUND store.steampowered.com` (세션 허용 도메인 밖) | 현재 불가 |
| WebFetch | Steam 리뷰 API (store.steampowered.com/appreviews/413150?json=1...) | 실패 | 동일한 ENOTFOUND (같은 호스트) | 현재 불가 |
| WebFetch | steamdb.info/tags/ | 실패 | ENOTFOUND steamdb.info | 현재 불가 |
| WebFetch | steamspy.com/genre/Indie | 실패 | ENOTFOUND steamspy.com | 현재 불가 |
| WebFetch | vginsights.com | 실패 | ENOTFOUND vginsights.com | 현재 불가 |
| WebFetch | newsletter.gamediscover.co | 실패 | ENOTFOUND newsletter.gamediscover.co | 현재 불가 (검색 요약 경유만 가능) |
| WebFetch | howtomarketagame.com | 실패 | ENOTFOUND howtomarketagame.com | 현재 불가 (검색 요약 경유만 가능) |
| WebFetch | old.reddit.com/r/gamedev/ | 실패 | "Claude Code is unable to fetch from old.reddit.com" (도구 차원 차단) | 불가. 검색 결과 경유 간접 접근만 가능 |

## 확인된 사실

- [사실] WebSearch는 2026-12-18 시점에 정상 작동하며 최신 자료를 반환했다. 결과에 2026-01-27자 howtomarketagame 글("what the hell happened in 2025"), GameDiscoverCo의 "Steam 2026 biz update" 글, "Best of 2025 revenue" 글이 포함됐다.
- [사실] WebFetch는 이번 세션에서 시도한 모든 호스트에서 실패했다. 오류는 DNS 해석 실패(ENOTFOUND)이며, 안내문은 해당 도메인이 세션 네트워크 허용 목록에 없다는 의미라고 설명한다. Reddit은 별도로 도구 차원에서 차단됐다.
- [사실] 검색 요약에 인용된 2차 수치(예: 2025년 Steam 출시 20,282개 중 리뷰 1,000개 이상 608개, 인디 매출 비중 25% 등)가 보였으나 원문을 열람해 검증하지 않았다. 본 조사에 쓰려면 원문 확인이 필요하며 지금은 [미검증]이다.
- [사실] 검색 요약이 GameDiscoverCo 장르 분석의 일부가 유료임을 언급했다.

## 해석과 제약

- [추정] WebFetch 실패 원인은 샌드박스 네트워크 허용 목록이며, 허용 도메인을 추가하면 접근이 풀릴 가능성이 높다. 해당 사이트가 봇을 차단하는지, 로그인 벽, JavaScript 렌더링 문제는 접속 자체가 안 되어 확인하지 못했다.
- [사실] 현재 상태에서는 Steam/SteamDB/SteamSpy/VG Insights 원본 데이터(장르별 출시 수, 리뷰 수 분포, 가격)를 직접 수집할 수 없다. 이 상태의 조사는 "검색 요약과 2차 인용 기반"이며, 실제 시장 데이터 조사를 완료했다고 보고할 수 없다.
- [의견] 가능한 경로: (A) 대표가 위 도메인을 세션 네트워크 허용 목록에 추가(우선순위: store.steampowered.com, steamdb.info, steamspy.com, howtomarketagame.com, newsletter.gamediscover.co, vginsights.com, reddit.com 접근 방식 별도 확인). (B) 허용이 어려우면 WebSearch 요약과 2차 인용만으로 "예비 조사"로 범위를 낮추고, 그 한계를 모든 산출물에 명시.

## 개발팀장에게 요청/확인할 것
- Bash/curl로 같은 도메인이 접근 가능한지(프록시 경유) 점검 결과 교차 확인. 접근 가능하면 Steam 공개 API(리뷰, appdetails)와 SteamSpy API 활용 가능성이 열린다.

## 대표 결정이 필요한 사항
- 위 도메인 네트워크 허용 여부(혹은 예비 조사로 축소 여부). 유료 구독(GameDiscoverCo, VG Insights 등)은 승인 없이 가입하지 않았다.
