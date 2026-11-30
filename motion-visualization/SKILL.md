---
name: "motion-visualization"
description: "모션시각화. Turn a YouTube link, a one-line topic, or a document into an explainer video (auto-playing HTML + silent MP4, 16:9 PPT or 9:16 shorts) or a motion magazine (swipeable single HTML), Korean-first. Use when the user asks for a motion visualization, an explainer video, shorts or a magazine-style guide, '모션시각화', '영상처럼 설명', '쇼츠로', '매거진으로', or a beginner edition. Asks one numbered question set, then works as an orchestrator: script, motion, design, layout, diagrams and real-screen callouts come from companion skills when installed (otherwise built-in defaults), and the bundled engine assembles, checks and records. Does not publish anything."
---

# 모션시각화 (motion-visualization)

유튜브·주제·문서 → 움직이는 설명 영상(HTML + MP4) 또는 매거진.

**구조 (v0.4.0)**: 모션시각화는 **지휘자 + 엔진**이다.
- 직접 하는 것: 입구(질문·자료·근거), 엔진(재생·자막·카메라·넘기기·녹화·점검), 조립, 보고.
- 불러 쓰는 것: 대본·움직임·디자인·구도·도식·실제 화면 주석·효과. 어느 단계에 어느 스킬의 어느 파일을 읽는지는 **`references/orchestration.md`** 한 곳에 있다. 함께 쓰는 스킬은 선택이며, 없으면 같은 문서의 '스킬이 없을 때 기본값'으로 진행한다. 다른 스킬은 읽기만 하고 고치지 않는다.
- 디자인은 입력마다 새로 짠다. 이전 결과물의 디자인을 복사하지 않는다.

## 경로

| 경로 | 언제 | 쓰는 것 |
|---|---|---|
| **설명 영상 (기본)** | PPT판 16:9, 숏폼판 9:16 | orchestration.md 1~9단계 → `plan.md` → `design.html`(`references/stage-format.md`) → `scripts/stage_build.py` |
| 빠른 초안 | 사용자가 "빨리", "초안", "틀대로"라고 할 때만 | 장면 JSON(`references/explainer-format.md`) → `build.py` |
| 매거진 | 읽고 따라 하는 안내서, 출처·체크리스트가 중요할 때 | `references/content-format.md` → `build.py` |

## 0. 먼저 확인

1. **다른 스킬이 더 맞는 요청인가?** 음악 홍보 영상, 4:5 캐러셀, 정지 카드뉴스, 학습 상호작용 중심 설명, 도식 한 장 등은 orchestration.md 0절을 본다(그 스킬이 설치돼 있을 때만). 넘기기 전에 한 줄로 확인받는다.
2. **입력 종류를 구분하고 질문은 `references/intake.md`의 A~F 한 벌만**, 한 메시지로 묻는다.
   - 선택형 질문 도구가 있으면 쓰고, 없으면 채팅에 번호로. 목적에 맞는 선택지에 '추천'을 표시한다.
   - 요청에 이미 답이 있으면 뺀다("쇼츠로" = E 숏폼, "PPT로" = E PPT판, "매거진으로" = E 매거진, "영상은 빼고" = F HTML만). "기본"이면 바로 진행한다.
   - 같은 작업의 다음 편은 앞의 답을 그대로 쓴다.
   - 답을 기다리는 동안 원본 읽기·자막 받기·로고 찾기는 먼저 해도 된다. 조립·녹화는 답을 받은 뒤에 한다.

## 진행 순서 (설명 영상)

경로: `<스킬>` = 이 스킬 폴더. 작업 파일(plan.md, design.html, 캡처, shots)은 작업 폴더의 `<주제>/`, 결과물은 결과물 폴더의 `<주제>/`(intake.md 5절). 스크립트는 모두 `<스킬>/scripts/` 안에 있다.

1. **입구·근거.** intake.md 3절로 자료를 모으고, 주장 표(orchestration.md 1b)를 조사메모로 남긴다. 수준은 요청에 없으면 처음 배우는 사람(쉬운 말). 저장 위치는 intake.md 5절.
2. **읽는 목적.** 장면 3개가 안 되는 내용이면 표 하나나 짧은 답이 더 나은지 먼저 따진다. `references/cognitive-load.md`로 누가 보고 무엇을 알게 되는지 한 줄을 정한다.
3. **plan.md 채우기.** orchestration.md의 단계 2~6을 차례로 하고, 각 단계에 적힌 파일만 읽어 plan.md 양식을 채운다.
   - 2 장면표: explainer-video / short-form-video
   - 3 움직임 표: motion-art-direction
   - 4 스타일 시트: 사용자가 지정한 디자인 스킬 → 브랜드 → `references/art-direction.md`
   - 5 구도: shot-composition
   - 6 부품: 필요한 장면이 있을 때만(도식, 실제 화면, UI 반응)
   - 스킬끼리 규칙이 부딪히면 orchestration.md '충돌하면' 순서를 따른다. 스킬이 없으면 '스킬이 없을 때 기본값'.
4. **design.html 작성.** plan.md의 토큰·장면표·구도를 그대로 옮긴다. 엔진 규칙, 예약된 class 이름, **미확인 표시·마지막 출처 장면**은 `references/stage-format.md`. 예시 `examples/stage/dark-tech-agents.html`은 문법 참고용이며 디자인은 복사하지 않는다.
5. **조립.** `python scripts/stage_build.py design.html -o <주제폴더>/<이름>.html [--ratio 9:16]`. '디자인 점검'·'근거 점검' 경고는 고친다.
6. **점검.** `check.py <html> --shots <작업폴더>/shots`. 글자 겹침·넘침·자막 위치·길이 경고를 고친다.
   - 전체 흐름은 `beats-1280.png`(모아보기)로 본다.
   - 경고 난 비트와 표지·가장 빽빽한 장면·실제 화면 장면은 `beats/NN.jpg`로 크게 본다.
   - orchestration.md 8절 체크리스트로 점검하고, `references/quality-gate.md`의 설명 영상 점수표로 채점한다. 가장 약한 장면 2개를 한 번 고친다.
7. **녹화.** F에서 MP4를 골랐을 때만 `scripts/record.py`(`--ratio 16:9`, `--ratio 9:16`, 둘 다면 `--both`).
   - 기본 해상도는 긴 변 1280px(720p)이다. 게시용 1080p는 `--size 1920`.
   - 녹화는 영상 길이만큼 걸린다. 백그라운드로 돌리지 말고 제한 시간을 영상 길이의 2배 + 60초 이상으로 둔다.
   - `ffprobe`로 길이·해상도를 확인하고 한 장면을 뽑아 본다. 영상은 무음이다.
8. **보고.** 아래 '보고'를 따른다.

## 진행 순서 (매거진·빠른 초안)

1. **이미지.** `assets/brands/` 보관함 먼저(공개판에는 상표 파일 대신 받는 곳·규칙을 적은 `sources.json`만 있다). 없으면 `references/image-sourcing.md` 순서로 공식 자료를 받아 넣고 `sources.json`을 쓴다. 설명하는 사이트 화면은 `scripts/capture.py`로 찍는다.
2. **옷 고르기.** `paper`, `calm`, `warm`, `night`. 브랜드 색이 뚜렷하면 `meta.accent`.
3. **content.json 작성.** 양식은 `references/content-format.md`. 초보자판은 `references/beginner-rules.md`도 따른다. `meta.goal`과 `purpose`를 적고, 두 대상 비교는 `sides`로 고정한다.
4. **조립.** `python scripts/build.py content.json -o <주제폴더>/<이름>.html`. 경고(이미지 없음, 긴 줄표, 인지부하, 밀도)를 고친다.
5. **점검.** `check.py <html> --shots <작업폴더>/shots --full`. 매거진은 `slides-sheet.png`와 `cover-390.png`를 본다. 장면 안 스크롤 경고가 나오면 항목을 줄이거나 나눈다.
6. **매거진 MP4.** 같은 `record.py`가 장면마다 `--hold`초씩 넘기며 녹화한다.
7. **시리즈.** 각 편 `meta.series`에 같은 목록을 넣고, 자기 편에만 `"current": true`를 준다.

## 보고

- 파일 위치, 한 줄 목적
- 품질 점수표와 PASS/FAIL/NOT RUN: `references/quality-gate.md`. 시험하지 않은 항목은 만점을 주지 않는다.
- 점검 결과: 통과와 미확인을 구분한다.
- plan.md '사용 기록': 예정했던 스킬과 실제로 쓴 스킬, 쓰지 않거나 설치되지 않은 스킬, 실패한 스킬
- 그림 출처, 원문과 달라진 점
- 대표 캡처 1장

스킬 파일(엔진·스크립트)을 고쳤으면 `scripts/selftest.py --browser`로 FAIL 0을 확인한다(`tests/TESTS.md`).

## 실행 환경

- 조립(`build.py`, `stage_build.py`): 파이썬 3 표준 라이브러리만 필요. Pillow가 있으면 큰 그림을 자동으로 줄인다. 출력은 UTF-8로 고정해 한국어 Windows 콘솔에서도 깨지지 않는다.
- 점검(`check.py`)·캡처(`capture.py`)·녹화(`record.py`): Playwright와 Chrome/Edge/Chromium이 필요하다. 녹화는 시스템 `ffmpeg`도 필요하다. 없으면 `check.py`는 정적 점검만 하고 SKIP을 출력한다. 이때는 "화면 점검 미확인"이라고 알린다.
- 프레임 모아보기: `sheet.py <폴더> -o sheet.png`
- 여러 파이썬이 섞여 Playwright를 못 찾으면 Playwright가 설치된 파이썬으로 직접 실행하고, 필요하면 `PYTHONHOME`·`PYTHONPATH` 환경 변수를 비운다.
- PowerShell에서 한글 파일 이름에 변수를 넣을 때는 `"${n}일차"`처럼 쓴다.

**파이썬을 실행할 수 없는 환경이면(매거진):** `assets/template.html`을 복사해 `__CONTENT_JSON__` 자리에 content.json을 넣고(`</`는 `<\/`로), `__TITLE__`을 제목으로 바꾼다. 이미지는 `https://` 주소나 data URI로 넣는다. 이 경우 인지부하 경고와 화면 점검은 받을 수 없다.

## 피드백을 받으면

`references/quality-gate.md`의 '피드백을 받았을 때' 5단계를 따른다. 사용자 말과 내 추측을 나누고, 고칠 곳 하나와 다음 실험 하나를 제안한다.

## 지키는 것

- 원문에 없는 사실·숫자·성공 경험을 만들지 않는다. 미확인은 초보자판에서도 지우지 않는다.
- `template.html`을 읽지 않는다. content.json이나 design.html을 채팅에 통째로 다시 쓰지 않는다(`references/pitfalls.md`).
- 로고는 공식 자료만 쓰고, 변형하지 않고, 출처를 표시한다. 재구성 화면·AI 그림은 그렇다고 밝힌다.
- 다른 스킬 파일은 고치지 않는다.
- 파일 만들기까지만 한다. 업로드·공유·게시는 사용자가 따로 요청할 때만.
