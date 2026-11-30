#!/usr/bin/env python3
"""모션시각화 check: static checks, plus browser checks when Playwright is available.

usage: python check.py out.html [--shots DIR] [--no-browser]
Static : leftover placeholders, content JSON parse, em dash, empty images.
Browser: 1280px and 390px widths -> script errors, horizontal overflow, diagram card,
         step popup open/Esc close, copy toast, checklist, FAQ. Saves cover + one mobile shot.
If Playwright or its browser is missing, says so and reports the layout as unverified.
"""
import argparse, base64, json, os, re, sys
from pathlib import Path

for _s in (sys.stdout, sys.stderr):  # Korean Windows consoles default to cp949
    try:
        _s.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass

SLIDE_OVER = """() => { const s = document.querySelector('.slide.cur'); if (!s) return 0;
  const sr = s.getBoundingClientRect(); let mb = 0;
  s.querySelectorAll('.blk,.sec-head,.cover-grid,.masthead').forEach(e => {
    const r = e.getBoundingClientRect(); if (r.height) mb = Math.max(mb, r.bottom - sr.top + s.scrollTop); });
  return Math.round(mb - s.clientHeight); }"""


def deck_overflow(b, url):
    """Open the deck at a common laptop size (1280x800) and measure how far real content goes below the visible area."""
    pg = b.new_page(viewport={"width": 1280, "height": 800})
    pg.goto(url, wait_until="domcontentloaded", timeout=30000)
    pg.wait_for_timeout(1200)
    n = pg.evaluate("(window.MV && MV.count) || 0")
    over = {}
    for k in range(n):
        pg.evaluate("i => MV.go(i)", k)
        pg.wait_for_timeout(900)
        px = pg.evaluate(SLIDE_OVER)
        if px > 16:
            over[k] = px
    pg.close()
    return over


SLIDE_HCLIP = """() => { const s = document.querySelector('.slide.cur') || document.querySelector('.slide'); if (!s) return 0;
  const W = innerWidth; let m = 0;
  s.querySelectorAll('.blk *, .cover-grid *').forEach(e => { const r = e.getBoundingClientRect();
    if (r.width && r.height) m = Math.max(m, r.right - W, -r.left); });
  return Math.round(m); }"""


A11Y = r"""() => {
  const s = document.querySelector('.slide.cur') || document.body, W = innerWidth, out = {small: [], tiny: [], low: [], nokey: []};
  const vis = e => { const r = e.getBoundingClientRect(), cs = getComputedStyle(e);
    return r.width > 0 && r.height > 0 && cs.visibility !== 'hidden' && cs.display !== 'none' && +cs.opacity > 0.05 && r.right > 0 && r.left < W; };
  const name = e => (e.className && typeof e.className === 'string' ? '.' + e.className.trim().split(/\s+/)[0] : e.tagName.toLowerCase()) + ':' + (e.textContent || e.getAttribute('aria-label') || '').trim().slice(0, 14);
  const parse = c => { let m = c.match(/rgba?\(([^)]+)\)/); if (m) { const p = m[1].split(/[ ,/]+/).filter(Boolean).map(Number); return [p[0], p[1], p[2], p.length > 3 ? p[3] : 1]; }
    m = c.match(/color\(srgb ([^)]+)\)/); if (m) { const p = m[1].split(/[ /]+/).filter(Boolean).map(Number); return [p[0] * 255, p[1] * 255, p[2] * 255, p.length > 3 ? p[3] : 1]; } return null; };
  const lum = c => { const f = v => { v /= 255; return v <= 0.03928 ? v / 12.92 : Math.pow((v + 0.055) / 1.055, 2.4); }; return 0.2126 * f(c[0]) + 0.7152 * f(c[1]) + 0.0722 * f(c[2]); };
  const bgOf = e => { let layers = []; for (let x = e; x; x = x.parentElement) { const cs = getComputedStyle(x); if (cs.backgroundImage && cs.backgroundImage !== 'none' && !/gradient/.test(cs.backgroundImage)) return null; const c = parse(cs.backgroundColor); if (c && c[3] > 0) { layers.push(c); if (c[3] >= 0.99) break; } }
    let r = [255, 255, 255]; for (let i = layers.length - 1; i >= 0; i--) { const c = layers[i]; r = [c[0] * c[3] + r[0] * (1 - c[3]), c[1] * c[3] + r[1] * (1 - c[3]), c[2] * c[3] + r[2] * (1 - c[3])]; } return r; };
  const ctl = Array.from(document.querySelectorAll('.deckbar button, .dots button, .modebtn, .toc a')).concat(Array.from(s.querySelectorAll('a, button, summary, label, [tabindex], .node, [data-dlg], [data-copy]')));
  ctl.forEach(e => { if (!vis(e) || getComputedStyle(e).pointerEvents === 'none') return; if (e.tagName === 'A' && !e.closest('.toc') && (e.closest('p, li, td, .dm') || (e.parentElement && e.parentElement.textContent.trim().length > e.textContent.trim().length + 5))) return; const r = e.getBoundingClientRect(); if (Math.min(r.width, r.height) < 24) out.small.push(name(e) + ' ' + Math.round(r.width) + 'x' + Math.round(r.height)); });
  s.querySelectorAll('*').forEach(e => { if (!vis(e)) return; const cs = getComputedStyle(e);
    if (cs.cursor === 'pointer' && !e.matches('a[href], button, summary, label, input, select, textarea, [tabindex]') && !e.closest('a[href], button, summary, label, [tabindex]')) out.nokey.push(name(e));
    const own = Array.from(e.childNodes).some(n => n.nodeType === 3 && n.textContent.trim().length > 1); if (!own) return;
    const fs = parseFloat(cs.fontSize); if (fs < 12) out.tiny.push(name(e) + ' ' + fs + 'px');
    const fg = parse(cs.color), bg = bgOf(e); if (!fg || !bg) return; const f = [fg[0] * fg[3] + bg[0] * (1 - fg[3]), fg[1] * fg[3] + bg[1] * (1 - fg[3]), fg[2] * fg[3] + bg[2] * (1 - fg[3])];
    const L1 = lum(f), L2 = lum(bg), ratio = (Math.max(L1, L2) + 0.05) / (Math.min(L1, L2) + 0.05), big = fs >= 24 || (fs >= 18.66 && +cs.fontWeight >= 700);
    if (ratio < (big ? 3 : 4.5)) out.low.push(name(e) + ' ' + ratio.toFixed(1)); });
  return out; }"""


def deck_a11y(b, url):
    """Phone width deck pass (Visual Intelligence v8 post-design: touch targets, tiny text, contrast, keyboard)."""
    pg = b.new_page(viewport={"width": 390, "height": 844})
    pg.goto(url, wait_until="domcontentloaded", timeout=30000)
    pg.wait_for_timeout(1200)
    n = pg.evaluate("(window.MV && MV.count) || 0")
    agg = {"small": {}, "tiny": {}, "low": {}, "nokey": {}}
    for k in range(max(n, 1)):
        if n:
            pg.evaluate("i => MV.go(i)", k)
            pg.wait_for_timeout(900)
        pg.evaluate("document.querySelectorAll('.slide.cur .reveal').forEach(e=>e.classList.add('in'))")
        pg.wait_for_timeout(750)
        r = pg.evaluate(A11Y)
        for key in agg:
            for item in r[key]:
                agg[key].setdefault(item.rsplit(" ", 1)[0] if key != "nokey" else item, (k + 1, item))
    pg.close()
    return {k: list(v.values()) for k, v in agg.items()}


def deck_hclip(b, url):
    """Phone width (390x844): content cut off at the right edge inside a slide. Page-level scrollWidth misses this
    because each slide clips its own overflow (found 2026-11-27 with a 3-column compare table)."""
    pg = b.new_page(viewport={"width": 390, "height": 844})
    pg.goto(url, wait_until="domcontentloaded", timeout=30000)
    pg.wait_for_timeout(1200)
    n = pg.evaluate("(window.MV && MV.count) || 0")
    cut = {}
    for k in range(n):
        pg.evaluate("i => MV.go(i)", k)
        pg.wait_for_timeout(900)
        px = pg.evaluate(SLIDE_HCLIP)
        if px > 4:
            cut[k] = px
    pg.close()
    return cut


def static(html):
    res = []
    for ph in ("__CONTENT_JSON__", "__TITLE__", "/*__THEME_OVERRIDE__*/"):
        if ph in html and ph != "/*__THEME_OVERRIDE__*/":
            res.append(("FAIL", "자리표시 남음: " + ph))
    m = re.search(r'<script type="application/json" id="content">(.*?)</script>', html, re.S)
    if not m:
        return res + [("FAIL", "content JSON 없음")]
    try:
        c = json.loads(m.group(1))
    except Exception as e:
        return res + [("FAIL", "content JSON 오류: %s" % e)]
    empty = [k for k, v in (c.get("images") or {}).items() if not v]
    res.append(("OK" if not empty else "WARN", "이미지 %d개, 비어 있는 것 %s" % (len(c.get("images") or {}), empty or "없음")))
    res.append(("OK" if "\u2014" not in m.group(1) else "WARN", "긴 줄표(—) " + ("없음" if "\u2014" not in m.group(1) else "있음")))
    n = len(c.get("sections") or c.get("scenes") or [])
    res.append(("OK" if n else "FAIL", "섹션 %d개" % n))
    return res


OVERLAP = """() => { const ns = [...document.querySelectorAll('.scene:not(.leave) .node.on')].map(n => n.getBoundingClientRect()); let c = 0;
  for (let i = 0; i < ns.length; i++) for (let j = i + 1; j < ns.length; j++) { const a = ns[i], b = ns[j];
    const w = Math.min(a.right, b.right) - Math.max(a.left, b.left), h = Math.min(a.bottom, b.bottom) - Math.max(a.top, b.top);
    if (w > 4 && h > 4) c++; } return c; }"""

STAGE_LINT = """() => {
  const st = document.getElementById('stage'); const sc = document.querySelector('.scene.cur');
  const o = {clash: [], spill: [], sub: false};
  if (!st || !sc) return o;
  const SR = st.getBoundingClientRect(); const k = SR.width / (document.documentElement.classList.contains('P') ? 1080 : 1920);
  const hidden = el => { for (let e = el; e && e !== sc; e = e.parentElement) { const cs = getComputedStyle(e);
      if (cs.display === 'none' || cs.visibility === 'hidden' || +cs.opacity < 0.3) return true;
      if (e.hasAttribute('data-in') && !e.classList.contains('on')) return true; } return false; };
  const leaves = [...sc.querySelectorAll('*')].filter(e => [...e.childNodes].some(n => n.nodeType === 3 && n.textContent.trim()) && !hidden(e) && !e.closest('svg'));
  const name = e => (e.className && typeof e.className === 'string' ? '.' + e.className.split(' ')[0] : e.tagName.toLowerCase()) + ':' + e.textContent.trim().slice(0, 10);
  const rs = leaves.map(e => { const r = document.createRange(); r.selectNodeContents(e); return r.getBoundingClientRect(); });
  for (let i = 0; i < leaves.length; i++) for (let j = i + 1; j < leaves.length; j++) {
    if (leaves[i].contains(leaves[j]) || leaves[j].contains(leaves[i])) continue;
    const a = rs[i], b = rs[j]; const w = Math.min(a.right, b.right) - Math.max(a.left, b.left), h = Math.min(a.bottom, b.bottom) - Math.max(a.top, b.top);
    if (w > 6 * k && h > 6 * k) o.clash.push(name(leaves[i]) + ' / ' + name(leaves[j])); }
  const cam = sc.querySelector('.cam'); const moved = cam && cam.style.transform && cam.style.transform !== 'none';
  leaves.forEach((e, i) => { const cs = getComputedStyle(e); const r = rs[i];
    if (cs.display !== 'inline' && e.clientWidth > 0 && e.scrollWidth > e.clientWidth * 1.03 + 3 && cs.overflowX !== 'auto' && cs.overflowX !== 'scroll') o.spill.push(name(e) + ' 상자 넘침');
    else if (!moved && (r.left < SR.left - 2 || r.right > SR.right + 2 || r.top < SR.top - 2 || r.bottom > SR.bottom + 2) && r.width > 0) o.spill.push(name(e) + ' 화면 밖'); });
  const sb = document.querySelector('#sub.on span');
  if (sb && document.documentElement.classList.contains('P')) { const r = sb.getBoundingClientRect(); o.sub = (SR.bottom - r.bottom) < 320 * k; }
  return o;
}"""
TO_EL = """(sel) => { const el = document.querySelector(sel); if (window.MV && MV.go && el) { const s = el.closest('.slide'); if (s) MV.go(+s.dataset.i); } }"""

JS_PROBE = """() => {
  const r = {};
  r.overflow = document.documentElement.scrollWidth > innerWidth + 1;
  r.sections = document.querySelectorAll('main section').length;
  r.missing = document.querySelectorAll('.missing').length;
  r.mode = window.MVX ? 'explainer' : ((window.MV && MV.mode) || 'scroll');
  r.beats = window.MVX ? MVX.count : 0;
  r.count = (window.MV && MV.count) || 0;
  return r;
}"""


FULL = False


def browser(path, shots):
    try:
        from playwright.sync_api import sync_playwright
    except Exception:
        return [("SKIP", "Playwright 없음: 화면 점검 미확인 (pip install playwright && playwright install chromium)")]
    res = []
    url = Path(path).resolve().as_uri()
    try:
        with sync_playwright() as p:
            b, why = None, []
            for ch in (None, "chrome", "msedge"):  # bundled Chromium first, then installed Chrome/Edge
                try:
                    b = p.chromium.launch(channel=ch) if ch else p.chromium.launch()
                    break
                except Exception as e:
                    why.append(str(e).splitlines()[0][:80])
            if b is None:
                return [("SKIP", "브라우저 실행 불가: %s (화면 점검 미확인)" % "; ".join(why)[:200])]
            for w in (1280, 390):
                pg = b.new_page(viewport={"width": w, "height": 900})
                errs = []
                pg.on("pageerror", lambda e: errs.append(str(e)))
                pg.goto(url, wait_until="domcontentloaded", timeout=30000)
                pg.add_style_tag(content="html{scroll-behavior:auto!important}")
                pg.wait_for_timeout(1200)
                pg.evaluate("document.querySelectorAll('.reveal').forEach(e=>e.classList.add('in'))")
                pg.wait_for_timeout(900)
                r = pg.evaluate(JS_PROBE)
                tag = "%dpx" % w
                res.append(("FAIL" if errs else "OK", tag + " 스크립트 오류 " + (str(errs[:2]) if errs else "없음")))
                res.append(("FAIL" if r["overflow"] else "OK", tag + " 가로 넘침 " + ("있음" if r["overflow"] else "없음")))
                if r["missing"]:
                    res.append(("WARN", tag + " 빈 이미지 자리 %d개" % r["missing"]))
                if r["mode"] == "explainer":
                    total_s = pg.evaluate("MVX.total()") / 1000
                    port = pg.evaluate("document.documentElement.classList.contains('P')")
                    lo, hi = (45, 65) if port else (120, 190)  # 넘을 때만 경고(짧은 것은 허용)
                    res.append(("OK" if total_s <= hi else "WARN", tag + " 설명 영상 %d비트, 예상 길이 %.0f초 (기본 목표 %s %d~%d초, intake 4절)" % (r["beats"], total_s, "숏폼" if port else "PPT", lo, hi)))
                    if w == 1280:
                        pg.keyboard.press("ArrowRight"); pg.wait_for_timeout(400)
                        pg.keyboard.press("ArrowLeft"); pg.wait_for_timeout(400)
                    if shots and (FULL or w == 1280):
                        imgs = []
                        clash = []
                        tclash, spill, subbad = {}, {}, []
                        for k in range(r["beats"]):
                            pg.evaluate("i => MVX.go(i)", k); pg.wait_for_timeout(1200)
                            imgs.append(base64.b64encode(pg.screenshot(type="jpeg", quality=68)).decode())
                            bd = os.path.join(shots, "beats"); os.makedirs(bd, exist_ok=True)
                            with open(os.path.join(bd, "%02d.jpg" % (k + 1)), "wb") as fb:
                                fb.write(base64.b64decode(imgs[-1]))
                            n_ov = pg.evaluate(OVERLAP)
                            if n_ov:
                                clash.append(k + 1)
                            lt = pg.evaluate(STAGE_LINT)
                            for it in lt["clash"]:
                                tclash.setdefault(k + 1, it)
                            for it in lt["spill"]:
                                spill.setdefault(k + 1, it)
                            if lt["sub"]:
                                subbad.append(k + 1)
                        res.append(("WARN" if clash else "OK", tag + " 구조도 노드 겹침 " + ("%d비트: %s" % (len(clash), clash[:8]) if clash else "없음")))
                        res.append(("WARN" if tclash else "OK", tag + " 글자끼리 겹침 " + ("%d비트: %s" % (len(tclash), ", ".join("%d비트 %s" % kv for kv in list(tclash.items())[:4])) if tclash else "없음")))
                        res.append(("WARN" if spill else "OK", tag + " 글자 넘침·잘림 " + ("%d비트: %s" % (len(spill), ", ".join("%d비트 %s" % kv for kv in list(spill.items())[:4])) if spill else "없음")))
                        if subbad:
                            res.append(("WARN", tag + " 9:16 자막이 아래 320px 안(플랫폼 버튼에 가림) %d비트: %s" % (len(subbad), subbad[:8])))
                        res.append(("OK", "비트별 큰 캡처 " + os.path.join(shots, "beats") + " (경고 난 비트는 여기서 크게 본다)"))
                        cols = 4 if w == 1280 else 6
                        sheet = b.new_page(viewport={"width": 1600, "height": 900})
                        sheet.set_content("<style>body{margin:0;padding:12px;background:#222;color:#ccc;font:600 13px sans-serif}div{display:grid;grid-template-columns:repeat(%d,1fr);gap:10px}img{width:100%%;display:block;border-radius:6px}</style><div>" % cols + "".join('<figure style="margin:0"><img src="data:image/jpeg;base64,%s">%d</figure>' % (x, n + 1) for n, x in enumerate(imgs)) + "</div>")
                        f2 = os.path.join(shots, "beats-%d.png" % w)
                        sheet.screenshot(path=f2, full_page=True); sheet.close()
                        res.append(("OK", "비트 모아보기 저장 " + f2))
                    if w == 390:
                        # explainer: stage is a scaled 1920x1080 canvas, so font px is not meaningful here; check controls,
                        # contrast and keyboard across every beat (Visual Intelligence v8 post-design)
                        agg = {"small": {}, "low": {}, "nokey": {}}
                        for k in range(r["beats"]):
                            pg.evaluate("i => MVX.go(i)", k); pg.wait_for_timeout(900)
                            ax = pg.evaluate(A11Y)
                            for key in agg:
                                for item in ax[key]:
                                    agg[key].setdefault(item.rsplit(" ", 1)[0] if key != "nokey" else item, (k + 1, item))
                        LAB = {"small": "누르는 영역 24px 미만", "low": "명암 대비 부족(4.5:1, 큰 글자 3:1)", "nokey": "마우스로만 누를 수 있는 요소(키보드 불가)"}
                        for key, lab in LAB.items():
                            items = list(agg[key].values())
                            if items:
                                res.append(("WARN", "설명 영상 %s %d곳: %s" % (lab, len(items), ", ".join("%d비트 %s" % (sl, it) for sl, it in items[:4]))))
                            else:
                                res.append(("OK", "설명 영상 %s 없음" % lab))
                    errs2 = list(errs)
                    pg.close()
                    if errs2:
                        res.append(("FAIL", tag + " 재생 중 스크립트 오류 " + str(errs2[:2])))
                    continue
                over = {}
                if w == 1280 and r["mode"] == "deck":
                    over = deck_overflow(b, url)
                    if over:
                        res.append(("WARN", "장면 안 스크롤 필요(노트북 1280x800, 표지=1번): " + ", ".join("%d번 장면 +%dpx" % (k + 1, v) for k, v in over.items())
                                    + ". 항목을 줄이거나 섹션을 나누기. 매거진 MP4에도 넘친 부분은 안 보일 수 있음"))
                    else:
                        res.append(("OK", "장면 안 넘침 없음(노트북 1280x800)"))
                    cut = deck_hclip(b, url)
                    if cut:
                        res.append(("FAIL", "휴대폰(390px) 장면 오른쪽 잘림: " + ", ".join("%d번 장면 +%dpx" % (k + 1, v) for k, v in cut.items())
                                    + ". 표·긴 낱말·그림 폭 확인"))
                    else:
                        res.append(("OK", "휴대폰(390px) 장면 잘림 없음"))
                    ax = deck_a11y(b, url)
                    LAB = {"small": "누르는 영역 24px 미만", "tiny": "12px 미만 글자", "low": "명암 대비 부족(4.5:1, 큰 글자 3:1)", "nokey": "마우스로만 누를 수 있는 요소(키보드 불가)"}
                    for key, lab in LAB.items():
                        items = ax[key]
                        if items:
                            res.append(("WARN", "휴대폰 %s %d곳: %s" % (lab, len(items), ", ".join("%d번 %s" % (sl, it) for sl, it in items[:4]))))
                        else:
                            res.append(("OK", "휴대폰 %s 없음" % lab))
                    i0 = pg.evaluate("MV.index()")
                    pg.locator("#nx").click(); pg.wait_for_timeout(700)
                    i1 = pg.evaluate("MV.index()")
                    pg.keyboard.press("ArrowRight"); pg.wait_for_timeout(700)
                    i2 = pg.evaluate("MV.index()")
                    pg.evaluate("""() => { const d = document.getElementById('deck'); const mk = (x) => new Touch({identifier: 1, target: d, clientX: x, clientY: 300});
                      d.dispatchEvent(new TouchEvent('touchstart', {touches: [mk(600)], changedTouches: [mk(600)], bubbles: true}));
                      d.dispatchEvent(new TouchEvent('touchend', {touches: [], changedTouches: [mk(400)], bubbles: true})); }""")
                    pg.wait_for_timeout(700)
                    i3 = pg.evaluate("MV.index()")
                    pg.locator("#pv").click(); pg.wait_for_timeout(700)
                    i4 = pg.evaluate("MV.index()")
                    ok = (i0, i1, i2, i3, i4) == (0, 1, 2, 3, 2)
                    res.append(("OK" if ok else "FAIL", "넘겨 보기 %d장: 다음 버튼·→ 키·스와이프·이전 버튼 %s" % (r["count"], [i0, i1, i2, i3, i4])))
                if w == 1280:
                    if pg.locator(".node").count() > 1:
                        pg.evaluate(TO_EL, ".node"); pg.wait_for_timeout(700)
                        pg.locator(".node").nth(1).click()
                        ok = pg.locator(".node").nth(1).get_attribute("aria-pressed") == "true"
                        res.append(("OK" if ok else "FAIL", "구조도 카드 누르기"))
                    if pg.locator("[data-dlg]").count():
                        pg.evaluate(TO_EL, "[data-dlg]"); pg.wait_for_timeout(700)
                        pg.locator("[data-dlg]").first.click()
                        op = pg.evaluate("document.getElementById('dlg').open")
                        pg.keyboard.press("Escape")
                        cl = not pg.evaluate("document.getElementById('dlg').open")
                        res.append(("OK" if op and cl else "FAIL", "팝업 열기/Esc 닫기"))
                    if pg.locator("[data-copy]").count():
                        pg.evaluate(TO_EL, "[data-copy]"); pg.wait_for_timeout(700)
                        pg.locator("[data-copy]").first.click()
                        pg.wait_for_timeout(200)
                        t = pg.evaluate("document.getElementById('toast').classList.contains('on')")
                        res.append(("OK" if t else "WARN", "복사 버튼 알림"))
                    if pg.locator("#checks input").count():
                        pg.evaluate(TO_EL, "#checks"); pg.wait_for_timeout(700)
                        pg.locator("#checks input").first.check()
                        res.append(("OK", "체크리스트 " + pg.inner_text("#pct")))
                    if pg.locator("details.faq summary").count():
                        pg.evaluate(TO_EL, "details.faq"); pg.wait_for_timeout(700)
                        pg.locator("details.faq summary").first.click()
                        res.append(("OK" if pg.evaluate("document.querySelector('details.faq').open") else "FAIL", "질문 펼치기"))
                if errs:
                    res.append(("FAIL", tag + " 누른 뒤 스크립트 오류 " + str(errs[:2])))
                if shots:
                    os.makedirs(shots, exist_ok=True)
                    pg.evaluate("window.scrollTo(0,0);window.MV&&MV.go&&MV.go(0);document.getElementById('toast').classList.remove('on')")
                    pg.wait_for_timeout(800)
                    pg.wait_for_timeout(200)
                    f = os.path.join(shots, "cover-%d.png" % w)
                    pg.screenshot(path=f)
                    res.append(("OK", "캡처 저장 " + f))
                    if FULL and w == 1280 and r["mode"] == "deck":
                        imgs = []
                        for k in range(r["count"]):
                            pg.evaluate("i => MV.go(i)", k); pg.wait_for_timeout(1300)
                            imgs.append(base64.b64encode(pg.screenshot(type="jpeg", quality=70)).decode())
                        sheet = b.new_page(viewport={"width": 1600, "height": 900})
                        sheet.set_content("<style>body{margin:0;padding:16px;background:#ddd;font:600 14px sans-serif}div{display:grid;grid-template-columns:repeat(4,1fr);gap:12px}img{width:100%;border-radius:8px;display:block}span{display:block;margin:4px 0 0}</style><div>" + "".join('<figure style="margin:0"><img src="data:image/jpeg;base64,%s"><span>%s</span></figure>' % (x, ("%d · 스크롤 필요 +%dpx(1280x800)" % (n + 1, over[n])) if n in over else str(n + 1)) for n, x in enumerate(imgs)) + "</div>")
                        f2 = os.path.join(shots, "slides-sheet.png")
                        sheet.screenshot(path=f2, full_page=True); sheet.close()
                        res.append(("OK", "장면 모아보기 저장 " + f2))
                    elif FULL and w == 1280:
                        f2 = os.path.join(shots, "full-%d.png" % w)
                        pg.screenshot(path=f2, full_page=True)
                        res.append(("OK", "전체 캡처 저장 " + f2))
                pg.close()
            b.close()
    except Exception as e:
        res.append(("FAIL", "화면 점검 중 오류: %s" % str(e).splitlines()[0][:160]))
    return res


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("html")
    ap.add_argument("--shots")
    ap.add_argument("--no-browser", action="store_true")
    ap.add_argument("--full", action="store_true", help="also save a full-page shot (with --shots)")
    a = ap.parse_args()
    global FULL
    FULL = a.full
    with open(a.html, encoding="utf-8") as f:
        html = f.read()
    res = static(html)
    if not a.no_browser:
        res += browser(a.html, a.shots)
    for s, m in res:
        print("[%s] %s" % (s, m))
    fails = sum(1 for s, _ in res if s == "FAIL")
    print("결과: 실패 %d / 경고 %d / 미확인 %d" % (fails, sum(1 for s, _ in res if s == "WARN"), sum(1 for s, _ in res if s == "SKIP")))
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
