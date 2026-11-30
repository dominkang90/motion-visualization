#!/usr/bin/env python3
"""모션시각화 stage_build: 매번 새로 짠 디자인 파일(design.html) -> 재생·자막·넘기기·녹화가 되는 HTML 한 파일.

usage: python stage_build.py design.html -o out.html [--ratio 16:9|9:16]
design.html = <link>/<style> + <section class="scene" ...> 들 + (선택) <script type="application/json" id="meta">{...}</script>
이미지: src="brand:<브랜드>/<파일>" (assets/brands), src="asset:<경로>" (design.html 기준 상대경로) -> data URI로 넣음.
"""
import argparse, base64, json, mimetypes, os, re, sys

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
BRANDS = os.path.join(HERE, "..", "assets", "brands")
ENGINE = os.path.join(HERE, "..", "assets", "stage.js")

SHELL = """<!doctype html>
<html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>%(title)s</title>
<style>
*{box-sizing:border-box}html,body{margin:0;height:100%%;background:#0a0a0a;overflow:hidden;-webkit-font-smoothing:antialiased;word-break:keep-all}
.shell{position:fixed;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center}
.fit{position:relative;overflow:hidden}
#stage{position:absolute;left:0;top:0;transform-origin:0 0;overflow:hidden}
.scene{position:absolute;inset:0;opacity:0;transition:opacity .45s;pointer-events:none}
.scene.cur{opacity:1;pointer-events:auto}
.cam{position:absolute;left:0;top:0;width:100%%;height:100%%;transform-origin:0 0;transition:transform var(--cam-dur,1.1s) var(--cam-ease,cubic-bezier(.65,0,.25,1))}
.noanim,.noanim *{transition:none!important;animation-delay:0s!important}
.sub{position:absolute;left:0;right:0;bottom:var(--sub-bottom,6%%);text-align:center;z-index:50;pointer-events:none;opacity:0;transition:opacity var(--sub-dur,.15s)}
:where(.P) .sub{bottom:var(--sub-bottom,340px)}
.sub.on{opacity:1}
.ctl{width:100%%;height:56px;display:flex;align-items:center;justify-content:center;gap:12px;background:#141414;color:#aaa;font:600 13px system-ui,sans-serif;flex:none}
.ctl button{width:40px;height:40px;border-radius:50%%;border:1px solid #444;background:transparent;color:#fff;font-size:16px;cursor:pointer}
.ctl #pp{background:#fff;color:#111}
.rec .ctl{display:none}
@media (prefers-reduced-motion:reduce){*{transition-duration:.01s!important;animation-duration:.01s!important}}
</style>
%(head)s
</head><body>
<div class="shell"><div class="fit" id="fit"><div id="stage">
%(body)s
<div class="sub" id="sub"></div><div class="prog" id="prog"></div>
</div></div>
<div class="ctl"><button id="pv" aria-label="이전">‹</button><button id="pp" aria-label="재생/멈춤">▶</button><button id="nx" aria-label="다음">›</button><span id="cnt"></span></div></div>
<script type="application/json" id="content">%(content)s</script>
<script>window.STAGE_META=%(meta)s;</script>
<script>%(engine)s</script>
</body></html>
"""

BANNED = [
    (r"box-shadow:\s*\d+px\s+\d+px\s+0\b", "딱딱한 오프셋 그림자(6px 6px 0) 대신 그림자 없음 또는 아주 옅은 흐림"),
    (r"border(?:-width)?:\s*[4-9]px", "4px 이상 굵은 테두리"),
    (r"[\U0001F300-\U0001FAFF]", "이모지"),
    (r"\u2014", "긴 줄표(—)"),
]


def data_uri(path):
    mime = mimetypes.guess_type(path)[0] or "application/octet-stream"
    if path.lower().endswith(".svg"):
        mime = "image/svg+xml"
    if path.lower().endswith(".webp"):
        mime = "image/webp"
    with open(path, "rb") as f:
        return "data:%s;base64,%s" % (mime, base64.b64encode(f.read()).decode())


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("design")
    ap.add_argument("-o", "--out", required=True)
    ap.add_argument("--ratio", choices=["16:9", "9:16"])
    a = ap.parse_args()
    src = open(a.design, encoding="utf-8").read()
    base = os.path.dirname(os.path.abspath(a.design))
    warn = []
    meta = {}
    m = re.search(r'<script type="application/json" id="meta">(.*?)</script>', src, re.S)
    if m:
        meta = json.loads(m.group(1)); src = src.replace(m.group(0), "")
    if a.ratio:
        meta["ratio"] = a.ratio

    def img(mm):
        q, ref = mm.group(1), mm.group(2)
        p = os.path.join(BRANDS, ref[6:]) if ref.startswith("brand:") else os.path.join(base, ref[6:])
        if not os.path.isfile(p):
            warn.append("이미지 없음: " + ref); return q + ref
        return q + data_uri(p)
    src = re.sub(r'(["\'(])((?:brand|asset):[^"\')\s]+)', img, src)
    head = "\n".join(re.findall(r"<link[^>]+>|<style[\s\S]*?</style>", src))
    body = re.sub(r"<link[^>]+>|<style[\s\S]*?</style>", "", src).strip()
    scenes = re.findall(r'<section[^>]*class="[^"]*\bscene\b[^"]*"[^>]*>', body)
    if not scenes:
        warn.append("필수: <section class=\"scene\"> 가 없음")
    total_beats, longs = 0, []
    for i, s in enumerate(scenes):
        bm = re.search(r"data-beats='(.*?)'", s)
        try:
            beats = json.loads(bm.group(1)) if bm else [""]
        except Exception:
            warn.append("필수: 장면 %d data-beats JSON 오류" % (i + 1)); beats = [""]
        total_beats += len(beats)
        for b in beats:
            if len(str(b).replace("**", "")) > 34:
                longs.append("장면 %d: %s" % (i + 1, str(b)[:18]))
    if longs:
        warn.append("자막이 깁니다(34자 넘음) %d곳: %s" % (len(longs), longs[:3]))
    for pat, why in BANNED:
        n = len(re.findall(pat, head + body))
        if n:
            warn.append("디자인 점검: %s %d곳" % (why, n))
    last = re.split(r'<section[^>]*class="[^"]*\bscene\b', body)[-1]
    if "출처" not in last and "credits" not in last:
        warn.append("근거 점검: 마지막 장면에 '출처'가 없음(stage-format.md '미확인·출처')")
    content = {"meta": dict(meta, kind="explainer", engine="stage"), "scenes": [{"n": i + 1} for i in range(len(scenes))], "images": {}}
    html = SHELL % {"title": (meta.get("title") or "모션시각화").replace("<", "&lt;"), "head": head, "body": body,
                    "content": json.dumps(content, ensure_ascii=False).replace("<", "\\u003c"),
                    "meta": json.dumps(meta, ensure_ascii=False).replace("<", "\\u003c"),
                    "engine": open(ENGINE, encoding="utf-8").read()}
    os.makedirs(os.path.dirname(os.path.abspath(a.out)) or ".", exist_ok=True)
    open(a.out, "w", encoding="utf-8").write(html)
    print("완성: %s\n  장면 %d개 / 비트 %d개 / %dKB / 비율 %s" % (a.out, len(scenes), total_beats, os.path.getsize(a.out) // 1024, meta.get("ratio", "16:9")))
    for w in warn:
        print("  경고: " + w)
    return 1 if any(w.startswith("필수") for w in warn) else 0


if __name__ == "__main__":
    sys.exit(main())
