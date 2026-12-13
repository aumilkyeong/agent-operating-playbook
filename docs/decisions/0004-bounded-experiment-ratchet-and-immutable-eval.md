# ADR-0004: 불변 평가 경계와 유계 단조 실험 래칫을 Layer B·C에 분리하고 무중단 실행을 기각한다

- **상태(Status)**: Superseded by ADR-0005
- **일자(Date)**: 2026-12-05
- **관련 원리 / 자산**: [ADR-0001](./0001-keep-agents-md-minimal.md) · [ADR-0002](./0002-tool-neutrality-and-adapters.md) · [ADR-0003](./0003-validated-scaling-and-frontier-calibration.md) · [ADR-0005](./0005-v1-universal-ambition-architecture.md) · [templates/AGENTS.md](../../templates/AGENTS.md) · [templates/task-contract.md](../../templates/task-contract.md) · [docs/principles.md](../principles.md) · [docs/placement-model.md](../placement-model.md) · [docs/evolution-loop.md](../evolution-loop.md) · `skills/autonomous-experiment-loop/SKILL.md` (v1.0.0에서 [bounded-experiment-ratchet](../../skills/bounded-experiment-ratchet/SKILL.md)로 통합) · [scripts/verify.py](../../scripts/verify.py) · [외부 출처 기록](../sources/2026-12-karpathy-autoresearch.md)

> **대체 안내**: 본 ADR의 불변 평가 경계, 유계 단조 래칫, 출력 위생, 롤백 독립 원장, 단순성 기준 및 무중단 실행 기각 결정은 v1.0.0 백지 재설계([ADR-0005](./0005-v1-universal-ambition-architecture.md))와 [bounded-experiment-ratchet](../../skills/bounded-experiment-ratchet/SKILL.md)로 완전 통합·승계되었습니다.

---

## 배경 (Context)

외부 1차 오픈소스 저장소([2026-12-karpathy-autoresearch.md](../sources/2026-12-karpathy-autoresearch.md), 커밋 `228791f` 직접 열람)를 기존 `v0.2.0` 플레이북과 대조한 결과, 반복적 가설 검증·성능 최적화·벤치마크 수렴 과업을 에이전트에게 위임할 때 보완이 필요한 운영 패턴과 동시에 범용화해서는 안 되는 충돌 규칙이 확인되었습니다.

1. **불변 평가 계측기와 최소 가변 표면 경계 부재**: 기존 원리 1은 작성·검증 컨텍스트 분리와 모듈화를 다루지만, 보상 해킹(에이전트가 평가 함수·회귀 테스트·예산 상수·의존성 경계를 임의로 완화해 통과시키는 문제)을 구조적으로 막는 **불변 계측기 vs. 최소 가변 표면 분리**와 **무변경 기준선(Baseline) 선측정** 규율이 명시되어 있지 않았습니다.
2. **단조 개선 래칫과 롤백 독립 실험 원장 부재**: 기존 원리 3·4는 2회 실패 리셋과 실패 경계 로그를 다루지만, 격리 브랜치에서 검증된 개선만 선단에 누적하고 미달·크래시 시 즉시 되돌리면서 실패 가설 기록은 VCS 롤백과 분리된 경량 원장(ledger)에 보존해 동일 막다른 길 재시도를 막는 실행 루프 패턴이 없었습니다.
3. **실행 출력 리다이렉션과 단순성 채택 기준 보강 필요**: 장문 로그를 파일로 리다이렉션해 고정 요약 키만 추출하고 크래시 시에만 제한된 로그 끝부분(tail)을 열람하는 컨텍스트 위생 규율과, 미세 지표 이득에 과도한 복잡도를 추가하는 변경을 기각하고 코드 단순화를 채택하는 **단순성 기준(Simplicity Criterion)**이 구체화되어 있지 않았습니다.
4. **무중단 루프(`NEVER STOP`)·전체 권한 해제와의 정면 충돌**: 원문의 무제한 반복 실행과 전체 권한 해제는 로컬 고정비·외부 부작용 0·단일 스칼라·완전 가역 조건에서만 성립하며, 범용 에이전트 운영에 그대로 도입하면 API 비용 폭주·권한 경계 붕괴·굿하트 법칙(지표 왜곡)으로 이어집니다.

한편, 반복 실험 래칫은 모든 일반 개발 세션이 아닌 특정 탐색·최적화 과업에서만 호출되는 다단계 절차이므로, [ADR-0001](./0001-keep-agents-md-minimal.md)과 [placement-model.md](../placement-model.md)에 따라 루트 `AGENTS.md`(Layer A)에 추가하지 않고 Layer B·C에 분리해야 합니다.

---

## 결정 (Decision)

1. **5대 원리 구조 유지 및 Layer A(`templates/AGENTS.md`) 무수정 원칙**:
   - 6번째 원리를 신설하지 않고 기존 원리 1·2·3의 실전 패턴으로 통합합니다.
     - **원리 1**: 불변 평가 계측기 vs. 최소 가변 표면 분리(Layer B 강제 우선), 무변경 기준선 선측정.
     - **원리 2**: 유계 단조 개선 래칫, 반복당 고정 예산 정규화·조기 실패(Fast-Fail)·하드 타임아웃·크래시 2분류.
     - **원리 3**: 실행 출력 리다이렉션 및 구조화 요약 추출(크래시 시 제한 tail 열람), 롤백 독립 실험 원장, 단순성 기준(불변 회귀 테스트 선행 조건부).
   - 반복 실험 래칫은 상황별(on-demand) 워크플로우이며 단일 외부 저장소 근거이므로, **[templates/AGENTS.md](../../templates/AGENTS.md)(Layer A)는 0줄 변경(순 토큰 증가 0)**으로 유지합니다.
2. **무중단 루프(`NEVER STOP`), 전체 권한 해제 및 도메인 특수 구현의 범용 채택 기각**:
   - 조기 종료 방지는 원리 2의 **유계 루프**(총 반복 횟수·총 시간·토큰/비용·연속 실패 상한) 및 **결정론적 샌드박스·승인 게이트** 안에서만 허용하며, 무제한 실행과 권한 전면 해제는 범용 규범에서 명시적으로 배제합니다.
   - ML 사전학습·단일 하드웨어 종속 구현 및 서사적 수사는 범용 코딩 에이전트 플레이북 범위 밖으로 판정해 핵심 자산에서 기각합니다.
3. **Layer C 파일럿 스킬 및 작업 계약 보강**:
   - [ADR-0003](./0003-validated-scaling-and-frontier-calibration.md)의 단일 외부 1차 문헌 파일럿 예외 규율에 따라, 반복 실험·최적화 절차를 도구·도메인 중립 지연 로딩 스킬 `skills/autonomous-experiment-loop/SKILL.md`(v1.0.0에서 [bounded-experiment-ratchet](../../skills/bounded-experiment-ratchet/SKILL.md)로 통합)로 선제 배치하고 분기 가지치기 감사의 검증 대상으로 둡니다.
   - [templates/task-contract.md](../../templates/task-contract.md)의 가드레일(4절)에 불변 평가 경계 보호, 반복 실험 시 가변/불변 경계·단순성 기준, 반복당 타임아웃·조기 실패(무중단 실행 금지) 항목을 간결하게 보강합니다.
4. **Layer B 결정론적 게이트 확장 ([ADR-0002](./0002-tool-neutrality-and-adapters.md)·[ADR-0003](./0003-validated-scaling-and-frontier-calibration.md) 보강)**:
   - [scripts/verify.py](../../scripts/verify.py)의 필수 파일 목록(Gate 1)에 신규 출처 기록·ADR-0004·신규 파일럿 스킬을 등록하고, 도구 중립성 게이트(Gate 3)에 신규 출처 고유명사 패턴(`karpathy`, `autoresearch`, `nanochat`)을 추가해 핵심 자산과 `skills/`로의 출처·도메인 오염을 기계적으로 차단합니다.
   - 대상 프로젝트에서 불변 평가 경계를 적용할 때는 산문 금지 선언에 기대지 않고 파일 권한·훅·CI diff 검사(Layer B)로 강제할 것을 배치 기준에 명시합니다.

---

## 결과 및 트레이드오프 (Consequences)

- **기대 효과**:
  - 루트 `AGENTS.md`의 상시 토큰 예산을 전혀 늘리지 않으면서도(0 byte 증가) 성능 최적화·벤치마크 수렴·격리 가설 탐색을 안전하게 위임할 수 있는 재사용 가능 절차를 확보합니다.
  - 평가 조작(보상 해킹), 장문 로그로 인한 컨텍스트 오염, 롤백 후 동일 막다른 길 재시도, 미세 지표 이득을 위한 복잡도 누적, 무제한 실행으로 인한 비용·안전 사고를 구조적으로 예방합니다.
- **감수하는 트레이드오프**:
  - 일반 세션에서 상시 로드되는 `templates/AGENTS.md`에는 불변 평가 경계나 출력 리다이렉션 세부가 직접 적히지 않으므로, 반복 실험·최적화 과업에서는 작업 계약서나 `skills/autonomous-experiment-loop/SKILL.md`(v1.0.0에서 [bounded-experiment-ratchet](../../skills/bounded-experiment-ratchet/SKILL.md)로 통합)를 명시적으로 호출해야 합니다.
  - 본 패턴 역시 단일 외부 저장소에서 추상화된 파일럿 절차이므로 다양한 팀·도메인에서의 실전 반복 검증이 필요합니다.
- **완화 장치**:
  - [templates/task-contract.md](../../templates/task-contract.md) 4절에 불변 평가 경계 보호와 스킬 지연 참조 포인터를 두어 비자명한 작업 착수 시 자연스럽게 노출하고, [evolution-loop.md](../evolution-loop.md) 분기 가지치기 감사에서 실전 효용이 낮으면 파일럿 스킬을 정리·강등합니다.

---

## 검증 및 추적성 (Verification & Traceability)

- **출처 근거**: [docs/sources/2026-12-karpathy-autoresearch.md](../sources/2026-12-karpathy-autoresearch.md) (로컬 클론 기준 커밋 `228791f` 추적 파일 10건 중 핵심 7건 직접 열람, `progress.png`·`uv.lock`·`.python-version` 제외, 외부 코드 미실행).
- **실행 자산**: `skills/autonomous-experiment-loop/SKILL.md` (v1.0.0에서 [bounded-experiment-ratchet](../../skills/bounded-experiment-ratchet/SKILL.md)로 통합), [templates/task-contract.md](../../templates/task-contract.md), [docs/principles.md](../principles.md), [docs/placement-model.md](../placement-model.md) (Layer A `templates/AGENTS.md` 무변경 유지).
- **자동 게이트**: [scripts/verify.py](../../scripts/verify.py) Gate 1~5 (필수 파일 등록, `AGENTS.md` 예산 유지, 핵심 문서 + `skills/` 도구·출처 중립성, 상대 링크, 민감정보/로컬 경로 0건).
