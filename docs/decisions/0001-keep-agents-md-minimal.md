# ADR-0001: 루트 `AGENTS.md`를 에세이가 아닌 최소 판단 기준으로 제한한다

- **상태(Status)**: Accepted (Amended by ADR-0005)
- **일자(Date)**: 2026-12-03
- **관련 원리 / 자산**: [templates/AGENTS.md](../../templates/AGENTS.md) · [docs/principles.md](../principles.md) · [docs/placement-model.md](../placement-model.md) · [scripts/verify.py](../../scripts/verify.py) · [외부 출처 기록](../sources/2026-12-howborisusesclaudecode.md) · [ADR-0005](./0005-v1-universal-ambition-architecture.md)

> **v1.0.0 개정 주석 ([ADR-0005](./0005-v1-universal-ambition-architecture.md))**: 하드 예산 상한(`≤120줄`, 핵심 `≤80줄`, `<24KB`, `<2,000 est_tokens`)과 최소 상시 기준 원칙은 그대로 유지합니다. v1.0.0에서는 대상 범위를 범용 프론티어 에이전트로, 포인터를 3줄→4줄(`목적 · 원시 접근권 · 외부 검증기 · 지연 참조`)로, 핵심 섹션을 5개→6개(100% Tailwind 전용)로 확장 개정했습니다.

---

## 배경 (Context)

AI 코딩 에이전트 운용 초기에는 반복되는 실수를 막기 위해 루트 지침 파일에 코딩 컨벤션, 배포 절차, 예외 사례, 장황한 금지 목록을 계속 덧붙이는 경향이 강합니다.
그러나 실전 운용과 외부 사례([2026-12-howborisusesclaudecode.md](../sources/2026-12-howborisusesclaudecode.md)에서 요약한 모델 세대 진화 흐름 포함)에서 다음 문제가 반복적으로 확인되었습니다.

1. **컨텍스트 희석**: 매 턴 상시 로드되는 파일이 길어질수록 진짜 중요한 행동 분기 규칙의 주의력 비중이 떨어집니다.
2. **모델 발전에 따른 역효과**: 구세대 모델을 보완하던 경직된 절차·사전 계획 강제는 차세대 모델에서 오히려 추론 유연성을 떨어뜨리는 병목이 됩니다.
3. **비대화 편향**: 새 지침은 쉽게 추가되지만 기존 지침은 삭제되지 않아, 하드 예산 게이트 없이는 문서 크기가 단조 증가합니다.

---

## 결정 (Decision)

1. **최소 판단 기준 원칙**: [templates/AGENTS.md](../../templates/AGENTS.md)에는 매 턴의 행동 분기에 직접 쓰이는 짧고 고신호인 휴리스틱(`트리거 → 행동/에스컬레이션`)만 수록한다.
2. **3계층 분리 강제**:
   - 기계적으로 검증·차단할 수 있는 규칙(포맷·린트·테스트·시크릿·권한 격리)은 **Layer B(결정론적 인프라)**로 내린다.
   - 3단계 이상 절차, 상세 체크리스트, 도메인 루브릭, 하위 모듈 규칙은 **Layer C(`skills/`·`docs/`·하위 `AGENTS.md`)**로 분리해 필요 시에만 읽는다.
3. **결정론적 예산 게이트 도입**: [scripts/verify.py](../../scripts/verify.py)에서 `templates/AGENTS.md`에 대해 다음 상한을 CI로 강제한다.
   - 전체 줄 수 ≤ 120줄
   - 핵심 섹션(`## 1.`~끝) ≤ 80줄
   - UTF-8 바이트 크기 < 24,576 bytes (24 KB)
   - 보수적 추정 토큰(`한글*0.75 + 기타*0.3`) < 2,000
4. **동시 가지치기 규율**: 새 휴리스틱을 추가할 때는 노후·중복 지침을 함께 제거하거나 하위 계층으로 이동한다([evolution-loop.md](../evolution-loop.md)).

---

## 결과 및 트레이드오프 (Consequences)

- **기대 효과**:
  - 매 턴 소비되는 고정 컨텍스트 비용을 2,000토큰 미만으로 유지하고 신호 밀도를 높인다.
  - 문서가 에세이나 잡동사니 매뉴얼로 팽창하는 것을 CI 단계에서 구조적으로 차단한다.
  - 프로젝트별 맞춤 설정을 `## 0. 프로젝트 포인터` 3줄로 최소화해 도입 장벽을 낮춘다.
- **감수하는 트레이드오프**:
  - 세부 절차나 배경 근거를 `AGENTS.md` 한 파일만 보고 모두 파악할 수는 없으며, 필요 시 `docs/`나 `skills/`를 추가로 열어야 한다.
- **완화 장치**:
  - `## 0. 프로젝트 포인터`에 지연 참조 경로를 명시하고, [docs/principles.md](../principles.md)와 [docs/placement-model.md](../placement-model.md)에 섹션별 의도 추적 매트릭스를 제공한다.

---

## 검증 및 추적성 (Verification & Traceability)

- **실행 자산**: [templates/AGENTS.md](../../templates/AGENTS.md) — 5개 핵심 섹션(독립 검증, 격리/루프, 컨텍스트 위생, 인프라 복리화, 미지 정렬/연산 배분)이 모두 예산 상한 내에서 유지됨.
- **자동 게이트**: [scripts/verify.py](../../scripts/verify.py)의 `templates/AGENTS.md` 예산 게이트 및 [.github/workflows/verify.yml](../../.github/workflows/verify.yml) CI 실행.
- **운영 절차**: [docs/placement-model.md](../placement-model.md) 및 [docs/evolution-loop.md](../evolution-loop.md)의 승격/강등·가지치기 규칙과 연결됨.
