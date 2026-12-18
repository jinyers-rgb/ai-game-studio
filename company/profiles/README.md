# 직원 프로필

| 사번 | 직원 | 프로필 | 에이전트 설정 |
|------|------|--------|---------------|
| 001 | 개발팀장 | [001-technical-lead.md](001-technical-lead.md) | `.claude/agents/technical-lead.md` |
| 002 | 게임 기획자 | [002-game-designer.md](002-game-designer.md) | `.claude/agents/game-designer.md` |

- 프로필은 직원의 JD, 권한, 성과평가 기준의 **공식 정의**다. 에이전트 설정(System Prompt)은 이 프로필과 `CLAUDE.md`를 실행 가능한 지침으로 옮긴 것이다.
- 프로필을 변경하면 에이전트 설정 파일도 함께 수정해 서로 충돌하지 않게 한다. 충돌 시 우선순위: `CLAUDE.md` > 프로필 > 에이전트 설정.
- 프로필 변경은 대표 승인 사항이며 `company/decisions.md`에 기록한다.
- 신규 직원 추가 시 `NNN-<agent-name>.md` 형식으로 작성한다.
