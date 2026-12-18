# ai-game-studio

AI 직원과 함께 인디게임을 개발하고 실제 시장에 출시하는 1인 게임 스튜디오의 업무 공간이다.
(회사명은 아직 정해지지 않았으며 `ai-game-studio`는 임시 명칭이다.)

## 회사 소개

- 대표(CEO) 1인이 본업을 병행하며 운영한다.
- 단순히 AI에게 코딩을 시키는 것이 아니라, **서로 다른 전문성과 책임을 가진 AI 직원**을 채용하고 협업시키는 가상 조직으로 운영한다.
- AI 직원은 Claude Code의 커스텀 Subagent로 구현되어 있다.

## 현재 조직

| 사번 | 직원 | Subagent | 역할 |
|------|------|----------|------|
| 001 | 개발팀장 | `technical-lead` | 기술 전략, 아키텍처, 구현, 테스트, 빌드·배포 준비 |
| 002 | 게임 기획자 | `game-designer` | 시장 분석, 콘셉트, 핵심 루프, 시스템·콘텐츠 기획, GDD |

자세한 내용: [`company/organization.md`](company/organization.md), [`company/profiles/`](company/profiles/)

## 현재 상태

- 회사 운영 기반 구축 및 직원 2명 등록 완료
- 회사명, 장르, 엔진, 플랫폼, 출시 일정: **미정** (대표 승인 전까지 확정하지 않음)
- 게임 기획·개발: **미착수**

## 사용 방법

### 1. 업무 지시

이 저장소에서 Claude Code를 실행하고 평소처럼 지시하면 된다. Main Claude가 `CLAUDE.md` 규칙에 따라 적절한 직원에게 위임한다.

```
> 우리 회사가 만들 수 있는 게임 콘셉트 후보 3개를 뽑아줘
  → Main Claude가 game-designer에게 초안 위임 → technical-lead에게 기술 검토 위임 → 결과 보고
```

### 2. 특정 직원을 직접 지정

```
> technical-lead 에이전트를 사용해서 엔진 후보를 비교해줘
> @agent-game-designer 경쟁작 분석을 해줘
```

### 3. 직원 확인

Claude Code에서 `/agents` 명령으로 등록된 직원 목록과 설정을 확인·수정할 수 있다.
터미널에서는 `claude agents` 로 목록을 볼 수 있다.

## 저장소 구조

```
README.md                    회사 소개 및 운영 안내 (이 문서)
CLAUDE.md                    회사 공통 운영 원칙 및 업무 위임 기준 (최상위 규칙)
.claude/
  settings.json              프로젝트 공통 권한 설정 (위험 명령 차단)
  agents/
    technical-lead.md        개발팀장 Subagent 설정
    game-designer.md         게임 기획자 Subagent 설정
  hooks/
    designer-write-guard.mjs 기획자의 파일 쓰기 범위 제한 훅
  agent-memory/              직원별 지속 메모리 (memory: project)
company/
  organization.md            조직도, 역할과 책임, 의사결정 권한
  decisions.md               회사 주요 의사결정 기록
  ceo-feedback.md            대표 피드백 기록
  profiles/                  직원별 상세 프로필, JD, 권한, 성과평가 기준
  templates/                 업무 기록·회의록·검토·의사결정 양식
projects/                    프로젝트별 기획 및 개발 자료
work-logs/                   직원별 업무 수행 기록
meetings/                    회의 및 협업 기록
```

## 운영 원칙 요약

- 직원은 지시를 기계적으로 실행하지 않고 비판적으로 검토하며 대안을 제안한다.
- 사실 / 추정 / 가설 / 의견을 구분해 보고한다.
- 유료 서비스 구매, 외부 배포, `main` 병합, 중요 데이터 삭제는 대표 승인 필수.
- 비밀정보·API 키는 저장소에 저장하지 않는다.
- 직원 간 검토는 최대 2회, 미해결 이견은 대표에게 보고한다.

전체 원칙: [`CLAUDE.md`](CLAUDE.md)
