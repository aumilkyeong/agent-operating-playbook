# 외부 참고 출처 기록 — Felix Rieseberg `"Be More Ambitious"` (2026-12)

> 이 문서는 `agent-operating-playbook` v1.0.0 백지 재설계 시 참고한 외부 1차 키노트 및 선행 에세이의 **출처 메타데이터, 수집·검증 범위, 무대 사실 오기 감사, 교차 차분, 편향·반례, 기각 및 추상화 추적표**를 투명하게 기록합니다.
> **원문 비복제 원칙**: 본 저장소는 강연 자막·슬라이드·에세이 원문을 복제하거나 번역 재배포하지 않습니다.

---

## 1. 출처 메타데이터 및 검증 범위 (Provenance Metadata)

| 항목 | 1차 검증 내용 |
| --- | --- |
| **1차 키노트 URL** | `https://www.youtube.com/watch?v=ig6qrUzLd1c` (Slush 2026, 헬싱키) |
| **발표자 / 공식 제목** | Felix Rieseberg (Anthropic 엔지니어링 리드 · `Claude.ai · Cowork · Claude Code Desktop`) / `“Be More Ambitious"` |
| **게시일 / 실측 길이** | `2026-11-25` / **28분 26초** (공식 9개 챕터; 일부 2차 색인의 `8:26` 표기는 오류) |
| **선행 1차 에세이** | `felixrieseberg.com` (`2026-10-13` 공개, 약 2,242단어) |
| **수집·교차 감사 시점** | `2026-12-13` |
| **검증 범위 및 한계** | 키노트 메타데이터·9개 챕터·영어 자동 자막(ASR)·키프레임 시각 슬라이드 판독·오디오 의심 구간 청취·선행 에세이 원문 대조 및 외부 1차 기록 팩트체크를 거친 독립 인사이트 분석 결과를 참조함. 단, 공식 수동 자막 부재 및 슬라이드 초 단위 중간 애니메이션 미전수 확인 제약이 있음. |

---

## 2. 무대 사실 오기 · 교차 차분 · 4대 렌즈 편향 감사

### 2.1 무대 발화에서 확인된 사실 오기·과장 4건 (핵심 자산 유입 차단)
1. **야코비안 추측(Jacobian conjecture) 반증 차원 오기**: 무대에서 `"two dimensions or more"`로 발화했으나, 2026년 7월 Levent Alpöge의 실제 반증은 **$n \ge 3$ 차원**이며 2차원은 여전히 미해결.
2. **Claude Code 공개월 및 SWE-bench 수치 오기**: 무대에서 `"January"`, `"~30% → ~67%"`로 회고했으나, 공식 발표 기록은 **2025-02-24** 공개이며 SWE-bench Verified 점수는 Sonnet 3.5 `33.4% / 49.0%` → Sonnet 3.7 `62.3% / 70.3%`.
3. **NASA TESS 외계행성 사례 압축 과장**: 단일 프롬프트 확정 발견처럼 축약했으나, 실제로는 PM Pavel Rabtsevich가 약 2주간 Claude Code와 Codex를 병행해 126,000+ 별 광도곡선을 분석한 **미확정 후보(`TOI-7930.01/.02`)** 단계(선행 에세이에는 `"may have helped discover"` 유보 존재).
4. **동기부여 일화 과장**: George Dantzig의 1939년 현대 통계학 미해결 문제 2건을 `"100 years"` 난제로 과장하고, 2026년 4월 공식 2시간 마라톤 돌파(2명)를 `"so many people"`로 부풀림.

### 2.2 선행 에세이 ↔ 키노트 교차 차분 핵심
- **에세이에는 있으나 키노트에서 생략·약화된 프로토콜**: ① Altitude의 창작 영역 한계 및 기존 프로세스 대체 시 **과거 이력 백테스트 + 1분기 병행(Shadow Run)**, ② Depth **4단계 원문 메타프롬프트**, ③ 통념 검증의 **`adversarially check` + 미관측 표본(`out-of-sample`) 검증**(키노트에서는 아첨 편향에 취약한 `"prove these beliefs"`로 약화), ④ Outside Judge의 **시간 유보(`2026년 10월 현재 필수`) 및 직접 호출 즉시 피드백**, ⑤ Range의 **멀티에이전트 결합 및 반(反)역할극 규칙**, ⑥ 전 축 공통 실행 환경(**소프트웨어 설치 가능 컴퓨터 + MCP 커넥터(플레이북 중립 표기: 표준 도구 커넥터)**).
- **키노트 순증 신호**: Chapter 8(`Building for future potential`)의 **`"Build what gets better when the model does"`** 제품 아키텍처 기준, 특화 수학 하네스(2024)→범용 모델 흡수(2025) 타임라인, 분석 역할극의 교차 도메인 성능 저하 관찰(`"mixed data"` 유보 동반).

### 2.3 4대 렌즈 편향 및 구조적 맹점
1. **벤더·고예산 연산 편향**: 최상위 모델 토큰 단가가 2배인 벤더 임원 관점과 사실상 제약 없는 사내 연산 환경의 전제가 깔려 있어, 전 과업 다학제·극단 반복 적용 시 일반 팀의 ROI가 역전됨.
2. **보안·권한·비가역 운영 공백**: 접근권 확대 시 급증하는 프롬프트 인젝션·권한 상승·컨텍스트 오염·비용 폭주 및 결제·의료·법률·인사·고객 커뮤니케이션 등 비가역 영역의 안전 경계가 강연에서 빠져 있음.
3. **생존자 편향 및 조기 진입 리스크**: 모델 제공사가 범용 작업 인터페이스를 직접 장악하는 가운데, 비(非)연구소 스타트업의 조기 진입 런웨이 리스크와 도메인 해자 요건이 생략됨.
4. **정량 대조 부족 및 유지보수 침묵**: 역할극 저하·통념 반증·100ms 목표가 일화 중심이며, 생성 비용 하락과 무관하게 유지되는 유지보수·지원 부채에 대한 통제가 부재함.

---

## 3. 도구 중립 추상화 · 격차 판정 · 명시적 기각 추적표

> 모든 인사이트는 벤더·인물·사례 고유명사를 제거하고 도구 중립 운영 규범으로 재정립했습니다([ADR-0002](../decisions/0002-tool-neutrality-and-adapters.md), [ADR-0005](../decisions/0005-v1-universal-ambition-architecture.md), [ADR-0006](../decisions/0006-empirical-pilot-and-elasticity-governance.md)).

| 출처 항목 | 도구 중립 추상화 인사이트 | 적용 조건 및 반례(실패 모드) | v1.0.0 반영 계층 및 자산 |
| --- | --- | --- | --- |
| `I-01` 톱니형 전선 & 보정 지체 | 특화→범용 흡수 가속에 따른 **Calibration Lag** 극복을 위한 Impossible List 분기 재실행 | 톱니형 **골짜기**(주관·실시간 조직 맥락·법/윤리 책임) 비외삽, 예산 상한 준수 | **원리 6**, [evolution-loop.md](../evolution-loop.md), [capability-frontier.md](../../templates/capability-frontier.md), [tailwind-frontier-audit](../../skills/tailwind-frontier-audit/SKILL.md) |
| `I-02` Altitude & Access + Shadow Run | 1단계 위 Outcome + 원시 자료·실행·관측·롤백 접근권(Layer B1) 선행 배선 + 백테스트·1주기 Shadow Run | 창작·과잉 추상화·고위험 저검증 영역 제외; 최소권한 샌드박스·승인 게이트 필수 | **원리 1**, **Layer B1**, [AGENTS.md](../../templates/AGENTS.md), [task-contract.md](../../templates/task-contract.md), [altitude-access-upgrade](../../skills/altitude-access-upgrade/SKILL.md) |
| `I-03` 반역할극 & 4단계 방법론 선추출 | Layer A는 원시 자료·실제 도구 불변식만 유지; 분석 역할극 배제(`mixed data` 유보, 문체 예외) + 4단계 선추출은 Layer C Pilot 격리 | 실행 도구 부재 시 추측 환각; 단순 과업 과잉 엔지니어링; Pilot A 실증 전 Layer A 승격 금지 | **원리 3**, [AGENTS.md](../../templates/AGENTS.md)(Tailwind만), [depth-inquiry-protocol](../../skills/depth-inquiry-protocol/SKILL.md)(Pilot · Headwind 태그) |
| `I-04` 구전 통념 적대적 반증 & Out-of-Sample | `"증명"` 대신 원시 데이터 기반 **적대적 반증(`adversarially check`)** + 미관측 보류 표본 교차 확인 | 아첨 편향·다중 비교(p-hacking)·상관→인과 오인 차단 | **원리 3**, [AGENTS.md](../../templates/AGENTS.md), [depth-inquiry-protocol](../../skills/depth-inquiry-protocol/SKILL.md) |
| `I-05` Outside Judge & 도전 목표(Stretch) | 동일 세션 자기채점 금지(영구 불변식 승격) + 직접 호출 불변 계측기; 도전 목표는 **최상위 모델+불변 E2E/회귀+비용 상한+폐기 기한** 4조건 결합 | 단일 수치 굿하트·보상 해킹·환각·비용 폭주 차단 | **원리 2·3·4**, [AGENTS.md](../../templates/AGENTS.md), [bounded-experiment-ratchet](../../skills/bounded-experiment-ratchet/SKILL.md)(모드 B) |
| `I-06` Range: 명사→동사 & 다학제 격리 | 산출물 명사→행동 동사 치환 + 보완≤2·적대 1 학문의 **말투 아닌 구체 기법** 격리 병렬 실행 + 결함 제거 diff 계측 | 역할극 변질·컨텍스트 비대화·합의 마비·단순 과업 비용 낭비 방지 | **원리 4**, [range-verb-crew](../../skills/range-verb-crew/SKILL.md)(Pilot · Headwind 태그) |
| `I-07` Tailwind 아키텍처 & Elasticity | Headwind 래퍼 장기 투자 중단, Tailwind 투자 + 하네스 무수정 **Model-Upgrade Elasticity** 실측 + 조기 진입·도메인 해자 점검 | 조기 진입 런웨이 고갈·모델 제공사 범용 UI 잠식 경계 | **원리 6**, [placement-model.md](../placement-model.md)(Step 0), [tailwind-frontier-audit](../../skills/tailwind-frontier-audit/SKILL.md), [capability-frontier.md](../../templates/capability-frontier.md) |
| `I-08` 사전 기각 탈피 & 저비용 격리 실험 | 가역적 도전 과제의 사전 기각 대신 타임박스·비용 상한·기본 폐기 기한 격리 실험 | Confabulation·비가역 변경·실험 재고의 운영 부채화 차단 | **원리 5**, [AGENTS.md](../../templates/AGENTS.md), [task-contract.md](../../templates/task-contract.md), [validated-scaling-audit](../../skills/validated-scaling-audit/SKILL.md) |
| Sec. 6 통제된 A/B 파일럿 | Pilot A(N=3~5, 블라인드 루브릭) & Pilot B(Elasticity + Shadow Run)의 `PASS/INCONCLUSIVE/FAIL` 단일 SSOT | 일화 기반 규칙 승격 방지 | [evolution-loop.md](../evolution-loop.md), [ADR-0006](../decisions/0006-empirical-pilot-and-elasticity-governance.md) |
| 무대 수사 · `"prove these beliefs"` · 사실 오기 4건 | `"불가능을 학습하지 않았다"`, Dantzig/마라톤/하이스트 비유, 확증형 프롬프트, 사실 오기 | RLHF 조기 포기 경향과 모순, 아첨 편향 유발, 사실성 훼손 | **명시적 기각** ([ADR-0005](../decisions/0005-v1-universal-ambition-architecture.md) · Gate 3 차단) |
