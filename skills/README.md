# Skills — 지연 로딩(On-Demand) 운영 스킬 디렉터리

이 디렉터리는 **Layer C(지연 로딩 자산)**에 해당하는 재사용 가능한 절차·체크리스트·루브릭 스킬을 점진적으로 확장하기 위한 공간입니다.

루트 `AGENTS.md`는 매 턴 상시 로드되는 최소 판단 기준으로 유지하고([ADR-0001](../docs/decisions/0001-keep-agents-md-minimal.md)), 3단계 이상 절차나 특정 작업 유형에만 필요한 워크플로우는 이 디렉터리 아래에 독립 스킬로 분리합니다([docs/placement-model.md](../docs/placement-model.md)).

---

## 언제 스킬을 추가하는가?

[docs/evolution-loop.md](../docs/evolution-loop.md)에 따라 아래 조건을 만족할 때 Phase B에서 점진적으로 추가합니다.

1. 동일한 작업 패턴이나 검증·인터뷰·리뷰 절차가 실전에서 **2회 이상 반복**되었다.
2. 결정론적 스크립트·린트·CI(Layer B)로 완전히 대체할 수 없는 **판단 포함 워크플로우**이다.
3. 매 턴 항상 필요하지 않고 특정 상황(구현 전 미지 정렬, 대립 검증, 주기적 가지치기 등)에서만 열면 충분하다.

---

## 권장 디렉터리 규약 (Phase B+)

```text
skills/
├── README.md
└── <skill-name>/
    ├── SKILL.md          # 트리거 조건, 입력, 핵심 단계, 종료 조건 (간결하게 유지)
    ├── references/       # 필요 시 체크리스트·진리표·루브릭 분리 (선택)
    └── scripts/          # 결정론적 보조 검증 스크립트 (선택)
```

### 작성 가드레일
- **도구 중립성 강제**: 특정 벤더·모델·인물명·출처 고유명사·CLI 명령에 의존하지 않는 기능적 표현만 사용합니다([ADR-0002](../docs/decisions/0002-tool-neutrality-and-adapters.md), [ADR-0003](../docs/decisions/0003-validated-scaling-and-frontier-calibration.md), [ADR-0004](../docs/decisions/0004-bounded-experiment-ratchet-and-immutable-eval.md) — `scripts/verify.py` Gate 3 자동 검사 대상).
- **간결성 유지**: `SKILL.md` 본문에 방대한 예시를 몰아넣지 말고 `references/`로 분리합니다.
- **검증 게이트 통과**: 스킬 추가 후 `python3 scripts/verify.py`를 실행해 도구 중립성, 상대 링크 무결성, 민감정보·로컬 경로 0건을 확인합니다.

---

## 제공 스킬 목록 (Active & Pilot Skills)

> 원칙적으로 실전 2회 반복 마찰을 거쳐 스킬을 추가하되, [ADR-0003](../docs/decisions/0003-validated-scaling-and-frontier-calibration.md)·[ADR-0004](../docs/decisions/0004-bounded-experiment-ratchet-and-immutable-eval.md)에 따라 외부 1차 문헌에서 도출한 구조적 절차는 Layer C **파일럿(Pilot)**으로 선제 배치해 분기 가지치기 감사에서 실전 효용을 검증할 수 있습니다.

| 스킬 | 상태 | 경로 | 용도 |
| --- | --- | --- | --- |
| **Validated Scaling Audit** | Pilot (분기 가지치기 검증 대상) | [validated-scaling-audit/SKILL.md](./validated-scaling-audit/SKILL.md) | 제약 3분류 진단, 위험도×검증 가능성 분류, 학습용 실험 기본 폐기 규율, 3대 확장 신호 및 실패 경계 기록 감사 |
| **Autonomous Experiment Loop** | Pilot (분기 가지치기 검증 대상) | [autonomous-experiment-loop/SKILL.md](./autonomous-experiment-loop/SKILL.md) | 불변 평가 계측기·최소 가변 표면 분리, 무변경 기준선 선측정, 출력 리다이렉션·롤백 독립 원장, 단순성 기준 기반 유계 단조 실험 래칫 |

---

## 추가 확장 후보 (Phase B+)

실전 마찰(2회 이상 반복)에 근거해 필요한 스킬만 선별 추가합니다.

- **미지 정렬 인터뷰(Unknowns Interview)**: 되돌리기 비싼 변경 전 아키텍처·데이터 모델·외부 계약의 미지를 우선순위 순으로 질문하는 절차
- **독립 대립 검증(Independent Adversarial Verification)**: 작성자와 분리된 시각에서 진리표·경계 사례·요구사항 누락을 점검하는 루브릭
- **블라인드스팟·이해 점검(Blindspot & Comprehension Check)**: 비자명한 변경 후 사람이 핵심 경계와 트레이드오프를 빠르게 이해했는지 확인하는 검토 가이드
- **주기적 규칙 가지치기(Periodic Rule Pruning)**: 노후·중복 지침을 식별하고 Layer B/C로 승격·강등하는 감사 루틴
