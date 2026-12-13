# ADR-0005: v1.0.0 범용 프론티어 에이전트 6대 원리·이원 Layer B·6개 직교 스킬로 백지 재설계한다

- **상태(Status)**: Accepted
- **일자(Date)**: 2026-12-13
- **관계(Relationships)**: Amends [ADR-0001](./0001-keep-agents-md-minimal.md), [ADR-0002](./0002-tool-neutrality-and-adapters.md) · Supersedes [ADR-0003](./0003-validated-scaling-and-frontier-calibration.md), [ADR-0004](./0004-bounded-experiment-ratchet-and-immutable-eval.md)
- **관련 자산**: [README.md](../../README.md) · [templates/AGENTS.md](../../templates/AGENTS.md) · [templates/task-contract.md](../../templates/task-contract.md) · [docs/principles.md](../principles.md) · [docs/placement-model.md](../placement-model.md) · [skills/README.md](../../skills/README.md) · [외부 출처 기록](../sources/2026-12-rieseberg-be-more-ambitious.md)

---

## 배경 (Context)

`v0.1.0 → v0.3.0`은 코딩 에이전트 PR·저장소 운영을 중심축으로 삼고 5대 원리를 고정한 채, 외부 문헌 인사이트를 Layer C 파일럿 스킬(`validated-scaling-audit`, `autonomous-experiment-loop`)로 순차 덧대어 확장해 왔습니다.

그러나 외부 1차 키노트 및 선행 에세이 감사([2026-12-rieseberg-be-more-ambitious.md](../sources/2026-12-rieseberg-be-more-ambitious.md))와 기존 `v0.3.0` 자산의 전수 대조 결과, 증분 패치(`v0.4.0`)로는 해소할 수 없는 4가지 구조적 한계가 확인되었습니다.

1. **도메인 중심축 불일치**: 프론티어 에이전트 운영은 소프트웨어 구현·유지보수뿐 아니라 원시 데이터 분석·구전 통념 반증(Depth), 명사→동사 다학제 협업(Range), 모델 진화 순풍 하네스·제품 아키텍처 점검(Tailwind)을 포괄해야 합니다.
2. **제1 프리미티브 부재 (`Altitude + Access`)**: 기존 플레이북은 주어진 작업(Task)을 안전하게 검증·격리하는 데 강했지만, 과업 추상도를 상위 결과(Outcome)로 올리고 이를 가능케 하는 원시 데이터·컴퓨팅·커넥터·관측·롤백 접근권(Access)을 선행 배선하는 축이 비어 있었습니다.
3. **Layer B의 방어 편중**: 기존 Layer B는 린트·샌드박스·시크릿 스캔 같은 방어 울타리에 치중해, 고도와 깊이를 여는 실행·검증 인프라(Capability & Outside Judge) 배선을 일급 계층으로 다루지 못했습니다.
4. **미검증·Headwind 기법과 영구 불변식의 혼재 위험**: 외부 문헌의 무대 수사, 아첨 유발 프롬프트(`"prove these beliefs"`), 세대 종속 프롬프팅 기법(역할극 배제·4단계 선추출·도전 목표·명사→동사 치환)을 영구 상시 규칙(Layer A)에 무분별하게 승격하면 자체 최소화·Tailwind 원칙과 정면 충돌합니다.

---

## 결정 (Decision)

1. **도메인 확장 및 6대 범용 프론티어 에이전트 원리 백지 수립**:
   - 플레이북 적용 범위를 코딩 저장소 전용에서 **범용 프론티어 에이전트 운영**(코딩 중심 + 원시 분석·다학제 협업·하네스/제품 감사)으로 확장합니다.
   - 기존 5대 원리와 `ADR-0003`/`0004`의 검증된 불변식(위험도×검증 4사분면, 제약 분류·`1/10~1/30` 단축 진단, 3대 확장 신호, 기본 폐기 규율, 승인 피로·권한 분류기/Allowlist, 불변 계측·기준선·유계 단조 래칫·출력 위생·롤백 독립 원장·단순성 기준)을 해체·재통합해 **6대 직교 원리**([docs/principles.md](../principles.md))로 재구성합니다.
   - **Outside Judge 영구 불변식 승격**: 원저자 에세이는 Outside Judge를 `"2026년 10월 현재 필수"`로 시간 유보했으나, 모델 세대와 무관한 세션 자기편향 차단 및 조직 감사 책임을 위해 이를 **원리 2의 영구 운영 불변식**으로 채택합니다.
2. **이원 Layer B(`B1 / B2`) 및 Step 0 Tailwind/Headwind 배치 필터 도입**:
   - Layer B를 **Layer B1(원시 접근권·실행/관측·직접 호출 외부 검증기·롤백 배선)**과 **Layer B2(샌드박스·권한 분류기/Allowlist·불변 경계 잠금·예산/타임아웃·위생 게이트)**로 이원화합니다([docs/placement-model.md](../placement-model.md)).
   - 모든 배치 판단에 **Step 0 Tailwind/Headwind 필터**를 선행 적용해, 모델 성능 향상 시 가치가 사라지는 Headwind 기법의 **Layer A 배치를 금지**하고 Layer C Pilot + 만료 점검 태그로 격리합니다.
3. **`ADR-0001` 개정 (예산 유지 · Layer A 100% Tailwind 전용 · 4줄 포인터 · 6섹션)**:
   - [ADR-0001](./0001-keep-agents-md-minimal.md)의 하드 예산 상한(`≤120줄`, 핵심 `≤80줄`, `<24KB`, `<2,000 est_tokens`)은 그대로 유지하되, 대상 범위를 범용 에이전트로, 포인터를 3줄→4줄(`목적 · 원시 접근권 · 외부 검증기 · 지연 참조`)로, 핵심 섹션을 5개→6개로 개정합니다.
   - `templates/AGENTS.md`에는 **100% Tailwind 상시 행동 불변식**만 남기고, 미실증·Headwind 프롬프팅 기법 3건(4단계 방법론 선추출, 도전 목표, 명사→동사 치환)은 Layer C Pilot으로 강등합니다.
4. **`ADR-0003`·`ADR-0004` 대체 및 6개 직교 스킬 + 1페이지 코어 계약서 재편**:
   - `ADR-0003`과 `ADR-0004`를 본 ADR로 대체(`Superseded by ADR-0005`)하고, 6개 직교 Layer C 스킬([skills/README.md](../../skills/README.md))을 수립합니다: `validated-scaling-audit`(경로 유지·v1 진화), `altitude-access-upgrade`, `depth-inquiry-protocol`, `range-verb-crew`, `bounded-experiment-ratchet`(구 `autonomous-experiment-loop` 대체·모드 A/B 분리), `tailwind-frontier-audit`.
   - [templates/task-contract.md](../../templates/task-contract.md)는 관료화 방지를 위해 1페이지 코어(75줄, 상한 ≤100줄)로 동결하고 다단계 특수 절차는 스킬 포인터로 위임하며, [README.md](../../README.md)에 3단계 점진적 도입 티어(Tier 1/2/3)를 제공합니다.
5. **명시적 기각 원장 확정**:
   - 무대 수사(`"모델은 불가능을 학습하지 않았다"`, Dantzig/마라톤/하이스트 비유), 아첨 유도 프롬프트(`"prove these beliefs"`), 문체 예외 없는 페르소나 전면 금지, 외부 검증기·회귀 제약·최상위 모델·비용 상한 없는 도전 목표, 무제한 접근권·무중단 실행·권한 전면 해제, 비가역·고책임·저검증 영역 자동 고도 상향, 톱니형 골짜기 외삽, 무방비 범용 AI UI 추종을 핵심 규범에서 명시적으로 기각합니다.

---

## 결과 및 트레이드오프 (Consequences)

- **기대 효과**:
  - 코딩·분석·다학제 협업·하네스/제품 감사를 단일 운영체계로 통합하면서도 `templates/AGENTS.md`를 `~1,467 est_tokens`(예산 대비 26.7% 여유)로 억제합니다.
  - 고도 상향과 접근권 확장을 최소권한 샌드박스·권한 분류기·불변 외부 검증기·Shadow Run 롤백 기준 안에 구조적으로 가두어 운영 사고를 예방합니다.
  - Headwind 기법을 Layer C Pilot + 만료 태그로 격리해 모델 세대 교체 시 깔끔하게 가지치기할 수 있습니다.
- **감수하는 트레이드오프**:
  - `v0.3.0` 대비 `MAJOR (v1.0.0)` 비호환 개편(5→6원리, `autonomous-experiment-loop` → `bounded-experiment-ratchet`)으로 기존 사용자에게 이행 안내가 필요합니다.
  - 신규 6개 스킬 모두 단일 외부 문헌에서 추상화된 `Pilot` 상태이므로 실전 통제 검증이 필요합니다.
- **완화 장치**:
  - [CHANGELOG.md](../../CHANGELOG.md)에 1:1 Breaking Changes 이행 경로를 명시하고, 역사 문서의 삭제 스킬 링크를 인라인 역사 표기 + 승계 링크로 정비합니다. Pilot 스킬의 `Active` 승격·폐기는 [ADR-0006](./0006-empirical-pilot-and-elasticity-governance.md)의 통제된 A/B 실증 게이트로 통제합니다.

---

## 검증 및 추적성 (Verification & Traceability)

- **출처 근거**: [docs/sources/2026-12-rieseberg-be-more-ambitious.md](../sources/2026-12-rieseberg-be-more-ambitious.md) 및 기존 3건 역사 출처 기록.
- **실행 자산**: [templates/AGENTS.md](../../templates/AGENTS.md), [templates/task-contract.md](../../templates/task-contract.md), [docs/principles.md](../principles.md), [docs/placement-model.md](../placement-model.md), [skills/README.md](../../skills/README.md) 및 6개 스킬.
- **자동 게이트**: [scripts/verify.py](../../scripts/verify.py) 6대 게이트 및 [.github/workflows/verify.yml](../../.github/workflows/verify.yml) CI.
