# Changelog

이 프로젝트의 주요 변경 사항은 이 파일에 기록됩니다.
형식은 [Keep a Changelog](https://keepachangelog.com/ko/1.1.0/)를 참고하며, 버전 관리는 [Semantic Versioning](https://semver.org/lang/ko/)을 따릅니다.

## [Unreleased]

## [0.1.0] - 2026-12-03

### Added
- **실행 자산 (`templates/`)**
  - [templates/AGENTS.md](./templates/AGENTS.md): 5대 범용 운영 원리를 80줄 이하·2,000토큰 미만 최소 상시 판단 기준으로 정제한 실행 템플릿
  - [templates/task-contract.md](./templates/task-contract.md): 비자명한 위임 작업을 위한 할 일·가드레일·종료조건 표준 작업 계약 양식
- **운영 원리·아키텍처 문서 (`docs/`)**
  - [docs/principles.md](./docs/principles.md): 5대 범용 에이전트 운영 원리 해설, 근거, 안티패턴 및 추적 매트릭스
  - [docs/placement-model.md](./docs/placement-model.md): 루트 `AGENTS.md`(Layer A) · 결정론적 인프라(Layer B) · 지연 로딩 자산(Layer C) 3계층 배치 기준
  - [docs/evolution-loop.md](./docs/evolution-loop.md): Phase B 점진적 개선 루프(실전 마찰→ADR→수정+가지치기→회귀→버저닝)
- **아키텍처 결정 기록 (`docs/decisions/`)**
  - [docs/decisions/README.md](./docs/decisions/README.md): ADR 작성 규약 및 인덱스
  - [docs/decisions/0001-keep-agents-md-minimal.md](./docs/decisions/0001-keep-agents-md-minimal.md): 루트 `AGENTS.md` 최소화 및 예산 게이트 결정
  - [docs/decisions/0002-tool-neutrality-and-adapters.md](./docs/decisions/0002-tool-neutrality-and-adapters.md): 핵심 원리 도구 중립성 유지 및 어댑터 분리 결정
- **출처 기록 및 스킬 스캐폴드**
  - [docs/sources/2026-12-howborisusesclaudecode.md](./docs/sources/2026-12-howborisusesclaudecode.md): 외부 참고 출처 메타데이터·수집 시점·2차 큐레이션 한계 요약(원문 비복제)
  - [skills/README.md](./skills/README.md): 지연 로딩 스킬 디렉터리 안내 및 확장 기준
- **결정론적 검증 게이트 및 CI**
  - [scripts/verify.py](./scripts/verify.py): 필수 파일·예산·도구 중립성·상대 링크·민감정보/로컬 경로 자동 검증 스크립트(Python 3 표준 라이브러리 전용)
  - [.github/workflows/verify.yml](./.github/workflows/verify.yml): Push 및 Pull Request 시 `python3 scripts/verify.py` 자동 실행 CI
- **저장소 기본 문서**
  - [README.md](./README.md), [LICENSE](./LICENSE) (MIT)
