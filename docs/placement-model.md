# 3계층 배치 모델 (3-Layer Placement Model)

에이전트 운영 지침을 한 파일에 모두 적으면 컨텍스트가 오염되고, 반대로 모든 규칙을 프롬프트 설득에만 맡기면 안전과 일관성이 무너집니다.
이 문서는 새로운 지침·절차·자동화 자산을 **어느 계층에 배치할지 결정하는 기준**을 정의합니다.

관련 문서: [templates/AGENTS.md](../templates/AGENTS.md) · [docs/principles.md](./principles.md) · [ADR-0001](./decisions/0001-keep-agents-md-minimal.md) · [ADR-0002](./decisions/0002-tool-neutrality-and-adapters.md) · [ADR-0003](./decisions/0003-validated-scaling-and-frontier-calibration.md) · [ADR-0004](./decisions/0004-bounded-experiment-ratchet-and-immutable-eval.md)

---

## 3계층 구조 개요

### Layer A — 루트 `AGENTS.md` (상시 판단 기준 / Always-on Judgement Heuristics)
- **역할**: 매 턴 행동 분기에 직접 쓰이는 짧고 고신호인 휴리스틱(`트리거 → 행동/에스컬레이션`).
- **수용 조건** (아래 3가지를 모두 만족할 때만 배치):
  1. 거의 모든 작업 세션에서 반복적으로 발생하는 판단 분기인가?
  2. 결정론적 린트·훅·CI(Layer B)로 대체할 수 없는 의미적 판단인가?
  3. 1~3문장의 간결한 휴리스틱으로 표현되며 예산 상한 내에서 유지되는가?
- **예산 상한** ([scripts/verify.py](../scripts/verify.py)로 자동 강제):
  - 전체 ≤ 120줄, 핵심 섹션(`## 1.`~끝) ≤ 80줄
  - UTF-8 크기 < 24,576 bytes (24 KB)
  - 보수적 추정 토큰(`한글*0.75 + 기타*0.3`) < 2,000
- **배치 금지 대상**: 3단계 이상 절차, 특정 디렉터리 전용 규칙, 장황한 스타일 예시, 특정 벤더 CLI 명령어·모델명, 테스트·린트로 잡을 수 있는 기계적 검사.

### Layer B — 결정론적 인프라 (Hooks · CI · Linter · Sandbox)
- **역할**: 에이전트의 주의력이나 기억에 의존하지 않고 **기계적으로 100% 강제**해야 하는 불변식과 안전 경계.
- **배치 대상**:
  - 단위·통합·속성 테스트(property tests), 타입체크, 빌드 검증
  - 자동 포맷터·린터, 아키텍처 의존성 검사
  - 민감정보·시크릿·로컬 절대경로 스캔
  - 파일시스템·네트워크 샌드박스
  - 권한 분류기·허용목록(Allowlist) 및 파괴적 명령 차단 훅
  - 불변 평가·계약 파일 변경 감지/차단 훅·CI 및 의존성 잠금 게이트
  - 라이프사이클 훅(작업 전후 검사, 루프 종료 가드, 하드 타임아웃·조기 실패, 구조화 요약 출력)
  - 컨텍스트 예산·토큰·파일 크기 상한 모니터링
- **이 저장소의 구현 예시**: [scripts/verify.py](../scripts/verify.py)와 [.github/workflows/verify.yml](../.github/workflows/verify.yml)가 문서 예산·도구 중립성·링크 무결성·공개 배포 안전망을 결정론적으로 강제합니다.

### Layer C — 지연 로딩 자산 (`skills/` · `docs/` · 하위 `AGENTS.md`)
- **역할**: 특정 작업 유형이나 하위 모듈에 진입했을 때만 선택적으로 읽는(On-Demand / Progressive Disclosure) 상세 지식과 절차.
- **배치 대상**:
  - 도메인별 상세 E2E 검증 절차 및 배포 런북
  - 진리표(Truth Table)·리뷰 루브릭(`REVIEW.md`)·체크리스트
  - 멀티 에이전트 오케스트레이션 워크플로우 및 주기적 유지보수 루틴 템플릿
  - 검증 비례 확장·실험 폐기 감사([validated-scaling-audit](../skills/validated-scaling-audit/SKILL.md)), 불변 평가 경계·유계 단조 실험 래칫([autonomous-experiment-loop](../skills/autonomous-experiment-loop/SKILL.md)), 사전 미지 인터뷰·블라인드스팟 점검·이해 퀴즈 스킬([skills/README.md](../skills/README.md))
  - 비자명한 작업 계약 양식([templates/task-contract.md](../templates/task-contract.md))
  - 모노레포 하위 패키지별 중첩(nested) `AGENTS.md`

---

## 배치 의사결정 순서 (Decision Order)

새로운 규칙이나 개선 아이디어를 얻었을 때, 아래 순서대로 위에서부터 먼저 검토합니다. **루트 `AGENTS.md`는 항상 마지막 선택지입니다.**

| 우선순위 | 질문 | 예(Yes)일 때 배치 |
| --- | --- | --- |
| 1 | 코드·스크립트·훅·CI·샌드박스로 결정론적 검사/차단이 가능한가? | **Layer B (결정론적 인프라)** |
| 2 | 특정 작업 유형(리뷰, E2E, 인터뷰, 릴리스 등)이나 특정 하위 경로에서만 필요한가? | **Layer C (지연 로딩: `skills/` · `docs/` · 하위 `AGENTS.md`)** |
| 3 | 3단계 이상의 절차, 긴 체크리스트, 사례 해설인가? | **Layer C (지연 로딩)** — 루트에는 1줄 포인터만 허용 |
| 4 | 모든 턴의 행동 분기에 직접 쓰이는 짧은 판단 기준이며, 기존 중복 규칙을 가지치기해 예산 안에 넣을 수 있는가? | **Layer A (루트 `AGENTS.md`)** |
| 5 | 위 어디에도 해당하지 않는 1회성 선호나 과잉 제약인가? | **배치하지 않음(기각)** |

---

## 5대 원리 × 3계층 배치 매핑표

[templates/AGENTS.md](../templates/AGENTS.md)의 5개 핵심 섹션이 세 계층에 어떻게 분산 구현되는지 보여줍니다.

| 원리 / `AGENTS.md` 섹션 | Layer A — 루트 `AGENTS.md` (상시 판단 기준) | Layer B — 결정론적 인프라 (Hooks · CI · Linter · Sandbox) | Layer C — 지연 로딩 (`skills/` · `docs/` · 하위 `AGENTS.md`) |
| --- | --- | --- | --- |
| **1. 독립 검증 우선** | 증거 없는 완료 금지, 작성·검증 분리, 검증 단위 모듈화 및 비례 확장 판단 | 테스트·타입체크·속성 테스트·CI 검증 게이트(`verify.py` 등), 불변 평가·계약 파일 보호 훅/CI, 되돌림률 추적 | 도메인 E2E 검증 런북, 진리표·리뷰 루브릭(`REVIEW.md`), 위험도×검증 가능성 분류([validated-scaling-audit](../skills/validated-scaling-audit/SKILL.md)), 불변 계측기·기준선 절차([autonomous-experiment-loop](../skills/autonomous-experiment-loop/SKILL.md)) |
| **2. 격리 실행과 루프 제어** | 격리 위임 기준, 유계 루프/조기 종료 방지, 미신뢰 입력·승인 경계 판단 | 파일·네트워크 샌드박스, 권한 분류기·Allowlist, 라이프사이클 훅, 하드 타임아웃·조기 실패 게이트, 시크릿 스캔 | [task-contract.md](../templates/task-contract.md), 유계 단조 실험 래칫([autonomous-experiment-loop](../skills/autonomous-experiment-loop/SKILL.md)), 오케스트레이션 워크플로우·유지보수 루틴 템플릿 |
| **3. 컨텍스트 위생과 비례성** | 점진적 로딩, 판단 기준·비례성 우선, 2회 실패 시 오염 차단 | 루트 `AGENTS.md` 줄·바이트·토큰 예산 게이트, 컨텍스트 상한 모니터링, 검증 스크립트 구조화 요약 출력 | [skills/README.md](../skills/README.md) 하위 스킬(출력 리다이렉션·롤백 독립 원장·단순성 기준 포함), 상세 설계 문서(`docs/`), 패키지별 하위 `AGENTS.md` |
| **4. 1회 수정이 아닌 인프라 복리화** | 2회 반복 결함의 시스템 환류 + 동시 가지치기, SSOT·관리 파일 보호 | SSOT 생성·동기화 검증 스크립트, 린트·회귀 테스트 자동 승격, `skills/` 도구 중립성 게이트 | [evolution-loop.md](./evolution-loop.md)(가지치기 + 실패 경계 재검증), [ADR 아카이브](./decisions/README.md) |
| **5. 미지 정렬과 연산 배분** | 선(先) 미지 해명, 방향 정렬 후 검증 집중, 핵심 경계 중심 보고 | (필요 시) 고위험 경로 변경 감지 CI 라벨/승인 게이트 | 사전 미지 인터뷰 스킬, 제약 3분류·학습용 실험 폐기 규율([task-contract.md](../templates/task-contract.md), [validated-scaling-audit](../skills/validated-scaling-audit/SKILL.md)) |

---

## 계층 간 승격(Promotion)과 강등(Demotion)

배치는 고정되지 않으며 [docs/evolution-loop.md](./evolution-loop.md)에 따라 주기적으로 재배치합니다.

- **Layer A → Layer B (결정론적 승격)**: `AGENTS.md`의 규칙이 스크립트·린트·CI 검사로 자동 판별 가능해지면 즉시 Layer B로 내리고 Layer A 문장을 삭제합니다.
- **Layer A → Layer C (지연 로딩 강등)**: 특정 작업이나 도메인에서만 쓰이는 지침이 `AGENTS.md`에 섞여 있다면 `skills/` 또는 `docs/`로 이동합니다.
- **Layer C → Layer B (자동화 승격)**: 사람이 매번 체크리스트로 확인하던 항목 중 기계화 가능한 항목을 테스트·검증 스크립트로 승격합니다.
- **노후 규칙 삭제 (Pruning)**: 모델 역량 향상이나 아키텍처 단순화로 더 이상 실패가 발생하지 않는 제약은 어느 계층에서든 과감히 제거합니다.
