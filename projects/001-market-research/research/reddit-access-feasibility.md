# Reddit 데이터 수집 가능성 조사 (Project 001, 4-3 플레이어 니즈 분석용)

- 작성: 개발팀장(technical-lead) / 조사일: 2026-12-18 (모든 "조회일"은 이 날짜)
- 방법: WebSearch만 사용. **reddit.com 추가 요청 없음, 차단 우회 시도 없음, 계정·앱·API 키 신청 없음.** WebFetch/curl로 Reddit 공식 문서를 직접 열어보지 못했다(도메인 접근 제한). 따라서 아래 Reddit 정책 내용은 대부분 **2차 자료**(블로그·뉴스·스레드 미러)에 근거하며, 공식 원문 대조가 필요하다.
- 출처 신뢰도 주의: redditapis.com, apiserpent.com, xpoz.ai, rawneed 등은 대체 서비스를 파는 **이해관계 있는 업체**다. 이들의 서술은 [추정] 이하로 취급한다.

## 0. 결론 (요약)

1. [사실] 비인증 접근(.json 등)은 Reddit이 2026-05경 정책으로 막았다. 우리가 받은 403은 이 정책과 부합한다. 우회하지 않는다.
2. [추정] 정당한 경로는 "공식 Data API 승인 요청"이다. 다만 승인제(Responsible Builder Policy)이며, 상업 이용은 별도 계약이 필요하다는 보도가 일관된다. 우리는 "상업 기업의 내부 시장조사"라 **무료 비상업 티어에 해당하지 않을 가능성이 높다**. 확정은 Reddit 약관 해석이므로 대표 판단.
3. [의견] 소량·일회성 조사를 위해 승인 신청·계약을 추진하는 것은 비용 대비 효과가 낮다. **Reddit 없이 4-3을 진행하고(Steam 리뷰·토론 + 개발자 포스트모템 + 사람이 직접 읽는 소량 보완), 공백을 문서에 명시**하는 것을 추천한다. 대표가 Reddit 자체 확인을 원하면 "대표가 브라우저로 직접 읽고 요약 전달"이 가장 안전하다.

## 1. 공식 Data API

| 항목 | 내용 | 구분 / 출처 (조회일 2026-12-18) |
|---|---|---|
| 접근 방식 | REST, 호스트 `oauth.reddit.com`, 모든 요청에 OAuth 토큰 필요 | [사실-2차] https://zernio.com/blog/reddit-api-documentation , https://www.activepieces.com/blog/reddit-api-access-in-2026-how-to-get-started |
| 무료 한도 | 무료 대상 OAuth 클라이언트당 분당 100쿼리(10분 평균). 미인증은 훨씬 낮음(10 QPM 보도) | [사실-2차] https://data365.co/blog/reddit-api-limits , https://dev.to/zuplo/dive-into-the-reddit-api-full-guide-and-controversy-379f |
| 앱 등록 | 과거엔 셀프서비스 앱 등록. 2025-11 Responsible Builder Policy 도입 후 **사전 승인 필요**, Developer Support 양식으로 신청, 응답 목표 약 7일이나 거절·수개월 대기 사례도 보고됨 | [사실-2차] https://www.cpomagazine.com/digital/reddits-2026-api-changes-what-enterprise-data-and-privacy-teams-need-to-know/ , https://r.datuan.dev/r/redditdev/comments/1oug31u/introducing_the_responsible_builder_policy_new/npnaxhk/?context=3 (r/redditdev 원 스레드 미러) |
| 신규 신청 중단 보도 | "2026-10-31부터 공개 API 신규 신청 미접수, 2027-01-12부터 미등록 앱 차단" | [추정/미검증] CPO Magazine 단일 출처. 다른 출처로 확인 못 함. **사실이면 지금은 신규 신청 자체가 불가능할 수 있음** |
| 무료 범위 | 개인, 모더레이터, **비상업** 연구 목적 | [사실-2차] 위 zernio, data365 |
| 상업 이용 | 별도 계약 필요, 수동 심사. 가격 비공개 또는 "1,000콜당 $0.24" 인용(2차 블로그 반복, 미검증) | [사실-2차/가격은 미검증] https://citybiz.co 기사(검색결과 제목 기준), https://www.theregister.com/2023/04/18/reddit_charging_ai_api/ (2023, 유료화 방침 보도) |
| 데이터 보유·재사용 | 2026-07-20 개정으로 승인된 용도 밖 사용·보관 금지 조항이 생겼다는 보도 | [추정/미검증] 단일 2차 출처(검색 요약) |
| 콘텐츠 정책 | 2024-05 공개 콘텐츠 정책: 상업적 이용·AI 학습은 계약 필요 | [사실-2차] https://techcrunch.com/2024/05/09/reddit-locks-down-its-public-data-in-new-content-policy-says-use-now-requires-a-contract , https://www.axios.com/2024/05/09/reddit-public-data-content-policy-ai-privacy |
| 다중 앱 | 한도를 늘리려는 복수 앱 등록 금지 | [사실-2차] zernio 등 |

**우리 용도 판단 [추정]:** 회사는 상업 게임 개발이 목적이고, 시장조사 결과가 사업 의사결정에 쓰인다. "내부 소량 읽기"라 해도 영리 법인의 업무 목적이므로 "비상업"으로 보기 어렵다는 해석이 더 안전하다. 반대로 "개인 대표가 연구 목적으로 소량 열람"이라는 해석도 이론상 가능하나, 근거가 약하고 신청서에 사실과 다르게 쓰면 약관 위반이 된다. **해당 여부는 Reddit 약관 해석이며 대표가 판단·책임질 사항**이다. 나는 어느 쪽도 확정하지 않는다.

## 2. 비인증 JSON 접근 차단 배경

- [사실-2차] Reddit이 2026-05-28경 r/modnews에 "Protecting communities from scrapers and platform abuse" 공지, 약 5/30부터 비인증 `.json` 요청이 403 반환. 로그인·인증 접근은 영향 없다고 알려짐. 유예기간 없음. 출처: https://dev.to/tonywangca/why-reddit-blocked-unauthenticated-json-in-2026-and-how-to-still-get-reddit-data-58b9 , https://news.lavx.hu/article/reddit-api-changes-unauthenticated-requests-now-blocked-affecting-tools-and-scrapers , https://aiweekly.co/node/2176
- [미확인] Reddit 공지 원문은 열람하지 못했다. 날짜와 문구는 2차 보도 기준.
- [의견] 2023 API 유료화, 2024 콘텐츠 정책, 2025 Responsible Builder Policy, 2026 비인증 차단은 일관된 "무인증·무계약 수집 억제" 흐름이다. 우회는 약관 위반 위험과 계정·IP 차단 위험이 있고, 회사 평판상으로도 부적절하므로 하지 않는다.

## 3. 제3자 데이터셋·아카이브

| 대상 | 현황 | 라이선스·약관 리스크 | 출처 |
|---|---|---|---|
| Pushshift | 2023-05 공개 접근 종료, 모더레이터 한정 | 해당 없음(접근 불가) | https://www.redditapis.com/blogs/best-pushshift-alternatives-2026 (업체 블로그, 2차) |
| Academic Torrents 덤프 | 2005-06~2025-06(또는 2024-12까지) 월별 덤프 토렌트 존재 [추정] | 명시적 라이선스 없음. 원 콘텐츠는 Reddit/사용자 권리. **상업 이용 불명확** | https://www.wikiwand.com/en/Academic_Torrents , https://source.coop/dataforcanada/d4c-datapkg-web-corpus/archive/reddit/subreddits25 ("no license specified") |
| Arctic Shift | 2005-12~2026-02 전 공개 서브레딧 커버 주장 | HF 카드 license: other(커스텀) | https://huggingface.co/datasets/Dk587/arctic/blob/main/README.md |

- [의견] 덤프 다운로드는 규모(수 TB)가 1인 회사 시장조사에 과하고, 상업 이용 권리가 불명확해 **CLAUDE.md의 "라이선스 불명확 데이터는 대표 승인 필요" 대상**이다. 이 환경에서는 토렌트·대용량 다운로드 호스트도 허용 목록에 없을 가능성이 높다 [추정]. **비추천.**
- 덤프의 특정 서브레딧(r/gamedev, r/IndieDev, r/Games 등) 일부만 쓰는 방식도 법적 불명확성은 동일하다.

## 4. 대안 경로 비교

| 경로 | 가능 여부 | 필요한 조치(누가) | 비용 | 약관·법적 리스크 | 데이터 품질 | 추천도 |
|---|---|---|---|---|---|---|
| A. 비인증 .json/.rss/old.reddit/스크래핑 | 기술적으로 가능성은 있으나 **금지** | — | — | 차단 우회·약관 위반 | — | 하지 않음 |
| B. 공식 Data API 신청(무료 비상업 티어) | 불확실. 신규 신청 중단 보도 있음 | 대표 명의 계정·앱 신청, 용도 진술(대표) | 0 | 상업 법인이 비상업 티어를 신청하면 용도 오기재 위험 | 높음(구조화 데이터) | 낮음 |
| C. 공식 Data API 상업 계약 | 가능성 있으나 수동 심사·가격 비공개 | 대표가 Reddit과 계약 협의 | [추정] 최소 수준도 소량 연구엔 과함 | 낮음(정당) | 높음 | 낮음(지금 단계에서 과투자) |
| D. 제3자 덤프(Academic Torrents, Arctic Shift) | 환경·권리 모두 불명확 | 대표 승인 + 허용 호스트 추가 | 0(저장·시간 비용) | 상업 이용 권리 불명확, 대용량 | 중(과거 데이터, 정제 부담) | 낮음 |
| E. WebSearch 결과 내 Reddit 스레드 요약 활용 | 부분 가능. 이번 세션에서도 Reddit 도메인은 검색 필터에서 거부됨(`reddit.com` not accessible to our user agent), 미러 사이트는 검색에 노출되나 미러의 정당성·정확성 불명 | 없음 | 0 | 미러 사용은 불확실, 인용은 최소화 | 낮음(샘플 편향, 검증 어려움) | 보조용 |
| F. 대표(사람)가 브라우저로 직접 읽고 요약 전달 | 가능 | 대표 시간 투입(예: 서브레딧 3~5개, 인기·반복 불만 스레드 10~20개) | 0, 대표 시간 | 개인 열람이므로 낮음. 원문 대량 복제 금지, 요약·패턴만 기록 | 중(주관적, 소량) | 선택적 권장 |
| G. Steam 리뷰·Steam 커뮤니티 토론 | 리뷰는 공식 문서화된 엔드포인트 있음(구 `store.steampowered.com/appreviews`는 deprecated, 대체 `IUserReviewsService/GetAppReviews`). **현재 이 환경에서 steam 호스트는 차단**(시범 수집 중, `tool-check-technical-lead.md` 참조). 허용 시 재시도 | 호스트 허용(대표), 시범 수집(개발팀장) | 0 | Steam Web API 약관 준수 필요(키 개인 책임, 부하 금지; 약관은 2010년판 표기로 최신 여부 미확인) | 높음(게임별 리뷰 직접 관련, 플레이 시간 포함) | 높음(핵심) |
| H. 개발자 포스트모템·GDC·Game Developer·공식 블로그, 유튜브 리뷰 요약, Steam 토론 | WebSearch로 가능 | 기획자 | 0 | 인용 범위만 지키면 낮음 | 중~높음(성공·실패 요인 서술) | 높음 |
| I. 합법 공개 API가 있는 타 커뮤니티(Hacker News API, Stack Exchange 등) | 가능하나 게임 소비자 니즈와 거리 | 조사 시 확인 필요 | 0 | 각 약관 확인 | 낮음(주제 불일치) | 낮음 |
| J. 기타 커뮤니티(Discord, itch.io 코멘트, 게임 포럼) | 일부 가능, 약관·접근성 개별 확인 필요 [가설] | 기획자 개별 확인 | 0 | 개별 약관 | 중 | 보조 |

출처(G): https://partner.steamgames.com/doc/store/getreviews , https://partner.steamgames.com/doc/webapi/IUserReviewsService , https://steamcommunity.com/dev/apiterms

## 5. 시장조사 품질 영향 (4-3 관점)

- **Reddit 없이 생기는 공백 [의견]:** (1) 장르 취향·피로감·"원하는 기능"을 서술형 토론으로 보는 층이 얇아진다. (2) 출시 전 단계 인디 개발자 커뮤니티의 마케팅 경험담(r/gamedev, r/IndieDev)이 약해진다. (3) 한국어권이 아닌 영어권 코어 팬덤 목소리가 줄어든다.
- **보완:**
  1. Steam 리뷰(부정 리뷰·플레이 시간 구간별 불만) 패턴 분석이 핵심 대체재. 호스트 허용 후 시범 수집으로 가능성 확인.
  2. 개발자 포스트모템·공식 블로그·GameDiscoverCo 등의 요약으로 "공급 측 시각" 확보.
  3. 대표 또는 기획자 보조의 소량 수동 열람(경로 F)으로 Reddit 확인 사항을 **"표본 N개, 비대표적"** 으로 표기해 가설 검증에 사용.
  4. 07-sources와 03-player-insights에 "Reddit 미수집, 사유와 영향"을 한계로 명시하고, 4-3 결론은 [가설] 등급으로 둔다. 기획자 가설(`phase1a-player-hypotheses.md`)을 Steam 리뷰로 반증/지지 검증.
- [의견] Reddit 데이터가 없다고 시장조사가 불가능해지지는 않는다. 장르 선정은 Steam 판매·리뷰·경쟁 데이터가 더 직접적 근거다. Reddit은 "장르 선정"보다 "기획 단계 콘셉트 차별화" 때 더 가치가 있으므로, 후보가 TOP3로 좁혀진 뒤 수동 열람을 하는 편이 효율적이다.

## 6. 대표 결정 필요 사항

1. **Reddit 공식 API를 추진할지:** 추천은 "추진하지 않음". 추진한다면 (a) 앱 등록·계약 명의(대표 개인 vs 회사 미정), (b) "상업 이용 해당 여부" 판단과 신청서 기재 내용(대표 책임), (c) 신규 신청 중단 보도가 사실인지 Reddit 공식 문서 확인이 선행되어야 한다.
2. **경로 F(대표가 직접 열람)를 할지:** 한다면 시간 상한(예: 총 1~2시간)과 대상 서브레딧을 정해달라. 기획자가 열람 가이드(검색어·스레드 선정 기준·기록 양식)를 만들어 줄 수 있다.
3. **추가 허용 호스트:**
   - Steam 시범 수집용: `store.steampowered.com`, `api.steampowered.com`(리뷰 API; 진행 중인 별도 시범 수집 결과에 따라 확정). 
   - Reddit 관련 추가 허용은 **불필요**(공식 API 신청 경로를 택하더라도 신청 자체는 사람이 브라우저로 하는 일이며, 선택 시 `oauth.reddit.com`이 필요).
   - 덤프 경로는 토렌트/대용량 호스트가 필요하나 비추천.
4. **덤프·제3자 데이터 사용 금지 방침 확정 여부:** 권리 불명확 데이터는 사용하지 않는 것을 제안.

## 7. 확인하지 못한 사항

- Reddit 공식 문서 원문(Data API Terms, Developer Terms, Responsible Builder Policy, r/modnews 2026-05 공지, 비상업 정의, 상업 가격표)을 직접 열람하지 못했다. 위 내용은 2차 자료.
- 2026-10-31 신규 신청 중단, 2027-01-12 차단, 2026-07-20 약관 개정은 각각 단일 출처 보도이며 미검증.
- "$0.24/1,000콜" 가격은 미검증.
- 무료 티어에서 "영리 법인의 내부 조사"가 허용되는지 공식 판단 없음.
- Academic Torrents·Arctic Shift의 현재 최신 상태와 정확한 라이선스 문구.
- Steam 커뮤니티 토론 데이터에 대한 공식 API 존재 여부와 이용 약관(리뷰 API만 확인). Steam Web API 약관 최신판 여부.
- WebSearch가 Reddit 스레드를 직접 보여주는지는 확인 못함(reddit.com 도메인 필터 거부). 스레드 미러 사이트(r.datuan.dev 등)의 합법성·정확성 미확인.
- 한국 법·약관상 리스크(약관 위반의 법적 효과)는 전문가 해석이 필요하며 이 문서는 법률 자문이 아니다.
