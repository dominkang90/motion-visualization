# 지휘 순서: 기존 스킬을 단계마다 불러 쓰기

모션시각화는 **입구·엔진·조립·점검**만 직접 한다. 대본, 움직임, 디자인, 구도, 도식, 실제 화면 주석, 효과는 이미 있는 스킬의 참고 파일을 **절차로 읽어서** 쓴다. 

**함께 쓰는 스킬은 모두 선택이다.** 아래 스킬 이름은 작성자 환경 기준이다. 같은 skills 폴더에 있으면 표의 파일을 읽어 쓰고, 없으면 그 단계는 맨 아래 '스킬이 없을 때 기본값'으로 진행한다. 어느 쪽으로 했는지 plan.md 사용 기록에 적는다.

## 지키는 것

- 다른 스킬은 **읽기만** 한다. 고칠 곳이 보이면 사용자에게 따로 묻는다.
- 아래 스킬 대부분은 명시 호출 전용이거나 자기 승인 대기 단계가 있다. 여기서는 **표에 적힌 파일만** 읽고 그 규칙을 따른다. 그 스킬의 전체 흐름(시안 대기·설치·렌더)을 대신 발동하지 않는다.
- 스킬 경로: 이 스킬과 같은 skills 폴더의 `<스킬 폴더>/`. 없으면 '미설치'로 적고 기본값으로 진행한다.
- 각 단계 결과는 작업 폴더의 **`plan.md` 한 파일**에 쌓는다(아래 양식). `design.html`은 plan.md만 보고 쓴다. 채팅에 길게 쓰지 않는다.
- 영어 기준 수치(말 속도, 화면 여백)는 시작값이다. 한국어 자막과 실제 화면으로 확인한다.

## 0. 먼저: 다른 스킬로 보낼 요청인가

표의 스킬이 설치돼 있을 때만 해당한다. 없으면 모션시각화로 할 수 있는 범위를 알려 주고 진행한다.

| 요청 | 보낼 곳 | 이유 |
|---|---|---|
| 음악·비트에 맞춘 25~35초 홍보 영상 | `promo-motion-video` | 소리 합성·비트 컷 전용 |
| 인스타 4:5 모션 캐러셀(장별 MP4) | `motion-carousel` | 4:5·장별 형식 고정 |
| 매장·브랜드 월간 콘텐츠, 브랜드 무드 릴스 | `brand-motion-studio` | 브랜드 편집기·캡션 |
| 고객에게 보여 줄 제안 시각화 묶음 | `client-pitch-visual` | 공통 브리프·랜딩·여정도 |
| 정지 카드뉴스 | `threads-carousel-claude-skill` / `content-lego` | 정지 이미지 |
| 퀴즈·실습 같은 학습 상호작용이 핵심 | `interactive-explainer-studio` | 학습 흐름·근거 계약 |
| 도식 한 장 / 진행도·상태 | `diagram-design` / `archify` | 호출어 구분 유지 |
| 탭형 학습 안내서 HTML | `teaching`(티칭) | |
| 참고 영상이 어떻게 만들어졌는지 분해 | `rea-video` | |
| 사용자가 HyperFrames를 지정 | `hyperframes` | 렌더러가 다름 |

이 표에 해당하지 않는 **설명 영상(PPT판·숏폼판)과 매거진**이 모션시각화의 일이다. 표에 해당하면 바로 넘기지 말고, intake 질문 메시지에 "이 요청은 ○○ 스킬이 더 맞아요. 그쪽으로 할까요?" 한 줄을 넣어 확인받는다.

## 1~9. 단계 지도

| # | 단계 | 맡는 곳 | 읽을 파일(최소) | plan.md에 남길 것 |
|---|---|---|---|---|
| 1 | 입구·자료 | 모션시각화 | `references/intake.md`(질문 2절·자료 3절·저장 5절) | 입력, 답한 선택, 자료 목록 |
| 1b | 근거 기록 | `interactive-explainer-studio` | `references/evidence-contract.example.json`(필드만) | 주장 표: 번호·출처·시각/위치·발췌·종류(사실/시연/해석)·확인 결과 → 조사메모로 저장 |
| 1c | 유튜브 화면 | `watch`(영상 프레임 도구) | `SKILL.md` | 프레임 모아보기, 못 본 구간 |
| 1d | 깊은 조사(C-B) | `exhaustive-survey`(전수조사 스킬) | `SKILL.md` | 조사 결과를 원본 자료로 |
| 2 | 대본·장면 흐름 | PPT판 `explainer-video` / 숏폼판 `short-form-video` | explainer: `references/script-to-screen-workflow.md` 1·3·5절(공식·스토리보드·자막). 말 속도(2절)는 영어 기준이라 쓰지 않는다. shorts: `SKILL.md`의 retention arc 표 + `references/retention-pacing.md` 3절(첫 장면 훅) | 장면표: 장면·자막 비트·시각 아이디어 하나·주 움직임·전환·자산. 목적별 순서는 intake 4절 |
| 3 | 움직임 언어 | `motion-art-direction` | `SKILL.md`(Tone & energy matrix·Restraint) + `references/direction-playbook.md`(톤 셀 5개·Pacing map·Pre-render checklist, 브랜드 경로면 Brand → motion translation도) | 움직임 표: 이징·기본 시간 단위·전환·스태거·강도·멈춤 |
| 4 | 디자인 시스템 | 아래 4절 순서 | 4절 + 양식은 `explainer-video/references/script-to-screen-workflow.md` 6절(숏폼판도 이 절만 읽는다). 양식의 EASING·TIMING 줄은 3단계 움직임 표로, SAFE 줄은 5b로 채운다 | 스타일 시트: 글꼴·색(의미 고정)·크기 3단계·여백·모서리 |
| 5 | 장면 구도 | `shot-composition` | `SKILL.md`(Decision tree·Core workflow) + `references/camera-and-grids.md`(그리드·안전영역·push-in/pull-out) | 장면별 초점 위치, 카메라(`data-cam` 값), 9:16 재배치 계획 |
| 5b | 세로판 안전영역 | `short-form-video` | `references/retention-pacing.md` 5절 | 그 표의 Universal 줄을 쓴다. shot-composition·camera-and-grids와 숫자가 다르면 Universal 줄이 이긴다. 자막은 엔진 기본 340px(stage-format.md) |
| 6 | 부품 | 아래 6절 | 6절 | 부품 목록(파일·출처 스킬·원본/재구성 표시) |
| 7 | 조립 | 모션시각화 엔진 | `references/stage-format.md` | `design.html` → `scripts/stage_build.py` |
| 8 | 점검 | 아래 8절 | 8절 | 점수표, 고친 장면 |
| 9 | 녹화·보고 | 모션시각화 | `SKILL.md` 진행 순서, `references/quality-gate.md`(설명 영상 점수표) | MP4, 보고 |

## 충돌하면 (위가 이긴다)

1. **사실·권리**: intake(상업 이용·출처), 화면설명 원칙(실제 화면만).
2. **읽힘**: 이 스킬의 숫자(안전영역 5b, 숏폼 도식 노드 3개 이하, 목표 길이 intake 4절). 다른 스킬의 개수 규칙(예: 순환도 정거장 5~8개)보다 앞선다. 줄이거나 장면을 나눈다.
3. **도식 장면**: diagram-design `animation.md` Semantic primitives 표 아래 금지 줄. 도식 밖 요소는 톤 셀을 따른다.
4. **구현**: unslop Motion(transform·opacity). 이 스킬은 등장 가림막용 clip-path도 허용한다. ui-motion-reference 패턴이 left·width를 움직이면 같은 모양을 transform으로 다시 만든다.
5. **움직임 성격**: 톤 셀. 카메라는 `--cam-ease`로 톤 셀 이징에 맞춘다. 오버슈트는 도식·숫자에 쓰지 않는다.

다른 스킬이 가리키는 파일이 없으면(예: diagram-design의 type-cycle.md) 가장 가까운 타입으로 대신하고 plan.md 사용 기록에 적는다. 그 스킬은 고치지 않는다.

## 4. 디자인 시스템 고르는 순서

1. **사용자가 디자인 스킬을 지정하면 그것.** `nothing-design`은 `references/tokens.md`·`components.md`만 읽어 토큰을 가져온다. `hue`로 만든 `<이름>-design` 스킬이 있으면 그 `references/tokens.md`. hue 자체(디자인 스킬 생성기)는 사용자가 요청할 때만 쓴다.
2. **브랜드 자료가 있으면 그 브랜드 색.** 로고·공식 화면·참고 링크에서 색 3개와 글꼴 느낌을 뽑는다. 방법은 `motion-carousel/SKILL.md` 1절 4번(대표색 k-means). 로고 SVG면 `promo-motion-video/SKILL.md` 1절 4번처럼 #hex를 뽑는다. 로컬 PNG·SVG면 Python(PIL)으로 같은 계산을 한다. 막히면 추정이라고 밝힌다. 브랜드가 정해 주지 않는 글꼴 크기·여백·모서리는 art-direction.md에서 가장 가까운 방향의 시작값을 쓴다. 로고는 이 스킬 `assets/brands/`·`references/image-sourcing.md`.
3. **둘 다 없으면** 이 스킬 `references/art-direction.md`의 방향표에서 하나를 근거와 함께 고른다(정지 화면 토큰만. 움직임은 3단계 표를 따른다).

## 6. 부품 만들기

| 부품 | 맡는 곳 | 읽을 파일 | 무대에 넣는 법 |
|---|---|---|---|
| 구조·흐름·비교 도식 (도식 장면이 있을 때) | `diagram-design` | `SKILL.md` 타입 고르기(그 스킬의 스타일 가이드 관문·그리기 전 확인·style-guide/프로필 저장은 하지 않는다. 색·글꼴은 4단계 스타일 시트) → `references/type-<타입>.md`, `references/primitives-core.md`, `references/animation.md`(Modes·Semantic primitives·Anti-patterns) | 장면 안에 inline `<svg>`로 쓴다. 색·글꼴은 4단계 스타일 시트로 덮는다. animation.md의 `step` 순서를 엔진 `data-in` 비트로 옮긴다. 숏폼은 노드 3개 이하. 움직임 금지는 '충돌하면' 3 |
| 실제 화면 짚기 (실제 화면 장면이 있을 때) | `annotated-screenshot`(화면설명) | `SKILL.md` 원칙 | 캡처는 이 스킬 `scripts/capture.py`. 영상은 같은 원본 픽셀 좌표로 엔진 상자 + `data-cam` 확대. 매거진처럼 정지 주석 PNG가 필요하면 `scripts/annotate.js`(표시 1~3개)를 쓴다. 실제 화면만, 계정·결제 정보는 찍지 않는다 |
| 효과·전환 (화면 속 UI 반응을 보여 줄 때) | `ui-motion-reference` | `references/patterns.md`. patterns.md에 없을 때만 `references/catalog.json` | 화면 속 버튼·탭·팝업 같은 UI 반응을 보여 줄 때만. CSS transform·opacity로 다시 구현 |
| 기성 효과 블록(사용자가 요청할 때만) | `hyperframes` 레지스트리 | 네트워크가 될 때만 | 블록 출처·라이선스를 사용 기록에 적는다. 실패하면 직접 쓴다 |

## 8. 점검

1. `scripts/check.py --shots`: 실패 0. 글자 겹침·넘침·자막 위치·길이 경고는 고친다. 명암 경고는 장식용 흐린 글자만 남기고 고친다. 전체는 `beats-1280.png`, 자세히는 `beats/NN.jpg`(경고 난 비트 + 표지·가장 빽빽한 장면·실제 화면 장면).
2. **움직임**: `motion-art-direction/references/direction-playbook.md`의 Pre-render direction checklist.
3. **AI티 점검**: `unslop/SKILL.md`의 Appendix A 중 Surfaces and color, Icons, Motion, Template look 묶음. 앱 화면 기준인 '제목 굵기 400~500' 같은 글자 규칙은 영상 큰 제목에는 적용하지 않는다. 영상 화면 보완 규칙은 `references/art-direction.md` 2절.
4. **근거**: `interactive-explainer-studio/references/quality-gates.md`의 1절(근거)·3절(실제 화면). stage-format.md '미확인·출처'.
4-1. **채점**은 위 1~4의 결과를 근거로 `references/quality-gate.md` 설명 영상 점수표에 매긴다.
5. 가장 약한 장면 2개를 한 번 고친다.

## plan.md 양식

```
# <주제> 제작 계획
## 0 입력·선택   입력 종류 / A~F 답 / 보낼 곳 확인(0절): 모션시각화 / goal: 누가 보고 무엇을 알게 되나 한 줄 / 목표 길이
## 1 근거        주장 표 → <주제>-조사메모.md
## 2 장면표      장면 | 비트(자막) | 시각 아이디어 | 주 움직임 | 전환 | 자산      (explainer-video 3절 / short-form retention arc)
## 3 움직임 표   이징 | 기본 단위 | 전환 | 스태거 | 강도 | 멈춤                  (motion-art-direction 톤 셀: ○○)
## 4 스타일 시트 글꼴 | 색(의미) | 크기 3단계 | 여백 | 모서리                    (출처: 브랜드 / ○○-design / art-direction 방향 ○○)
## 5 구도        장면 | 초점 위치 | 카메라 | 9:16 재배치                         (shot-composition)
## 6 부품        파일 | 맡은 스킬 | 원본·재구성
## 8 점검        check 결과 | 체크리스트 위반 | 고친 장면
## 사용 기록     예정 vs 실제(사용·미사용·실패)
```

## 모션시각화가 직접 채우는 빈 곳

다른 스킬에 없거나 이 엔진에만 맞는 것:

- **엔진 규칙**: 비트·`data-in`·카메라·판(`.L`/`.P`)·예약된 class 이름 → `references/stage-format.md`
- **한국어 자막 길이**: 비트 시간은 엔진이 글자 수로 계산(`meta.minBeat`). 영어 말 속도(초당 2.3단어)는 쓰지 않는다.
- **유튜브 상업 이용 규칙**(intake B), 입력 자동 구분, 저장 위치·조사메모 → `references/intake.md`
- **화면 점검·녹화**: `check.py`(넘침·겹침·명암), `record.py`(16:9·9:16·둘 다)
- **매거진**: `content.json` → `build.py`(이 스킬 고유 틀)

## 스킬이 없을 때 기본값

| 단계 | 기본값 |
|---|---|
| 1b 근거 | 주장 표 열: 번호 · 출처(주소·영상 시각) · 발췌 · 종류(사실/시연/해석) · 확인 결과 · 쓰인 장면 |
| 1c 유튜브 화면 | yt-dlp + ffmpeg로 프레임을 뽑아 `scripts/sheet.py`로 모아보기. 못 본 구간은 "화면 미확인" |
| 2 대본 | intake 4절 목적별 순서. 장면 하나에 생각 하나, 첫 장면에 질문이나 놀라운 사실, 마지막은 한 줄 결론 |
| 3 움직임 | 이징 2개(등장 감속형 하나, 퇴장 가속형 하나), 기본 단위 0.5초, 순차 등장 간격 80ms, 이동 거리 24px 이하, 숫자·도식에 튕김 없음 |
| 4 디자인 | `references/art-direction.md` 방향표 |
| 5 구도 | 12칸 그리드, 초점은 3등분 선 위, 카메라는 비트당 한 번. 9:16은 위 120·아래 320·오른쪽 120px 비움 |
| 6 부품 | 도식은 장면 안 inline `<svg>`(노드 9개 이하, 숏폼 3개 이하)를 `data-in` 비트로 하나씩. 실제 화면은 `scripts/capture.py` + 엔진 상자·`data-cam` 확대 |
| 8 점검 | `check.py` + art-direction.md 2절 + quality-gate.md |
