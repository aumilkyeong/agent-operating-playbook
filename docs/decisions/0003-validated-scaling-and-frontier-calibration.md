# ADR-0003: 검증 역량 비례 확장, 기본 폐기 규율, 실패 경계 재검증을 Layer B·C로 분리한다

- **상태(Status)**: Superseded by ADR-0005
- **일자(Date)**: 2026-12-05
- **관련 원리 / 자산**: [ADR-0001](./0001-keep-agents-md-minimal.md) · [ADR-0002](./0002-tool-neutrality-and-adapters.md) · [ADR-0005](./0005-v1-universal-ambition-architecture.md) · [templates/AGENTS.md](../../templates/AGENTS.md) · [templates/task-contract.md](../../templates/task-contract.md) · [docs/principles.md](../principles.md) · [docs/placement-model.md](../placement-model.md) · [docs/evolution-loop.md](../evolution-loop.md) · [skills/validated-scaling-audit/SKILL.md](../../skills/validated-scaling-audit/SKILL.md) · [scripts/verify.py](../../scripts/verify.py) · [외부 출처 기록](../sources/2026-12-addyosmani-ambition-bottleneck.md)

> **대체 안내**: 본 ADR의 핵심 불변식(위험도×검증 4사분면, 제약 분류·단축 진단, 3대 확장 신호, 기본 폐기 규율, 실패 경계 재검증)은 v1.0.0 백지 재설계([ADR-0005](./0005-v1-universal-ambition-architecture.md), [ADR-0006](./0006-empirical-pilot-and-elasticity-governance.md))로 통합·승계되었습니다.

---

## 배경 (Context)

외부 1차 에세이([2026-12-addyosmani-ambition-bottleneck.md](../sources/2026-12-addyosmani-ambition-bottleneck.md))를 기존 5대 원리와 대조한 결과, 생성 비용 급감 이후 위임 규모를 키울 때 드러나는 네 가지 운영 격차가 식별되었습니다.

1. **검증 속도 초과 확장과 운영 신호 부재**: 개별 작업의 검증 게이트는 정의되어 있으나, 위임 규모·병렬도를 확장할 때 저품질 산출(slop)과 미배포 재고(inventory)를 감지하고 확장을 멈출 정량 신호(되돌림률, 근거→결정 지연 시간, 기준 미달 실험의 제때 폐기율)가 부재했습니다.
2. **구계획 관성과 제약 미분리**: 과거 고비용 시절의 일정·프로세스를 단순 압축하는 대신, 진짜 외부 제약·관성 절차·누락된 자동 검증을 분리해 검증부터 구축하는 진단 절차가 없었습니다.
3. **생성 비용과 유지보수 비용의 비대칭**: 학습용 프로토타입과 유지보수용 제품 코드를 구분하지 않고 기본 폐기 기한(Default Kill Date) 없이 기능을 누적하면 운영·보안·지원 부채가 빠르게 쌓입니다.
4. **가지치기 대비 비대칭적인 진화 루프**: [evolution-loop.md](../evolution-loop.md)는 모델 개선 시 노후 규칙을 덜어내는 가지치기(pruning)는 정의했으나, 과거 실패한 위임 과업을 기록하고 모델·검증 개선 시 재검증해 사람과 모델의 과소 추정을 실증 교정하는 대칭 루프가 없었습니다.

한편, 이 격차들을 6번째 원리로 신설하거나 [templates/AGENTS.md](../../templates/AGENTS.md)에 장황하게 추가하면 [ADR-0001](./0001-keep-agents-md-minimal.md)의 최소 상시 기준 원칙과 정면으로 충돌합니다.

---

## 결정 (Decision)

1. **5대 원리 구조 유지 및 기존 원리 내 통합**:
   - 6번째 원리를 신설하지 않고 기존 5대 원리의 하위 실전 패턴으로 통합합니다.
     - **원리 1**: 검증 역량 비례 확장, 3대 운영 신호(되돌림률·근거→결정 지연·제때 폐기율), 위험도 × 검증 가능성 분류.
     - **원리 4**: 실패 경계 기록 및 세대별 재검증 루틴([evolution-loop.md](../evolution-loop.md)).
     - **원리 5**: 제약 3분류와 구계획 재검토, 단계적 검증 깔때기, 학습용 구현 vs. 유지보수용 구현 분리(사전 유지 기준·기본 폐기 기한·폭발 반경 격리).
   - 경영·신규 사업 전략이나 수사적 역사 비유는 코딩 에이전트 운영 플레이북 범위 밖으로 판정해 핵심 자산에서 기각합니다.
2. **Layer A 최소 유지 (1-in, 1-out 규율)**:
   - [templates/AGENTS.md](../../templates/AGENTS.md)의 줄 수(38줄)를 늘리지 않고 `## 1. 독립 검증 우선`에 "위임 규모·병렬도는 자동 검증이 감당하는 속도에 맞춰 확장한다(되돌림 증가 시 확장 중단·검증 보강)" 한 구절만 압축 반영하며, 기존 중복 어구를 함께 다듬어 추정 토큰 증가를 0 이하로 유지합니다.
3. **Layer C 실행 자산 분리 및 단일 출처 파일럿 예외**:
   - 특정 작업(장기 추정 재검토, 백로그 위임 분류, 학습용 실험, 분기/세대 교체 재검증)에서만 필요한 절차는 [templates/task-contract.md](../../templates/task-contract.md), [docs/evolution-loop.md](../evolution-loop.md), 그리고 지연 로딩 스킬 [skills/validated-scaling-audit/SKILL.md](../../skills/validated-scaling-audit/SKILL.md)로 분리합니다.
   - [evolution-loop.md](../evolution-loop.md)의 2회 실전 마찰 임계치에 대한 명시적 예외로, 검증된 외부 1차 문헌에서 도출한 구조적 절차는 상시 컨텍스트를 오염시키지 않는 Layer C **파일럿 스킬(Pilot)**로 선제 배치하되 분기 가지치기 감사의 검증 대상으로 둡니다.
4. **Layer B 결정론적 게이트 확장 ([ADR-0002](./0002-tool-neutrality-and-adapters.md) 보강)**:
   - [ADR-0002](./0002-tool-neutrality-and-adapters.md)의 3개 핵심 파일 보호 범위를 `skills/` 하위 마크다운 전체까지 확장해 [scripts/verify.py](../../scripts/verify.py) Gate 3으로 자동 강제하고, 출처 저자명 패턴(`addy`, `osmani`, `addyosmani`, `cherny`)과 신규 필수 파일 존재 여부를 함께 검증합니다.

---

## 결과 및 트레이드오프 (Consequences)

- **기대 효과**:
  - 루트 `AGENTS.md`의 상시 토큰 예산을 늘리지 않으면서도 위임 확장·실험 폐기·실패 경계 재검증의 실행 가능한 운영 규율을 확보합니다.
  - 고위험·비가역 도메인에 자동 검증 없이 스코프만 키우는 실패 모드를 되돌림률 브레이크와 기본 폐기 기한으로 구조적으로 차단합니다.
  - `skills/` 디렉터리가 도구 중립성 자동 게이트의 보호를 받게 되어 향후 지연 로딩 스킬 확장 시 벤더 오염을 기계적으로 막습니다.
- **감수하는 트레이드오프**:
  - 본 결정에서 추가된 세부 패턴(제약 3분류, 3대 신호, 실패 경계 기록)과 Layer A의 비례 확장 한 구절은 단일 외부 1차 출처에서 도출되었으므로, 모든 팀 환경에서 2회 이상 실전 마찰로 검증된 상태는 아닙니다.
- **완화 장치**:
  - Layer A(`templates/AGENTS.md`)는 기존 원리 1과 직결되는 한 구절만 1-in, 1-out 가지치기로 반영해 순 토큰 증가를 0 이하로 묶고, 모든 다단계 절차와 체크리스트는 선택 호출되는 Layer C 파일럿에 배치해 기본 세션 부담을 0으로 유지합니다. [evolution-loop.md](../evolution-loop.md)의 분기 가지치기 감사에서 실전 효용이 낮거나 사용되지 않는 파일럿 절차는 제거합니다.

---

## 검증 및 추적성 (Verification & Traceability)

- **출처 근거**: [docs/sources/2026-12-addyosmani-ambition-bottleneck.md](../sources/2026-12-addyosmani-ambition-bottleneck.md) (1차 텍스트 확인, 이미지 미열람 한계 명시).
- **실행 자산**: [templates/AGENTS.md](../../templates/AGENTS.md) (`## 1`), [templates/task-contract.md](../../templates/task-contract.md), [skills/validated-scaling-audit/SKILL.md](../../skills/validated-scaling-audit/SKILL.md), [docs/evolution-loop.md](../evolution-loop.md).
- **자동 게이트**: [scripts/verify.py](../../scripts/verify.py) Gate 1~5 (`AGENTS.md` 예산, 핵심 문서 + `skills/` 도구 중립성, 상대 링크, 민감정보/로컬 경로 0건).
