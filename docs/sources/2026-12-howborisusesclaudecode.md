# 외부 참고 출처 기록 — `howborisusesclaudecode.com` (2026-12)

> 이 문서는 `agent-operating-playbook` v0.1.0의 5대 원리와 3계층 배치 모델을 추상화할 때 참고한 외부 2차 자료의 **출처 메타데이터, 수집 시점, 해석 한계**를 투명하게 기록합니다.
> **원문 비복제 원칙**: 본 저장소는 외부 사이트의 원문 문구·팁 목록을 복제하거나 재배포하지 않습니다.

---

## 1. 출처 메타데이터 (Provenance Metadata)

| 항목 | 내용 |
| --- | --- |
| **출처 URL** | `https://howborisusesclaudecode.com/` |
| **수집·열람 시점** | `2026-12-03` |
| **크롤링·접근 정책 확인** | `robots.txt` (`Allow: /`) 준수 |
| **자료 성격** | Anthropic 비공식 커뮤니티 큐레이션(`@CarolinaCherry`) — 2차 아카이브 |
| **수록 범위 요약** | Boris Cherny(`@bcherny`)뿐 아니라 Claude Code 팀원(`@trq212`, `@_catwu`, `@sidbid`, `@noahzweben` 등)의 2026년 1월~9월 공개 기록(25개 Part · 142개 팁 + 4개 하위 페이지 `/claudeonomics`, `/recap`, `/dreaming`, `/origins`)을 종합한 비공식 큐레이션 |

---

## 2. 2차 큐레이션 한계 및 해석 유의사항

1. **비공식 2차 편집물**: 원저자(Anthropic 또는 개별 팀원)가 직접 관리하는 공식 문서가 아니라 커뮤니티 큐레이터가 소셜 포스트·인터뷰 등을 재구성한 2차 아카이브입니다. 발췌 과정에서 원문 맥락이 축약되거나 후속 정정이 지연될 수 있습니다.
2. **단일 생태계 편향**: 특정 제품(Claude Code)과 특정 조직의 개발 워크플로우 경험이 강하게 반영되어 있으므로, 도구 특화 기능(단축키, 슬래시 명령, 전용 설정 파일)을 그대로 보편 규범으로 일반화해서는 안 됩니다.
3. **시점 유의사항 (Temporal Drift)**:
   - 2026년 1월~9월 사이의 기록 자체에서도 **모델 세대 교체에 따라 과거 관행(예: Plan Mode 필수화, 방대한 상시 시스템 프롬프트 유지)이 스스로 폐기·축소되는 진화 흐름**이 뚜렷하게 관찰됩니다.
   - 따라서 개별 시점의 정적 팁을 그대로 암기·복사하는 방식은 수명이 짧으며, **구조적 운영 원리와 주기적 가지치기 메커니즘**만 추상화해 채택해야 합니다.

---

## 3. 원문 비복제 및 도구 중립 추상화 매핑

본 저장소는 위 출처의 개별 팁을 복제하지 않고, 도구 중립적으로 재정립한 독자적 원리와 실행 자산으로 반영했습니다([ADR-0002](../decisions/0002-tool-neutrality-and-adapters.md)).

| 추상화된 핵심 테마 | 본 저장소 반영 문서 |
| --- | --- |
| 독립 검증 설계 · 작성/검증 분리 · 검증 단위 모듈화 | [docs/principles.md](../principles.md) (원리 1), [templates/AGENTS.md](../../templates/AGENTS.md) (`## 1`) |
| 격리 워크스페이스 · 유계 루프 · 결정론적 안전 경계 | [docs/principles.md](../principles.md) (원리 2), [templates/task-contract.md](../../templates/task-contract.md) |
| 컨텍스트 희소성 · 최소 상시 기준 · 점진적 로딩 · 가지치기 | [docs/principles.md](../principles.md) (원리 3), [docs/placement-model.md](../placement-model.md), [ADR-0001](../decisions/0001-keep-agents-md-minimal.md) |
| 1회성 교정 탈피 · 인프라 복리화 · 진화 루프 | [docs/principles.md](../principles.md) (원리 4), [docs/evolution-loop.md](../evolution-loop.md) |
| 미지 정렬 우선 · 저비용 초안/고연산 검증 배분 · 결정 중심 보고 | [docs/principles.md](../principles.md) (원리 5), [templates/AGENTS.md](../../templates/AGENTS.md) (`## 5`) |
