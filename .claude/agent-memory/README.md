# 직원별 지속 메모리 (Agent Memory)

각 Subagent는 `memory: project` 설정으로 이 폴더 아래 **자기 이름의 폴더**를 지속 메모리로 사용한다.

| 직원 | 메모리 폴더 |
|------|-------------|
| 개발팀장 | `technical-lead/` |
| 게임 기획자 | `game-designer/` |

## 동작 방식 (Claude Code 공식 기능)

- 에이전트가 실행될 때 `MEMORY.md`의 앞부분(약 200줄 / 25KB)이 해당 에이전트의 시스템 프롬프트에 자동 주입된다.
- 에이전트는 Read/Write/Edit 도구로 이 폴더의 파일을 직접 갱신한다.
- `MEMORY.md`는 **색인**으로 짧게 유지하고, 긴 내용은 같은 폴더의 주제별 파일(예: `ceo-preferences.md`, `lessons.md`)로 나눈다.
- `memory: project` 범위이므로 Git으로 버전 관리되며 대표가 언제든 검토·수정할 수 있다.

## 운영 규칙

- 비밀정보·인증정보를 메모리에 적지 않는다 (Git에 커밋된다).
- 회사 결정의 근거는 `company/decisions.md`이며, 메모리는 개인 작업 맥락과 학습을 위한 보조 기록이다. 둘이 다르면 `company/decisions.md`가 우선한다.
- 대표는 메모리 내용이 잘못되었으면 직접 수정하거나 Main Claude에게 수정을 지시할 수 있다.
