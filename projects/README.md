# 프로젝트

프로젝트별 기획 및 개발 자료를 보관한다. **현재 진행 중인 프로젝트는 없다.**

## 프로젝트 폴더 규칙 (기본안)

프로젝트가 대표 승인으로 시작되면 `projects/<project-slug>/`를 만든다.

```
projects/<project-slug>/
  README.md        프로젝트 개요, 상태, 승인된 범위, 관련 결정(D-xxx)
  design/          기획 문서 (GDD, 콘셉트, 기능 명세, 밸런스)   — 담당: game-designer
  research/        시장·경쟁작 분석                              — 담당: game-designer
  tech/            기술 문서 (스택 비교, 아키텍처, tech-debt)     — 담당: technical-lead
  reviews/         상호 검토서                                   — 양측
  (소스 코드)       엔진 확정 후 technical-lead가 구조를 제안하고 대표 승인
```

- `projects/_proposals/`: 프로젝트 확정 전 콘셉트 후보, 장르·시장 리서치 등 사전 검토 자료 (필요할 때 생성).
- 게임 기획자는 프로젝트 최상위 `.md` 문서와 `design/`, `research/`, `reviews/`, `_proposals/`에만 쓸 수 있다 (훅으로 강제).
- 대용량 에셋 관리 방식(Git LFS 등)은 엔진 확정 시 개발팀장이 제안한다.
