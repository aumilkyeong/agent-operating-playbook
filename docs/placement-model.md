# 3계층 배치 모델 (3-Layer Placement Model — Dual Layer B)

에이전트 운영 지침을 한 파일에 몰아넣으면 컨텍스트가 오염되고, 반대로 접근권·검증·안전 경계를 프롬프트 설득에만 맡기면 고도 상향과 자율이 모두 무너집니다.
이 문서는 새로운 지침·도구·검증·절차를 **어느 계층에 배치하고 언제 승격·강등·폐기할지 결정하는 기준**을 정의합니다.

관련 문서: [templates/AGENTS.md](../templates/AGENTS.md) · [docs/principles.md](./principles.md) · [docs/evolution-loop.md](./evolution-loop.md) · [ADR-0001](./decisions/0001-keep-agents-md-minimal.md) · [ADR-0002](./decisions/0002-tool-neutrality-and-adapters.md) · [ADR-0005](./decisions/0005-v1-universal-ambition-architecture.md) · [ADR-0006](./decisions/0006-empirical-pilot-and-elasticity-governance.md)

---

## 3계층 구조 개요

### Layer A — 루트 `AGENTS.md` (상시 Tailwind 판단 기준 / Always-on Judgement Heuristics)
- **역할**: 매 턴 행동 분기에 직접 쓰이는 짧고 고신호인 **모델 진화 순풍(Tailwind)** 휴리스틱(`트리거 → 행동/에스컬레이션`).
- **수용 조건** (아래 4가지를 모두 만족할 때만 배치):
  1. 거의 모든 작업 세션(코딩·분석·운영·설계)에서 반복 발생하는 의미적 판단 분기인가?
  2. 모델 성능이 2배 오르고 비용이 절반이 되어도 가치가 유지·증가하는 **Tailwind 불변식**인가?
  3. Layer B 인프라로 기계적 대체가 불가능하며, 외부 단일 출처의 미실증 기법이 아닌가?
  4. 1~2문장으로 압축되며 1-in 1-out 가지치기를 통해 하드 예산 상한 내에 유지되는가?
- **예산 및 구조 상한** ([scripts/verify.py](../scripts/verify.py) Gate 2 자동 강제):
  - 전체 ≤ 120줄, 핵심 섹션(`## 1.`~끝) ≤ 80줄, 필수 헤딩(`## 0.`~`## 6.`) 각 1회 오름차순
  - UTF-8 크기 < 24,576 bytes (24 KB), 보수적 추정 토큰(`한글*0.75 + 기타*0.3`) < 2,000
- **배치 금지 대상**: 3단계 이상 절차, 특정 도메인·과업 전용 프롬프팅 기법(Headwind), 장황한 예시, 특정 벤더·모델·인물·프로토콜·CLI 고유명사, Layer B로 잡히는 기계적 검사.

### Layer B — 실행 환경 · 외부 검증기 · 결정론적 안전 경계 (이원 인프라)
`v1.0.0`의 Layer B는 단순 방어 울타리를 넘어 **접근권·외부 검증기 배선(B1)**과 **결정론적 안전·예산·위생 게이트(B2)**의 이원 인프라로 동작합니다.

#### Layer B1 — 접근권 및 외부 검증기 배선 (Capability & Outside Judge Wiring)
- **역할**: 프롬프트 기교 대신 고도(Altitude)와 깊이(Depth)를 실질적으로 여는 실행·관측·검증·복구 프리미티브.
- **배치 대상**:
  - 소프트웨어 설치 가능한 격리 컴퓨팅 환경(스크립트·SQL·컨테이너·다중 OS 빌드 및 재현 환경)
  - 원시 데이터·도구 커넥터(읽기 전용 우선 원시 로그·DB·크래시 리포트·스택트레이스·메모리 덤프·세션 리플레이·지원 인박스·버전↔커밋 매핑)
  - 에이전트가 직접 호출해 즉시 객관적 피드백을 받는 **불변 외부 검증기(Outside Judge)**: 단위·통합·속성 테스트, 실환경 E2E, 성능·정확도 벤치마크, 홀드아웃(out-of-sample) 검증 스크립트
  - 즉시 복구 가능한 **롤백 프리미티브**(버전 태깅, 스냅샷, 피처 플래그, 카나리·롤백 준비 상태)

#### Layer B2 — 결정론적 안전 · 승인 · 예산 · 위생 게이트 (Safety, Approval & Hygiene Gates)
- **역할**: 에이전트의 주의력에 기대지 않고 **기계적으로 100% 강제**하는 안전·권한·비용·품질 불변식.
- **배치 대상**:
  - 파일시스템·네트워크 샌드박스 및 최소권한(Least Privilege) 실행 경계
  - 승인 피로(Approval Fatigue)를 대체하는 **권한 분류기·허용목록(Allowlist)** 및 파괴적·외부 전송·비가역 명령 차단 훅
  - 불변 평가 하네스·고정 검증 데이터·핵심 회귀 테스트·잠긴 의존성 수정 차단 훅/CI
  - 라이프사이클 훅, 반복당 고정 예산·조기 실패(Fast-Fail)·하드 타임아웃, 토큰·비용 상한 차단
  - 포맷터·린터·타입체크, 시크릿·로컬 절대경로 스캔, 구조화 요약 출력, `AGENTS.md` 예산·중립성·앵커·스킬 스키마 CI([scripts/verify.py](../scripts/verify.py), [.github/workflows/verify.yml](../.github/workflows/verify.yml))

### Layer C — 지연 로딩 자산 (`skills/` · `templates/` · `docs/` · 하위 `AGENTS.md`)
- **역할**: 특정 과업 유형이나 하위 모듈에 진입할 때만 선택 열람(On-Demand / Progressive Disclosure)하는 다단계 절차·루브릭·템플릿·Pilot 기법.
- **배치 대상**:
  - 6개 직교 지연 로딩 스킬([skills/README.md](../skills/README.md)) 및 필요 시 분리되는 `references/`·`scripts/`
  - 1페이지 코어 작업 계약서([templates/task-contract.md](../templates/task-contract.md)), 대칭 교정 기록부([templates/capability-frontier.md](../templates/capability-frontier.md))
  - 도메인별 E2E 검증 런북, 진리표(Truth Table), 리뷰 루브릭, 모노레포 하위 패키지별 중첩(nested) `AGENTS.md`
  - 세대 교체 시 삭제 심사를 받는 **Headwind 만료 점검 태그** 부착 임시 프롬프팅·워크플로우 자산

---

## 배치 의사결정 순서 (Decision Order)

새로운 규칙·도구·워크플로우를 검토할 때는 반드시 **0단계 Tailwind/Headwind 분류**부터 아래 순서대로 판정합니다. **루트 `AGENTS.md`(Layer A)는 항상 마지막 선택지입니다.**

| 우선순위 | 판단 질문 | 배치 결정 |
| --- | --- | --- |
| **0 (사전 필터)** | 6~12개월 뒤 모델 성능이 2배 오르고 비용이 절반이 되면 가치가 커지는가(**Tailwind**), 사라지는가(**Headwind**)? | **Tailwind** → 영구 인프라·자산 검토 진행<br>**Headwind** → **Layer A 배치 금지**, 필요 시 Layer C Pilot 임시 격리 + **만료 점검 태그** 부여 |
| **1** | 원시 자료·실행·관측·롤백 접근권 연결 또는 직접 호출 가능한 외부 검증기인가? | **Layer B1 (Capability & Outside Judge)** |
| **2** | 샌드박스·권한 분류기/Allowlist·불변 잠금·린트·예산·중립성·시크릿처럼 기계적 강제가 가능한가? | **Layer B2 (결정론적 안전·예산·위생 게이트)** |
| **3** | 특정 과업 유형, 3단계 이상 절차, 또는 외부 단일 출처의 미실증 Pilot 기법인가? | **Layer C (지연 로딩 `skills/` · `templates/` · `docs/` · 하위 `AGENTS.md`)** — A/B 실증 전 Layer A 승격 금지 |
| **4** | 거의 모든 세션의 행동 분기에 쓰이는 1~2문장 Tailwind 판단 기준이며 1-in 1-out 예산 내 유지되는가? | **Layer A (루트 `AGENTS.md`)** |
| **5** | 위 어디에도 해당하지 않는 1회성 선호·무대 수사·과잉 제약인가? | **배치하지 않음 (기각)** |

---

## 6대 원리 × 3계층 배치 매핑표

[templates/AGENTS.md](../templates/AGENTS.md)의 6개 핵심 섹션이 세 계층에 어떻게 분산 구현되는지 보여줍니다.

| 원리 / `AGENTS.md` 섹션 | Layer A — 루트 `AGENTS.md` (상시 Tailwind 기준) | Layer B1/B2 — 접근권·검증기 및 결정론적 게이트 | Layer C — 지연 로딩 (`skills/` · `templates/` · `docs/`) |
| --- | --- | --- | --- |
| **1. 고도와 접근권 우선** | 반복·검토 작업의 측정 가능 고도 1단계 상향(고위험·창작 제외), 원시 접근권 선행 확인, 선 미지 해명·계약 경계 | **B1**: 원시 로그/DB/커넥터·격리 컴퓨팅·다중 OS 재현·롤백 프리미티브<br>**B2**: 고위험 경로 변경 감지·최소권한 경계 | [altitude-access-upgrade](../skills/altitude-access-upgrade/SKILL.md)(백테스트·Shadow Run), [validated-scaling-audit](../skills/validated-scaling-audit/SKILL.md)(제약 4분류·`1/10~1/30` 진단), [task-contract.md](../templates/task-contract.md) |
| **2. 불변 외부 검증 우선** | 자기채점·무증거 완료 금지, 작성·검증 분리·불변 경계 보호, 검증 단위 모듈화·비례 확장 | **B1**: 직접 호출 단위/속성/실환경 E2E·벤치마크 계측기<br>**B2**: 불변 평가·계약·의존성 수정 차단 훅/CI, 되돌림률 추적 | [validated-scaling-audit](../skills/validated-scaling-audit/SKILL.md)(위험도×검증 4사분면·3대 신호), [bounded-experiment-ratchet](../skills/bounded-experiment-ratchet/SKILL.md)(불변 계측·기준선), 도메인 진리표·리뷰 루브릭 |
| **3. 원시 근거와 반증 우선 깊이** | 최원시 자료·실제 실행 도구 우선, 확증 편향 차단·반례 우선, 미검증 추론·상관 단정 금지 | **B1**: 쿼리·스크립트·통계 계측·홀드아웃 검증 실행 환경<br>**B2**: 재현성 아티팩트·회귀 테스트 게이트 | [depth-inquiry-protocol](../skills/depth-inquiry-protocol/SKILL.md)(반역할극 4단계 방법론·적대적 반증·Out-of-Sample, Headwind 태그), [bounded-experiment-ratchet](../skills/bounded-experiment-ratchet/SKILL.md)(모드 B Stretch) |
| **4. 격리 위임, 유계 루프 및 안전 경계** | 격리 위임 기준, 유계 루프·조기 종료 방지, 미신뢰 입력 무시·우회 금지·롤백 확인 및 승인 경계 | **B2**: 파일·네트워크 샌드박스, 권한 분류기·Allowlist, 라이프사이클 훅, 하드 타임아웃·조기 실패·예산 상한, 시크릿 스캔 | [range-verb-crew](../skills/range-verb-crew/SKILL.md)(명사→동사 다학제 격리 크루, Headwind 태그), [bounded-experiment-ratchet](../skills/bounded-experiment-ratchet/SKILL.md)(유계 단조 래칫·크래시 2분류), [task-contract.md](../templates/task-contract.md) |
| **5. 컨텍스트 위생, 비례성 및 실험 폐기 규율** | 점진적 로딩·근거 우선·2회 실패 리셋, 연산 비례성·저비용 격리 실험 폐기, 결정 중심 보고 | **B2**: `AGENTS.md` 예산·구조 게이트, 스킬 이중 예산 게이트, 덮어쓰기 출력 리다이렉션·요약 출력 규격 | [validated-scaling-audit](../skills/validated-scaling-audit/SKILL.md)(Build-to-Learn Kill Protocol·깔때기), [bounded-experiment-ratchet](../skills/bounded-experiment-ratchet/SKILL.md)(롤백 독립 원장·단순성 기준), 하위 `AGENTS.md` |
| **6. 모델 진화 순풍과 대칭적 복리 진화** | 2회 반복 마찰의 Tailwind 인프라 환류 + 동시 가지치기, SSOT·전역 설정 보호, 4분류 실패 경계 기록 | **B2**: SSOT 동기화 검증, 전 핵심·스킬 도구 중립성·GFM 앵커·인덱스·ADR 상태 동기화 CI(`verify.py`) | [tailwind-frontier-audit](../skills/tailwind-frontier-audit/SKILL.md)(Tailwind/Headwind·Elasticity·도메인 해자·대칭 교정), [evolution-loop.md](./evolution-loop.md)(Pilot A/B SSOT), [capability-frontier.md](../templates/capability-frontier.md) |

---

## 계층 간 승격(Promotion), 강등(Demotion) 및 만료 폐기

배치는 고정되지 않으며 [docs/evolution-loop.md](./evolution-loop.md)에 따라 주기적으로 재배치합니다.

- **Layer A → Layer B2 (결정론적 승격)**: `AGENTS.md` 문장이 스크립트·린트·훅·CI로 자동 판별 가능해지면 즉시 Layer B2로 내리고 Layer A 문장을 삭제합니다.
- **Layer A → Layer C (지연 로딩 강등)**: 특정 과업 전용이거나 세대 종속(Headwind) 성격이 드러난 지침은 `skills/` 또는 `docs/`로 강등하고 만료 점검 태그를 붙입니다.
- **Layer C → Layer B1/B2 (인프라 승격)**: 사람이 매번 체크리스트로 확인하던 접근권 배선이나 검증 절차를 재사용 스크립트·커넥터·CI 게이트로 승격합니다.
- **Layer C Pilot → Active 승격 (실증 게이트 필수)**: 단일 외부 출처에서 도출한 Pilot 스킬·기법은 [docs/evolution-loop.md](./evolution-loop.md#통제된-ab-실증-파일럿-프로토콜-empirical-pilot-gate)의 통제된 A/B 파일럿 `PASS`를 통과한 경우에만 `Active`로 승격합니다.
- **Headwind 만료 및 노후 규칙 삭제 (Pruning)**: 모델 역량 향상이나 아키텍처 단순화로 더 이상 실패를 막지 못하는 제약은 어느 계층에서든 과감히 삭제하고 [templates/capability-frontier.md](../templates/capability-frontier.md)에 기록합니다.
