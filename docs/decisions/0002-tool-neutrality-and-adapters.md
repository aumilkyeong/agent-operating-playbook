# ADR-0002: 핵심 원리와 템플릿의 도구 중립성을 유지하고 어댑터를 분리한다

- **상태(Status)**: Accepted (Amended by ADR-0005, ADR-0006)
- **일자(Date)**: 2026-12-03
- **관련 원리 / 자산**: [templates/AGENTS.md](../../templates/AGENTS.md) · [templates/task-contract.md](../../templates/task-contract.md) · [docs/principles.md](../principles.md) · [docs/placement-model.md](../placement-model.md) · [scripts/verify.py](../../scripts/verify.py) · [외부 출처 기록](../sources/2026-12-howborisusesclaudecode.md) · [ADR-0005](./0005-v1-universal-ambition-architecture.md) · [ADR-0006](./0006-empirical-pilot-and-elasticity-governance.md)

> **v1.0.0 개정 주석 ([ADR-0005](./0005-v1-universal-ambition-architecture.md), [ADR-0006](./0006-empirical-pilot-and-elasticity-governance.md))**: 도구 중립성 및 어댑터 분리 원칙은 그대로 유지하되, Gate 3 자동 검사 범위를 `templates/*.md`, `docs/principles.md`, `docs/placement-model.md`, `docs/evolution-loop.md`, `skills/**/*.md` 전체로 확대하고 ASCII 전용 단어 경계 정규식으로 한글 조사 결합 미탐을 제거했습니다.

---

## 배경 (Context)

AI 코딩 에이전트 생태계에서는 CLI 도구(예: Claude Code, Codex CLI 등), 슬래시 명령, 단축키, 모델명, 설정 파일명이 수개월 단위로 빠르게 변합니다.
초기 설계 참고 출처([2026-12-howborisusesclaudecode.md](../sources/2026-12-howborisusesclaudecode.md))에서도 특정 도구 기능이나 모델 세대에 밀착된 팁은 몇 달 만에 스스로 폐기되거나 대체되는 반면, **독립 검증, 격리 실행, 컨텍스트 위생, 인프라 복리화, 미지 정렬** 같은 구조적 원리는 도구가 바뀌어도 그대로 유효함을 확인할 수 있었습니다.

핵심 운영 템플릿과 원리 문서에 특정 벤더·CLI 명령·모델명을 하드코딩하면 다음과 같은 문제가 발생합니다.
1. 다른 에이전트 도구로 옮기거나 복수 도구를 혼용할 때 템플릿을 전면 재작성해야 합니다.
2. 특정 모델명·명령어에 묶인 조언은 버전 교체 시 오동작하거나 낡은 관행을 고착시킵니다.
3. 도구 고유 기능과 보편 운영 원리가 뒤섞여 의도 추적성이 흐려집니다.

---

## 결정 (Decision)

1. **핵심 자산의 도구 중립성(Tool Neutrality)**:
   - [templates/AGENTS.md](../../templates/AGENTS.md), [templates/task-contract.md](../../templates/task-contract.md), [docs/principles.md](../principles.md)에는 특정 벤더명, 모델명, CLI 슬래시 명령, 단축키, 벤더 전용 파일명을 하드코딩하지 않는다.
   - 대신 기능적·구조적 개념어(예: "격리 작업 공간(worktree/branch)", "독립 검증 워커", "저연산 초안 / 고연산 검증", "컨텍스트 분리")를 사용한다.
2. **결정론적 중립성 게이트**:
   - [scripts/verify.py](../../scripts/verify.py)에 도구 중립성 정규식 게이트를 두어 위 3개 핵심 파일에서 금지 패턴 검출 0건을 강제한다.
3. **사실적 출처·배경 문서의 명시적 분리**:
   - 외부 참고 출처 기록([docs/sources/](../sources/2026-12-howborisusesclaudecode.md))과 의사결정 배경을 기록하는 ADR(`docs/decisions/`)은 사실적 출처 추적을 위해 도구 중립성 게이트의 명시적 제외 범위로 둔다.
4. **도구별 어댑터 계층 분리(Future Extension)**:
   - 향후 특정 에이전트 CLI나 IDE에 특화된 훅·설정·명령 매핑이 필요해지더라도 핵심 템플릿을 수정하지 않고 별도 어댑터 계층(예: 프로젝트별 얇은 어댑터 또는 향후 `adapters/` 디렉터리)으로 분리해 SSOT([docs/principles.md](../principles.md#6-모델-결함-보완이-아니라-모델-진화-순풍-아키텍처에-투자한다) — v0.1 원리 4 승계)를 보존한다.

---

## 결과 및 트레이드오프 (Consequences)

- **기대 효과**:
  - 어떤 코딩 에이전트 도구나 모델 세대를 쓰더라도 동일한 `AGENTS.md`와 `task-contract.md` 기준선을 즉시 재사용할 수 있다.
  - 모델·CLI 세대가 바뀌어도 핵심 플레이북의 수명이 길게 유지된다.
  - 외부 팁 아카이브의 단순 복제가 아닌 독립적·보편적 운영 원리 저장소로서의 정체성이 분명해진다.
- **감수하는 트레이드오프**:
  - 특정 도구를 처음 쓰는 사용자는 "내 CLI에서는 어떤 명령으로 컨텍스트를 초기화하는가?" 같은 구체 매핑을 별도로 확인해야 한다.
- **완화 장치**:
  - [templates/AGENTS.md](../../templates/AGENTS.md)의 `## 0. 프로젝트 포인터`에서 프로젝트 고유 검증 명령과 지연 참조 경로를 주입할 수 있게 두고, 도구 특화 매핑이 필요해지면 Phase B에서 독립 어댑터 문서로 확장한다.

---

## 검증 및 추적성 (Verification & Traceability)

- **보호 대상 핵심 자산**: [templates/AGENTS.md](../../templates/AGENTS.md), [templates/task-contract.md](../../templates/task-contract.md), [docs/principles.md](../principles.md).
- **자동 게이트**: [scripts/verify.py](../../scripts/verify.py)의 도구 중립성 게이트(3개 핵심 파일 0건 검출) 및 [.github/workflows/verify.yml](../../.github/workflows/verify.yml) CI.
- **제외 범위 문서화**: 출처 기록(`docs/sources/`) 및 ADR(`docs/decisions/`)의 역할 경계를 본 ADR과 `scripts/verify.py` 양쪽에 일치시킨다.
