# Architecture Decision Records (ADR)

이 디렉터리는 `agent-operating-playbook`의 핵심 설계 선택과 트레이드오프를 기록합니다.
원리·예산·배치 경계·도구 중립성·실증 거버넌스 등 되돌리기 어렵거나 운영 철학에 영향을 주는 결정은 반드시 ADR로 남겨 의도 추적성을 유지합니다.

---

## 결정 인덱스 (Decision Index)

| ID | 제목 | 상태 | 일자 | 주요 연결 자산 |
| --- | --- | --- | --- | --- |
| [ADR-0001](./0001-keep-agents-md-minimal.md) | 루트 `AGENTS.md`를 에세이가 아닌 최소 판단 기준으로 제한한다 | Accepted (Amended by ADR-0005) | 2026-12-03 | [templates/AGENTS.md](../../templates/AGENTS.md), [placement-model.md](../placement-model.md), [verify.py](../../scripts/verify.py) |
| [ADR-0002](./0002-tool-neutrality-and-adapters.md) | 핵심 원리와 템플릿의 도구 중립성을 유지하고 어댑터를 분리한다 | Accepted (Amended by ADR-0005, ADR-0006) | 2026-12-03 | [templates/AGENTS.md](../../templates/AGENTS.md), [task-contract.md](../../templates/task-contract.md), [principles.md](../principles.md), [verify.py](../../scripts/verify.py) |
| [ADR-0003](./0003-validated-scaling-and-frontier-calibration.md) | 검증 역량 비례 확장, 기본 폐기 규율, 실패 경계 재검증을 Layer B·C로 분리한다 | Superseded by ADR-0005 | 2026-12-05 | [ADR-0005](./0005-v1-universal-ambition-architecture.md), [validated-scaling-audit](../../skills/validated-scaling-audit/SKILL.md) |
| [ADR-0004](./0004-bounded-experiment-ratchet-and-immutable-eval.md) | 불변 평가 경계와 유계 단조 실험 래칫을 Layer B·C에 분리하고 무중단 실행을 기각한다 | Superseded by ADR-0005 | 2026-12-05 | [ADR-0005](./0005-v1-universal-ambition-architecture.md), [bounded-experiment-ratchet](../../skills/bounded-experiment-ratchet/SKILL.md) |
| [ADR-0005](./0005-v1-universal-ambition-architecture.md) | v1.0.0 범용 프론티어 에이전트 6대 원리·이원 Layer B·6개 직교 스킬로 백지 재설계한다 | Accepted | 2026-12-13 | [templates/AGENTS.md](../../templates/AGENTS.md), [principles.md](../principles.md), [placement-model.md](../placement-model.md), [skills/README.md](../../skills/README.md) |
| [ADR-0006](./0006-empirical-pilot-and-elasticity-governance.md) | 통제된 A/B 실증 승격, 탄력성 교정 및 6대 결정론적 검증 게이트를 강제한다 | Accepted | 2026-12-13 | [evolution-loop.md](../evolution-loop.md), [capability-frontier.md](../../templates/capability-frontier.md), [tailwind-frontier-audit](../../skills/tailwind-frontier-audit/SKILL.md), [verify.py](../../scripts/verify.py) |

---

## 작성 규약 (ADR Authoring Rules)

1. **파일명**: `NNNN-short-kebab-title.md` (4자리 연번 + 영문 소문자 케밥 케이스).
2. **상태 생명주기**:
   - `Proposed`: 검토 중인 제안
   - `Accepted`: 승인되어 현재 기준선으로 적용 중
   - `Accepted (Amended by ADR-XXXX)`: 핵심 결정은 유지하되 후속 ADR에 의해 범위·세부가 확장·개정됨
   - `Superseded by ADR-XXXX`: 후속 ADR로 대체됨(기존 파일은 삭제하지 않고 상태·대체 링크 및 파손 역사 링크만 정비)
   - `Deprecated`: 배경 조건 소멸로 폐기됨
3. **자동 검증 규율**: ADR은 사실적 출처 추적을 위해 Gate 3(도구 중립성) 제외 범위에 포함되지만, Gate 4(상대 링크·GFM 앵커), Gate 5(안전 스캔), Gate 6(본 인덱스 등재 및 `상태(Status)` 열 동기화)는 엄격히 적용됩니다.

---

## 표준 ADR 양식 (Template)

```markdown
# ADR-NNNN: <결정 제목 — 동사형 명제>

- **상태(Status)**: Proposed | Accepted | Accepted (Amended by ADR-XXXX) | Superseded by ADR-XXXX | Deprecated
- **일자(Date)**: YYYY-MM-DD
- **관련 원리 / 자산**: <상대 경로 링크>

## 배경 (Context)
이 결정을 내리게 만든 실전 마찰, 제약 조건, 관찰된 사실을 기술한다.

## 결정 (Decision)
무엇을 채택하고 무엇을 배제하는지 명확하고 검증 가능한 문장으로 선언한다.

## 결과 및 트레이드오프 (Consequences)
- **기대 효과**:
- **감수하는 트레이드오프**:
- **완화 장치**:

## 검증 및 추적성 (Verification & Traceability)
이 결정이 어떤 결정론적 게이트, 템플릿, 문서에 반영되어 검증되는지 연결한다.
```
