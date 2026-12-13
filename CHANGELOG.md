# Changelog

이 프로젝트의 주요 변경 사항은 이 파일에 기록됩니다.
형식은 [Keep a Changelog](https://keepachangelog.com/ko/1.1.0/)를 참고하며, 버전 관리는 [Semantic Versioning](https://semver.org/lang/ko/)을 따릅니다.

## [Unreleased]

## [1.0.0] - 2026-12-13

### Breaking Changes
- **범용 프론티어 에이전트 운영체계로 백지 재설계 ([ADR-0005](./docs/decisions/0005-v1-universal-ambition-architecture.md))**: 코딩 저장소 전용 5대 원리 구조를 해체하고, 소프트웨어 구현·유지보수 + 원시 데이터 분석·통념 반증 + 다학제 협업 + 순풍 하네스·제품 감사를 포괄하는 **6대 범용 프론티어 에이전트 운영 원리**([docs/principles.md](./docs/principles.md))로 전면 개편
- **루트 `templates/AGENTS.md` 재구성**: `## 0` 포인터를 3줄→4줄(`목적 · 원시 접근권 · 외부 검증기 · 지연 참조`)로, 핵심 섹션을 5개→6개(100% Tailwind 전용, 실측 41줄 · `1,466.7/2,000 est_tokens`)로 개편([ADR-0001](./docs/decisions/0001-keep-agents-md-minimal.md) 개정)
- **스킬 디렉터리 재편**: 구 `skills/autonomous-experiment-loop/SKILL.md`를 제거하고 6개 직교 스킬 체계의 [skills/bounded-experiment-ratchet/SKILL.md](./skills/bounded-experiment-ratchet/SKILL.md)로 통합·승계(모드 A 정량 래칫 + 모드 B 격리 아키텍처 Stretch 분리)
- **검증 게이트 강화 ([ADR-0006](./docs/decisions/0006-empirical-pilot-and-elasticity-governance.md))**: `scripts/verify.py`를 5대→6대 게이트로 업그레이드(ASCII 경계 Gate 3 확대, 정밀 GFM `#anchor` 검증 Gate 4, 스킬 이중 예산·5섹션 스키마·고아 디렉터리·인덱스·ADR 상태 동기화 Gate 6)

### Added
- **실행 템플릿 (`templates/`)**
  - [templates/capability-frontier.md](./templates/capability-frontier.md): 4분류 원인 `Impossible / Capability Frontier List`, 분기별 `Model-Upgrade Elasticity` 실측표, `Headwind` 가지치기 이력을 통합한 대칭 교정 기록부 템플릿
- **지연 로딩 직교 스킬 (`skills/` — 총 6개)**
  - [skills/altitude-access-upgrade/SKILL.md](./skills/altitude-access-upgrade/SKILL.md): 위험도×검증 선행 게이트, 1단계 위 Outcome, Layer B1 원시 접근권·Outside Judge 배선, 과거 백테스트·2주 베이스라인·1주기 Shadow Run 전환 스킬
  - [skills/depth-inquiry-protocol/SKILL.md](./skills/depth-inquiry-protocol/SKILL.md): 반역할극 4단계 방법론 선추출, 실제 도구 실행, 구전 통념 적대적 반증(`adversarially check`), Out-of-Sample 교차 검증 스킬(Pilot · Headwind 만료 태그)
  - [skills/range-verb-crew/SKILL.md](./skills/range-verb-crew/SKILL.md): 비례성 관문, 명사→동사 치환, 반역할극 다학제 격리 서브에이전트(보완≤2+적대 1), 결함 제거 diff 계측 스킬(Pilot · Headwind 만료 태그)
  - [skills/bounded-experiment-ratchet/SKILL.md](./skills/bounded-experiment-ratchet/SKILL.md): 가역 스냅샷 환경에서 불변 계측·기준선·4대 안전 가드레일 기반 정량 래칫(모드 A) 및 검증기 결합 Stretch 프로토타입(모드 B) 통합 스킬
  - [skills/tailwind-frontier-audit/SKILL.md](./skills/tailwind-frontier-audit/SKILL.md): Tailwind/Headwind 분류, Model-Upgrade Elasticity 실측, 조기 진입·도메인 해자 점검, 대칭 교정(가지치기 ↔ Impossible List) 감사 스킬
- **아키텍처 결정 및 외부 출처 기록**
  - [docs/decisions/0005-v1-universal-ambition-architecture.md](./docs/decisions/0005-v1-universal-ambition-architecture.md): v1.0.0 백지 재설계, 이원 Layer B, Outside Judge 영구 불변식 승격, Headwind Layer C 격리, 기각 원장 결정 (`ADR-0001`/`0002` 개정, `ADR-0003`/`0004` 대체)
  - [docs/decisions/0006-empirical-pilot-and-elasticity-governance.md](./docs/decisions/0006-empirical-pilot-and-elasticity-governance.md): 통제된 A/B 실증 파일럿(회색 구간 포함), Elasticity 교정, 6대 결정론적 검증 게이트 결정
  - [docs/sources/2026-12-rieseberg-be-more-ambitious.md](./docs/sources/2026-12-rieseberg-be-more-ambitious.md): Slush 2026 키노트 및 2026-10 선행 에세이 메타데이터, 4건 사실 오기 감사, 교차 차분, 4대 렌즈 편향·반례, 기각·추상화 추적표(원문 비복제)

### Changed
- **핵심 템플릿 및 운영 문서**
  - [templates/task-contract.md](./templates/task-contract.md): 관료화 방지를 위해 1페이지 코어(75줄, 상한 ≤100줄)로 동결하고 고도·접근권·외부 검증기·불변 경계·기본 폐기 규율·유계 상한 중심으로 재설계
  - [docs/placement-model.md](./docs/placement-model.md): 이원 Layer B(`B1 Capability & Outside Judge` / `B2 Safety, Approval Classifier/Allowlist & Hygiene Gates`)와 Step 0 Tailwind/Headwind 필터 도입
  - [docs/evolution-loop.md](./docs/evolution-loop.md): 통제된 A/B 실증 파일럿(Pilot A/B · `PASS/INCONCLUSIVE/FAIL` 단일 SSOT), 4분류 실패 경계 재검증 및 Model-Upgrade Elasticity 교정 루틴 통합
  - [skills/validated-scaling-audit/SKILL.md](./skills/validated-scaling-audit/SKILL.md): 제약 4분류(누락 접근권 분리) 및 비가역·고책임 영역 경계 보강
  - [README.md](./README.md), [skills/README.md](./skills/README.md), [docs/decisions/README.md](./docs/decisions/README.md): 3단계 점진적 도입 티어(Tier 1/2/3), 6개 스킬 조합 순서도, 전체 추적 매트릭스 및 ADR 상태 동기화
  - 역사 문서(`ADR-0001`~`0004`, `docs/sources/2026-12-karpathy-autoresearch.md`) 상태·개정 주석 및 삭제 구 스킬 참조 링크 이행 정비

### Removed
- 구 `skills/autonomous-experiment-loop/SKILL.md` ([skills/bounded-experiment-ratchet/SKILL.md](./skills/bounded-experiment-ratchet/SKILL.md)로 통합·대체)

## [0.3.0] - 2026-12-05

### Added
- **지연 로딩 스킬 (`skills/`)**
  - `skills/autonomous-experiment-loop/SKILL.md` *(v1.0.0에서 [bounded-experiment-ratchet](./skills/bounded-experiment-ratchet/SKILL.md)로 통합)*: 불변 평가 계측기·최소 가변 표면 분리, 무변경 기준선 선측정, 반복 예산·하드 타임아웃·조기 실패·크래시 2분류, 출력 리다이렉션·롤백 독립 실험 원장, 단순성 기준을 통합한 유계 단조 실험 래칫 파일럿 스킬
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
