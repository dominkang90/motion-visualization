# 디자인 파일(design.html) 작성법

`design.html` 하나에 **디자인 전체(CSS)와 장면(HTML)**을 쓴다. 틀이 없으므로 배치·요소·움직임을 자유롭게 짠다. 엔진은 비트에 맞춰 class만 붙여 준다.

```html
<link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/variable/pretendardvariable-dynamic-subset.min.css">
<script type="application/json" id="meta">{"title":"제목","ratio":"16:9","minBeat":2300}</script>
<style>
  :root{ --bg:#0B0D10; --fg:#EDEDED; --mute:#8A93A3; --acc:#B6F24A; --ease:cubic-bezier(.2,.7,.2,1) }
  #stage{ background:var(--bg); color:var(--fg); font-family:"Pretendard Variable",sans-serif }
  .scene{ opacity:0; transition:opacity .5s }            /* 장면 전환은 직접 정의 */
  .scene.cur{ opacity:1 }
  [data-in]{ opacity:0; transform:translateY(24px); transition:opacity .5s var(--ease), transform .5s var(--ease) }
  [data-in].on{ opacity:1; transform:none }
  .sub span{ font:700 44px/1.4 inherit; background:rgba(0,0,0,.7); padding:10px 26px; border-radius:12px }
  .sub mark{ background:none; color:var(--acc) }
  .P .title{ font-size:120px }                           /* 9:16 판은 .P, 16:9 판은 .L 아래에 */
</style>

<section class="scene" data-beats='["질문 자막","두 번째 자막 **강조**"]' data-cam='{"1":[1400,500,1.6]}'>
  <div class="cam">
    <h1 class="title" data-in="0">큰 제목</h1>
    <img src="brand:pickle/pieup.webp" data-in="1">
    <div class="ring" data-at="1"></div>
  </div>
</section>
```

## 엔진이 해 주는 것

| 무엇 | 규칙 |
|---|---|
| 비트 | `data-beats` 배열 = 자막 한 줄씩. 길이로 시간 자동(`data-dur="2500,3000"`으로 직접). `**말**` → `<mark>` |
| 등장·퇴장 | `data-in="n"` → n번째 비트부터 `.on`, `data-out="n"` → `.off`, `data-at="n,m"` → 그 비트에만 `.at` |
| 장면 상태 | 장면에 `.cur` / `.past` / `.next`, 현재 비트 `.beat-2`(+`data-beat="2"`), 지나온 비트 `.past-0 .past-1…` (CSS로 무엇이든: `.scene.past-2 .chart{…}`) |
| 카메라 | `data-cam='{"비트":[x,y,배율]}'` → `.cam`을 그 점 중심으로 확대·이동(무대 좌표 1920×1080 / 1080×1920) |
| 판 | `<html>`에 `.L`(16:9) 또는 `.P`(9:16). `data-only="16:9"` 장면은 그 판에만 |
| 이미지 | `src="brand:브랜드/파일"`(로고 보관함), `src="asset:파일"`(design.html 옆) → 파일 안에 넣어 줌 |
| 그 밖 | 자막 상자 `#sub`(모양은 디자인이 정함), 진행 `#prog`(CSS 변수 `--p` 0~1), 비트마다 `beat` 이벤트(직접 JS 효과용) |
| 계속 떠 있는 요소 | `<section>` 밖에 둔 요소는 모든 장면 위에 계속 보인다(장 표시·로고·진행 표시). 장면에 따라 바꾸려면 `#stage:has(.scene.cur.s3) .chap{…}` 또는 `beat` 이벤트 |

## 미확인·출처 (필수)

- 확인 못 한 내용이 나오는 장면에는 `미확인` 글자 표시를 디자인에 맞게 넣는다(작아도 됨, 지우지 않음). 자막에 밝혀도 된다.
- 다시 그린 화면은 `다시 그린 화면`, 실제 캡처는 `출처 · 캡처 날짜`를 그 장면에 적는다.
- **마지막 장면은 출처**: 영상 채널·제목·링크, 조사 자료, 확인 날짜, 원본 화면을 썼으면 `비상업 공유용`. 숏폼은 끝 장면과 합쳤도 된다. `출처`라는 글자가 없으면 `stage_build.py`가 경고한다.
- 장면별 근거는 조사메모의 주장 표에 남긴다(orchestration.md 1b).

## 두 판을 한 파일로

한 design.html로 16:9·9:16을 다 만들면 한 판에만 필요한 장면에 `data-only="16:9"` 또는 `"9:16"`. 비트 최소 시간은 `<script id="meta">`의 `minBeat`. (장면 JSON 경로의 `only`·`meta.minBeat`와 같은 뜻)

## 덮어쓸 수 있는 엔진 기본값 (`:root`나 `#stage`에 CSS 변수로)

| 변수 | 기본 | 용도 |
|---|---|---|
| `--cam-dur` / `--cam-ease` | `1.1s` / `cubic-bezier(.65,0,.25,1)` | 카메라 이동. 움직임 표의 기본 단위·이징에 맞춘다 |
| `--sub-bottom` | 16:9 `6%`, 9:16 `340px` | 자막 높이. 9:16은 아래 320px(플랫폼 버튼) 위에 둔다. `check.py`가 320px 안이면 경고 |
| `--sub-dur` | `.15s` | 자막 바뀜 시간 |

장면 전환(`.scene` opacity .45s)은 디자인에서 `.scene{transition:…}`로 덮는다. `.sub{bottom:…}`를 직접 쓰면 두 판에 모두 적용되므로, 9:16에서는 `.P .sub{…}`를 따로 쓴다.

## 규칙

- `examples/stage/dark-tech-agents.html`은 엔진 문법(비트·카메라·`.P` 세로 배치) 참고용이다. 색·배치·움직임은 복사하지 않는다.

- 디자인 class 이름에 엔진 예약어를 쓰지 않는다: `scene cur past next beat-N past-N cam on off at noanim sub prog L P rec`. 짧은 이름(`b1`, `l`, `r`)보다 장면 접두어(`s8-bubble`)를 붙인다.

- 무대 크기는 16:9 = 1920×1080, 9:16 = 1080×1920 px. 모든 크기는 px로, 두 판 모두 쓰면 `.P` 아래에 세로 배치를 따로 적는다.
- 움직임은 CSS transition/animation이 기본. 꼭 필요할 때만 `document.addEventListener('beat', e => …)`로 JS 효과(숫자 올라감 등). `e.detail.anim`이 false면 즉시 최종 상태로.
- 외부 라이브러리 없이. 글꼴 CDN 링크만 허용.
- 빌드: `python scripts/stage_build.py design.html -o out.html [--ratio 9:16]` → 점검 `check.py out.html --shots dir` → 녹화 `record.py out.html -o out.mp4 [--both] [--size 1920]`.
- 점검은 `dir/beats-1280.png`(모아보기)와 `dir/beats/NN.jpg`(비트별 큰 캐프처)를 낸다. 모아보기는 작아서 겹침이 안 보일 수 있다. 경고 난 비트와 표지·가장 빽빽한 장면·실제 화면 장면은 큰 캐프처로 본다.
