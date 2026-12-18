# 도구·데이터 접근 확인 (모바일 기준) — 개발팀장 (technical-lead)

- 확인 일시: 2026-12-18 / 근거 지시서: `brief-v2-mobile.md` 7.2, 7.3, 9장
- 범위: 실제 수집 없음. 접근 확인용 호출 + WebSearch로 문서·약관·API 존재 여부 확인.
- 표기: [사실]=이번에 직접 확인(호출 결과 또는 검색 결과에 인용된 원문), [추정], [가설], [의견]. 검색 결과는 요약본이라 **약관 원문을 직접 읽은 것은 하나도 없다.** 따라서 "약관상 자동 수집 허용 여부"는 전부 "미확인"으로 둔다.

## 1. 네트워크 호출 사용량

| 구분 | 호출 | 결과 |
|---|---|---|
| Main Claude 선확인(재시도 안 함) | 12호스트 | developer.apple.com만 200, 나머지 11개 프록시 403 |
| 이번 신규 호스트 HEAD 1회씩 | 9회 (총 예산 20회 중) | developer.android.com **200**, 나머지 8개 403 |
| WebSearch | 12회 | 전부 동작 (호출 예산과 별개로 취급) |

신규 확인 호스트 결과 [사실, 2026-12-18 curl]
- 200: `developer.android.com`
- 403(차단): `rss.marketingtools.apple.com`, `www.grac.or.kr`, `www.deconstructoroffun.com`, `newsletter.gamediscover.co`, `www.adjust.com`, `info.liftoff.ai`, `www.appfigures.com`, `www.appsflyer.com`
- 주의: Main Claude가 시험한 `rss.applemarketingtools.com`과 이번에 시험한 `rss.marketingtools.apple.com`은 서로 다른 호스트명이다. 검색 결과에서 실제 피드 URL은 후자로 확인된다. 허용 요청은 후자를 기준으로 하되, 허용 후 막히면 전자도 요청한다 [추정].
- 프록시 안내에 따라 나머지 호스트는 더 찔러보지 않았다. 우회 시도 없음.

## 2. 출처별 접근 가능성 표

"약관 자동수집"은 모두 **미확인**(원문 미열람). 호출 수는 [추정]이며 근거는 3장에 있다.

| # | 출처 | 얻을 수 있는 필드 | 공식 API/무료 경로 | 무료 범위 | 필요 호스트 | 예상 호출 | 대체 경로 | 약관 자동수집 |
|---|---|---|---|---|---|---|---|---|
| 1 | iTunes Search/Lookup API | 앱 이름, 장르, 가격, 평점·평점 수, 출시일, 개발사, 앱 크기, 지원 기기 등 메타데이터. 다운로드·매출은 없음 [추정, 필드 목록은 공식 문서 원문 미열람] | 공식 문서 있음 [사실: developer.apple.com 보관 문서가 검색에 나옴]. 키 불필요 | 무료. **공식 한도 약 20회/분, 변경 가능** [사실: 검색 인용된 Apple 문서]. 초과 시 HTTP 403 보고(포럼, 2차). 대량은 EPF 권장(Apple 문서 인용) | itunes.apple.com | 150~600 | WebSearch 요약, 앱 페이지 | 미확인 |
| 2 | App Store 차트 (Apple Marketing Tools RSS) | 국가별 top-free / top-paid / top-grossing 순위(앱 단위). 최대 100개 | 공식 피드로 보임 [사실: 검색에서 URL 형식 확인] `rss.marketingtools.apple.com/api/v2/<국가>/apps/<차트>/<10\|25\|50\|100>/apps.json` | 무료, 키 없음 | rss.marketingtools.apple.com | 20~60 | 구형 itunes RSS(genre 필터 가능했음) | 미확인 |
| 2-주의 | 위 피드의 한계 | **게임만 따로 필터하는 기능이 없다는 2차 증언** [추정, 개발자 블로그]. grossing은 신규 피드에서 빠졌다는 업체 주장도 있음 [미검증]. 구형 itunes RSS는 robots.txt로 자동 접근이 막혔다는 업체 주장 [미검증] | | | | | 해결책: 차트 100개를 받아 Lookup으로 장르 필터 | |
| 3 | App Store 고객 리뷰 RSS (구형 경로) | 리뷰 본문, 별점, 버전, 작성일. 앱당 최근 약 500건(10페이지) | **공식 지원 여부 불확실.** 2차 자료는 "아직 동작" vs "이전 엔드포인트 폐쇄" 로 엇갈림, 둘 다 날짜 불명 [추정] | 무료 | itunes.apple.com | 앱 30개 x 10p = 300 (조정 가능) | WebSearch 리뷰 요약, 대표 수동 열람 | 미확인 |
| 4 | App Store Connect API 리뷰 | 내 앱 리뷰만 | 공식, 하지만 **타 앱 불가** [사실: 포럼 인용] | — | — | 해당 없음 | — | 해당 없음 |
| 5 | App Store 웹페이지 | 인앱 구매 목록·가격(Lookup에 없음 [추정]), 연령 등급, 리뷰 일부 | 공식 API 없음, 페이지 수집 | 무료 | apps.apple.com | 30~100 (선택) | 3번 + Lookup | 미확인 |
| 6 | Google Play 앱 정보 | 다운로드 구간, 평점·평점 수, 가격, 인앱 여부, 출시일 | **타 앱 데이터용 공식 공개 API 없음** [사실: 검색에서 Developer/Reporting API는 "내 앱만" 이라는 약관 문구 확인]. 남는 것은 스토어 페이지 수집뿐 | 페이지는 무료 열람 | play.google.com | 100~300 | WebSearch 요약, 3자 분석 사이트 무료 요약 | **미확인.** 소비자용 Play 약관은 사용자 개인정보 수집 금지 문구가 검색에 인용됨 [사실, 해석은 보류]. 일반 Google 약관의 자동 접근 조항은 검색에서 못 찾음 |
| 7 | Google Play 차트·리뷰 | 공식 경로 없음 | 없음 | — | play.google.com | — | 3자 분석 사이트(유료 위주) | 미확인 |
| 8 | Apple 정책: 심사 지침, Small Business Program | 수수료 15%(연 100만 달러 이하, 연결 계정 합산), AI 데이터 공유 동의 규정(5.1.2(i), 2025-11) | 공식 문서, 무료 | 전부 무료 | **developer.apple.com (이미 200)** | 3~8 | — | 해당 없음(문서 열람) |
| 9 | Google 정책: 서비스 수수료, AI 생성 콘텐츠, 정책 센터 | 15%(최초 100만 달러/연). 2026-06-30부터 EEA·UK·US, 2026-09-30부터 호주·일본은 신규/기존 설치별 새 구조 [사실: 도움말 인용]. AI 생성 콘텐츠 정책 | 공식 도움말, 무료 | 무료 | support.google.com (차단) | 3~8 | WebSearch 요약(이번에도 충분히 나옴), developer.android.com(200) | 해당 없음 |
| 10 | Sensor Tower | 무료 블로그·리포트(예: 모바일 게임 매출, 한국 시장 인사이트)의 요약 수치. 상세 다운로드·매출 추정은 유료 [2차: 한도 비공개/체험 제한] | 공식 API는 유료 | 블로그·리포트 PDF는 열람 가능 [사실: 검색에서 sensortower.com/ko/blog 다수 확인, 가입 필요 여부는 미확인] | sensortower.com | 10~25 | WebSearch 요약(보도 기사 인용) | 미확인 |
| 11 | AppMagic | 무료 공개 리포트 PDF 있음 [사실: appmagic.rocks/files/.../EN_MobileMarkeLandscape2026.pdf 가 검색에 나옴]. 무료 계정 데이터는 워터마크 등 제한(2차, 상충) | 유료 중심 | 리포트 PDF만 사용 | appmagic.rocks | 3~8 | WebSearch | 미확인. **Sensor Tower 인수 보도(2026-05, 단일 2차 자료)는 미검증** |
| 12 | Appfigures | 무료 Starter 플랜(앱 몇 개 추적, 2차 자료). 타 앱 다운로드·매출 추정은 유료 | 유료 중심 | 거의 무용 [추정] | www.appfigures.com (차단) | 0 | 사용 안 함 권고 | 미확인 |
| 13 | data.ai (App Annie) | 2026 기준 서비스 종료 취지의 2차 자료("Now That It's Gone", 검색 제목) | — | 사용 불가 [2차] | — | 0 | Sensor Tower로 흡수된 것으로 알려짐 [추정] | 해당 없음 |
| 14 | Adjust "Gaming App Insights 2026" | 장르별 설치·리텐션·CPI 등 벤치마크 | PDF가 공개 링크로 보임 [추정, 가입 요구 여부 미확인] | 무료 PDF | www.adjust.com, a.storyblok.com | 2~4 | WebSearch 요약 | 미확인 |
| 15 | Liftoff 리포트 | 캐주얼 게임 UA·리텐션 벤치마크 | 입력 폼 필요 [사실: 검색 인용 "Fill in the form"] | 이메일 등록 필요 → **대표 확인 전 사용 불가** | info.liftoff.ai | 0 | 보도 기사 요약(WebSearch) | 미확인 |
| 16 | AppsFlyer / Unity | AppsFlyer "State of Gaming 2026"은 LinkedIn 언급만 확인. 다운로드 경로·가입 여부 미확인. Unity 2026 리포트는 못 찾음 | — | 불명 | www.appsflyer.com | 0~3 | WebSearch | 미확인 |
| 17 | 미디어: PocketGamer.biz, Mobilegamer.biz, Deconstructor of Fun | 포스트모템, 사례, 동향 기사. 유료벽 여부는 검색으로 확인 못 함 | 공식 API 없음 | 불명 | 3개 호스트 모두 차단 | 각 20~40 | WebSearch로 기사 제목·요약 | 미확인 |
| 18 | GameDiscoverCo | 무료판은 PC·콘솔 중심, 모바일 언급은 일부. 유료 Plus 별도 | — | 무료 뉴스레터 부분만 | newsletter.gamediscover.co (차단) | 5~15 | WebSearch | 미확인 |
| 19 | 한국: 2025 대한민국 게임백서 | 2024년 기준 국내 시장 23.8515조 원(+3.9%), 모바일 +3.4% 등 [사실: 2026-03 보도 인용]. PDF는 kocca.kr에서 무료라는 보도 [검색 요약, 직접 PDF 링크 미확인] | 무료 공공 자료 | 무료 | www.kocca.kr (차단) | 3~8 | 보도 기사(WebSearch) | 공공자료이나 이용조건 미확인 |
| 20 | 한국: 모바일인덱스 | 월간 게임 사용자·매출 TOP 순위 기사 형태(openads.co.kr 재게시). 무료/유료 경계는 검색으로 불명 [사실: 2026-07 데이터 기사 확인] | 공식 API 불명 | 일부 무료 | www.mobileindex.com (차단) | 10~30 | WebSearch로 openads.co.kr 등 재게시 기사 | 미확인 |
| 21 | 한국: 게임물관리위원회 | 등급분류 절차: GRAC 직접 신청 vs 스토어 자체등급분류(IARC) 후 정보 등록 [2차: 앱인토스 블로그]. 2026-11 보도에서 민간 GCRB 심의가 모바일까지 확대 [단일 기사]. 최신 수수료·절차는 확인 못 함 | 공식 사이트 | 무료 | www.grac.or.kr (차단) | 5~15 | WebSearch, 앱인토스 블로그 | 해당 없음(공공 안내) |
| 22 | Steam 수집 데이터(참고본) | 이미 확보 | — | — | 불필요 | 0 | — | — |
| 제외 | Reddit | — | — | — | — | 0 | — | D-004 |

## 3. 예상 호출 수 근거와 범위

기획자가 조사 계획을 짤 때 쓸 수 있도록 단위를 적는다. 모두 [추정]이며, Steam 수집에서 사전 추정의 1.8배가 나왔으므로(`data/collection-report.md`) **상한은 2배로 잡는다.**

- 차트: 차트 3종 x 국가 3~5개(미국, 한국, 일본 등 기획자 선택) x 1~2시점 = 약 20~60
- Lookup: 차트·검색 결과에서 모은 앱 ID를 일괄 조회. 한 번에 여러 ID 조회가 가능하다는 것은 알려져 있으나 상한은 확인 못 했다 [추정, 문서 원문 미열람]. 1,000~3,000개 앱이면 보수적으로 50~300
- Search API: 키워드·장르별 후보 발굴 100~300 (장르 10개 x 검색어 몇 개)
- 리뷰 RSS: 앱 30개 x 페이지 10 = 300 (대표 사례에 한정)
- 합계(Apple 계열): 낙관 250 / 현실 500~800 / 비관 1,500
- 소요 시간: 한도 약 20회/분 [사실]이므로 최소 3초 간격. 800회면 약 40~50분 순수 대기. 403은 429가 아닌 403으로 올 수 있으므로 **403 발생 시 즉시 중단**하고 대기 후 재개(우회 금지).
- Google Play 페이지: 100~300 (허용 시, 약관 확인 후). 한도는 모름 [미확인]. 간격 2~3초 이상 권고
- 리포트·미디어·한국 자료 열람: 각 호스트 합산 100 이내
- 전체 현실 약 700~1,200호출. 호출 수는 Steam 때(4,450)보다 훨씬 작다.

## 4. 한계와 구조적 문제 (조사 계획에 반영해야 할 것)

1. [사실] Apple 공식 경로로는 **다운로드·매출 수치를 얻을 수 없다.** 평점 수와 차트 순위만 있다. 다운로드·매출은 Sensor Tower·AppMagic의 추정치(무료 리포트 범위)나 보도 인용으로만 얻는다. 지시서 4-1의 "다운로드·매출 성과 분포"는 **원자료 기반 분석이 불가능**하고, "평점 수 분포(수요 대리 지표)"와 "차트 집중도"로 대체해야 한다 [의견].
2. [사실] Google Play는 공식 공개 API가 없고(내 앱 전용), 페이지 수집은 약관 해석이 필요하다. Android 쪽 정량 데이터는 현재 환경에서 **WebSearch 요약 외에 길이 없다.** 허용해도 약관 미확인 상태에서 자동 수집은 대표 결정이 필요하다 [의견: 소량 수동 확인과 2차 리포트 인용으로 한정 추천].
3. [추정] 차트 피드는 게임 필터가 없을 수 있어, 100위 목록에서 게임을 후처리로 골라야 한다. 신규 앱(소규모 개발사 출시작)은 차트에 안 잡히므로 **생존자 편향이 Steam 때보다 크다.** Search API로 보완하되 순위·정렬 편향이 있다.
4. [사실] 평점 수는 장르별 수요 지표로 쓸 수 있으나 Steam 리뷰 수와 같은 의미가 아니다. Steam 결과를 그대로 옮기지 않는다.
5. [사실] 한국 자료(백서, 모바일인덱스)는 현재 호스트가 차단이라 WebSearch 요약과 기사 인용 수준이다.

## 5. 대표에게 요청할 최소 호스트 허용 목록

우선순위 근거는 "허용해야만 얻는 데이터가 있는가"와 "WebSearch로 대체가 되는가"다.

### 필수 (이것만 열려도 Apple 쪽 정량 조사가 가능)
| 호스트 | 이유 |
|---|---|
| itunes.apple.com | Search/Lookup API(메타데이터·평점 수·출시일), 리뷰 RSS. 공식 문서가 있는 유일한 무료 정량 경로 |
| rss.marketingtools.apple.com | 국가별 top-free/paid/grossing 차트(공식 피드로 보임). 차트 집중도 분석의 유일한 무료 원자료. 호스트명이 이전 시험 호스트와 다르다는 점 주의 |

### 권장
| 호스트 | 이유 |
|---|---|
| play.google.com | Android 다운로드 구간·평점·인앱 여부를 얻을 유일한 경로. **약관 미확인이므로 허용만 요청하고 수집 방식(소량 수동 수준)은 대표 확인 후 진행** |
| sensortower.com | 무료 리포트·블로그의 매출·다운로드 집계(1차에 가까운 업계 수치). WebSearch로 요약은 얻으나 표·원문 수치는 열람해야 정확함 |
| appmagic.rocks | 무료 공개 리포트 PDF(2026 모바일 시장 개요) |
| www.kocca.kr | 대한민국 게임백서(국내 시장 규모·플랫폼별 비중) |
| support.google.com | Google Play 수수료·정책·AI 콘텐츠 정책 원문. 요약은 WebSearch로 되나 원문 확인용 |

### 선택
| 호스트 | 이유 |
|---|---|
| apps.apple.com | 인앱 구매 구조 등 Lookup에 없는 필드(소량) |
| www.mobileindex.com | 한국 순위. 재게시 기사로 대체 가능 |
| www.pocketgamer.biz, mobilegamer.biz | 사례·포스트모템. WebSearch로 제목·요약 확보 가능 |
| www.adjust.com, a.storyblok.com | Gaming App Insights 2026 PDF (벤치마크). WebSearch 요약으로 일부 대체 |
| www.grac.or.kr | 한국 등급분류 절차 원문. 출시 단계에서 필요, 시장조사에는 불필요 |
| www.deconstructoroffun.com, newsletter.gamediscover.co | 모바일 분석·포스트모템 보조 |

### 요청하지 않음
- www.appfigures.com (무료 범위 쓸모 적음 [추정]), data.ai (서비스 종료 취지 2차 자료), info.liftoff.ai(이메일 등록 필요), www.appsflyer.com (자료 위치 미확인)
- developer.apple.com, developer.android.com은 이미 열려 있음 [사실]

[의견] "필수 2개 + 권장 중 play.google.com, sensortower.com, www.kocca.kr" 5개만 열어도 시장 구조(차트·평점 수 분포), 한국 규모, 업계 매출 수치까지 확보 가능하다. 나머지는 WebSearch 보강으로 감당된다.

## 6. 약관 미확인 항목 (조사 계획에서 해결해야 함)

1. iTunes Search/Lookup API 이용 약관(자동·대량 조회, 데이터 보관·재배포, 연구 목적 이용) — Apple 문서에서 호출 한도(약 20회/분)만 확인
2. Apple Marketing Tools RSS 이용 약관
3. 고객 리뷰 RSS가 공식 지원인지, 리뷰 본문을 보관·분석해도 되는지
4. Google Play 스토어 페이지 자동 수집 허용 여부 (Google 일반 약관·robots.txt)
5. Sensor Tower, AppMagic 무료 리포트의 수치 인용 조건
6. Adjust, Liftoff, AppsFlyer 리포트 이용 조건(가입 필요 여부 포함)
7. 한국콘텐츠진흥원 백서 이용 조건, 모바일인덱스 데이터 재이용 조건
8. 각 호스트의 robots.txt (직접 확인하지 않음)

## 7. 직원별 가능/불가능

| 직원 | 가능 | 불가능 |
|---|---|---|
| 기획자 | WebSearch, WebFetch(허용 호스트 한정). 문서·리포트 열람과 요약, 기사 인용, 무료 PDF 읽기 | 코드 실행 불가 → 대량 API 호출·집계 불가. 허용 안 된 호스트 열람 불가 |
| 개발팀장 | Bash로 curl, python3.13 / pandas / numpy / jq 사용(데이터 수집 스크립트, 집계, 간격 조절, 검증). WebSearch | 허용 안 된 호스트 접근 불가(우회 금지). 유료 가입·이메일 등록·로그인 불가. 약관 판단은 못 함 |
| 역할 분담 [의견] | 개발팀장: API 수집·집계(차트, Lookup, Search, 리뷰 RSS). 기획자: 리포트·기사·정책 문서 읽기, 사례·포스트모템 | 대표: 호스트 허용, 약관 해석 승인, 이메일 등록 자료 허용 여부, Google Play 수집 방식 결정 |

## 8. 기획자 조사 계획에 넣을 권고

1. **조사 단위를 "정량 가능한 것"과 "서술 근거만 가능한 것"으로 나눈다.** 정량: Apple 차트 순위, 평점 수, 가격, 출시일, 장르. 서술/2차: 다운로드·매출, Android 전반, 한국 시장.
2. 평점 수를 수요 대리지표로 쓰되, 한계(생존자 편향, 플랫폼 차이)를 처음부터 명시한다.
3. 장르 분류는 App Store 장르 필드가 거칠어서 [추정] 장르 태그는 후처리(앱 이름·설명 키워드)가 필요하다. 이 작업량을 계획에 넣는다.
4. 약관 미확인 항목 때문에 Google Play 자동 수집은 **계획 기본값에서 제외**하고 대표 승인 후 확장 항목으로 둔다.
5. 이메일 등록이 필요한 리포트는 사용하지 않고, 대표 확인 후 필요하면 추가한다.
6. 호출 수는 사전 보고를 지킨다. 예상 700~1,200, 상한 2,000을 넘기면 중단하고 보고한다. 이번 Steam 때 사전 보고 없이 1.8배를 쓴 실수를 반복하지 않는다.
7. 허용 전에도 진행 가능한 것: 스토어 정책·수수료·AI 콘텐츠 정책(developer.apple.com, developer.android.com, WebSearch), 보도 기사 기반 시장 개요, Steam 참고본과의 비교 틀 설계.
8. 허용된 뒤 첫 단계는 **소량 검증(각 API 5~10회)** 으로 필드·한도·응답 형식을 확인하고 나서 본 수집을 시작한다. 현재는 Lookup 응답 필드, 차트의 게임 필터 가능 여부, 리뷰 RSS 생존 여부가 모두 미검증이다.
9. 수익 모델(광고/인앱/유료)은 공식 데이터에 필드가 거의 없다(유료 여부와 인앱 보유 여부 정도). 모델별 구조는 리포트·사례 기반 서술이 된다는 점을 계획에 못박는다.

## 9. 출처 (WebSearch, 2026-12-18 확인. 원문 미열람, 검색 요약 인용)

- Apple Search API 문서: https://developer.apple.com/library/archive/documentation/AudioVideo/Conceptual/iTuneSearchAPI/Searching.html , 한도 논의: https://developer.apple.com/forums/thread/66399
- Apple Marketing Tools 피드 형식(2차 포함): https://rss.marketingtools.apple.com/api/v2/cg/apps/top-paid/100/apps.json , https://dev.to/scrapemint/apple-publishes-its-app-store-charts-as-a-free-json-feed-rank-trackers-charge-40mo-for-it-40m
- 리뷰 RSS 상태(2차): https://developer.apple.com/forums/thread/97934 , https://apify.com/bovi/appstore-reviews
- 타 앱 리뷰 불가: https://developer.apple.com/forums/thread/758029
- Google Play 약관 및 Developer API 약관: https://play.google.com/intl/en_ca/about/play-terms/ , https://developers.google.com/android-publisher/terms
- Google 수수료: https://support.google.com/googleplay/android-developer/answer/112622 , AI 콘텐츠: https://support.google.com/googleplay/android-developer/answer/14094294
- Apple Small Business Program: https://developer.apple.com/app-store/small-business-program/ , 심사 지침 AI 데이터 공유: https://techcrunch.com/2025/11/13/apples-new-app-review-guidelines-clamp-down-on-apps-sharing-personal-data-with-third-party-ai
- 분석 사이트 요금(2차): https://www.appfigures.com/pricing , https://www.capterra.com/p/200383/Sensor-Tower/ , https://appdrift.co/blog/best-data-ai-app-annie-alternatives-2026
- 리포트: https://www.adjust.com/blog/gaming-app-insights-2026/ , https://info.liftoff.ai/2025-casual-gaming-apps-report , https://appmagic.rocks/files/view/upload/Reports/EN_MobileMarkeLandscape2026.pdf
- 한국: https://www.thisisgame.com/articles/417906 (게임백서 보도), https://sports.khan.co.kr/article/202603251522003 , https://sensortower.com/ko/blog/state-of-gaming-in-korea-2025-report-KR , https://toss.im/apps-in-toss/blog/game_rating_classification , https://news.bizwatch.co.kr/article/mobile/2026/11/03/0019
- GameDiscoverCo: https://newsletter.gamediscover.co/about
