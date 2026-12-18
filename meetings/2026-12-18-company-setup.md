# 회의/협업 기록: 회사 운영 기반 구축 및 직원 등록

- 일자: 2026-12-18
- 형태: 대표 보고 (설립 작업 결과)
- 참여: 대표 / Main Claude
- 관련 결정: D-001, D-002

## 수행 내용
- `CLAUDE.md`(최상위 운영 원칙·위임 규칙), 조직도, 직원 프로필 2건, 의사결정·피드백 기록, 문서 양식 작성
- Subagent 2건 등록: `technical-lead`, `game-designer` (model: sonnet, memory: project)
- 프로젝트 공통 권한 설정(`.claude/settings.json`)과 기획자 쓰기 범위 제한 훅 추가

## 실행 검증 (Claude Code 2.1.352, 헤드리스 `claude -p`)
| 항목 | 결과 |
|------|------|
| 두 에이전트가 사용 가능한 agent 목록에 로드됨 | [사실] 확인 |
| Main Claude가 `game-designer`에게 위임하고 결과 수신 | [사실] 확인 |
| `game-designer` 도구: Read, Write, Edit, Glob, Grep, WebSearch, WebFetch (Bash 없음) | [사실] 확인 |
| `technical-lead` Bash 실행 (`node --version`) | [사실] 확인 |
| 각 직원의 정체성·핵심 가치 인식 | [사실] 확인 |
| 기획자 쓰기 제한: `projects/<p>/src/` 차단, `projects/<p>/design/` 허용 | [사실] 확인 (테스트 파일은 삭제) |
| 개인 메모리 자동 주입 및 업무 후 메모리·업무 기록 갱신 | 미검증 (테스트 중 기록 수정을 금지했음). 첫 실제 업무에서 확인 필요 |

## 발견한 문제와 조치
- 에이전트 frontmatter의 `hooks:`에 등록한 훅이 Subagent 실행 시 동작하지 않았다 [사실].
- 조치: 훅을 프로젝트 레벨(`.claude/settings.json`)로 옮기고, 훅 입력의 `agent_type` 값이 `game-designer`일 때만 적용하도록 변경. 재검증 결과 정상 차단.

## 후속 조치
| 할 일 | 담당 |
|------|------|
| 첫 실제 업무에서 메모리·업무 기록 갱신 동작 확인 | Main Claude |
| 회사명·장르·엔진 등 미결 사항(Q-001~006) 결정 착수 여부 | 대표 |
