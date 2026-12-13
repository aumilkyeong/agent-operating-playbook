# agent-operating-playbook (v1.0.0)

도구·벤더·모델 세대에 종속되지 않는 **범용 프론티어 에이전트 운영 플레이북(Universal Frontier Agent Operating Playbook)**입니다.

소프트웨어 구현·유지보수를 중심에 두되, 원시 데이터 분석·조직 통념 검증(Depth), 다학제 협업(Range), 모델 진화 순풍 하네스·제품 아키텍처 감사(Tailwind & Elasticity)까지 단일 운영체계로 통합합니다.

> **핵심 운영 명제**: **검증 가능한 에이전트 야심(Validated Ambition)**은 `[접근권(Access) + 불변 외부 검증기(Outside Judge) + 결정론적 안전·예산 경계(Guardrails)]`가 선행 확보된 가역·검증 가능 범위 안에서만 `[고도(Altitude) · 깊이(Depth) · 범위(Range)]`를 올리고, 모든 규칙·하네스·인터페이스는 `[모델 진화 순풍(Tailwind)]` 방향으로 구축·실증할 때 복리로 성립한다.

---

## 왜 이 플레이북이 필요한가?

- **진짜 병목은 프롬프트가 아니라 고도와 원시 접근권이다**: 조각 작업만 지시하거나 원시 자료·실행·관측·롤백 환경을 연결하지 않으면 최상위 모델도 보수적 중간 수단만 반복한다.
- **동일 세션 자기채점과 무방비 확장은 사고를 키운다**: 불변 외부 검증기(Outside Judge)와 샌드박스·권한 분류기·유계 상한 없이 위임 규모나 도전 목표를 올리면 보상 해킹·저품질 산출(slop)·운영 사고가 동반 증폭된다.
- **결함 보완(Headwind) 규칙은 다음 세대에서 짐이 된다**: 구세대 모델의 구멍을 메우려 쌓은 장황한 상시 규칙은 컨텍스트를 오염시키므로, 모델이 강해질수록 가치가 커지는 순풍(Tailwind) 인프라와 실증 기반 대칭 교정(가지치기 ↔ 불가능 목록 ↔ 탄력성 실측)이 필요하다.

---

## 6대 범용 프론티어 에이전트 운영 원리

자세한 근거·제외 경계·안티패턴·실전 패턴은 [docs/principles.md](./docs/principles.md)를 참고하세요.

1. **과업의 고도는 프롬프트가 아니라 원시 접근권이 결정한다.** — 반복 조각 작업 뒤에 측정 가능한 상위 결과(Outcome)가 있으면 1단계 위 목표로 올리되, 원시 자료·실행·관측·롤백 접근권을 최소권한 경계 안에 먼저 배선한다(창작·비가역 고위험 저검증 영역 제외).
2. **생성이 아니라 불변 외부 검증기가 위임의 한계를 결정한다.** — 동일 세션 자기채점을 금지하고, 생성 컨텍스트 밖의 직접 호출 계측기·독립 검증 패스·불변 경계 잠금 및 자동 검증 역량 비례 확장(되돌림률 브레이크)으로 위임 한계를 넓힌다.
3. **분석의 깊이는 추측이 아니라 원시 근거와 적대적 반증으로 열린다.** — 표면 어휘 흉내나 확증형 "증명"을 피하고 최원시 자료·실제 실행 도구·반례 우선 반증(`adversarially check`)과 미관측 표본(out-of-sample) 검증으로 근거를 만든다.
4. **장기·다학제 자율 실행은 격리 워크스페이스와 유계 안전 경계 안에 가둔다.** — `외부 검증기 → 종료조건 → 안전·예산 경계 → 접근권 → 프롬프트` 순으로 격리 위임하고, 승인 피로는 권한 분류기·허용목록·샌드박스로 대체하며 무제한 실행을 금지한다.
5. **컨텍스트·연산·유지보수는 희소 자원이므로 비례 배분과 기본 폐기로 지킨다.** — 최소 상시 규칙·점진적 로딩·연산 비례성(Align Cheap, Verify Deep)을 지키고, 가역적 도전 과제는 사전 기각 대신 기본 폐기 기한(Default Kill Date)이 붙은 저비용 격리 실험으로 검증한다.
6. **모델 결함 보완이 아니라 모델 진화 순풍 아키텍처에 투자한다.** — 모델이 강해질수록 가치가 커지는(Tailwind) 접근권·검증·인간 인터페이스에 투자하고, Model-Upgrade Elasticity 실측·통제된 A/B 파일럿·대칭 교정(가지치기 ↔ 4분류 Impossible List)으로 진화시킨다.

### 의도 추적 매트릭스 (Traceability Matrix)

| `templates/AGENTS.md` 섹션 | 대응 원리 | 3계층 배치 매핑 | 핵심 ADR |
| --- | --- | --- | --- |
| [1. 고도와 접근권 우선](./templates/AGENTS.md) | [원리 1](./docs/principles.md#1-과업의-고도는-프롬프트가-아니라-원시-접근권이-결정한다) | [6대 원리 × 3계층](./docs/placement-model.md#6대-원리--3계층-배치-매핑표) | [ADR-0005](./docs/decisions/0005-v1-universal-ambition-architecture.md) |
| [2. 불변 외부 검증 우선](./templates/AGENTS.md) | [원리 2](./docs/principles.md#2-생성이-아니라-불변-외부-검증기가-위임의-한계를-결정한다) | [6대 원리 × 3계층](./docs/placement-model.md#6대-원리--3계층-배치-매핑표) | [ADR-0001](./docs/decisions/0001-keep-agents-md-minimal.md), [ADR-0005](./docs/decisions/0005-v1-universal-ambition-architecture.md) |
| [3. 원시 근거와 반증 우선 깊이](./templates/AGENTS.md) | [원리 3](./docs/principles.md#3-분석의-깊이는-추측이-아니라-원시-근거와-적대적-반증으로-열린다) | [6대 원리 × 3계층](./docs/placement-model.md#6대-원리--3계층-배치-매핑표) | [ADR-0005](./docs/decisions/0005-v1-universal-ambition-architecture.md), [ADR-0006](./docs/decisions/0006-empirical-pilot-and-elasticity-governance.md) |
| [4. 격리 위임, 유계 루프 및 안전 경계](./templates/AGENTS.md) | [원리 4](./docs/principles.md#4-장기다학제-자율-실행은-격리-워크스페이스와-유계-안전-경계-안에-가둔다) | [6대 원리 × 3계층](./docs/placement-model.md#6대-원리--3계층-배치-매핑표) | [ADR-0005](./docs/decisions/0005-v1-universal-ambition-architecture.md) |
| [5. 컨텍스트 위생, 비례성 및 실험 폐기 규율](./templates/AGENTS.md) | [원리 5](./docs/principles.md#5-컨텍스트연산유지보수는-희소-자원이므로-비례-배분과-기본-폐기로-지킨다) | [6대 원리 × 3계층](./docs/placement-model.md#6대-원리--3계층-배치-매핑표) | [ADR-0001](./docs/decisions/0001-keep-agents-md-minimal.md), [ADR-0005](./docs/decisions/0005-v1-universal-ambition-architecture.md) |
| [6. 모델 진화 순풍과 대칭적 복리 진화](./templates/AGENTS.md) | [원리 6](./docs/principles.md#6-모델-결함-보완이-아니라-모델-진화-순풍-아키텍처에-투자한다) | [6대 원리 × 3계층](./docs/placement-model.md#6대-원리--3계층-배치-매핑표) | [ADR-0002](./docs/decisions/0002-tool-neutrality-and-adapters.md), [ADR-0005](./docs/decisions/0005-v1-universal-ambition-architecture.md), [ADR-0006](./docs/decisions/0006-empirical-pilot-and-elasticity-governance.md) |

---

## 이원 Layer B 기반 3계층 배치 아키텍처

상세 기준과 Step 0 Tailwind/Headwind 필터는 [docs/placement-model.md](./docs/placement-model.md)에 정의되어 있습니다.

- **Layer A — 루트 `AGENTS.md` (상시 Tailwind 판단 기준)**: 매 턴 행동 분기에 직접 쓰이는 모델 비종속 Tailwind 휴리스틱만 배치합니다. 하드 줄·바이트·토큰·구조 게이트로 통제하며, 미실증·Headwind 프롬프팅 기법은 Layer A에 넣지 않습니다.
- **Layer B — 이원 인프라 (Capability & Outside Judge + Safety Gates)**:
  - **Layer B1 (접근권·외부 검증기)**: 원시 자료 커넥터, 격리 컴퓨팅·다중 실행/재현 환경, 직접 호출 불변 외부 검증기(단위/속성/실환경 E2E·계측), 롤백 프리미티브.
  - **Layer B2 (안전·승인·예산·위생 게이트)**: 샌드박스·최소권한, 권한 분류기·Allowlist(승인 피로 대체), 불변 평가 경계 잠금 훅/CI, 하드 타임아웃·조기 실패·예산 상한, 린트·시크릿·`verify.py`.
- **Layer C — 지연 로딩 자산 (`skills/` · `templates/` · `docs/` · 하위 `AGENTS.md`)**: 6개 직교 스킬([skills/README.md](./skills/README.md)), 1페이지 코어 작업 계약서([templates/task-contract.md](./templates/task-contract.md)), 대칭 교정 기록부([templates/capability-frontier.md](./templates/capability-frontier.md)), 상세 런북·하위 패키지 지침.

---

## 저장소 구조

| 경로 | 역할 |
| --- | --- |
| [templates/AGENTS.md](./templates/AGENTS.md) | 프로젝트 루트에 복사해 쓰는 상시 Tailwind 최소 판단 기준(4줄 포인터 + 6대 원리) |
| [templates/task-contract.md](./templates/task-contract.md) | 비자명한 작업의 목표·접근권·외부 검증기·가드레일·종료조건 1페이지 코어 계약서 |
| [templates/capability-frontier.md](./templates/capability-frontier.md) | 프로젝트 선택 복사용 대칭 교정 기록부(4분류 Impossible List · Elasticity 실측표 · 가지치기 이력) |
| [docs/principles.md](./docs/principles.md) | 6대 범용 프론티어 에이전트 운영 원리 해설(근거·제외 경계·안티패턴·실전 패턴) |
| [docs/placement-model.md](./docs/placement-model.md) | Layer A / B1(접근권·검증기) / B2(안전·예산 게이트) / C 배치 및 Step 0 Tailwind 필터 |
| [docs/evolution-loop.md](./docs/evolution-loop.md) | 5단계 실증 진화 루프, Pilot A/B 단일 SSOT(PASS/INCONCLUSIVE/FAIL), 대칭 교정 및 3대 확장 신호 |
| [docs/decisions/README.md](./docs/decisions/README.md) | ADR 규약 및 인덱스 ([ADR-0001](./docs/decisions/0001-keep-agents-md-minimal.md)~[ADR-0006](./docs/decisions/0006-empirical-pilot-and-elasticity-governance.md)) |
| [skills/README.md](./skills/README.md) | 6개 직교 지연 로딩 스킬 규약·조합 순서 ([validated-scaling-audit](./skills/validated-scaling-audit/SKILL.md) · [altitude-access-upgrade](./skills/altitude-access-upgrade/SKILL.md) · [depth-inquiry-protocol](./skills/depth-inquiry-protocol/SKILL.md) · [range-verb-crew](./skills/range-verb-crew/SKILL.md) · [bounded-experiment-ratchet](./skills/bounded-experiment-ratchet/SKILL.md) · [tailwind-frontier-audit](./skills/tailwind-frontier-audit/SKILL.md)) |
| [scripts/verify.py](./scripts/verify.py) | 6대 결정론적 검증 게이트(필수 파일·예산/구조·ASCII 중립성·GFM 앵커·안전 스캔·스킬 스키마/인덱스/ADR 동기화) |
| [.github/workflows/verify.yml](./.github/workflows/verify.yml) | Push / Pull Request 자동 검증 CI 워크플로우 |
| [CHANGELOG.md](./CHANGELOG.md) | 버전별 변경 및 Breaking Changes 이행 이력 |
| [LICENSE](./LICENSE) | MIT 라이선스 |

---

## 적용 방법 — 3단계 점진적 도입 티어 (Quick Start)

작업 규모와 조직 성숙도에 비례해 단계적으로 도입합니다. 1인 개발자나 소규모 팀이 처음부터 거버넌스 전체를 얹을 필요는 없습니다.

- **Tier 1 — 1인·소규모 즉시 착수 (10분)**
  1. [templates/AGENTS.md](./templates/AGENTS.md)를 프로젝트 루트에 복사하고 `## 0. 환경·접근권 포인터` 4줄만 채웁니다.
  2. 비자명한 작업에만 1페이지 코어 [templates/task-contract.md](./templates/task-contract.md)로 목표·접근권·외부 검증기·상한을 합의합니다.
  3. 테스트·린트·시크릿 스캔·샌드박스 등 기존 결정론적 인프라(Layer B)를 외부 검증기로 연결합니다.
- **Tier 2 — 팀·반복 운영 확장**
  1. 당면 병목에 맞는 지연 로딩 스킬 1~2개만 선택 적용합니다([skills/README.md](./skills/README.md) 조합 순서 참조).
  2. [templates/capability-frontier.md](./templates/capability-frontier.md)를 복사해 실패 경계 목록과 3대 확장 신호(되돌림률·결정 지연·제때 폐기율)를 추적합니다.
- **Tier 3 — 플랫폼·거버넌스 고도화**
  1. [docs/evolution-loop.md](./docs/evolution-loop.md)의 통제된 A/B 실증 파일럿(Pilot A/B)으로 스킬·프로세스 전환을 정량 검증합니다.
  2. 분기별 [tailwind-frontier-audit](./skills/tailwind-frontier-audit/SKILL.md)로 Model-Upgrade Elasticity를 실측하고 노후 Headwind 규칙을 가지치기합니다.

### 이 저장소 자체 결정론적 검증 실행

Python 3 표준 라이브러리만으로 동작합니다.

```bash
python3 scripts/verify.py
```

6대 검증 게이트:
1. 필수 블루프린트 파일 존재 및 비어 있지 않음 확인
2. `templates/AGENTS.md` 예산(전체 ≤ 120줄, 핵심 ≤ 80줄, UTF-8 < 24,576B, 추정 토큰 < 2,000) 및 `## 0.`~`## 6.` 유일·오름차순 구조 게이트
3. 전 핵심 문서(`templates/*.md`, `docs/principles.md`, `docs/placement-model.md`, `docs/evolution-loop.md`) 및 `skills/**/*.md` ASCII 경계 도구·출처 중립성 게이트
4. 저장소 전체 마크다운 상대 경로 링크 및 GFM `#heading-anchor` 실존 무결성(동일 파일 내부 앵커 포함)
5. 공개 배포 안전망 스캔(로컬 사용자 홈 경로, API 키·토큰·개인키, 개인 이메일 주소 0건)
6. 스킬 스키마·이중 예산(`≤ 120줄` & `≤ 16,384B` / `≤ 3,200 est_tokens`)·고아 디렉터리·인덱스 완전성 및 ADR 상태 동기화 게이트

---

## 출처 및 라이선스

외부 참고 출처의 메타데이터, 수집 범위, 팩트체크 감사, 편향·반례 및 원문 비복제 원칙은 아래 문서에 투명하게 기록되어 있습니다.

- [docs/sources/2026-12-howborisusesclaudecode.md](./docs/sources/2026-12-howborisusesclaudecode.md)
- [docs/sources/2026-12-addyosmani-ambition-bottleneck.md](./docs/sources/2026-12-addyosmani-ambition-bottleneck.md)
- [docs/sources/2026-12-karpathy-autoresearch.md](./docs/sources/2026-12-karpathy-autoresearch.md)
- [docs/sources/2026-12-rieseberg-be-more-ambitious.md](./docs/sources/2026-12-rieseberg-be-more-ambitious.md)

이 저장소는 [MIT License](./LICENSE)로 배포됩니다.
