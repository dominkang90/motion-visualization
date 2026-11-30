<p align="center">
  <img src="docs/hero.svg" alt="모션시각화: 문서 → content.json → 움직이는 매거진 HTML → 자동 점검" width="100%">
</p>

<p align="center">
  <b>문서 한 편을 움직이는 매거진으로.</b><br>
  AI는 내용만 짧게 정리하고, 디자인·모션·점검은 스킬이 맡습니다.
</p>

<p align="center">
  <img alt="Claude Code" src="https://img.shields.io/badge/Claude_Code-지원-D97757">
  <img alt="Claude 앱" src="https://img.shields.io/badge/Claude_웹·데스크톱-ZIP_업로드-D97757">
  <img alt="ChatGPT" src="https://img.shields.io/badge/ChatGPT-업로드-10A37F">
  <img alt="Codex" src="https://img.shields.io/badge/Codex-지원-10A37F">
  <img alt="Python" src="https://img.shields.io/badge/필요한_것-Python_3_표준만-3776AB">
</p>

---

## v0.4.0에서 달라진 것

**지휘자 + 엔진 구조.** 설명 영상의 디자인을 정해진 틀에 내용만 갈아 끼우지 않고, 입력마다 새로 짭니다. 대본·움직임·디자인·구도·도식은 함께 쓰는 스킬이 있으면 불러 쓰고, 없으면 기본값으로 진행합니다.

| 무엇 | 설명 |
|---|---|
| 입구 질문 한 벌 | 유튜브 링크·주제 한 줄·문서를 자동으로 구분하고, 용도·상업 이용·조사처·목적·형식·MP4 여부를 번호 질문으로 한 번에 묻습니다(`references/intake.md`) |
| 자유 디자인 엔진 | `design.html`(CSS + 장면)만 쓰면 `stage_build.py`가 재생·자막·넘기기·카메라 확대·녹화를 붙입니다(`assets/stage.js`, `references/stage-format.md`) |
| 지휘 문서 | 단계마다 어느 스킬의 어느 파일을 읽는지, 규칙이 부딪히면 무엇이 이기는지, 스킬이 없을 때 기본값(`references/orchestration.md`) |
| 화면 방향표 | 방향 8가지와 영상 한 장면 규칙(`references/art-direction.md`) |
| 점검 추가 | `check.py`가 글자끼리 겹침, 상자·화면 밖 넘침, 9:16 자막 위험영역(아래 320px), 목표 길이 초과를 경고하고 비트별 큰 캡처(`beats/NN.jpg`)를 저장. `stage_build.py`는 마지막 출처 장면이 없으면 경고 |
| 설명 영상 점수표 | 자동 재생 영상에 맞게 '상호작용' 대신 '흐름·움직임'(`references/quality-gate.md`) |
| 프레임 모아보기 | `scripts/sheet.py`로 영상 프레임을 한 장에 |
| 자체 시험 | 일부러 틀린 자유 디자인 파일로 경고가 나는지까지 확인(PASS 25 / FAIL 0) |

<p align="center"><img src="docs/stage-example.png" alt="자유 디자인 예시: 다크 테크 방향의 AI 에이전트 설명 영상, 모든 비트 모아보기" width="100%"></p>

> 예시는 `examples/stage/dark-tech-agents.html`(유튜브 영상 내용을 다시 설명한 것, 원본 화면은 쓰지 않음, 마지막 장면에 출처). 엔진 문법 참고용입니다.

## v0.3.0에서 달라진 것

[Visual Intelligence v8](https://github.com/dominkang90/visual-intelligence-v8)의 품질 기준을 적용했습니다.

| 무엇 | 설명 |
|---|---|
| 눌러서 고르기 | `decide`의 예/아니오를 누르면 지나온 길과 답만 남고 나머지는 흐려짐. 처음에는 모두 보여 MP4·인쇄에도 내용이 남음 |
| 확인·추정·예시 표시 | 본문 그 자리에 `미확인`·`추정`·`예시` |
| 휴대폰 접근성 점검 | `check.py`가 누름 영역 24px, 글자 12px, 명암 대비 4.5:1, 키보드 접근을 확인(설명 영상은 모든 비트) |
| 대비 개선 | 강조색 글자는 더 진한 글자용 색, 흐린 글자·상태색 조정, 진행 점 누름 영역 24px |
| 설명 영상 색 고정 | `meta.sides`면 비교 카드도 왼쪽 청록·오른쪽 강조색 |
| 품질 점수·피드백 | `references/quality-gate.md`: 100점 점수표(시험 안 한 항목 만점 금지), 피드백 5단계 |
| 자체 시험 | `python scripts/selftest.py --browser` → PASS / FAIL / NOT RUN (`tests/TESTS.md`) |
| 초보자 예제 정리 | 장면 넘침을 없애려고 14 → 23섹션으로 나눔(사실은 그대로) |

## v0.2.0에서 달라진 것

| 무엇 | 설명 |
|---|---|
| 넘겨 보기(기본) | 한 섹션 = 한 장면. 버튼·← → 키·스와이프로 넘김. 주소 뒤 `?mode=scroll`이면 긴 페이지 |
| 설명 영상 | 16:9 PPT판·9:16 숏폼판 자동 재생 HTML(`references/explainer-format.md`). `record.py`로 무음 MP4 |
| 인지부하 점검 | `build.py`가 같은 말 반복, 단위 섞인 결론 숫자, 한 칸에 두 대상, 장면마다 뒤집히는 색, 마지막 장에만 있는 미확인, 너무 많은 장면을 경고(`references/cognitive-load.md`) |
| 새 블록 | `decide`(질문 2~4개로 고르기), `compare`(왼쪽·오른쪽과 색을 고정한 2열 비교표), 본문 `미확인` 표시 |
| 휴대폰 잘림 점검 | `check.py`가 390px에서 장면 오른쪽이 잘리는지 확인 |
| 시작 전 질문 | 형식·영상 파일 두 가지만 묻고, 고른 것만 만든다 |

> 아래 그림·수치는 v0.1.0(스크롤 페이지) 때 것입니다. 스킬 안내 예제(`examples/skill-guide.json`)에는 노트북 화면 장면 넘침이 아직 남아 있습니다.

## 한눈에

| | 손으로 만들 때 | 모션시각화로 만들 때 |
|---|---|---|
| AI가 쓰는 것 | 페이지 전체(디자인·동작 코드 포함) | **`content.json` 하나** |
| 디자인 | 매번 새로 | 뼈대는 재사용, **옷(테마) 4벌** 중 선택 |
| 확인 | 화면 캡처를 여러 번 | **`check.py` 한 번** + 대표 캡처 2장 |
| 수준 | 한 가지 | **전문가판 / 초보자판** |

<p align="center"><img src="docs/compare.svg" alt="같은 초보자판 페이지: 손으로 37,940자, 스킬로 16,191자" width="760"></p>

> 위 수치는 실제 측정한 **글자 수**입니다. 토큰 수와 금액은 측정하지 않았습니다.

---

## 어떻게 움직이나요

```mermaid
flowchart LR
    A[원본 문서] --> B{수준}
    B -->|전문가판| C[content.json]
    B -->|초보자판| C2[content.json<br>쉬운 말 · 낱말 사전]
    L[(로고·사진<br>공식 자료)] --> C & C2
    C & C2 --> D[build.py<br>뼈대 + 옷 + 이미지]
    D --> E[매거진 HTML 한 파일]
    E --> F[check.py<br>1280px · 390px]
    F -->|통과| G[보고: 확인한 것 / 못 한 것 / 출처]
    F -->|실패| C
```

| 단계 | 누가 | 하는 일 |
|:-:|---|---|
| 1 | AI | 원본에서 결론·단계·주의점·확인한 것과 못 한 것을 뽑음 |
| 2 | 사용자 | 전문가판 / 초보자판 / 둘 다 (말하지 않으면 전문가판) |
| 3 | AI | 공식 홍보 자료에서 로고·사진, 출처 기록 |
| 4 | AI | 옷 고르기: `paper` · `calm` · `warm` · `night` |
| 5 | AI | **content.json 작성** |
| 6 | 자동 | `build.py`가 HTML 한 파일로 조립 |
| 7 | 자동 | `check.py`가 열어서 눌러 보고 캡처 |
| 8 | AI | 결과 보고 |

---

## 옷 4벌

같은 내용, 다른 옷입니다. `--theme`으로 바꾸고, `--accent "#2F6FEB"`로 강조색만 바꿀 수도 있습니다.

<p align="center"><img src="docs/themes.png" alt="paper, calm, warm, night 네 가지 옷" width="100%"></p>

## 이렇게 나옵니다

<table>
<tr>
<td width="68%"><img src="docs/example-guide.png" alt="컴퓨터 화면 예시"></td>
<td width="32%"><img src="docs/mobile.png" alt="휴대폰 화면 예시"></td>
</tr>
<tr>
<td align="center">컴퓨터 (calm)</td>
<td align="center">휴대폰 390px</td>
</tr>
</table>

움직이는 것들: 스크롤하면 떠오르는 섹션, 올라가는 숫자, 흐르는 점선, 눌러 보는 구조도, 단계별 "자세히" 팝업, 복사 버튼, 진행률이 차오르는 체크리스트. 움직임을 줄이는 설정(`prefers-reduced-motion`)을 켜 둔 사람에게는 멈춘 화면으로 보입니다.

---

## 설치

| 쓰는 곳 | 방법 |
|---|---|
| **Claude Code** | `motion-visualization/` 폴더를 `~/.claude/skills/`에 복사 (프로젝트용은 `.claude/skills/`) |
| **Claude 웹·데스크톱** | [릴리스](https://github.com/dominkang90/motion-visualization/releases/latest)에서 `motion-visualization.zip`을 받아 → Customize → Skills → + → Create skill → Upload a skill. 설정에서 코드 실행이 켜져 있어야 합니다 |
| **ChatGPT** | Skills → Create → Upload from your computer |
| **Codex** | `~/.agents/skills/`에 복사, 또는 `$skill-installer https://github.com/dominkang90/motion-visualization/tree/main/motion-visualization` |

```bash
# Claude Code 예시
git clone https://github.com/dominkang90/motion-visualization.git
cp -r motion-visualization/motion-visualization ~/.claude/skills/
```

공식 안내: [Claude Code Skills](https://code.claude.com/docs/en/skills) · [Skills in ChatGPT](https://help.openai.com/en/articles/20001066-skills-in-chatgpt) · [Codex skills](https://developers.openai.com/codex/skills/create-skill)

## 사용

AI에게 원본 문서를 주고 이렇게 말하면 됩니다.

```text
이 문서 모션시각화로 만들어 줘
이 가이드 매거진으로, 초보자판도 같이
초등학생도 이해하게 매거진으로 만들어 줘
```

직접 실행하려면:

```bash
python motion-visualization/scripts/build.py motion-visualization/examples/skill-guide.json -o out.html --theme calm
python motion-visualization/scripts/check.py out.html --shots shots/
```

<details>
<summary><b>블록 24종 보기</b> (content.json에서 고르는 부품)</summary>

| 블록 | 쓰임 | 블록 | 쓰임 |
|---|---|---|---|
| `verdict` | 결론 + 숫자 + 맞는 사람 | `steps` | 단계, 코드, 성공 확인, 팝업 |
| `scenes` | 문제 두 장면 | `words` | 따라 말할 문장 + 복사 |
| `diagram` | 눌러 보는 구조도 | `lanes` · `timing` | 두 방향 흐름, 실제 시간 기록 |
| `chips` · `callout` | 강조 알약, 한 줄 약속 | `annotated` | 실제 문서에 번호 주석 |
| `dict` | 낱말 사전 | `cases` | 검증된 예 / 아이디어 구분 |
| `folders` · `rules` | 분류 카드, 번호 규칙 | `safety` · `pull` | 금지·실수 대처, 강조 인용 |
| `faq` · `agenda` | 접는 질문, 진행표 | `checklist` · `ledger` | 진행률, 확인한 것/못 한 것 |
| `figure` · `code` · `text` · `html` | 그림, 코드, 문단, 예외 | | |

전체 필드: [`references/content-format.md`](motion-visualization/references/content-format.md)
</details>

<details>
<summary><b>폴더 구조</b></summary>

```text
motion-visualization/
├─ SKILL.md                 AI가 읽는 사용 설명서 (짧게)
├─ assets/
│  ├─ template.html         뼈대 + 옷 4벌 + 모션 (AI는 읽지 않음)
│  └─ brands/<브랜드>/sources.json   로고 받는 곳과 사용 규칙
├─ scripts/
│  ├─ build.py              content.json → HTML 한 파일
│  └─ check.py              정적 점검 + (가능하면) 브라우저 점검
├─ references/              필요할 때만 여는 문서
│  ├─ content-format.md     블록 양식
│  ├─ beginner-rules.md     초보자판 규칙
│  ├─ image-sourcing.md     로고·사진 모으기
│  └─ pitfalls.md           실수 메모
└─ examples/                skill-guide.json, pickle-beginner.json
```
</details>

---

## 확인한 것과 못 한 것

| 확인함 (2026-11, Windows) | 아직 확인 못 함 |
|---|---|
| `build.py` 조립: 서로 다른 주제 2개, 전문가판·초보자판, 옷 4벌 | Claude 웹·ChatGPT·Codex에서 실제 설치와 실행 |
| `check.py`: 1280px·390px에서 오류·넘침·팝업·복사·체크리스트·질문 | macOS·Linux 실행 |
| 필수 칸이 빠진 content.json은 조립 단계에서 실패로 멈춤 | 인터넷이 끊긴 상태의 글꼴(기본 글꼴로 대체됨) |

**브라우저 점검 조건:** Playwright(파이썬)와 Chromium·Chrome·Edge 중 하나. 없으면 정적 점검만 하고 `SKIP`으로 알립니다.

## 로고와 상표

이 저장소에는 **다른 회사의 로고 파일이 들어 있지 않습니다.** `assets/brands/*/sources.json`에 공식 받는 곳과 사용 규칙만 적어 두었습니다. 로고는 각 회사의 상표이므로 공식 자료에서 직접 받아 규칙에 맞게 쓰세요. `pickle-beginner.json` 예시는 로고를 넣기 전까지 빈 점선 상자로 보입니다. 이 프로젝트는 Anthropic, OpenAI, GitHub, Pickle과 관계없는 개인 프로젝트입니다.

## 라이선스

[MIT](LICENSE). 단, 다른 회사의 로고·상표는 이 라이선스에 포함되지 않습니다.
