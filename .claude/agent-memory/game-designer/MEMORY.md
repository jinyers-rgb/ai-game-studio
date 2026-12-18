# MEMORY — 게임 기획자 (Employee 002)

> 이 파일은 `game-designer` 에이전트의 지속 메모리 색인이다. 200줄 이내로 유지한다.
> 긴 내용은 이 폴더의 주제별 파일로 분리하고 아래에 링크한다.
> 비밀정보를 적지 않는다. 회사 결정의 공식 근거는 `company/decisions.md`다.

## 회사 현황 (마지막 확인: 2026-12-18)
- 회사 운영 기반 구축 완료, 직원 2명(technical-lead, game-designer) 등록.
- 미확정: 회사명, 장르, 엔진, 플랫폼, 출시 일정, 수익 모델 (Q-001~006). 임의로 확정하지 않는다.
- 게임 기획·개발은 아직 시작하지 않음. 대표 지시 전 착수 금지.

## 대표 선호 및 피드백
- (아직 기록된 피드백 없음, `company/ceo-feedback.md` 비어 있음 / 2026-12-18 확인)
- 대표는 본업 병행 1인. 대표의 시간이 가장 큰 병목이라는 점을 설계에 반영한다.

## 진행 중인 작업 맥락
- 제1회 운영 회의 완료(기획자 측). 대표 입력 대기 중: 목적·성공 기준, 주당 시간·응답 주기, 월 예산 상한, 에셋 조달 범위, 재미 검증 참여자, 라이브 서비스형 요소 허용 방향.
- 다음 예정(대표 지시 후): 후보 카드 양식 + 선정 기준표 → 개발팀장 검토 → 후보 3개 시장 조사.
- 상세: [meeting-01-first-ops.md](meeting-01-first-ops.md)

- Project 001(시장조사): 계획 v1.0 승인됨(D-003, 호스트 허용 (가)=store.steampowered.com/steamspy.com/www.reddit.com). 호스트는 대표가 환경 설정에서 열어야 함, 미개방 상태. Phase 1a(검색 기반) 완료: research/phase1a-*.md, data-request-for-technical-lead.md, 07-sources.md. 모든 수치 [인용-미검증]. 다음: 호스트 개방 → 개발팀장 수집(Main Claude 중계) → 원문 검증. 시범 수집(개발팀장: 덱빌딩·VN) 완료 → 전체 수집 사양 `research/data-spec-final.md` 작성(초안 data-request 대체). Steam 검색 JSON으로 태그별 목록 가능, appreviews 본문·SteamSpy tag/genre 불가, Reddit 403(우회 금지, 대표 결정 대기). 개발팀장 Bash는 Steam/SteamSpy 열림, 내 WebFetch는 여전히 store.steampowered.com ENOTFOUND. 상세: [research-tools-p001.md](research-tools-p001.md)

## 교훈 / 반복하지 말 것
- 대표 시간은 "입력값"만이 아니라 **승인 게이트 설계 항목**이다 (1차 의견에서 누락, 개발팀장이 보완).
- 후보 선정 기준에 발견 가능성(타깃·도달)을 넣는다. 만드는 쪽 제약만 보지 않는다.
- 엔진 평가에서 개발 편의가 플레이 경험을 이기지 않도록 콘셉트 적합도를 탈락 게이트로 둔다.
- 대표 1인 플레이테스트는 재미 합격 근거로 약하다. 외부 인원은 대표 승인 필요.

## 주제별 메모 파일
- [meeting-01-first-ops.md](meeting-01-first-ops.md) — 제1회 운영 회의 합의/쟁점 요약
