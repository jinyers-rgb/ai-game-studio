# 업무 기록: 모바일 조사 도구·데이터 접근 확인

- 일자: 2026-12-18 / 작성: 개발팀장
- 지시: Project 001 v2(D-006) 9장 1단계, 기획자 조사 계획 전 사전 확인

## 결과
- 산출물: `projects/001-market-research/research/tool-check-mobile-technical-lead.md`
- 접근 확인 호출 9회(예산 20회). 신규 확인: developer.android.com 200, 나머지 8개 403.
- WebSearch 12회로 API·약관·무료 범위 조사. 약관 원문은 못 읽어 자동수집 허용 여부는 전부 "미확인".
- 핵심 발견: Apple 공식 경로로 다운로드·매출 불가(평점 수·차트만). Google Play는 타 앱용 공식 API 없음. 차트 피드는 `rss.marketingtools.apple.com`이 정식 호스트로 보이며 Main Claude가 시험한 호스트명과 다름(둘 다 현재 차단).
- 최소 허용 요청: 필수 itunes.apple.com, rss.marketingtools.apple.com / 권장 play.google.com, sensortower.com, appmagic.rocks, www.kocca.kr, support.google.com.
- 예상 호출 현실 700~1,200, 상한 2,000.

## 의사결정 근거
- 약관은 검색 요약만 보고 판단하지 않고 미확인으로 남김. Google Play 수집은 대표 결정 사항으로 분리.
- 허용 요청은 "WebSearch로 대체 가능한가"를 기준으로 우선순위 부여.

## 시도했으나 안 된 것 / 한계
- 8개 신규 호스트 접속 실패(차단). 우회 안 함.
- 리뷰 RSS 생존 여부, Lookup 일괄 조회 상한, 차트 게임 필터 가능 여부는 검증 못 함.

## 남은 일
- 대표 호스트 허용 후: 각 API 5~10회 소량 검증 -> 본 수집 -> 호출 수 사전 보고.
- 약관·robots.txt 확인(허용 후 열람 가능한 문서 대상).

## 승인 요청
- 호스트 허용(필수 2 + 권장 5), Google Play 수집 방식, 이메일 등록이 필요한 리포트 사용 여부.
