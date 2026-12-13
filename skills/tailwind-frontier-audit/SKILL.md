# Skill: Tailwind & Frontier Audit (순풍 아키텍처 · 모델 탄력성 실측 · 대칭 교정 감사)

> Layer C(지연 로딩) Pilot 스킬입니다. 분기 회고, 신규 프론티어 모델 세대 교체, 또는 AI 하네스·에이전트 제품 로드맵 리뷰 시에만 호출합니다.
> 근거 문서: [docs/principles.md](../../docs/principles.md) · [docs/evolution-loop.md](../../docs/evolution-loop.md) · [templates/capability-frontier.md](../../templates/capability-frontier.md) · [ADR-0005](../../docs/decisions/0005-v1-universal-ambition-architecture.md) · [ADR-0006](../../docs/decisions/0006-empirical-pilot-and-elasticity-governance.md)

---

## 1. 트리거 조건 (When to Use)
아래 중 하나 이상에 해당할 때 호출합니다.
- 신규 프론티어 모델 세대 출시 직후 또는 분기별 회고 시
- AI 제품·사내 에이전트 플랫폼·반복 파이프라인의 핵심 기능 로드맵을 수립하거나 재평가할 때
- [templates/capability-frontier.md](../../templates/capability-frontier.md)의 불가능·실패 경계 목록과 Headwind 규칙 만료 항목을 대칭 교정할 때

---

## 2. 최소 입력 (Inputs)
- 검토 대상 AI 기능·에이전트 하네스·반복 파이프라인 상위 5개 및 현재 상시/지연 규칙 목록
- 핵심 워크플로우 1~2개의 고정 평가 테스트셋과 비교할 `구세대/경량 모델` vs. `최신 프론티어 모델` 실행 환경
- 기존 [templates/capability-frontier.md](../../templates/capability-frontier.md) 기록(최초 실행 시 본 감사에서 초기화)

---

## 3. 핵심 단계 (Procedure)

### 단계 1. Tailwind vs. Headwind 스트레스 테스트 (아키텍처 분류)
검토 대상 상위 5개 기능·하네스·규칙 각각에 아래 질문을 적용합니다.
- **"6~12개월 뒤 프론티어 모델 성능이 2배 오르고 비용이 절반이 되면, 이 자산의 가치는 올라가는가(Tailwind) 사라지는가(Headwind)?"**
- **Tailwind 자산**(원시 접근권 배선, 불변 외부 검증기, 안전·감사·롤백 인터페이스, 인간 의사결정 UI, 도메인 통합): 장기 인프라 투자 우선 대상으로 지정.
- **Headwind 자산**(오늘 모델의 결함을 메우는 경직된 단계 강제·임시 프롬프트 래퍼): 장기 투자 중단, 만료 점검 태그 부여 후 세대 교체 시 삭제·단순화 대상으로 등록.

### 단계 2. Model-Upgrade Elasticity 실측 (Pilot B 1단계)
- 핵심 워크플로우 1~2개에 대해 **하네스·프롬프트·코드를 전혀 수정하지 않은 채** `구세대/경량 모델` vs. `최신 프론티어 모델`을 동일 테스트셋으로 교체 실행합니다.
- 자동 성능 상승폭과 비용 변화를 [templates/capability-frontier.md](../../templates/capability-frontier.md) 2절에 기록합니다.
- **병목 진단**: 모델 업그레이드에도 성능 상승폭이 미미하면 모델 지능이 아니라 **누락된 접근권(Layer B1)·불완전한 외부 검증기·과잉 Headwind 규칙이 병목**임을 진단하고, 고도·접근권 개선 대상을 [altitude-access-upgrade](../altitude-access-upgrade/SKILL.md)(Pilot B 2단계)로 핸드오프합니다.

### 단계 3. 조기 진입 런웨이 및 도메인 해자 점검 (제품·플랫폼 전략 시)
- **조기 진입 타이밍 리스크(Too-Early Risk)**: 모델이 아직 도달하지 못한 능력에 선베팅할 때 모델 개선 전까지 견딜 수 있는 고객 가치와 런웨이가 존재하는지 점검합니다.
- **도메인 해자 점검**: 모델 제공사의 범용 작업 인터페이스 잠식에 대비해, 단순 범용 UI가 아니라 **도메인 고유 데이터 파이프라인·업무 시스템 깊이 통합·규제 감사 로그·전환 비용**이 유지되는지 분기 감사합니다.

### 단계 4. 대칭 교정 — Headwind 가지치기 ↔ Impossible List 재검증
1. **가지치기(Pruning)**: [docs/evolution-loop.md](../../docs/evolution-loop.md#주기적-가지치기-및-headwind-만료-감사-periodic-pruning-audit) 6개 질문으로 모델에 흡수된 Headwind 규칙·미실증 방치 Pilot·Layer B 중복 규칙을 삭제하고 기록합니다.
2. **불가능 목록 재실행(Impossible List Calibration)**: 과거 실패·기각한 고가치 과업 중 학습 가치가 가장 큰 3~5건을 동일 원자료·동일 외부 검증기로 재실행해 전선 이동을 실측하고, 미해결 시 4분류 원인(`목표 모호 / 접근권 부족 / 검증 누락 / 모델 한계`)을 갱신합니다.

---

## 4. 가드레일 (Guardrails)
- **톱니형 골짜기 비외삽**: 주관적 판단, 실시간 물리·조직 맥락, 법적·윤리적 책임 판단은 모델 세대가 바뀌어도 자동 신뢰 대상으로 외삽하지 않습니다.
- **예산 상한 준수**: 불가능 목록 전체를 무제한 재실행하거나 모든 워크플로우에 고단가 모델을 일괄 투입하지 않고, 합의된 분기 검증 예산 안에서 상위 3~5건만 선별 실행합니다.
- **실증 근거 없는 승격 금지**: 주관적 인상 평가 대신 사전에 고정한 정량 통과 기준(정답률·실행 성공 여부·오류율·비용)으로만 탄력성과 재실행 결과를 판정합니다.

---

## 5. 종료 조건 (Definition of Done)
- [ ] 상위 5개 기능·하네스·규칙이 `Tailwind / Headwind`로 분류되고 Headwind 장기 투자 중단·만료 일정이 확정되었다.
- [ ] 핵심 워크플로우 1~2개의 하네스 무수정 **Model-Upgrade Elasticity** 실측 결과와 병목 진단이 [templates/capability-frontier.md](../../templates/capability-frontier.md)에 기록되었다.
- [ ] (해당 시) 조기 진입 런웨이·도메인 해자 점검 결과와 [altitude-access-upgrade](../altitude-access-upgrade/SKILL.md)로의 Pilot B 2단계 핸드오프 대상이 명시되었다.
- [ ] Headwind 가지치기 내역과 예산 범위 내 Impossible List 재실행 결과(4분류 원인 갱신 포함)가 기록되었다.
