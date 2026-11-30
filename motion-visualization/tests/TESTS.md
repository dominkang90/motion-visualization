# 인수 시험

`python scripts/selftest.py --browser` 한 번으로 아래를 돌린다. 각 항목은 PASS / FAIL / NOT RUN. 돌리지 않은 것을 통과라고 말하지 않는다.

| # | 시험 | 기대 | 자동 |
|---|---|---|---|
| 1 | 예제 3개 조립 | 종료코드 0(그림 없음 경고는 괜찮음) | 예 |
| 2 | `fixtures/before.json`(고치기 전 Netlify vs Vercel) | 인지부하 경고 7종(단위·한 칸 두 대상·반복·미확인 위치·장면 수·색 뒤집힘·goal) | 예 |
| 3 | `fixtures/after.json`(고친 뒤) | 인지부하 경고 0 | 예 |
| 3-1 | `fixtures/explainer.json`(설명 영상) | 인지부하 경고 0, 비교 열을 뒤집으면 'compare 순서' 경고, 화면 점검 실패·경고 0 | 예 / `--browser` |
| 3-2 | `fixtures/stage-bad.html`(자유 디자인, 9:16) | 글자 겹침·상자 넘침·9:16 자막 위험영역 경고, `stage_build.py` 출처 장면 없음 경고 | `--browser` |
| 3-3 | `examples/stage/dark-tech-agents.html`(정상 예시) | 글자 겹침·넘침 경고 없음, 실패 0 | `--browser` |
| 4 | 고친 뒤 화면(390px) | 잘림·작은 누름 영역·12px 미만 글자·대비 부족·키보드 불가 0, 넘겨 보기 버튼·키·스와이프 동작 | `--browser` |
| 5 | 질문 고르기(decide) 누르기 | '예'를 누르면 그 줄이 강조되고 나머지가 흐려짐, '다시 고르기'로 되돌림 | 사람 |
| 6 | 실제 휴대폰에서 넘기기·누르기 | 스와이프·버튼이 손가락으로 무리 없이 눌림 | 사람 |
| 7 | 부정 피드백 주기 | 구체적인 수정 1개 + 확정 선호/추측 구분(`references/quality-gate.md`) | 사람 |

새 경고나 점검을 추가하면 `fixtures/before.json`에 그 문제를 넣고 2번 기대 목록에 한 줄 더한다.
