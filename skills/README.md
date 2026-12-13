# Skills — 6개 직교 지연 로딩(On-Demand) 운영 스킬

이 디렉터리는 **Layer C(지연 로딩 자산)**에 해당하는 재사용 가능한 다단계 운영 절차를 제공합니다.
루트 `AGENTS.md`는 매 턴 상시 로드되는 최소 Tailwind 판단 기준으로 유지하고([ADR-0001](../docs/decisions/0001-keep-agents-md-minimal.md)), 3단계 이상 절차·특수 워크플로우·Headwind 만료 점검 대상 기법은 이 디렉터리에 격리해 필요 시에만 호출합니다([docs/placement-model.md](../docs/placement-model.md), [ADR-0005](../docs/decisions/0005-v1-universal-ambition-architecture.md)).

---

## 제공 스킬 목록 (6 Orthogonal Skills)

> 외부 1차 문헌에서 도출한 `Pilot` 스킬은 [docs/evolution-loop.md](../docs/evolution-loop.md#통제된-ab-실증-파일럿-프로토콜-empirical-pilot-gate)의 통제된 A/B 실증 파일럿(`PASS`)을 거쳐 `Active`로 승격하며, **Headwind 만료 태그**가 붙은 기법은 모델 세대 교체 시 삭제·단순화를 심사합니다([ADR-0006](../docs/decisions/0006-empirical-pilot-and-elasticity-governance.md)).

| 스킬 | 상태 · 만료 태그 | 경로 | 단일 책임 용도 |
| --- | --- | --- | --- |
| **Validated Scaling Audit** | Pilot | [validated-scaling-audit/SKILL.md](./validated-scaling-audit/SKILL.md) | `1/10~1/30` 단축 진단, 제약 4분류, 위험도×검증 4사분면, 학습용 실험 기본 폐기 규율, 3대 확장 신호 |
| **Altitude & Access Upgrade** | Pilot | [altitude-access-upgrade/SKILL.md](./altitude-access-upgrade/SKILL.md) | 위험도×검증 사전 게이트, 고도 1단계 상향, 원시 Access·Outside Judge 배선, 백테스트·Shadow Run 전환 |
| **Depth Inquiry Protocol** | Pilot · Headwind 만료 태그 | [depth-inquiry-protocol/SKILL.md](./depth-inquiry-protocol/SKILL.md) | 분석 역할극 배제·4단계 방법론 선추출, 실제 도구 실행, 구전 통념 적대적 반증, Out-of-Sample 검증 |
| **Range Verb Crew** | Pilot · Headwind 만료 태그 | [range-verb-crew/SKILL.md](./range-verb-crew/SKILL.md) | 비례성 관문, 명사→동사 치환, 반(反)역할극 다학제 격리 서브에이전트(보완≤2+적대 1), 결함 제거 diff |
| **Bounded Experiment Ratchet** | Pilot · 모드 B Headwind 만료 태그 | [bounded-experiment-ratchet/SKILL.md](./bounded-experiment-ratchet/SKILL.md) | 가역 스냅샷 환경에서 불변 계측·기준선 기반 정량 단조 래칫(모드 A) 및 격리 아키텍처 Stretch 프로토타입(모드 B) |
| **Tailwind & Frontier Audit** | Pilot | [tailwind-frontier-audit/SKILL.md](./tailwind-frontier-audit/SKILL.md) | Tailwind/Headwind 분류, Model-Upgrade Elasticity 실측, 도메인 해자 점검, 대칭 교정(가지치기 ↔ Impossible List) |

---

## 스킬 조합 실행 순서 (Composition Order)

복합 과업이나 조직 도입 시 아래 순서로 필요한 스킬만 선택 조합합니다(단순 수정에는 어떤 스킬도 호출하지 않습니다).

```text
[1. validated-scaling-audit]   위험도×검증 선별 · 제약 4분류 · 학습용 폐기 규율 고정
             │
             ▼
[2. altitude-access-upgrade]   고도 1단계 상향 · 원시 Access/Outside Judge 배선 · Shadow Run
             │
             ▼
[3. depth-inquiry-protocol]    최원시 자료 · 실제 도구로 사실 확정 및 구전 통념 적대적 반증
             │
             ▼
[4. range-verb-crew]           복합 산출물 시 명사→동사 치환으로 다학제 격리 관점 보강
             │
             ▼
[5. bounded-experiment-ratchet] 정량 지표·가역 환경에서 최적화(모드 A) 또는 Stretch 돌파(모드 B)
             │
             ▼
[6. tailwind-frontier-audit]   분기·세대 교체 시 Elasticity 실측 · Headwind 가지치기 · 경계 재검증
```

---

## 디렉터리 규약 및 자동 검증 가드레일

```text
skills/
├── README.md
└── <skill-name>/
    ├── SKILL.md          # 필수 5섹션 · 이중 예산(≤120줄 & ≤16,384B / ≤3,200 est_tokens)
    ├── references/       # 장문 체크리스트·진리표·루브릭 분리 (선택)
    └── scripts/          # 결정론적 보조 검증 스크립트 (선택)
```

- **도구·출처 중립성 강제 (Gate 3)**: 모든 `skills/**/*.md`는 ASCII 경계 도구·출처 중립성 자동 검사 대상입니다. 출처 맥락은 외부 출처 문서를 직접 링크하지 않고 `ADR-NNNN`을 경유합니다.
- **스키마 및 이중 예산 강제 (Gate 6)**: 모든 `SKILL.md`는 `## 1. 트리거 조건`, `## 2. 최소 입력`, `## 3. 핵심 단계`, `## 4. 가드레일`, `## 5. 종료 조건` 5개 섹션을 순서대로 비어 있지 않게 갖추고, 줄 수(`≤ 120`)와 크기(`≤ 16,384B` / `≤ 3,200 est_tokens`) 상한을 모두 만족해야 합니다.
- **검증 실행**: 스킬 추가·수정 후 반드시 `python3 scripts/verify.py` 6/6 통과를 확인합니다.
