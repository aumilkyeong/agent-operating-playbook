# agent-operating-playbook

도구·벤더·모델 세대에 종속되지 않는 **범용 AI 코딩 에이전트 운영 플레이북(Universal Agent Operating Playbook)**입니다.

방대한 시스템 프롬프트나 특정 CLI 팁 목록을 쌓아 두는 대신, **최소 상시 판단 기준(`AGENTS.md`)**, **결정론적 인프라 게이트**, **지연 로딩 자산**의 3계층 구조로 에이전트 위임의 신뢰성과 복리 효율을 높이는 것을 목표로 합니다.

---

## 왜 이 플레이북이 필요한가?

- **과밀한 상시 규칙은 병목이 된다**: 매 턴 읽히는 지침 파일이 길어질수록 핵심 신호는 희석되고 컨텍스트가 오염됩니다.
- **도구 종속 팁은 빠르게 낡는다**: 특정 벤더 명령·단축키·모델명 중심의 레시피는 모델 세대가 바뀌면 곧바로 폐기 대상이 됩니다.
- **1회성 채팅 교정은 축적되지 않는다**: 프롬프트로 그날의 PR만 고치면 같은 실수가 다음 세션에서 반복됩니다.

이 저장소는 검증 가능한 최소 실행 자산과 의사결정 근거(ADR), 그리고 스스로를 검증하는 결정론적 게이트(`scripts/verify.py`)를 함께 제공합니다.

---

## 5대 범용 에이전트 운영 원리

자세한 근거·안티패턴·실전 패턴은 [docs/principles.md](./docs/principles.md)를 참고하세요.

1. **생성이 아닌 ‘독립 검증 설계’가 위임의 한계를 결정한다.** — 작성자·검증자를 분리하고 코드를 검증 단위로 모듈화해 실환경 E2E·속성 테스트·진리표로 증명하게 해야, 읽지 않고 맡길 영역이 넓어지고 사람은 핵심 경계만 심의할 수 있다.
2. **단일 컨텍스트의 장기 실행은 조기 종료와 목표 표류로 무너진다.** — 작업을 격리 워크스페이스·서브에이전트 하네스로 쪼개고 `검증→종료조건→트리거→프롬프트` 순으로 루프를 이양하며, 승인 피로는 분류기·샌드박스·훅으로 대체해야 병렬 자율이 성립한다.
3. **컨텍스트는 채울수록 강해지는 창고가 아니라 오염되는 희소 자원이다.** — 모델이 강해질수록 경직된 규칙·예시·사전 계획은 병목이 되므로 판단 기준·표현력 있는 인터페이스·점진적 로딩으로 덜어내고, 실패 경로는 되감기와 주기적 가지치기로 비워야 한다.
4. **결과물(PR)이 아니라 에이전트의 루틴과 인프라를 고쳐야 복리가 난다.** — 채팅의 1회성 교정은 세션마다 증발하지만, 실수와 도메인 지식을 지속 규칙·스킬·린트·루틴으로 코드화하면 오류가 누적 감소하고 자동화 수익이 병렬 에이전트 수만큼 곱해진다.
5. **고연산 추론은 엣지케이스 누락을 줄일 뿐 잘못된 방향은 못 고친다.** — 사람은 사전 인터뷰·저비용 프로토타입으로 미지(Unknowns)를 먼저 정렬하고, 저연산·밀착 루프로 초안 방향을 맞춘 뒤 검증·엣지케이스 탐색에 고연산·자율을 집중해야 한다.

### 의도 추적 매트릭스 (Traceability Matrix)

| `templates/AGENTS.md` 섹션 | 대응 원리 | 3계층 배치 기준 | 핵심 ADR |
| --- | --- | --- | --- |
| [1. 독립 검증 우선](./templates/AGENTS.md) | [원리 1](./docs/principles.md#1-생성이-아닌-독립-검증-설계가-위임의-한계를-결정한다) | [Layer A·B·C 매핑](./docs/placement-model.md#5대-원리--3계층-배치-매핑표) | [ADR-0001](./docs/decisions/0001-keep-agents-md-minimal.md), [ADR-0002](./docs/decisions/0002-tool-neutrality-and-adapters.md), [ADR-0003](./docs/decisions/0003-validated-scaling-and-frontier-calibration.md), [ADR-0004](./docs/decisions/0004-bounded-experiment-ratchet-and-immutable-eval.md) |
| [2. 격리 실행과 루프 제어](./templates/AGENTS.md) | [원리 2](./docs/principles.md#2-단일-컨텍스트의-장기-실행은-조기-종료와-목표-표류로-무너진다) | [Layer A·B·C 매핑](./docs/placement-model.md#5대-원리--3계층-배치-매핑표) | [ADR-0001](./docs/decisions/0001-keep-agents-md-minimal.md), [ADR-0002](./docs/decisions/0002-tool-neutrality-and-adapters.md), [ADR-0004](./docs/decisions/0004-bounded-experiment-ratchet-and-immutable-eval.md) |
| [3. 컨텍스트 위생과 비례성](./templates/AGENTS.md) | [원리 3](./docs/principles.md#3-컨텍스트는-채울수록-강해지는-창고가-아니라-오염되는-희소-자원이다) | [Layer A·B·C 매핑](./docs/placement-model.md#5대-원리--3계층-배치-매핑표) | [ADR-0001](./docs/decisions/0001-keep-agents-md-minimal.md), [ADR-0004](./docs/decisions/0004-bounded-experiment-ratchet-and-immutable-eval.md) |
| [4. 1회 수정이 아닌 인프라 복리화](./templates/AGENTS.md) | [원리 4](./docs/principles.md#4-결과물pr이-아니라-에이전트의-루틴과-인프라를-고쳐야-복리가-난다) | [Layer A·B·C 매핑](./docs/placement-model.md#5대-원리--3계층-배치-매핑표) | [ADR-0001](./docs/decisions/0001-keep-agents-md-minimal.md), [ADR-0002](./docs/decisions/0002-tool-neutrality-and-adapters.md), [ADR-0003](./docs/decisions/0003-validated-scaling-and-frontier-calibration.md) |
| [5. 미지 정렬과 연산 배분](./templates/AGENTS.md) | [원리 5](./docs/principles.md#5-고연산-추론은-엣지케이스-누락을-줄일-뿐-잘못된-방향은-못-고친다) | [Layer A·B·C 매핑](./docs/placement-model.md#5대-원리--3계층-배치-매핑표) | [ADR-0002](./docs/decisions/0002-tool-neutrality-and-adapters.md), [ADR-0003](./docs/decisions/0003-validated-scaling-and-frontier-calibration.md) |

---

## 3계층 배치 아키텍처

모든 지침을 한 파일에 몰아넣지 않고, 역할에 따라 세 계층으로 분리합니다. 상세 기준은 [docs/placement-model.md](./docs/placement-model.md)에 정리되어 있습니다.

- **Layer A — 루트 `AGENTS.md` (상시 판단 기준)**: 매 턴 행동 분기에 직접 쓰이는 짧고 고신호인 휴리스틱(`트리거 → 행동/에스컬레이션`). 엄격한 줄·바이트·토큰 예산 게이트로 관리합니다.
- **Layer B — 결정론적 인프라 (Hooks · CI · Linter · Sandbox)**: 테스트·타입체크·속성 테스트, 포맷·린트, 시크릿 스캔, 불변 평가·계약 보호 훅/CI, 샌드박스, 권한 분류기·Allowlist, 라이프사이클 훅·하드 타임아웃, 예산 모니터링.
- **Layer C — 지연 로딩 자산 (`skills/` · `docs/` · 하위 `AGENTS.md`)**: 도메인별 E2E 검증 절차, 진리표·리뷰 루브릭, 오케스트레이션 워크플로우, 검증 비례 확장 감사([validated-scaling-audit](./skills/validated-scaling-audit/SKILL.md)), 불변 평가·유계 단조 실험 래칫([autonomous-experiment-loop](./skills/autonomous-experiment-loop/SKILL.md)) 및 인터뷰·블라인드스팟 스킬, 하위 패키지 전용 지침.

---

## 저장소 구조

| 경로 | 역할 |
| --- | --- |
| [templates/AGENTS.md](./templates/AGENTS.md) | 프로젝트 루트에 복사해 쓰는 상시 최소 판단 기준 실행 자산 |
| [templates/task-contract.md](./templates/task-contract.md) | 비자명한 작업의 할 일·가드레일·종료조건 표준 작업 계약 양식 |
| [docs/principles.md](./docs/principles.md) | 5대 범용 운영 원리 해설(근거·안티패턴·실전 적용 패턴) |
| [docs/placement-model.md](./docs/placement-model.md) | 루트 `AGENTS.md` / 결정론적 인프라 / 지연 로딩 3계층 배치 기준 |
| [docs/evolution-loop.md](./docs/evolution-loop.md) | Phase B 점진적 개선 루프(마찰→ADR→수정+가지치기→회귀→버저닝) |
| [docs/decisions/README.md](./docs/decisions/README.md) | ADR 작성 규약 및 결정 인덱스 ([ADR-0001](./docs/decisions/0001-keep-agents-md-minimal.md), [ADR-0002](./docs/decisions/0002-tool-neutrality-and-adapters.md), [ADR-0003](./docs/decisions/0003-validated-scaling-and-frontier-calibration.md), [ADR-0004](./docs/decisions/0004-bounded-experiment-ratchet-and-immutable-eval.md)) |
| [docs/sources/2026-12-howborisusesclaudecode.md](./docs/sources/2026-12-howborisusesclaudecode.md) | 외부 참고 출처 메타데이터·수집 시점·2차 큐레이션 한계 요약 |
| [docs/sources/2026-12-addyosmani-ambition-bottleneck.md](./docs/sources/2026-12-addyosmani-ambition-bottleneck.md) | 외부 1차 에세이 메타데이터·확보 범위·반례 및 격차 추적표 |
| [docs/sources/2026-12-karpathy-autoresearch.md](./docs/sources/2026-12-karpathy-autoresearch.md) | 외부 1차 오픈소스 저장소 메타데이터·확보 범위·반례 및 격차 추적표 |
| [skills/README.md](./skills/README.md) | 지연 로딩 스킬 디렉터리 규약 및 스킬 목록 ([validated-scaling-audit](./skills/validated-scaling-audit/SKILL.md), [autonomous-experiment-loop](./skills/autonomous-experiment-loop/SKILL.md)) |
| [scripts/verify.py](./scripts/verify.py) | 예산·도구 중립성·상대 링크·민감정보·로컬 경로 결정론적 검증 게이트 |
| [.github/workflows/verify.yml](./.github/workflows/verify.yml) | Push / Pull Request 자동 검증 CI 워크플로우 |
| [CHANGELOG.md](./CHANGELOG.md) | 버전별 변경 이력 |
| [LICENSE](./LICENSE) | MIT 라이선스 |

---

## 적용 방법 (Quick Start)

1. **루트 판단 기준 배치**: [templates/AGENTS.md](./templates/AGENTS.md)를 대상 프로젝트 루트에 복사하고 `## 0. 프로젝트 포인터` 3줄(목적·핵심 검증 명령·지연 참조 경로)만 채웁니다.
2. **비자명한 작업 계약 합의**: 범위가 넓거나 되돌리기 비싼 작업을 위임하기 전에 [templates/task-contract.md](./templates/task-contract.md)로 할 일·가드레일·종료조건을 먼저 맞춥니다.
3. **결정론적 게이트 우선 구축**: 포맷·린트·테스트·시크릿 스캔은 프롬프트 설득에 기대지 말고 CI·훅·스크립트로 강제합니다.
4. **지연 로딩 분리**: 3단계 이상 절차나 도메인 루브릭은 `AGENTS.md`에 늘리지 말고 `skills/` 또는 `docs/`로 분리합니다.

### 이 저장소 자체 검증 실행

Python 3 표준 라이브러리만으로 동작합니다.

```bash
python3 scripts/verify.py
```

검증 항목:
1. 필수 파일 존재 및 비어 있지 않음 확인
2. `templates/AGENTS.md` 예산 게이트(전체 ≤ 120줄, 핵심 섹션 ≤ 80줄, UTF-8 < 24,576 bytes, 보수적 추정 토큰 < 2,000)
3. 핵심 문서(`templates/AGENTS.md`, `templates/task-contract.md`, `docs/principles.md`) 및 `skills/` 마크다운 도구 중립성 게이트
4. 저장소 전체 마크다운 상대 경로 링크 무결성
5. 공개 배포 안전망 스캔(로컬 사용자 홈 절대경로, API 키·토큰·개인키 패턴, 개인 이메일 주소 0건)

---

## 진화 루프 (Phase B)

이 플레이북은 완성된 교리가 아니라 실전 피드백으로 다듬는 살아 있는 기준선입니다. 반복되는 마찰(2회 이상)을 ADR로 기록하고, 새 지침을 넣을 때마다 낡은 규칙을 함께 가지치기하며, 실패 경계 재검증과 검증 게이트 통과 후 시맨틱 버전으로 스냅샷을 남깁니다. 자세한 절차는 [docs/evolution-loop.md](./docs/evolution-loop.md)를 참고하세요.

## 출처 및 라이선스

- 외부 참고 출처 메타데이터와 원문 비복제 원칙은 [docs/sources/2026-12-howborisusesclaudecode.md](./docs/sources/2026-12-howborisusesclaudecode.md), [docs/sources/2026-12-addyosmani-ambition-bottleneck.md](./docs/sources/2026-12-addyosmani-ambition-bottleneck.md), [docs/sources/2026-12-karpathy-autoresearch.md](./docs/sources/2026-12-karpathy-autoresearch.md)에 기록되어 있습니다.
- 이 저장소는 [MIT License](./LICENSE)로 배포됩니다.
