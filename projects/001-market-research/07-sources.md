# 07. 조사 출처 및 참고 자료

- 버전: **v3.0 (최종, Phase 3 반영)** / 상태: **최종화 (대표 보고용, 개발팀장 2/2회차 확인 전)** / 조회일: **2026-12-18** (별도 표기 없으면 전부 이 날짜)
- 변경 이력: v1.0 (Phase 1a, 검색 기반 예비) → v2.0 개발팀장 수집 데이터(S24) 반영, S12~S23 추가, 표기 규칙 추가 → **v3.0** S25(추가 집계 R1~R8), S26~S31(개발팀장 04 출처), 결정 기록 S32, Phase 3 데이터 정정·한계 추가. S1~S24 링크는 변경 없이 유지.
- 작성: game-designer
- **Phase 3 신규 웹 검색 없음**: 05·06·00의 새 수치는 전부 기존 출처(S1~S24), 개발팀장 추가 집계(S25), 04 문서(S26~S31)에서 인용하거나 산술한 것이다. 기획자는 Phase 3에서 새로 확인한 외부 사실을 추가하지 않았다.

## A. 가장 중요한 한계 (먼저 읽을 것)
1. **WebSearch 출처는 전부 "검색 요약"만 확인했다.** 이번 세션에서 WebFetch로 원문 페이지를 열람한 출처는 **없다**(steampageanalyzer.com 포함 전부 허용 도메인 밖, ENOTFOUND). 따라서 아래 외부 수치는 모두 `[인용-미검증]`이다.
2. **S24(개발팀장 수집 데이터)만 원자료 기반 `[사실-수집]`**이다(스토어 표기 값). 그 값의 한계는 01 문서 1.3(L1~L8)에 있다.
3. 유료벽(GameDiscoverCo 일부)·허용 도메인 제한 때문에 열람하지 못한 원문이 많다. 원문 검증이 필요하면 해당 도메인 허용이 필요하다(대표 환경 설정).
4. Reddit은 D-004에 따라 사용하지 않았다. 검색 결과에 노출된 Reddit 미러(redlib, birdcat 등) 링크는 **참고 인용에 쓰지 않고**, 같은 내용의 출처가 확인되는 경우에만 사용했다(Curse of Grimsey Island 항목은 미러 링크만 확인되어 `[인용-미검증, 신뢰 낮음]`).

## B. 표기 규칙 (판매량·매출)
| 표기 | 의미 | 예 |
|---|---|---|
| `[사실-수집]` | 개발팀장이 Steam/SteamSpy에서 수집한 값. 스토어 표기 리뷰 수·가격·태그 | 리뷰 수, 정가, 출시일 |
| `[사실-산술]` | 위 값으로 기획자가 사칙연산 | 증가 배율, 합산 |
| `[인용-미검증]` | WebSearch 요약. 원문 미열람 | 출처별 모든 외부 수치 |
| `[개발자 보고]` | 개발자 본인이 공개한 판매량·매출(공식 대시보드 값일 수 있으나 우리가 확인하지 못함) | Tiny Terraces, Gambonanza |
| `[외부 추정]` | 제3자 모델·도구가 추정한 판매량·매출 | Gamalytic, VG Insights, SteamSpy, Raijin, 리뷰 환산 시나리오 |
| `[언론 추정]` | 기사 작성자가 추정한 판매·매출 | GamesRadar의 The Operator $1.2~1.6M |
| 총매출 `[총]` / 순매출·실수령 `[순]` / `[구분 불명]` | 총매출은 환불·수수료·세금 이전, 순매출·실수령은 Steam 수수료 등 차감 후(개발사 실수령은 추가로 세금·퍼블리셔 몫 차감). 출처에 명시가 없으면 `[구분 불명]`이며 이 경우 총매출로 간주하지 않는다 | 01 문서 6.2 |
- **실제 판매량과 외부 추정치를 같은 열에 섞지 않는다.** 서로 다른 출처의 수치가 충돌하면 둘 다 병기하고 단일값으로 합치지 않는다(예: Minami Lane, Idle Pixel Fantasy).
- **리뷰→판매 환산은 시나리오(20/30/60)로만** 제시하며, 항상 "실제 판매량과 다를 수 있는 외부 추정"으로 표기한다(S15).
- Steam 수수료는 누적 매출 $10M까지 30%라는 보도를 사용(S16, 보도 간 표현 차이 있음).

---

## S1. 2025 Steam 출시 수 (Phase 1a, 변경 없음)
- SteamDB 19,112 / Gamalytic 12,732(12월 초)·20,353(이후) 인용: https://www.techspot.com/news/110592-nearly-half-19000-games-released-steam-year-went.html
- https://www.kitguru.net/gaming/joao-silva/steam-data-shows-over-19000-games-released-in-2025/
- https://howtomarketagame.com/2026/01/08/how-many-games-were-released-in-2025/ (검색 노출만, 미열람)
- https://mezha.ua/en/news/steam-games-statistics-315726/

## S2. 2025 출시 규모와 인기 도달 비율
- https://www.gamesradar.com/games/a-terrifying-20-282-games-were-released-on-steam-in-2025-and-just-608-managed-to-get-1-000-reviews-expert-finds-we-might-be-in-a-bit-of-an-indie-golden-age
- https://howtomarketagame.com/2026/01/27/what-the-hell-happened-in-2025/ (검색 노출만)

## S3. 성과 분포·중앙값
- https://80.lv/articles/analysts-report-drop-in-game-revenue-on-steam-despite-growing-number-of-releases (Gamalytic 중앙 $249 등)
- https://opencritic.com/news/22399/only-8-of-steam-games-gross-over-100-thousand-40-make-less-than-steam-listing-fees
- https://80.lv/articles/steam-earned-usd16b-in-2025-but-nearly-half-of-19-000-games-got-under-10-reviews
- https://wnhub.io/news/stores-and-publishing/item-49120 , https://wnhub.io/news/stores-and-publishing/item-51947
- https://www.notebookcheck.net/Indie-games-accounted-for-25-of-Steam-s-revenue-in-2025.1189429.0.html (Alinea Analytics 인용)
- https://www.baijing.cn/article/57220 (SUPERJUMP State of Indie, 중국어)
- https://www.steampageanalyzer.com/blog/median-steam-game-2026

## S4. 장르·시장 구조
- GameDiscoverCo 장르 매출: https://newsletter.gamediscover.co/p/which-genres-have-ruled-steam-a-new , https://gamedevreports.substack.com/p/gamediscoverco-steam-revenue-distribution (일부 유료)
- GameDiscoverCo long tail: https://gamedevreports.substack.com/p/gamediscoverco-the-long-tail-of-steam
- GameDiscoverCo 장르 흥행 변화: https://newsletter.gamediscover.co/p/how-have-the-genres-of-hit-pc-games
- https://80.lv/articles/75-of-revenue-on-steam-is-generated-by-action-titles-and-rpgs
- Gameworld Observer ($5 초과 중앙값): https://gameworldobserver.com/?p=28215
- Game Developer 태그 분석: https://gamedeveloper.com/business/analyzing-the-top-steam-tags-2
- https://automaton-media.com/en/news/study-of-best-selling-genres-on-steam-shows-sandbox-games-continue-to-stand-out-in-revenue/
- Statista(VG Insights 2020): https://statista.com/statistics/1356730/steam-indie-game-revenue-genre

## S5. 장르 기준선
- Steam Page Analyzer: https://www.steampageanalyzer.com/niches , https://www.steampageanalyzer.com/niches/visual-novel
- 내러티브 51개(VG Insights 인용 블로그): S2의 GamesRadar 기사 요약 내

## S6. 성장 세부 장르
- https://www.steampageanalyzer.com/blog/steam-niches-2026-filling-fastest (2026-09-27 스냅샷, 검색 요약만)
- https://www.pcgamer.com/games/life-sim/are-we-in-the-cozy-gaming-gold-rush-era-cozy-has-grown-over-250-percent-on-steam-and-200-percent-in-my-inbox-since-2024/
- https://www.pcgamer.com/games/life-sim/the-cozy-game-boom-is-the-clearest-trend-on-steam-over-five-years-of-data
- https://recognizingpatterns.substack.com/p/the-roguelite-cull-hasnt-happened (신뢰도 낮음)
- https://gamesradar.com/games/steam-in-2026-the-top-new-games-on-valves-store-are-a-shotgun-blast-of-dominant-trends-and-tropes-from-incrementals-to-roguelikes

## S7. 가격
- https://newsletter.gamediscover.co/p/are-steam-game-prices-dropping-and , https://gamedevreports.substack.com/p/gamediscoverco-people-are-spending
- https://www.gamigion.com/?p=27722
- https://80.lv/articles/report-the-majority-of-top-played-games-cost-usd20-or-less
- https://vginsights.com/indie-tools/game-pricing-tool (VG Insights는 Sensor Tower에 인수됨이라고 페이지 제목에 표기)

## S8. 사례 (Phase 1a, 변경 없음 + 사용 위치는 02 문서)
- The Operator: https://gamesradar.com/games/puzzle/in-a-huge-win-for-niche-games-this-solo-devs-4-hour-software-adventure-has-racked-up-usd1-million-in-revenue
- Gambonanza: https://automaton-media.com/en/news/it-still-feels-a-bit-random-honestly-solo-indie-dev-whose-breakout-hit-sold-200000-units-in-two-weeks-shares-detailed-breakdown-of-sales-and-what-boosted-wishli/ , https://nichegamer.com/gambonanza-sells-300000-copies-across-steam-and-mobile/
- Minami Lane: https://howtomarketagame.com/2024/12/18/minami-lane-6-months-of-development-750k-revenue/ , https://redlib.ssps.io/r/gamedev/comments/1c2dzu4/minami_lane_my_girlfriend_and_i_made_a_tiny_game (Reddit 미러 — 인용 보조만)
- Queen's Domain: https://www.noobfeed.com/articles/queens-domain-200000-copies-indie-rpg
- Tangy TD: https://kotaku.com/tangy-td-cakez-twitch-steam-pc-indie-success-story-2000679960
- Magic Research: https://dev.to/anulagarwal12/a-solo-game-developer-generated-over-400000-in-12-months-from-his-game-with-only-2-reddit-posts-5ahn
- Tiny Terraces: https://www.gamepressure.com/newsroom/how-much-can-you-earn-as-an-indie-dev-tiny-terraces-creator-share/zb889b
- Idle Pixel Fantasy: https://80.lv/articles/no-marketing-no-microtransactions-usd4-8k-and-23k-players-in-5-days-one-indie-story , https://www.gamesradar.com/games/solo-dev-spends-6-weeks-making-a-short-free-game-accidentally-wins-the-steam-algorithm-and-makes-usd4-200-in-5-days-then-rushes-to-prepare-a-big-update-seems-the-people-liked-my-honesty-and-that-i-dont-have-any-hidden-costs
- Danchi Days: https://automaton-media.com/en/game-development/developer-of-poignant-post-cozy-game-danchi-days-reveals-sales-reached-just-a-third-of-expectations-offers-candid-analysis-on-missteps-in-wishlist-conversion-and-marketing/
- Mythscroll(검색 요약 단독 확인, URL 별도 확인 필요 → **미확인**)
- Curse of Grimsey Island: https://cal1.lr.ggtyler.dev/r/gamedev/comments/1cm2la5/release_didnt_go_as_planned_can_anyone_help_me (Reddit 미러, 신뢰 낮음)
- V-Hunter Puzzler DX: https://yatchstudios.itch.io/v-hunter-puzzler-dx/devlog/543861/hunting-vampires-and-writing-postmortems
- Dungeons of Edera: https://www.gamedeveloper.com/game-platforms/post-mortem-on-our-launch-of-dungeons-of-edera-an-endlessly-replayable-dark-souls-roguelike
- Cabin Crew Life Simulator: https://www.gamesradar.com/games/simulation/success-beyond-expectations-earning-over-usd100-000-this-weird-job-sim-made-in-a-year-would-be-torture-for-me-but-its-changed-its-developers-life-after-bitter-failure
- Deep Pixel Melancholy: https://wnhub.io/news/stores-and-publishing/item-48313
- 저평가 전술 RPG: https://gamesradar.com/games/strategy/dev-of-slept-on-tactical-rpg-says-it-sold-badly-despite-glowing-reviews-my-next-project-will-be-more-focused-on-does-this-sell (게임명 미확인 → 02 문서 표에서 제외)
- Game Developer 솔로 경제성(총매출→순매출 사례): https://gamedeveloper.com/business/can-you-be-a-full-time-solo-indie-developer-

## S9. 개발자 포스트모템
- Extraneum: https://davidjalbert.itch.io/extraneum/devlog/1090186/extraneum-post-mortem-one-year-later
- Dream Warrior: https://high-tower-games.itch.io/dream-warrior/devlog/860725/dream-warrior-postmortem
- 위시리스트/키 배포 사례(Video Game Fables 등): https://gameworldobserver.com/2022/12/13/video-game-fables-revenue-steam-post-mortem-matt-sharp-momiji

## S10. 덱빌딩·로그라이크 플레이어 반응
- https://vaporlens.app/app/2862890/become_the_moon.md , https://vaporlens.app/app/2054770/combo_card_clashers.md , https://vaporlens.app/app/2097030/union_of_gnomes.md
- https://steamcommunity.com/app/646570/discussions/0/1620600279681610030
- https://www.taptap.io/post/5234225

## S11. 서사 게임 플레이어 반응
- https://www.destructoid.com/do-choices-matter-in-video-games/
- https://www.pcgamer.com/narrative-choice-is-one-of-the-most-misunderstood-promises-of-the-decade
- https://www.pcgamer.com/games/rpg/too-many-rpgs-dont-get-that-choices-that-matter-isnt-just-about-cause-and-effect-but-avowed-does/
- https://orca.cardiff.ac.uk/id/eprint/178841/1/VGOptionality_Revision3B.pdf

---

## (v2.0 추가) S12. 2026 출시 수와 AI 사용 공개 — 검색 요약 [인용-미검증]
- https://www.techpowerup.com/355452/nearly-50-of-all-new-steam-games-released-in-2026-openly-used-ai (SteamDB 인용: 2024 18,407 / 2025 21,169 / 2026 연중 30,244)
- https://www.gamingonlinux.com/2026/11/steam-is-officially-drowning-in-game-releases/ (2025 21,185 / 2026 연중 27,286, 월간 최고 3,738)
- https://www.gamesradar.com/games/steam-study-of-over-53-000-games-finds-60-90-percent-of-the-growth-in-monthly-releases-on-valves-store-is-from-games-using-ai-and-almost-none-of-them-make-money/ (Sulka Haro 분석 보도)
- https://dexerto.com/gaming/almost-half-of-all-new-steam-games-use-ai-now-3423933 (AI 공개 13.2% → 24% → 40.1%)
- https://gamesradar.com/games/valve-doesnt-want-to-talk-about-it-but-steams-slop-problem-is-obvious-ai-disclosures-are-up-nearly-500-percent-in-2-years-and-most-games-never-crack-10-concurrent-players
- https://www.pcgamer.com/gaming-industry/steam-week-in-review-this-indie-publisher-released-29-terrible-looking-steam-games-in-a-single-day-will-they-make-any-money/
- 한계: 추적 도구별 수치 차이, Valve가 2026-01 공개 요건을 변경해 연도 간 직접 비교 불가.

## S13. 모바일·타 플랫폼 비교 [인용-미검증]
- https://9to5mac.com/2026/02/25/app-store-gaming-revenue-hit-52-5b-in-2025-topping-google-play-and-steam-combined-report/
- https://gamedev.net/news/1834-mobile-revenue-remained-flat-across-2025-but-pc-gaming-sees-another-record-year/ (Sensor Tower 인용)
- https://wnhub.io/news/analytics/item-47614 (2024 모바일 vs Steam 백만 달러 확률)
- https://fungies.io/indie-developer-market-analysis-2026-2/ (블로그, 신뢰 낮음)
- https://www.pocketgamer.biz/is-steam-better-for-indies/
- 한계: 모바일 시장 규모 출처 간 불일치, 개발자 표본 상이. 콘솔 미조사.

## S14. AI 사용 공개와 플레이어 반응 [인용-미검증]
- https://www.pcgamer.com/software/ai/data-analyst-finds-ai-stigma-on-steam-can-reduce-the-number-of-reviews-a-game-gets-by-around-53-percent-and-the-reviews-it-does-get-are-more-negative/
- https://www.techpowerup.com/350230/games-made-with-gen-ai-suffer-up-to-53-worse-sales-on-steam
- https://www.notebookcheck.net/Party-Animals-hit-with-Steam-review-bombing-as-AI-slop.1299780.0.html
- https://kotaku.com/steam-next-fest-feb-2026-gen-ai-art-demos-2000673280
- https://www.pcgamer.com/gaming-industry/steam-week-in-review-spammy-ai-generated-capsule-art-is-a-pox-and-it-makes-browsing-steam-less-fun/
- https://www.creativebloq.com/3d/video-game-design/has-ai-ruined-steam-next-fest
- 한계: 단일 분석(리뷰 수 약 53% 적음, 긍정 중앙값 84.6% vs 88.3%), 인과·교란 변수 미분리.

## S15. 리뷰→판매 환산 계수 [인용-미검증]
- https://www.gamedeveloper.com/business/how-that-game-sold-on-steam-using-the-nb-number-2 , https://newsletter.gamediscover.co/p/how-that-game-sold-on-steam-using (NB number: 237개 게임, 평균 63·중앙값 58, 연도별 중앙값 2017 이전 74 / 2019 51 / 2020 38, 설문 2020-08)
- https://www.gamedeveloper.com/business/using-steam-reviews-to-estimate-sales (Birkett 2018 중앙값 77로 요약됨)
- https://gameworldobserver.com/2022/11/15/how-to-count-game-sales-steam-2022-review-multiplier
- https://wnhub.io/news/marketing/item-719 (신작 흥행작 비율 약 60배에 근접 보도 제목)
- https://www.steampageanalyzer.com/blog/steam-review-to-sales-multiplier , https://www.steampageanalyzer.com/blog/boxleiter-method-explained (2022년 이후 약 30배 주장, 상업 도구, 방법론 검증 불가)
- 한계: 설문은 2020년 기준. 장르·연도·플레이어 성향에 따라 변동. 이 프로젝트는 20/30/60을 시나리오로만 사용.

## S16. Steam 수수료 [인용-미검증]
- https://www.pcgamer.com/au/valves-new-revenue-sharing-favours-big-budget-games-and-indie-devs-arent-happy
- https://fortune.com/2018/12/01/steam-valve-developer-revenue-agreement/
- https://www.neowin.net/news/valve-introduces-new-revenue-share-tiers-for-steam-promising-bigger-cuts-for-studios/
- 한계: 2018년 보도. 구간 적용 방식(한계 vs 전체) 표현이 매체마다 다름. **Valve 공식 문서는 열람하지 못했다.** 현재 수수료 정책은 사용 전 재확인 필요.

## S17. 총매출 대 순액 사례 [인용-미검증]
- https://www.gamedeveloper.com/business/steam-indie-game-sales-numbers-battle-royale-tycoon (15,000장, 총 $120K, 순 약 $50K)
- https://gameworldobserver.com/2023/12/07/indoorlands-indie-park-sim-bad-roi-right-genre-steam
- https://www.gamedeveloper.com/business/master-spy-postmortem-we-didn-t-make-a-million-dollars-on-steam-but-that-s-okay-
- https://www.gamedeveloper.com/business/postmortem-from-an-unknown-indie-dev-first-launch-on-steam
- 한계: 연도·장르 상이. 방향 참고용.

## S18. Slay the Spire 2 / 로그라이크 덱빌더 [인용-미검증]
- https://www.steampageanalyzer.com/niches/roguelike-deckbuilder (2026-09-27 스냅샷: 연간 건수 2024=143, 2025=224, 2026 동일 주 +93%, 미출시 페이지 905)
- https://www.gamingonlinux.com/2026/03/slay-the-spire-2-becomes-the-biggest-roguelike-deck-builder-on-steam-ever/
- https://tech4gamers.com/slay-the-spire-2-574k-peak-players-steam/ (최대 동시 접속 574,638, 2026-03 Early Access, $24.99)
- https://www.gamesradar.com/au/games/roguelike/slay-the-spire-2-flies-past-165-000-concurrent-steam-players-instantly-nearly-tripling-the-all-time-peak-for-the-original-roguelike-icon-and-dethroning-marathon-as-steams-top-selling-game/

## S19. Queen's Domain 보조 확인 [인용-미검증]
- https://www.rpgsite.net/news/21804-queens-domain-has-sold-300k-copies-worldwide-sales-numbers-new (출시 24일 30만 장)
- https://games.gg/news/queens-domain-100000-sales-milestone/
- https://otakukart.com/indie-rpg-queens-domain-sells-230000-copies-and-generates-3-million-despite-being-mostly-developed-by-two-people/ ($3M 추정, 구분 불명)
- https://www.gematsu.com/2025/12/retro-style-first-person-fantasy-action-rpg-queens-domain-announced-for-pc
- https://www.gamesradar.com/games/action-rpg/a-new-action-rpg-that-picks-up-where-fromsoftware-left-off-with-kings-field-hit-50-000-steam-wishlists-in-a-week-and-i-totally-see-why

## S20. The Operator 보조 확인 [인용-미검증]
- https://www.indie-games.eu/how-the-operator-sold-nearly-50000-copies-in-its-first-month/
- https://schedule.gdconf.com/session/from-project-operator-to-the-operator-postmortem-of-supporting-a-solo-dev-to-find-launch-success/915086 (GDC 세션 소개: 위시리스트 34만+, 12만+ 판매, Steam 매출 $1.3M, 마케팅 $50K — 검색 요약 기준, 세션 본문 미열람)
- https://newsletter.gamediscover.co/p/how-this-tiny-dev-narrative-game
- https://raijin.gg/app/1771980/The_Operator (외부 추정 도구, 확신도 중간)

## S21. Tangy TD 보조 확인 [인용-미검증]
- https://www.pcgamer.com/gaming-industry/game-development/dev-breaks-down-in-tears-when-4-years-of-work-are-rewarded-with-usd250-000-earnings-in-a-week-i-dont-know-why-people-are-so-nice/
- https://80.lv/articles/solo-developer-bursts-into-tears-when-he-sees-his-tower-defence-game-earned-usd250-000
- https://www.3djuegos.com/pc/noticias/siento-que-no-me-merezco-rompio-a-llorar-pasar-1-460-dias-desarrollando-su-juego-petarlo-semana (1,460일 = 4년)
- https://spilled.gg/developer-steam-revenue-hours-tower-defense-game-sales

## S22. 플레이어 정성 조사 (03 문서) [인용-미검증]
- 덱빌더: https://gamesradar.com/slay-the-spire-dev-thinks-some-imitators-of-its-roguelike-deck-builder-dont-go-far-enough-we-showed-you-why-this-was-best , https://pcgamer.com/slay-the-spire-is-a-brilliant-genre-mash-up-with-third-act-problems , https://www.giantbomb.com/slay-the-spire/3030-59383/forums/my-frustrations-with-slay-the-spire-100-hours-late-1822259/
- 서바이버라이크: https://vaporlens.app/app/4625810/internet_survivor_survivors , https://www.gfinityesports.com/article/are-roguelike-games-turning-into-slop , https://www.destructoid.com/soulslikes-are-again-the-dominant-gaming-genre-and-the-fatigue-is-getting-real/
- 코지·경영(자동 요약 페이지): https://vaporlens.app/app/965190/night_rolls_cozy_store , https://vaporlens.app/app/3467040/bookshop_simulator , https://vaporlens.app/app/2922570/tailside_cozy_cafe_sim , https://vaporlens.app/app/3196440/vacation_cafe_simulator , https://vaporlens.app/app/2678990/minami_lane , https://vaporlens.app/app/239820/game_dev_tycoon , https://vaporlens.app/app/1429880/little_sim_world , https://vaporlens.app/app/726840/city_game_studio_your_game_dev_adventure_begins , https://vaporlens.app/app/1354830/cat_cafe_manager , https://vaporlens.app/app/3501540/spiritstead , https://www.steampageanalyzer.com/competitor-report/sample
- 서사: https://opencritic.com/kzwix/review/18955/the-necromancers-tale , https://gamegeeker.com/de/games/dispatch-2592160/review (Dispatch 긍정 97% 인용)
- 방치형(비-Steam 포럼): https://itch.io/post/13778508 , https://itch.io/post/15658446 , https://lemm.ee/post/32027332 , https://www.patreon.com/Subpixel/posts/10-rules-for-160530914

## S23. 보조 사례 (02 문서 5장) [인용-미검증]
- 서바이버라이크 소규모(연도 미확인): https://simonschreibt.de/?p=10395
- 공포: https://www.gamesradar.com/games/horror/steam-rejected-the-build-at-the-finish-line-the-last-3-months-were-intense-crunch-and-the-story-was-finished-3-days-before-launch-how-one-dev-scraped-together-a-horror-hit-that-accidentally-sold-150-000-copies , https://respawn.outlookindia.com/amp/story/gaming/gaming-news/indie-horror-horses-sells-18k-despite-steam-and-epic-store-bans
- 팩토리: https://www.gamingonlinux.com/2026/08/the-impressive-sandustry-already-hit-100k-sales-with-an-early-multiplayer-mod-out-now/
- Deep Pixel Melancholy 위시리스트: S8 wnhub 링크

## S24. 개발팀장 수집 데이터 (저장소 내부 파일, 원자료 기반 [사실-수집])
- 수집일 2026-12-18, 호스트 store.steampowered.com(검색 JSON·appdetails), steamspy.com(appdetails). 정의·한계: `research/data/collection-report.md`
- 집계 표: `research/data/tables_full.md`(A 출시 수, B 성과 분포, C 가격, D 긍정%, B' 층화 표본, E 저성과, M 중복)
- 덱빌딩 검증: `research/data/deckbuilding_verification.md`
- 사례 표: `research/data/table_G_cases.csv`, 저성과 표본 `research/data/table_E_lowperf.csv`, 층화 표본 `research/data/sample_*.csv`, 목록 `research/data/list_*.csv`
- 사양: `research/data-spec-final.md`, 접근성: `research/reddit-access-feasibility.md`(D-004로 사용 안 함)
- 한계 요약: 리뷰 10건 미만은 0으로 표기됨(L1), 코호트 기간 불일치(L2), 태그 폭 효과(L3), 소급 태그 가능(L4), 현재 정가(L5), SteamSpy 소유자 결측(L6), 층화 표본 n=30(L7), 리뷰≠판매(L8).

## (v3.0 추가) S25. 개발팀장 추가 집계 R1~R8 (저장소 내부, 원자료 기반 [사실-수집]/[사실-산술])
- `research/data/additional-tables.md` (호출 0, 목록·표본 CSV 읽기만): 0장 리뷰 표기 정의 정정, R1 출시 연도별 코호트, R2 가격대 n, R4 ≥1,000 층 개발사·퍼블리셔(후보 매핑 D=Cozy, E=Detective 대리), R5 리뷰 10~99건 표본(개발사 203건 미보강), R6 태그 폭 효과, R7 집중도 60% 이상 상위 N개 제외, R8 RPG∩Story Rich∩Turn-Based 3중 교집합, R3-b AI 공개 필드 캐시 확인(필드 없음).
- 보조 CSV: `r1_cohort_by_year.csv`, `r4_ge1000_developers.csv`, `r5_midtier_sample.csv`, `r8_rpg_storyrich_turnbased.csv`(위치: `research/data/`).
- 정정(기존 문서 유지, 메모 추가): 스토어 검색 리뷰 수 0 = 0~9건(목록 54,672건 중 1~9건 0개, SteamSpy 교차 시 표기 0건 표본 760건 중 24.5%가 1~9건 [하한 성격 추정]). `01-market-analysis.md` L8 아래, `02-case-studies.md` 4장 앞에 정정 메모. 03은 영향 없음(긍정%는 리뷰 10건 이상만 사용).
- 한계: 태그는 수집 시점 상태(소급 가능), 상한 도달 질의는 코호트 기간이 짧음, R1의 2023 대비 2026H1 비교는 연령 효과 포함, R4 후보 매핑은 비타깃 혼입(Detective: GeoGuessr·Contraband Police 등).

## (v3.0 추가) S26~S31. 04 기술 검토 출처 (개발팀장 조회, 2026-12-18, 전부 [인용-2차] 검색 요약, 원문 미열람)
04-technical-feasibility.md 9장 출처 표를 그대로 옮김. 기획자는 재확인하지 않았다.
- S26 Steam AI 공개 개정(2026-01): https://www.pcgamer.com/software/ai/steam-updates-ai-disclosure-form-to-specify-that-its-focused-on-ai-generated-content-that-is-consumed-by-players-not-efficiency-tools-used-behind-the-scenes/ , https://www.techpowerup.com/345302/steam-ai-disclosure-gets-clarification-for-ai-in-dev-tools , https://www.notebookcheck.net/Steam-updates-AI-disclosure-form-requiring-developers-to-report-visible-and-in-game-AI-but-not-background-tools.1206103.0.html
- S27 Steam Direct 등록비·환급($100): https://partner.steamgames.com/doc/gettingstarted/appfee
- S28 2025 출시작 중 총매출 $1,000 미만 비율(2차): https://respawn.outlookindia.com/gaming/gaming-news/thousands-of-steam-games-fail-to-recoup-100-submission-fee
- S29 위시리스트 경험칙: https://howtomarketagame.com/2026/06/25/archive-how-many-wishlists-should-i-have-when-i-launch-my-game/ , https://www.gamedeveloper.com/business/steam-the-new-wishlists-to-first-week-sales-expectations
- S30 현지화 가격: https://allcorrectgames.com/localization-pricing/ , https://www.gamedeveloper.com/programming/how-much-does-game-localization-cost- , https://www.pangea.global/blog/game-localization-cost-budget-planning-and-roi-for-studios/
- S31 CC0 에셋·미국 저작권청 AI Part 2: https://kenney.nl/support , https://www.copyright.gov/newsnet/2025/1060.html , https://ipwatchdog.com/2025/01/29/part-two-copyright-office-ai-report-says-creative-prompting-doesnt-constitute-authorship/

## (v3.0 추가) S32. 회사 결정·내부 문서
- `company/decisions.md` D-003(조사 계획 승인, 데이터 접근 (가) 범위), D-004(CSV 커밋, Reddit 미사용).
- `projects/001-market-research/README.md`(지시서), `research-plan.md`, `research/data/collection-report.md`(11장 정정 주석), `research/data/tables_full.md`(말미 정정).

## 05·06·00에서 쓴 수치의 출처 매핑 (Phase 3)
| 수치 | 출처 |
|---|---|
| ≥100 비율, ≥1000 비율, P90, 상위 1% 점유, 정가 중앙값, $15+ 비중, 긍정% | S24 → 01 4·6장 |
| 2026H1 ≥100 비율(같은 연령 비교), 연도별 코호트 | S25 R1 |
| 가격 구간별 n과 ≥100 비율 | S25 R2 |
| 자체 배급·외부·중견·비인디 비율, 레퍼런스 게임 리뷰·긍정 | S25 R4(r4_ge1000_developers.csv) |
| 중간층 정가 중앙값 | S25 R5(표본 30건, 개발사 미보강) |
| 태그 폭 효과(15쌍 중 12쌍, 순위상관 -0.63) | S25 R6 |
| 상위 N개 제외 재계산, Balatro·Megabonk·Brotato 등 상위 5 | S25 R7 |
| 3중 교집합 성과 | S25 R8 |
| 공수·현금·달력·AI 적합·수령액 환산·T5/T10/T20 | 04 문서(개발팀장 [추정]) |
| 사례 매출·개발 기간·팀 규모 | 02 → S8, S19~S21 [인용-2차] |
| 플레이어 불만·차별화 가설 | 03 → S10~S11, S22 [인용-2차, 가설] |

## 데이터 수집 한계 (종합)
- 원문 미열람 외부 수치 다수(S1~S23, S26~S31). 유료벽(GameDiscoverCo), 허용 도메인 제한. 기획자 WebFetch는 store.steampowered.com·steampageanalyzer.com 등에서 도달 불가(ENOTFOUND).
- 모바일·콘솔 직접 조사 없음.
- 4주 후 재수집(R3)·AI 공개 필드 확인(R3-b) 미수행(01 문서 7·10장, 06 10장). R5 개발사·퍼블리셔 203건 미보강(대표 승인 대기).
- Reddit 미사용(D-004), Steam 리뷰 본문 미수집(appreviews 302 차단, 우회하지 않음).
- 리뷰 0~9건 구간 구분 불가(정정 메모 참고). 리뷰는 판매량이 아니다(L8). 리뷰→판매 환산은 2020년 설문 기반(S15).
- 개발 공수·현금·수령액 비율은 전부 [추정]이며 이 환경에서 프로토타입으로 보정한 값이 없다(04 9장).
- 기획자는 게임을 직접 플레이하지 못했다. 플레이 경험 판단은 리뷰·문헌 기반이다.
- 05의 5점 점수는 모두 [의견]이며 루브릭 경계는 기획자 판단이다(05 2장).
