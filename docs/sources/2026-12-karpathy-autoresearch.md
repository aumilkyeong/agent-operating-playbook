# 외부 참고 출처 기록 — `karpathy/autoresearch` (2026-12)

> 이 문서는 `agent-operating-playbook`의 불변 평가 경계 분리, 유계 단조 실험 래칫, 롤백 독립 실험 원장, 출력 리다이렉션 컨텍스트 위생, 단순성 채택 기준을 추상화할 때 참고한 외부 1차 오픈소스 저장소의 **출처 메타데이터, 확보 범위, 편향·반례, 근거 추적표**를 투명하게 기록합니다.
> **역사 기준 안내**: 아래 표의 `원리 1~5` 번호는 작성 시점(`v0.3.0`) 기준이며, `v1.0.0` 6대 원리 체계로의 통합 승계 매핑은 [ADR-0005](../decisions/0005-v1-universal-ambition-architecture.md)를 참고하세요.
> **원문 비복제 원칙**: 본 저장소는 외부 저장소의 `program.md`·`README.md`·코드 블록을 복제하거나 번역 재배포하지 않으며, 모든 원문 텍스트는 분석 대상 데이터로만 취급했습니다.

---

## 1. 출처 메타데이터 (Provenance Metadata)

| 항목 | 내용 |
| --- | --- |
| **출처 URL** | `https://github.com/karpathy/autoresearch` |
| **저자 / 라이선스** | Andrej Karpathy (`@karpathy`) · MIT License (`README.md` 명시, 별도 `LICENSE` 파일 없음) |
| **분석 기준 커밋 (SHA)** | `228791fb499afffb54b46200aca536f79142f117` (`2026-03-25`) |
| **수집·열람 시점** | `2026-12-05` (로컬 정적 클론 열람, 외부 코드 미실행) |
| **자료 성격** | 저자 본인 작성 1차 공개 코드 저장소 (실행 가능 실험 하네스 + 자연어 운영 지침) |
| **확보 범위 및 제약** | 기준 커밋 추적 파일 10건 중 핵심 텍스트·코드 자산 7건(`README.md`, `program.md`, `prepare.py`, `train.py`, `pyproject.toml`, `analysis.ipynb`, `.gitignore`)을 **1차 직접 열람**함. 단, ① 나머지 3건 — 바이너리 티저 이미지(`progress.png`), 패키지 잠금 파일(`uv.lock`), 파이썬 버전 핀 파일(`.python-version`) — 은 분석 근거에서 제외했으며, ② GitHub Issues·PR 토론·파생 포크·링크된 소셜 포스트 및 기준 커밋(`2026-03-25`) 이후 변경 사항은 확인 대상에서 제외함. |

---

## 2. 해석 유의사항, 도메인 편향 및 반례(실패 모드)

1. **초협소 도메인 전제(단일 GPU · 단일 스칼라 · 완전 가역 로컬 루프)**: 이 저장소는 단일 NVIDIA GPU 위에서 5분 고정 예산으로 단일 스칼라 지표(`val_bpb`)만 최소화하고 외부 부작용 없이 `git reset`으로 되돌릴 수 있는 ML 사전학습 실험에 특화되어 있습니다. 다목적 요구사항, 외부 API·DB 상태 변경, 비가역 배포가 수반되는 범용 소프트웨어 엔지니어링에 그대로 이식하면 굿하트 법칙(지표 왜곡)과 운영 사고를 유발합니다.
2. **무제한 무중단 루프(`NEVER STOP`)와 전체 권한 해제의 위험성**: 원문 `program.md`는 사람 개시 후 수동 중단 전까지 무한 반복을 지시하고 `README.md`는 모든 권한 확인 해제를 안내합니다. 로컬 고정비 GPU 실험에서는 성립할 수 있으나, 범용 에이전트 환경에서는 API 토큰·비용 폭주, 프롬프트 인젝션 방어선 상실, 파괴적 변경 차단의 무력화로 직결되므로 본 플레이북의 **유계 루프·샌드박스·승인 경계 규범(원리 2)**과 충돌해 범용 채택을 기각합니다.
3. **산문 기반 불변 제약의 취약성**: 원문에서 `prepare.py` 수정 금지와 의존성 추가 금지는 `program.md`의 자연어 문장으로만 선언되며 파일시스템 권한·훅·CI로 강제되지 않습니다. 범용 운영에서는 평가 계측기 보호를 프롬프트 설득이 아닌 **Layer B(결정론적 인프라)**로 잠가야 합니다.
4. **고정 벽시계 예산의 이식성 한계**: 원문 `README.md` 스스로 지적하듯 고정 시간 예산은 동일 하드웨어 내 비교에는 유리하지만 이기종 환경 간 재현·비교 가능성을 떨어뜨립니다.
5. **단일 외부 저장소 근거의 실전 검증 필요성**: 본 출처에서 도출한 구조적 패턴은 상시 컨텍스트(`templates/AGENTS.md`, Layer A)를 늘리지 않고 Layer B·C에 파일럿 형태로 배치하며, [진화 루프](../evolution-loop.md)의 분기 가지치기 감사로 실전 효용을 지속 검증합니다([ADR-0004](../decisions/0004-bounded-experiment-ratchet-and-immutable-eval.md)).

---

## 3. 원문 근거 추적 · 격차 판정 · 도구 중립 추상화 매핑

> 모든 행의 출처 등급은 **1차 저장소 파일 직접 열람(`228791f`)** 기준이며, 원문 코드·문구를 복제하지 않고 도구·도메인 중립 운영 개념으로 재정립했습니다([ADR-0002](../decisions/0002-tool-neutrality-and-adapters.md), [ADR-0004](../decisions/0004-bounded-experiment-ratchet-and-immutable-eval.md)).

| 원문 파일 · 근거 위치 | 도구 중립 추상화 인사이트 | `v0.2.0` 대비 격차 판정 | 적용 조건 및 반례 (실패 모드) | 반영 계층 및 자산 |
| --- | --- | --- | --- | --- |
| `README.md` (How it works, Design choices), `program.md` (CAN/CANNOT), `prepare.py` (Constants, `evaluate_bpb`), `pyproject.toml` | **불변 평가 계측기와 최소 가변 표면의 명시적 분리**: 평가 함수·고정 검증 데이터·예산 상수·의존성 경계를 불변 영역으로 잠그고 에이전트 편집 범위를 최소 가변 표면으로 한정해 보상 해킹(평가 약화)과 Diff 폭발을 차단 | **신규 격차** | **적용**: 평가 기준이 안정적인 최적화·벤치마크·회귀 수렴 과업.<br>**반례**: 구현과 테스트가 함께 진화하는 일반 기능 개발에서 테스트 전면 동결은 장애를 유발(핵심 계약·회귀 테스트만 잠그고 신규 테스트 경로를 분리해야 함). 산문 금지 선언만 두면 우회 가능하므로 Layer B 강제 필요 | **Layer B** (불변 평가·계약 파일 변경 감지/차단 훅·CI), **Layer C** (`skills/autonomous-experiment-loop/SKILL.md`(v1.0.0: [bounded-experiment-ratchet](../../skills/bounded-experiment-ratchet/SKILL.md)), [task-contract.md](../../templates/task-contract.md), [principles.md](../principles.md) 원리 1) |
| `program.md` (Logging results, The experiment loop), `.gitignore` (`results.tsv`), `analysis.ipynb` | **단조 개선 래칫과 롤백 독립 실험 원장**: 검증된 개선만 브랜치 선단에 유지하고 미달·크래시 시 즉시 롤백하되, 가설·지표·상태(`keep`/`discard`/`crash`)는 VCS 롤백에 지워지지 않는 경량 append-only 원장에 보존해 막다른 길 재탐색을 막고 채택률·누적 기여도를 사후 관측 | **신규 격차** | **적용**: 완전 가역 로컬 코드·격리 브랜치에서 객관적 비교 지표가 있을 때.<br>**반례**: DB 마이그레이션·외부 API 쓰기·배포 등 비가역 부작용에는 단순 롤백 불가. 단일 스칼라 지표가 없는 다목적 제품 개발에서는 굿하트 법칙과 국소 최적 함정에 빠짐. 원장 비대화 시 요약·상한 필요 | **Layer C** (`skills/autonomous-experiment-loop/SKILL.md`(v1.0.0: [bounded-experiment-ratchet](../../skills/bounded-experiment-ratchet/SKILL.md)), [principles.md](../principles.md) 원리 2·3, [placement-model.md](../placement-model.md)) |
| `program.md` (Output format, Experiment loop `run.log` 리다이렉션·`grep`·`tail -n 50`) | **출력 리다이렉션과 구조화 요약 추출**: 장문 실행·빌드·테스트 로그는 파일로 리다이렉션해 컨텍스트 오염을 차단하고, 기계 파싱 가능한 고정 요약 키만 추출하며, 크래시 시에만 경계 제한 로그 꼬리(tail)를 열람 | **기존 원리 보강** | **적용**: 반복 출력이 긴 테스트·벤치마크·빌드·배치 실행.<br>**반례**: 요약 숫자만 보고 경고·부수 회귀를 놓치는 침묵 실패 위험; 초기화 단계 실패는 로그 상단에 원인이 있어 tail만 보면 오진할 수 있음 | **Layer B** (검증 스크립트의 기계 파싱 요약 출력 규격), **Layer C** ([principles.md](../principles.md) 원리 3, `skills/autonomous-experiment-loop/SKILL.md`(v1.0.0: [bounded-experiment-ratchet](../../skills/bounded-experiment-ratchet/SKILL.md))) |
| `program.md` (Simplicity criterion) | **단순성 기준 (복잡도 대비 개선 채택 게이트)**: 미세 지표 이득에 과도한 복잡도를 추가하는 변경은 기각하고, 동등 이상 성능에서 코드·규칙을 삭제·단순화하는 변경("단순화 승리")을 적극 채택 | **기존 원리 보강** | **적용**: 반복 최적화·리팩토링에서 지표와 유지보수성이 충돌할 때.<br>**반례**: 주관적 단순화 판단으로 필수 에러 처리·보안 가드·엣지케이스 방어를 삭제할 위험 → 불변 회귀·속성 테스트 통과를 필수 선행 조건으로 고정해야 함 | **Layer C** ([principles.md](../principles.md) 원리 3, [task-contract.md](../../templates/task-contract.md), `skills/autonomous-experiment-loop/SKILL.md`(v1.0.0: [bounded-experiment-ratchet](../../skills/bounded-experiment-ratchet/SKILL.md))) |
| `README.md` (Fixed time budget), `prepare.py` (`TIME_BUDGET`), `train.py` (워밍업 제외·NaN/발산 조기 중단), `program.md` (Timeout, Crashes) | **반복당 고정 예산 정규화 · 조기 실패 · 크래시 2분류**: 반복마다 동일 시간·자원 예산을 고정(워밍업 제외)해 공정 비교하고, 명백한 발산·오류는 즉시 중단(fast-fail)하며, 하드 타임아웃(예: 예산 2배)과 크래시 2분류(단순 오류는 유계 재시도 vs. 근본 실패는 즉시 폐기)로 낭비를 차단 | **기존 원리 보강** | **적용**: 동일 실행 환경에서 다수 대안을 비교하는 반복 탐색.<br>**반례**: 고정 시간 예산은 이기종 환경·공유 클러스터 노이즈에서 비교 공정성을 잃음. 모호한 재시도 허용("a few attempts")은 무한 디버깅을 부르므로 명시적 숫자 상한(예: 2회)이 필수 | **Layer B** (하드 타임아웃·조기 실패 게이트), **Layer C** (`skills/autonomous-experiment-loop/SKILL.md`(v1.0.0: [bounded-experiment-ratchet](../../skills/bounded-experiment-ratchet/SKILL.md)), [task-contract.md](../../templates/task-contract.md), [principles.md](../principles.md) 원리 2) |
| `program.md` (Setup 1~6, The first run) | **사전 점검(Pre-Flight) 및 무변경 기준선 선측정**: 자율 루프 진입 전 격리 브랜치 합의·선행 데이터 확인·사람 개시 승인을 거치고, 첫 실행은 반드시 수정 없는 기준선(Baseline) 계측으로 고정 | **기존 원리 보강** | **적용**: 정량 비교·성능 개선·반복 실험 루프.<br>**반례**: 단순 단일 버그·오탈자 수정에 전용 브랜치 합의와 기준선 계측을 강제하면 비례성(원리 3) 위배 | **Layer C** (`skills/autonomous-experiment-loop/SKILL.md`(v1.0.0: [bounded-experiment-ratchet](../../skills/bounded-experiment-ratchet/SKILL.md)), [principles.md](../principles.md) 원리 1·2) |
| `README.md` (`program.md`를 반복 개선하는 경량 스킬/운영 코드로 취급) | **1회성 산출물이 아닌 운영 지침·루프 규약을 반복 개선하는 인프라 복리화** | **이미 반영됨** (원리 4 및 `skills/` 구조와 일치) | 운영 지침을 가지치기 없이 비대화하면 컨텍스트 오염(원리 3) 유발 | [docs/principles.md](../principles.md) (원리 4 유지) |
| `program.md` (`LOOP FOREVER`, `NEVER STOP`), `README.md` (`disable all permissions`) | **무제한 무중단 실행 및 전체 권한 해제** | **기각 (기존 원리 2와 충돌 — 유계 루프·샌드박스 규범 유지)** | 로컬 고정비·외부 부작용 0·단일 스칼라·완전 가역 조건을 벗어나면 API 비용 폭주, 프롬프트 인젝션·파괴적 명령 방어선 상실, 잘못된 방향 대량 산출 유발. 조기 종료 방지는 반드시 총 반복·시간·비용·동일 실패 상한(유계 루프)과 결정론적 안전 경계 안에서만 허용 | 배치하지 않음 (기각 · 반례로 명시) |
| `prepare.py`, `train.py`, `pyproject.toml`, `README.md` (단일 NVIDIA GPU, `val_bpb`, BPE, FlashAttention3, Muon+AdamW, 포크 목록, 서두 SF 문구) | **ML 사전학습·하드웨어 특수 구현 및 서사적 수사** | **기각 (범위 외·도메인 특수)** | 범용 소프트웨어 엔지니어링에 직접 전이 불가하며 도구·도메인 중립성([ADR-0002](../decisions/0002-tool-neutrality-and-adapters.md))에 위배 | 배치하지 않음 (출처 맥락에만 유지) |
