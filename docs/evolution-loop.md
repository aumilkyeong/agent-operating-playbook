# 점진적 진화 루프 (Phase B Evolution Loop)

`agent-operating-playbook`은 한 번 쓰고 얼려 두는 정적 매뉴얼이 아니라, **실전 마찰을 근거로 인프라를 복리화하고 노후 규칙을 주기적으로 가지치기하는 살아 있는 기준선**입니다.
이 문서는 v0.1.0 배포 이후(Phase B) 플레이북을 개선하고 버저닝하는 표준 루프를 정의합니다.

근거 원리: [원리 3 (컨텍스트 위생과 가지치기)](./principles.md#3-컨텍스트는-채울수록-강해지는-창고가-아니라-오염되는-희소-자원이다) · [원리 4 (인프라 복리화)](./principles.md#4-결과물pr이-아니라-에이전트의-루틴과-인프라를-고쳐야-복리가-난다) · [3계층 배치 모델](./placement-model.md)

---

## 5단계 진화 루프

```text
[1. 실전 마찰 관찰] ──▶ [2. 계층 진단 & ADR] ──▶ [3. 최소 수정 + 가지치기]
         ▲                                                   │
         │                                                   ▼
[5. 시맨틱 버저닝 배포] ◀─────────────────────── [4. 결정론적 회귀 검증]
```

### 1단계: 실전 마찰 관찰 (Observe Real Friction)
- **1회성 우연에 반응하지 않는다**: 단발성 실수는 해당 작업 수정으로 종료합니다.
- **2회 반복 임계치**: 동일한 오류 패턴, 리뷰 지적, 승인 피로, 조기 종료, 컨텍스트 오염이 **2회 이상** 관찰될 때만 개선 후보로 승격합니다.
- 기록해야 할 최소 사실:
  - 어떤 작업 유형에서 어떤 실패·마찰이 발생했는가?
  - 당시 어떤 계층(A/B/C)이 비어 있거나 과잉 제약으로 작동했는가?

### 2단계: 계층 진단 및 ADR 작성 (Classify Layer & Record ADR)
- [docs/placement-model.md](./placement-model.md#배치-의사결정-순서-decision-order)에 따라 **Layer B(결정론적 인프라) → Layer C(지연 로딩) → Layer A(루트 `AGENTS.md`)** 순으로 배치 위치를 고릅니다.
- 다음 중 하나에 해당하면 [docs/decisions/README.md](./decisions/README.md) 규약에 따라 ADR을 추가하거나 기존 ADR을 갱신(Supersede)합니다.
  - 5대 원리 또는 3계층 경계의 해석 변경
  - `templates/AGENTS.md` 예산 상한 또는 핵심 섹션 구조 변경
  - 도구 중립성 경계 또는 어댑터 전략 변경
  - 검증 게이트(`scripts/verify.py`)의 불변식 추가·완화

### 3단계: 최소 수정 + 동시 가지치기 (Minimal Edit + Mandatory Pruning)
- **1-in, 1-out 원칙**: `templates/AGENTS.md`에 문장을 추가하거나 보강할 때는 중복되거나 Layer B/C로 내릴 수 있는 기존 문장을 함께 덜어냅니다.
- **도구 중립성 유지**: 특정 벤더·모델·CLI 명령어 의존성이 핵심 자산(`templates/AGENTS.md`, `templates/task-contract.md`, `docs/principles.md`)으로 흘러 들어가지 않도록 주의합니다([ADR-0002](./decisions/0002-tool-neutrality-and-adapters.md)).
- **의도 추적성 유지**: `templates/AGENTS.md` 섹션이 바뀌면 `README.md`, `docs/principles.md`, `docs/placement-model.md`의 연결 표도 함께 동기화합니다.

### 4단계: 결정론적 회귀 검증 (Deterministic Regression Gate)
- 수정 후 반드시 로컬에서 결정론적 검증 게이트를 실행해 종료 코드 `0`을 확인합니다.

```bash
python3 scripts/verify.py
```

- 반복 마찰이 기계적으로 탐지 가능한 성질이라면, 문서 수정에 그치지 않고 `scripts/verify.py`의 새 검증 항목으로 승격해 회귀를 영구 차단합니다.
- Pull Request 또는 `main` 푸시 후 GitHub Actions([.github/workflows/verify.yml](../.github/workflows/verify.yml)) 통과를 최종 확인합니다.

### 5단계: 시맨틱 버저닝 및 스냅샷 배포 (Semantic Versioning)
변경의 성격에 따라 [CHANGELOG.md](../CHANGELOG.md)를 갱신하고 태그를 부여합니다.

| 버전 증가 | 기준 | 예시 |
| --- | --- | --- |
| `PATCH` (`v0.1.x`) | 의미·계약 변화 없는 보정 | 오탈자 수정, 링크 정비, 해설 명확화, `verify.py` 버그 수정 |
| `MINOR` (`v0.x.0`) | 하위 호환 확장 및 개선 | `skills/` 새 지연 로딩 스킬 추가, `task-contract.md` 항목 보강, 새 `verify.py` 게이트 추가, `AGENTS.md` 하위 호환 휴리스틱 개선 |
| `MAJOR` (`v1.0.0`+) | 핵심 구조·계약의 비호환 변경 | 5대 원리 재구성, `templates/AGENTS.md` 필수 섹션·예산 계약 전면 개편 |

---

## 주기적 가지치기 체크리스트 (Periodic Pruning Audit)

모델 세대가 바뀌거나 분기 단위 회고를 진행할 때, 아래 질문으로 기존 지침을 점검하고 불필요한 규칙을 삭제합니다.

1. **이미 인프라가 막고 있는가?** — 린트·테스트·CI·샌드박스로 100% 잡히는 항목이 여전히 `AGENTS.md`에 남아 있지 않은가?
2. **모델 역량 향상으로 불필요해졌는가?** — 과거 모델의 한계를 우회하려고 넣었던 과도한 단계 분해·예시·금지 목록이 남아 있지 않은가?
3. **최근 3개월간 한 번도 행동을 바꾸지 않았는가?** — 실제 분기 판단에 기여하지 않고 토큰만 소모하는 상투적 문장이 없는가?
4. **도구 종속 표현이 스며들지 않았는가?** — 특정 도구 명령·단축키·모델명에 묶인 가정이 핵심 문서로 유입되지 않았는가?
5. **상세 절차가 루트로 새어 나오지 않았는가?** — 3단계 이상 절차가 `skills/`·`docs/` 대신 루트 템플릿에 쌓이고 있지 않은가?
