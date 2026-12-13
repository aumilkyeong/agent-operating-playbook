# ADR-0006: 통제된 A/B 실증 승격, 탄력성 교정 및 6대 결정론적 검증 게이트를 강제한다

- **상태(Status)**: Accepted
- **일자(Date)**: 2026-12-13
- **관계(Relationships)**: Amends [ADR-0002](./0002-tool-neutrality-and-adapters.md) · Complements [ADR-0005](./0005-v1-universal-ambition-architecture.md)
- **관련 자산**: [docs/evolution-loop.md](../evolution-loop.md) · [templates/capability-frontier.md](../../templates/capability-frontier.md) · [skills/tailwind-frontier-audit/SKILL.md](../../skills/tailwind-frontier-audit/SKILL.md) · [scripts/verify.py](../../scripts/verify.py) · [외부 출처 기록](../sources/2026-12-rieseberg-be-more-ambitious.md)

---

## 배경 (Context)

`v1.0.0` 재설계는 6개 직교 `Pilot` 스킬, 4분류 실패 경계 교정, Model-Upgrade Elasticity 실측, 그리고 대규모 문서 개편을 포함합니다. 이 과정에서 두 가지 거버넌스 결함이 드러났습니다.

1. **일화 기반 승격 및 판정 사각지대**: 외부 문헌에서 도출한 프롬프팅·워크플로우 기법을 정량 대조 없이 승격하면 효과가 없거나 토큰 비용만 키우는 Headwind 규칙이 영구 고착됩니다. 또한 단순 합격/기각 임계치만 두면 중간 회색 구간(`20~25%`, `20~40%` 등)에서 의사결정이 교착됩니다.
2. **기존 `scripts/verify.py` 5대 게이트의 검증 사각지대**:
   - 기존 Gate 3의 Python `\b` 단어 경계는 유니코드 한글(`가-힣`)을 단어 문자로 취급해 `"Claude는"`, `"MCP를"`, `"GPT-4o를"` 같은 **영문 벤더어 + 한글 조사 결합을 전부 미탐(False Negative)**했습니다. 또한 `docs/placement-model.md`, `docs/evolution-loop.md`, 신규 템플릿이 검사에서 누락되어 있었습니다.
   - 기존 Gate 4는 `#anchor` 프래그먼트와 동일 파일 내부 `#anchor` 링크를 무시해, 원리 재구성 시 깨진 앵커를 전혀 잡지 못했습니다.
   - 스킬 문서의 스키마·이중 예산(단일 행 장문 압축 우회 방지)·고아 디렉터리·인덱스 완전성·ADR 상태 동기화를 강제하는 자동 게이트가 없었습니다.

---

## 결정 (Decision)

1. **통제된 A/B 실증 파일럿 단일 SSOT 확정 ([docs/evolution-loop.md](../evolution-loop.md))**:
   - **Pilot A (방법론·스킬 승격)**: 교란 변수 통제(동일 원시 자료·도구·모델·예산, N=3~5, 블라인드 루브릭). `PASS`(결함 `≥25%` 감소 AND 비용 `≤1.5배` AND 재현성 100%) / `FAIL`(결함 `<20%` OR 비용 `>2.0배` OR 회귀 OR 재현성 `<100%`) / **`INCONCLUSIVE` 회색 구간**(회귀 0건·재현성 100% 조건에서 표본·절차 보정 후 1회 재시험, 2회 연속 미달 시 `FAIL`).
   - **Pilot B (Elasticity + Shadow Run 전환)**: 1단계 하네스 무수정 Model-Upgrade Elasticity 실측 → 2단계 사전 2주 베이스라인 대비 1주기 Shadow Run. `PASS`(수동 개입 `≥40%` 감소 AND 무음 회귀 0건 AND 검증 통과율 `≥` 기존) / `FAIL`(치명 오류 `≥1건` OR 감소 `<20%` OR 검증 통과율 `<` 기존 시 즉시 롤백) / **`INCONCLUSIVE` 회색 구간**(무오류·통과율 유지 조건에서 병목 1회 보정 후 1주기 연장 재평가, 미달 시 기존 유지).
2. **대칭 교정 실행 템플릿 도입 ([templates/capability-frontier.md](../../templates/capability-frontier.md))**:
   - 4분류 원인(`목표 모호 / 접근권 부족 / 검증 누락 / 모델 한계`) 기반 `Impossible / Capability Frontier List`, 분기별 `Model-Upgrade Elasticity` 실측표, `Headwind` 가지치기 이력을 프로젝트에 즉시 복사해 쓸 수 있는 경량 템플릿으로 제공합니다.
3. **`ADR-0002` 개정 및 `scripts/verify.py` 6대 결정론적 게이트 업그레이드**:
   - **Gate 1 (Required Files)**: `v1.0.0` 전체 필수 매니페스트 검증.
   - **Gate 2 (`AGENTS.md` Budget & Structure)**: 기존 예산 상한 유지 + 코드 펜스 밖 `## 0.`~`## 6.` 각 1회 오름차순 검증.
   - **Gate 3 (ASCII 경계 도구·출처 중립성 확대)**: 검사 대상을 `templates/*.md`(동적 glob), `docs/principles.md`, `docs/placement-model.md`, `docs/evolution-loop.md`, `skills/**/*.md`(동적 glob) 전체로 확대하고, **ASCII 전용 단어 경계(`(?<![A-Za-z0-9_])...(?![A-Za-z0-9_])`)**로 한글 조사 결합 미탐을 제거합니다. 핵심 문서·스킬은 `docs/sources/`를 직접 링크하지 않고 `ADR-NNNN`을 경유합니다.
     - **`mcp` 차단 및 `jacobian conjecture` 한정 근거**: `mcp`는 특정 벤더에서 유래한 프로토콜명이므로 핵심 자산·스킬에서 `"표준 도구·데이터 커넥터"`로 완전 중립화해 프로토콜 종속을 막고, 일반 수학 용어 오탐을 막기 위해 `jacobian` 단독 대신 `jacobian conjecture` 구문만 차단합니다.
   - **Gate 4 (상대 링크 + 정밀 GFM `#Heading Anchor`)**: 동일 파일 내부 `#anchor` 포함, `.md` 대상에 대해 코드 펜스·인라인 마크다운 제거, `unicodedata.category` 기반 슬러그(**연속 `--` 미압축**), 파일별 중복 헤딩 `-1/-2` 카운팅, `unquote().lower()` 대조를 강제합니다.
   - **Gate 5 (Public-Repo Safety)**: 로컬 경로·API 키/토큰·개인키·이메일 0건 유지.
   - **Gate 6 (Skill Schema, Dual Budget, Index & ADR Status Sync)**: 모든 `skills/*/SKILL.md`에 이중 예산(`lines ≤ 120` AND `bytes ≤ 16,384` AND `est_tokens ≤ 3,200`)과 필수 5섹션 순서·비어 있지 않음 검증, 고아 `skills/<dir>/` 적발, 실제 파싱된 마크다운 링크 `resolve()` 집합 기반 인덱스 완전성(`decisions/README.md`, `skills/README.md`, `README.md`), 각 `ADR-NNNN` 본문 `상태(Status)`와 인덱스 표 상태 열 일치 검증을 강제합니다.

---

## 결과 및 트레이드오프 (Consequences)

- **기대 효과**:
  - 플레이북 스스로가 6대 결정론적 외부 검증기(Outside Judge)를 통과해야만 변경이 허용되어 문서·앵커·인덱스·상태·중립성 드리프트가 구조적으로 차단됩니다.
  - 일화 기반 규칙 팽창과 한글 조사 결합 중립성 우회를 기계적으로 막습니다.
- **감수하는 트레이드오프**:
  - Gate 3·4·6이 엄격해져 문서 개편 시 인덱스·상태·역사 링크를 함께 정비해야 하며, `mcp` 같은 널리 쓰이는 프로토콜 약어도 핵심 문서에서는 기능적 용어로 풀어 써야 합니다.
- **완화 장치**:
  - 역사·출처 맥락을 기록하는 `docs/sources/`, `docs/decisions/`, `CHANGELOG.md`, `README.md`는 Gate 3 제외 범위로 유지하되, Gate 4·5는 저장소 전체에 예외 없이 적용합니다.

---

## 검증 및 추적성 (Verification & Traceability)

- **거버넌스 자산**: [docs/evolution-loop.md](../evolution-loop.md), [templates/capability-frontier.md](../../templates/capability-frontier.md), [skills/tailwind-frontier-audit/SKILL.md](../../skills/tailwind-frontier-audit/SKILL.md).
- **자동 게이트**: [scripts/verify.py](../../scripts/verify.py) Gate 1~6 및 [.github/workflows/verify.yml](../../.github/workflows/verify.yml) CI.
