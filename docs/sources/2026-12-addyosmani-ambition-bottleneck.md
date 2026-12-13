# 외부 참고 출처 기록 — Addy Osmani `Your Ambition is your Agent's Bottleneck.` (2026-12)

> 이 문서는 `agent-operating-playbook`의 검증 비례 확장, 학습용 실험 폐기 규율, 실패 경계 재검증 패턴을 추상화할 때 참고한 외부 1차 에세이의 **출처 메타데이터, 확보 범위, 편향·반례, 근거 추적표**를 투명하게 기록합니다.
> **역사 기준 안내**: 아래 표의 `원리 1~5` 번호는 작성 시점(`v0.2.0`) 기준이며, `v1.0.0` 6대 원리 체계로의 통합 승계 매핑은 [ADR-0005](../decisions/0005-v1-universal-ambition-architecture.md)를 참고하세요.
> **원문 비복제 원칙**: 본 저장소는 원문의 문단·표·프롬프트 목록을 복제하거나 번역 재배포하지 않습니다.

---

## 1. 출처 메타데이터 (Provenance Metadata)

| 항목 | 내용 |
| --- | --- |
| **출처 URL** | `https://x.com/addyosmani/article/2128026328871952420` |
| **원문 제목** | `Your Ambition is your Agent's Bottleneck.` |
| **저자** | Addy Osmani (`@addyosmani`) |
| **게시 시점** | `2026-12-02` (`2026-12-02T07:19:48.000Z`, 16 min read) |
| **수집·열람 시점** | `2026-12-05` |
| **자료 성격** | 저자 본인 작성 1차 에세이 (X Article) |
| **확보 범위 및 제약** | 사용자가 제공한 정적 원문 HTML 스니펫으로 **본문 텍스트 전체를 1차 직접 확인**함. 단, ① 본문 내 삽입된 이미지 15건(주변 본문 문맥상 배수 사다리·제약 분류·위험×검증 매트릭스·병목 표·프롬프트 예시 등에 대응하는 도표·표 이미지)은 바이너리 미열람 상태이므로 **텍스트 본문에 직접 서술된 내용만 근거로 채택**하고 이미지 내부 미기재 셀은 추정하지 않으며, ② 정적 스니펫 시점(`2026-12-02` 게시본) 이후의 본문 수정·댓글 논의는 확인 대상에서 제외됨. |

---

## 2. 해석 유의사항, 저자 편향 및 반례(실패 모드)

1. **AI 랩 관점과 예산 편향**: 저자 스스로 글 말미에서 AI 연구소 소속 관점에서 작성했음을 밝히며, 토큰·검증 예산 제약이 있는 팀은 무작정 비용을 소진하지 말고 기존 계획 중 학습 가치가 가장 큰 단일 과업으로 실험할 것을 권고합니다.
2. **단일 에세이·수사적 배수(10x~100x)의 과잉 일반화 위험**: 결제·보안·데이터 마이그레이션·규제 도메인처럼 되돌리기 비싼 영역에 자동 검증 없이 스코프를 확대하면 저품질 산출(slop)과 운영 사고가 같은 속도로 증폭됩니다. 원문 역시 "검증이 따라오는 속도만큼만 자릿수를 늘리라"고 경계합니다.
3. **생성 비용과 유지보수 비용의 비대칭**: 코드 생성이 싸져도 고객 지원·문서화·엣지케이스·보안 노출·제품 복잡도 비용은 줄지 않습니다. 학습용 구현과 유지보수용 구현을 분리하지 않으면 관리 불가능한 기능 재고가 누적됩니다.
4. **이미지 미열람 한계**: 본문 문단에 인용되지 않은 도표 이미지 내부 세부 항목은 1차 확인 대상에서 제외했으며, 향후 필요 시 별도 확인 전까지 플레이북 규범으로 승격하지 않습니다.
5. **실전 마찰 검증 필요성**: 본 출처에서 신규 채택한 패턴은 단일 외부 에세이 근거이므로 루트 `AGENTS.md` 비대화를 피하고 Layer B·C에 우선 배치하며, [진화 루프](../evolution-loop.md)에 따라 실전 반복 관찰로 유효성을 지속 검증합니다.

---

## 3. 원문 근거 추적 · 격차 판정 · 도구 중립 추상화 매핑

> 모든 행의 출처 등급은 **1차 원문 텍스트 확인** 기준이며, 원문 표현을 그대로 복사하지 않고 도구 중립 운영 개념으로 재정립했습니다([ADR-0002](../decisions/0002-tool-neutrality-and-adapters.md), [ADR-0003](../decisions/0003-validated-scaling-and-frontier-calibration.md)).

| 원문 섹션 (1차 텍스트 근거) | 도구 중립 추상화 인사이트 | 기존 플레이북 대비 격차 판정 | 적용 조건 및 반례 (실패 모드) | 반영 계층 및 자산 |
| --- | --- | --- | --- | --- |
| *Intro*, *The engine and the motor*, *Slop also scales* | 생성 비용 하락 시 진짜 병목은 검증·의사결정·폐기이며, "무엇이 좋은가"의 검증 기준 없이 양산하면 저품질도 동일 속도로 확대됨 | **이미 반영됨** (원리 1 핵심 명제와 일치) | 자동 검증 수단이 부재한 상태에서 단순 생성량만 속도로 착각할 때 실패 | [docs/principles.md](../principles.md) (원리 1 유지) |
| *You're usually the limiting factor* | 사람과 모델 모두 과거 인간 작업 속도 기준의 보수적 추정치를 답습함. 단계 미세 지시 대신 목표·가드레일·종료조건·검증으로 위임 | **이미 반영됨** (원리 2·3, `task-contract.md`) | 목표가 모호하거나 고위험·비가역 변경에 가드레일 없이 큰 목표만 던질 때 실패 | [templates/task-contract.md](../../templates/task-contract.md), [docs/principles.md](../principles.md) |
| *The ladder (2x~100x)*, *What actually stops you*, *Earning each zero* | 위임 규모·병렬도는 자동 검증 역량에 비례해 확장해야 하며, 3대 운영 신호(**되돌림률 · 근거→결정 지연 시간 · 기준 미달 실험의 제때 폐기율**)로 품질 저하와 미배포 재고(inventory)를 통제. 되돌림률 상승 시 확장을 멈추고 검증부터 보강 | **기존 원리 보강 + 신규 격차** | 검증 체계 없이 규모를 키우거나, 완료된 변경이 심의 대기로 쌓여 만료(재고화)될 때 실패 | **Layer A**([templates/AGENTS.md](../../templates/AGENTS.md) `## 1` 압축 보강), **Layer C**([docs/principles.md](../principles.md), [docs/evolution-loop.md](../evolution-loop.md), [validated-scaling-audit](../../skills/validated-scaling-audit/SKILL.md)) |
| *Why not tomorrow?*, *Move the machines* | 과거 고비용 시절의 일정을 단순 압축하기 전에 **제약 3분류**(① 진짜 외부 제약: 즉시 착수 ② 과거 관성 절차: 생략 검증 ③ 누락된 자동 검증: 선행 구축)로 구계획 자체를 재검토 | **신규 격차** | 압축 추정치를 대외 약속(commitment)으로 오용하거나 보안·규제 같은 진짜 제약을 무시할 때 실패 | **Layer C**([docs/principles.md](../principles.md) 원리 5, [templates/task-contract.md](../../templates/task-contract.md), [validated-scaling-audit](../../skills/validated-scaling-audit/SKILL.md)) |
| *Product ambition 1: Clear out your agreed-upon backlog* | 백로그를 우선순위뿐 아니라 **위험도 × 검증 가능성** 축으로 분류해 저위험·고검증 반복 항목은 자동 검증 루틴에 맡기고 인간 판단은 소수 고위험 항목에 집중 | **기존 원리 보강** | 스펙이 모호하거나 상호 충돌하는 요구사항을 검증 없이 일괄 처리해 리뷰 병목을 유발할 때 실패 | **Layer C**([docs/principles.md](../principles.md) 원리 1, [validated-scaling-audit](../../skills/validated-scaling-audit/SKILL.md)) |
| *Product ambition 2: Experiment 20 times, don't argue once* | 구현 비용이 회의 비용보다 낮을 때 추측 논쟁 대신 격리 프로토타입을 만들고, 저비용 필터→고비용 테스트 순의 **단계적 검증 깔때기**(내부 사용→소수 사용자 확인→소규모 코호트→본 실험)로 압축 | **기존 원리 보강** | 트래픽·표본이 부족한데 바로 대규모 A/B 테스트를 시도하거나 프로토타입을 프로덕션 코드와 격리하지 않을 때 실패 | **Layer C**([docs/principles.md](../principles.md) 원리 5, [validated-scaling-audit](../../skills/validated-scaling-audit/SKILL.md)) |
| *Product ambition 3: Build what you don't know* | **학습용 구현 vs. 유지보수용 구현 분리**: 생성은 싸도 유지보수·약속은 비싸므로 실험 전 **유지 기준(지표·기한), 기본 폐기 기한(Default Kill Date), 폭발 반경 격리(플래그·코호트·실험 라벨)**를 고정 | **신규 격차** | 사전 폐기 기한과 격리 없이 실험 기능을 상시 지원 범위에 편입해 기술·운영 부채가 누적될 때 실패 | **Layer C**([docs/principles.md](../principles.md) 원리 5, [templates/task-contract.md](../../templates/task-contract.md), [validated-scaling-audit](../../skills/validated-scaling-audit/SKILL.md)) |
| *Keep an impossible list* | **실패 경계 기록 및 세대별 재검증(Capability Frontier Log)**: 실패한 위임 과업의 5항목(과업·입력·목표·컨텍스트·실패한 검증·원인 분류)을 기록하고 모델·검증 개선 시 재실행해 과소 추정을 실증 교정 | **신규 격차** | 실패 원인을 진단하지 않고 무조건 모델 한계로 단정하거나, 토큰 예산 상한 없이 전 항목을 반복 재실행할 때 실패 | **Layer C**([docs/principles.md](../principles.md) 원리 4, [docs/evolution-loop.md](../evolution-loop.md), [templates/task-contract.md](../../templates/task-contract.md), [validated-scaling-audit](../../skills/validated-scaling-audit/SKILL.md)) |
| *Product ambition 4: The next product, the next business* | 신규 사업·자사 대체 스타트업 프로토타이핑 등 경영·사업 전략 영역 | **기각 (범위 외)** | 유통·신뢰·영업·지원 등 코딩 에이전트 운영 플레이북의 통제 경계 밖 요인이 지배적 | 배치하지 않음 (기각) |
| 공장 전동기·인쇄술·엠파이어 스테이트 빌딩 등 역사 비유 | 설득용 에세이 수사 | **기각** | 비유가 구체적 실행 조건·실패 모드를 가릴 수 있음 | 출처 맥락에만 남기고 핵심 자산 배제 |
