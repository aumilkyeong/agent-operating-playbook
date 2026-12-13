# 실증 진화 루프 (Empirical Evolution Loop)

`agent-operating-playbook`은 정적 교리가 아니라, **실전 마찰과 통제된 실증 파일럿을 근거로 순풍(Tailwind) 인프라를 복리화하고 노후 Headwind 규칙을 주기적으로 가지치기하는 살아 있는 운영 기준선**입니다.
이 문서는 플레이북을 개선·실증·교정·버저닝하는 표준 루프를 정의합니다.

근거 문서: [docs/principles.md](./principles.md) · [docs/placement-model.md](./placement-model.md) · [templates/capability-frontier.md](../templates/capability-frontier.md) · [ADR-0005](./decisions/0005-v1-universal-ambition-architecture.md) · [ADR-0006](./decisions/0006-empirical-pilot-and-elasticity-governance.md)

---

## 5단계 진화 루프

```text
[1. 실전 마찰 관찰] ──▶ [2. 계층·Tailwind 진단 & ADR] ──▶ [3. 최소 수정 + 가지치기]
         ▲                                                          │
         │                                                          ▼
[5. 시맨틱 버저닝 배포] ◀─────────────────────── [4. 결정론적 회귀 & A/B 실증]
```

### 1단계: 실전 마찰 관찰 (Observe Real Friction)
- **1회성 우연에 반응하지 않는다**: 단발성 실수는 해당 작업 수정으로 종료합니다.
- **2회 반복 임계치**: 동일한 오류 패턴, 승인 피로, 접근권 누락, 조기 종료, 컨텍스트 오염이 **2회 이상** 관찰될 때만 개선 후보로 승격합니다.
- 최소 기록 사실: 어떤 과업 유형에서 어떤 실패·마찰이 발생했고, 당시 어느 계층(A / B1 / B2 / C)이 비어 있었거나 과잉 제약으로 작동했는가?

### 2단계: 계층·Tailwind 진단 및 ADR 작성 (Classify & Record ADR)
- [docs/placement-model.md](./placement-model.md#배치-의사결정-순서-decision-order)에 따라 **Step 0 Tailwind/Headwind 분류 → Layer B1 → Layer B2 → Layer C → Layer A** 순으로 배치합니다.
- 아래에 해당하면 [docs/decisions/README.md](./decisions/README.md) 규약에 따라 ADR을 추가하거나 기존 ADR을 개정(`Amended`)·대체(`Superseded`)합니다.
  - 6대 원리 또는 3계층(이원 Layer B 포함) 경계의 해석 변경
  - `templates/AGENTS.md` 예산·구조 계약 또는 도구 중립성 정책 변경
  - 결정론적 검증 게이트(`scripts/verify.py`)의 불변식 추가·완화
  - 외부 1차 문헌 기반 Pilot 스킬의 선제 배치 또는 `Active` 승격·폐기

### 3단계: 최소 수정 + 동시 가지치기 (Minimal Edit + Mandatory Pruning)
- **1-in, 1-out 규율**: `templates/AGENTS.md`에 문장을 보강할 때는 중복되거나 Layer B/C로 내릴 수 있는 기존 문장을 함께 덜어내며, **Headwind 기법은 Layer A에 배치하지 않습니다**.
- **도구 중립성 유지**: 특정 벤더·모델·인물·출처 고유명사·프로토콜·CLI 명령이 핵심 자산(`templates/*.md`, `docs/principles.md`, `docs/placement-model.md`, `docs/evolution-loop.md`)과 `skills/**/*.md`에 유입되지 않게 유지하고, 출처 추적은 `ADR-NNNN`을 경유합니다([ADR-0002](./decisions/0002-tool-neutrality-and-adapters.md), [ADR-0006](./decisions/0006-empirical-pilot-and-elasticity-governance.md)).
- **의도 추적성 동기화**: 원리·섹션·스킬·ADR이 바뀌면 `README.md`, `docs/principles.md`, `docs/placement-model.md`, `skills/README.md`, `docs/decisions/README.md`를 함께 동기화합니다.

### 4단계: 결정론적 회귀 검증 및 A/B 실증 (Deterministic Gate & Empirical Verification)
- 수정 후 반드시 로컬에서 결정론적 검증 게이트를 실행해 종료 코드 `0`(6/6 PASS)을 확인합니다.

```bash
python3 scripts/verify.py
```

- 반복 마찰이 기계적으로 탐지 가능한 성질이라면 `scripts/verify.py`의 새 검증 항목으로 승격해 회귀를 영구 차단합니다.
- 외부 문헌에서 도출한 `Pilot` 스킬·규칙의 `Active` 승격이나 프로세스 고도 전환 채택은 아래 **통제된 A/B 실증 파일럿 프로토콜**로 판정합니다.
- Pull Request 또는 `main` 푸시 후 GitHub Actions([.github/workflows/verify.yml](../.github/workflows/verify.yml)) 통과를 최종 확인합니다.

### 5단계: 시맨틱 버저닝 및 스냅샷 배포 (Semantic Versioning)
변경 성격에 따라 [CHANGELOG.md](../CHANGELOG.md)를 갱신하고 태그를 부여합니다.

| 버전 증가 | 기준 | 예시 |
| --- | --- | --- |
| `PATCH` (`v1.0.x`) | 의미·계약 변화 없는 보정 | 오탈자 수정, 링크·앵커 정비, 해설 명확화, `verify.py` 버그 수정 |
| `MINOR` (`v1.x.0`) | 하위 호환 확장 및 개선 | 새 지연 로딩 스킬 추가, Pilot→Active 승격, `task-contract.md`·`verify.py` 하위 호환 보강 |
| `MAJOR` (`v2.0.0`+) | 핵심 구조·계약의 비호환 변경 | 6대 원리 재구성, `templates/AGENTS.md` 필수 섹션·예산 계약 개편, 기존 스킬 삭제·대체 |

---

## 통제된 A/B 실증 파일럿 프로토콜 (Empirical Pilot Gate)

외부 1차 문헌에서 도출한 `Pilot` 스킬·프롬프팅 기법(예: `depth-inquiry-protocol`, `range-verb-crew`, `bounded-experiment-ratchet` 모드 B)을 `Active`로 승격하거나, 기존 업무 프로세스를 고도 상향 워크플로우로 정식 전환할 때 **일화적 인상 대신 통제된 대조 실험으로 합격·보류·기각을 판정하는 단일 SSOT 규약**입니다([ADR-0006](./decisions/0006-empirical-pilot-and-elasticity-governance.md)).

### 파일럿 A — 방법론·스킬 승격 대조 실험 (교란 변수 통제)
- **표본 크기**: 되돌릴 수 있는 실무 분석·설계·최적화·리서치 과업 **N = 3~5건** (`N = 1` 우연 노이즈 방지).
- **통제 변수 (대조군·실험군 완전 동일 고정)**: ① 동일 최원시 자료 ② 동일 실행 도구 ③ 동일 모델 ④ 동일 최대 토큰·시간 예산 상한.
- **조작 변수 (유일한 차이)**: 대조군(기존 단일 프롬프트 + 자체 검수) vs. 실험군(대상 Pilot 스킬 절차 + 사전 고정 외부 검증기 통과까지 유계 반복).
- **평가 방식**: 출처를 가린 **블라인드 채점 루브릭**(정확성·재현성·치명/주요 결함 수·신규 검증 발견 수)으로 독립 평가자 또는 고정 회귀/테스트셋이 채점.
- **판정 기준**:
  - **`PASS` (Active 승격)**: N건 평균 **치명·주요 결함 수 ≥ 25% 감소** AND **토큰 비용 ≤ 1.5배** AND **재현성 100%**.
  - **`FAIL` (기각·폐기)**: 결함 감소 `< 20%` OR 토큰 비용 `> 2.0배` OR 회귀 오류 발생 OR **재현성 `< 100%`** 시 해당 도메인 적용 보류 또는 Pilot 폐기.
  - **`INCONCLUSIVE` (회색 구간 처리)**: `20% ≤ 결함 감소 < 25%` 또는 `1.5배 < 비용 ≤ 2.0배`(회귀 0건·재현성 100%)인 경우 표본 N을 보강하거나 절차를 보정해 **1회 재시험**하며, **2회 연속 `PASS` 미달 시 `FAIL`로 기각**합니다.

### 파일럿 B — 탄력성 실측 및 고도 상향 병행 전환 (Elasticity + Shadow Run)
- **1단계 (아키텍처 감사 & Model-Upgrade Elasticity 실측)**: [tailwind-frontier-audit](../skills/tailwind-frontier-audit/SKILL.md)로 상위 반복 파이프라인을 `Headwind / Tailwind`로 분류하고, 핵심 워크플로우 1~2개에서 **하네스·프롬프트 무수정 상태로 구세대/경량 모델 vs. 최신 프론티어 모델 교체 실행**을 통해 자동 성능 상승폭을 실측합니다.
- **2단계 (고도 상향 Shadow Run 전환)**: [altitude-access-upgrade](../skills/altitude-access-upgrade/SKILL.md)로 반복 과업 1건에 대해 **사전 2주 베이스라인**(수동 개입 횟수·처리 시간·오류율)을 계측한 뒤, 1단계 위 목표 + 최소권한 접근권·승인 게이트를 부여해 기존 방식과 1주기 병행(shadow run) 운영합니다.
- **판정 기준**:
  - **`PASS` (정식 전환)**: 사전 2주 베이스라인 대비 **수동 개입 횟수 ≥ 40% 감소** AND **치명 오류·무음 회귀 0건** AND **외부 검증 통과율 ≥ 기존 수준**.
  - **`FAIL` (즉시 롤백)**: 치명 오류·무음 회귀 `≥ 1건` OR 수동 개입 감소 `< 20%` OR **외부 검증 통과율 `< 기존 수준`** 시 즉시 기존 프로세스로 롤백하고 접근권·외부 검증기 설계를 재점검합니다.
  - **`INCONCLUSIVE` (회색 구간 처리)**: `20% ≤ 수동 개입 감소 < 40%`(무오류·검증 통과율 유지)인 경우 누락 접근권·검증기 병목을 1회 보정해 **1주기 연장 재평가**하며, 재평가에서도 `≥ 40%` 미달 시 기존 프로세스를 유지합니다.

---

## 주기적 가지치기 및 Headwind 만료 감사 (Periodic Pruning Audit)

모델 세대가 바뀌거나 분기 회고를 진행할 때 아래 6가지 질문으로 기존 지침·스킬을 점검하고 불필요한 규칙을 삭제한 뒤 [templates/capability-frontier.md](../templates/capability-frontier.md)에 기록합니다.

1. **이미 Layer B 인프라가 막고 있는가?** — 린트·테스트·훅·CI·샌드박스로 100% 잡히는 항목이 `AGENTS.md`나 `skills/`에 남아 있지 않은가?
2. **Headwind 만료 시점이 도래했는가?** — 모델 성능이 2배 오르면 불필요해지는 결함 보완형(Headwind) 프롬프팅·단계 강제 규칙이 모델에 흡수되지 않았는가?
3. **Pilot 실증 기한이 지났는가?** — 외부 문헌 기반 Pilot 스킬이 실전 사용·Pilot A/B 검증을 통과하지 못한 채 방치되고 있지 않은가?
4. **최근 3개월간 한 번도 행동을 바꾸지 않았는가?** — 분기 판단에 기여하지 않고 토큰만 소모하는 상투적 문장이 없는가?
5. **도구·출처 종속 표현이 스며들지 않았는가?** — 특정 벤더·모델·인물·프로토콜·CLI 가정이 핵심 자산으로 유입되지 않았는가?
6. **상세 절차가 루트 `AGENTS.md`나 코어 `task-contract.md`로 새어 나오지 않았는가?**

---

## 실패 경계 재검증 및 탄력성 교정 루틴 (Symmetric Frontier Calibration)

가지치기가 모델 향상에 따라 **노후 Headwind 규칙을 덜어내는 축**이라면, 불가능·실패 경계 재검증과 Model-Upgrade Elasticity 실측은 **보정 지체(Calibration Lag)를 해소하고 진짜 병목(모델 vs. 접근권·검증·과잉 규칙)을 실증 교정하는 대칭 축**입니다.

### 1. 실패·불가능 경계 기록 규격 ([templates/capability-frontier.md](../templates/capability-frontier.md))
에이전트가 시도했으나 실패한 비자명 과업이나 과거 "불가능하다"며 기각한 고가치 과업 3~5건을 아래 규격으로 기록합니다.
1. **과업 및 기대 결과(Outcome)**: 목표 범위와 측정 가능한 기대 상태
2. **입력·목표(Input / Goal)**: 당시 제공한 계약·프롬프트 요약
3. **환경·접근권(Access & Context)**: 실행 시점의 원시 자료·도구·제약 조건
4. **실패한 외부 검증기(Failed Outside Judge)**: 통과하지 못한 테스트·계측·심의 기준
5. **4분류 원인(Root Cause)**: `목표 모호(Underspecified)` · `접근권 부족(Missing Access)` · `검증 누락(Missing Outside Judge)` · `모델 한계(Model Limit)` 중 하나

### 2. 재실행 트리거 · 탄력성 실측 · 예산 규율
- **트리거**: 신규 프론티어 모델 세대 출시, Layer B1 접근권·외부 검증기 보강, 또는 분기 회고 시 실행합니다.
- **Model-Upgrade Elasticity 병행 실측**: 핵심 워크플로우 1~2개에 대해 **하네스·프롬프트를 전혀 수정하지 않은 채** 구세대/경량 모델과 최신 프론티어 모델을 동일 테스트셋으로 비교합니다. 성능 상승폭이 미미하면 모델이 아니라 **접근권·외부 검증기·과잉 규칙이 병목**임을 진단합니다.
- **골짜기 비외삽 및 예산 보호**: 주관적 판단·실시간 조직 맥락·법적/윤리적 책임 등 톱니형 전선의 골짜기 영역은 자동 신뢰 대상으로 외삽하지 않으며, 전체 목록을 무제한 재실행하지 않고 팀 예산 안에서 학습 가치가 가장 큰 3~5건만 선별 재검증합니다.

---

## 위임 확장 건전성 신호 (Validated-Scaling Signals)

위임 규모나 병렬도를 단계적으로 확장할 때는 단순 생성량이 아니라 아래 3대 운영 신호로 검증·결정·폐기 병목을 점검합니다.

| 제약 축 | 핵심 신호 | 이상 징후 및 대응 |
| --- | --- | --- |
| **검증 (Verification)** | **되돌림률 (Revert Rate)** | 되돌림률이 상승하면 **확장을 즉시 중단**하고 이전 단계로 돌아가 누락된 외부 검증기와 접근권 경계부터 보강한다. |
| **의사결정 (Deciding)** | **근거 → 결정 지연 시간** | 완료된 변경이 심의 대기로 쌓여 미배포 재고(inventory)가 되면 병렬 생성 속도를 줄이고 결정 경계를 단순화한다. |
| **폐기 (Killing)** | **기준 미달 실험의 제때 폐기율** | 사전 유지 기준을 못 넘긴 학습용 실험이 기본 폐기 기한(Default Kill Date) 내 정리되지 않으면 신규 실험 착수 전 잔여 실험부터 폐기한다. |
