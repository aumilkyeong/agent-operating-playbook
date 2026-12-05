# Changelog

이 프로젝트의 주요 변경 사항은 이 파일에 기록됩니다.
형식은 [Keep a Changelog](https://keepachangelog.com/ko/1.1.0/)를 참고하며, 버전 관리는 [Semantic Versioning](https://semver.org/lang/ko/)을 따릅니다.

## [Unreleased]

## [0.3.0] - 2026-12-05

### Added
- **지연 로딩 스킬 (`skills/`)**
  - [skills/autonomous-experiment-loop/SKILL.md](./skills/autonomous-experiment-loop/SKILL.md): 불변 평가 계측기·최소 가변 표면 분리, 무변경 기준선 선측정, 반복 예산·하드 타임아웃·조기 실패·크래시 2분류, 출력 리다이렉션·롤백 독립 실험 원장, 단순성 기준을 통합한 유계 단조 실험 래칫 파일럿 스킬
- **아키텍처 결정 및 외부 출처 기록**
  - [docs/decisions/0004-bounded-experiment-ratchet-and-immutable-eval.md](./docs/decisions/0004-bounded-experiment-ratchet-and-immutable-eval.md): 불변 평가 경계와 유계 단조 실험 래칫의 Layer B·C 분리, Layer A 무수정 유지, 무중단 실행·권한 전면 해제 기각 결정
  - [docs/sources/2026-12-karpathy-autoresearch.md](./docs/sources/2026-12-karpathy-autoresearch.md): 외부 1차 공개 저장소(커밋 `228791f` 직접 열람) 메타데이터, 확보·제외 범위, 반례 및 격차 추적표(원문 비복제)

### Changed
- **핵심 템플릿 및 운영 문서**
  - [templates/task-contract.md](./templates/task-contract.md): 4절 가드레일에 불변 평가 경계 보호, 반복 탐색 경계(선택), 단일 실행 타임아웃·조기 실패(무중단 실행 금지) 항목 보강 (`templates/AGENTS.md`는 변경 없음)
  - [docs/principles.md](./docs/principles.md), [docs/placement-model.md](./docs/placement-model.md), [docs/evolution-loop.md](./docs/evolution-loop.md), [README.md](./README.md), [skills/README.md](./skills/README.md), [docs/decisions/README.md](./docs/decisions/README.md): 불변 평가 경계, 유계 단조 래칫, 출력 리다이렉션·롤백 독립 원장, 단순성 기준 및 ADR-0004 추적성 반영
- **결정론적 검증 게이트**
  - [scripts/verify.py](./scripts/verify.py): 신규 필수 파일 3건 등록 및 도구·출처 중립성 게이트(Gate 3)에 출처 고유명사 패턴(`karpathy`, `autoresearch`, `nanochat`) 추가

## [0.2.0] - 2026-12-05

### Added
- **지연 로딩 스킬 (`skills/`)**
  - [skills/validated-scaling-audit/SKILL.md](./skills/validated-scaling-audit/SKILL.md): 제약 3분류 진단, 위험도×검증 가능성 위임 분류, 학습용 구현 기본 폐기 규율, 3대 확장 신호(되돌림률·결정 지연·제때 폐기율) 및 실패 경계 기록 감사 파일럿 스킬
- **아키텍처 결정 및 외부 출처 기록**
  - [docs/decisions/0003-validated-scaling-and-frontier-calibration.md](./docs/decisions/0003-validated-scaling-and-frontier-calibration.md): 검증 역량 비례 확장, 기본 폐기 규율, 실패 경계 재검증의 Layer B·C 분리 결정
  - [docs/sources/2026-12-addyosmani-ambition-bottleneck.md](./docs/sources/2026-12-addyosmani-ambition-bottleneck.md): 외부 1차 에세이 메타데이터, 이미지 미열람 한계, 반례 및 격차 추적표(원문 비복제)

### Changed
- **핵심 템플릿 및 운영 문서**
  - [templates/AGENTS.md](./templates/AGENTS.md): `## 1`에 자동 검증 역량 비례 확장 기준을 1-in, 1-out 가지치기 규율로 압축 반영(줄 수·토큰 증가 없음)
  - [templates/task-contract.md](./templates/task-contract.md): 작업 성격(유지보수용 vs. 학습·실험용), 제약 3분류, 학습·실험용 기본 폐기 규율(사전 유지 기준·기본 폐기 기한·폭발 반경 격리), 실패 경계 기록 후보 항목 추가
  - [docs/principles.md](./docs/principles.md), [docs/placement-model.md](./docs/placement-model.md), [docs/evolution-loop.md](./docs/evolution-loop.md): 위험도×검증 가능성 분류, 3대 확장 운영 신호, 제약 3분류, 학습용 구현 분리, 실패 경계 재검증 루틴 반영
- **결정론적 검증 게이트**
  - [scripts/verify.py](./scripts/verify.py): 신규 필수 파일 등록 및 도구 중립성 게이트(Gate 3)를 `skills/` 하위 마크다운 전체와 신규 출처 저자명 패턴까지 확장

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
