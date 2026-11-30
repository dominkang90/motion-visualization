/* 모션시각화 stage 엔진: 디자인은 매번 새로, 재생·자막·넘기기·녹화 연결만 공통.
 * 디자인 파일 규칙(references/stage-format.md):
 *  <section class="scene" data-beats='["자막1","자막2"]' [data-dur="ms,ms"] [data-cam='{"1":[x,y,z]}'] [data-only="16:9|9:16"]>
 *    <div class="cam"> ... 요소 ... </div>
 *  요소 data-in="n"  : n번째 비트(0부터)부터 .on
 *       data-out="n" : n번째 비트부터 .off
 *       data-at="n"  : n번째 비트에만 .at (지금 볼 곳)
 *  장면 루트에는 현재 비트가 class "beat-0"… 와 data-beat="0", 지나온 비트까지 "past-0","past-1"… 로 붙는다 → CSS로 무엇이든.
 *  data-cam: 비트별 카메라 [중심x, 중심y, 배율] (무대 좌표, 16:9=1920×1080, 9:16=1080×1920).
 *  자막의 **말**은 <mark>로 강조.
 */
(function () {
  var Q = new URLSearchParams(location.search), META = window.STAGE_META || {};
  var RATIO = Q.get('ratio') || META.ratio || '16:9', PORT = RATIO === '9:16', W = PORT ? 1080 : 1920, H = PORT ? 1920 : 1080;
  var REC = Q.get('rec') === '1', MINB = META.minBeat || 2300, PER = META.perChar || 95;
  document.documentElement.classList.add(PORT ? 'P' : 'L');
  if (REC) document.documentElement.classList.add('rec');
  var stage = document.getElementById('stage'), fit = document.getElementById('fit');
  stage.style.width = W + 'px'; stage.style.height = H + 'px';
  var scenes = [].slice.call(stage.querySelectorAll('.scene')).filter(function (s) { return !s.dataset.only || s.dataset.only === RATIO; });
  [].slice.call(stage.querySelectorAll('.scene')).forEach(function (s) { if (scenes.indexOf(s) < 0) s.remove(); });
  function esc(s) { return String(s == null ? '' : s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
  function hl(s) { return esc(s).replace(/\*\*(.+?)\*\*/g, '<mark>$1</mark>'); }
  var T = [];
  scenes.forEach(function (s, si) {
    var bs = []; try { bs = JSON.parse(s.dataset.beats || '[""]'); } catch (e) { bs = ['']; }
    var ds = (s.dataset.dur || '').split(',').map(function (x) { return +x || 0; });
    bs.forEach(function (say, bi) { var plain = String(say).replace(/\*\*/g, ''); T.push({ si: si, bi: bi, say: say, dur: ds[bi] || Math.max(MINB, 1300 + PER * plain.length) + (bi === 0 ? 400 : 0) }); });
  });
  var sub = document.getElementById('sub'), cur = -1, playing = false, timer = null;
  function layout() { var ah = innerHeight - (REC ? 0 : 56), k = Math.min(innerWidth / W, ah / H); fit.style.width = W * k + 'px'; fit.style.height = H * k + 'px'; stage.style.transform = 'scale(' + k + ')'; }
  addEventListener('resize', layout); layout();
  function camOf(s, bi) { var c = null; try { c = JSON.parse(s.dataset.cam || 'null'); } catch (e) {} if (!c) return null; var v = null; for (var k = 0; k <= bi; k++) if (c[k] !== undefined) v = c[k]; return v; }
  function apply(si, bi, anim) {
    scenes.forEach(function (s, i) { s.classList.toggle('cur', i === si); s.classList.toggle('past', i < si); s.classList.toggle('next', i > si); });
    var s = scenes[si]; s.className = s.className.replace(/\b(beat|past)-\d+\b/g, '').trim(); s.classList.add('beat-' + bi); for (var p = 0; p <= bi; p++) s.classList.add('past-' + p); s.dataset.beat = bi;
    if (!anim) s.classList.add('noanim'); else s.classList.remove('noanim');
    s.querySelectorAll('[data-in]').forEach(function (e) { e.classList.toggle('on', bi >= +e.dataset.in); });
    s.querySelectorAll('[data-out]').forEach(function (e) { e.classList.toggle('off', bi >= +e.dataset.out); });
    s.querySelectorAll('[data-at]').forEach(function (e) { e.classList.toggle('at', String(e.dataset.at).split(',').indexOf(String(bi)) >= 0); });
    var cam = s.querySelector('.cam'), v = camOf(s, bi);
    if (cam) cam.style.transform = v ? 'translate(' + (W / 2 - v[0] * v[2]) + 'px,' + (H / 2 - v[1] * v[2]) + 'px) scale(' + v[2] + ')' : '';
    if (!anim) { void s.offsetWidth; setTimeout(function () { s.classList.remove('noanim'); }, 30); }
    document.dispatchEvent(new CustomEvent('beat', { detail: { scene: s, si: si, bi: bi, anim: anim } }));
  }
  function setSub(t) { if (!sub) return; if (!t) { sub.classList.remove('on'); return; } sub.innerHTML = '<span>' + hl(t) + '</span>'; sub.classList.add('on'); }
  function go(i, anim) {
    if (anim === undefined) anim = true; i = Math.max(0, Math.min(T.length - 1, i)); var t = T[i]; cur = i;
    if (!anim || t.bi === 0) { } apply(t.si, t.bi, anim); setSub(t.say);
    var pr = document.getElementById('prog'); if (pr) pr.style.setProperty('--p', ((i + 1) / T.length));
    var cn = document.getElementById('cnt'); if (cn) cn.textContent = (i + 1) + ' / ' + T.length;
    if (playing) sched();
  }
  function sched() { clearTimeout(timer); timer = setTimeout(function () { if (cur < T.length - 1) go(cur + 1); else { playing = false; sync(); window.__done = true; } }, T[cur].dur); }
  function sync() { var b = document.getElementById('pp'); if (b) b.textContent = playing ? '❚❚' : '▶'; }
  function toggle() { playing = !playing; sync(); if (playing) { if (cur >= T.length - 1) go(0); else sched(); } else clearTimeout(timer); }
  var q = function (id) { return document.getElementById(id); };
  if (q('nx')) q('nx').onclick = function () { go(cur + 1); };
  if (q('pv')) q('pv').onclick = function () { go(cur - 1); };
  if (q('pp')) q('pp').onclick = toggle;
  addEventListener('keydown', function (e) { if (e.key === 'ArrowRight') go(cur + 1); else if (e.key === 'ArrowLeft') go(cur - 1); else if (e.key === ' ') { e.preventDefault(); toggle(); } });
  var sx = 0; fit.addEventListener('touchstart', function (e) { sx = e.touches[0].clientX; }, { passive: true });
  fit.addEventListener('touchend', function (e) { var dx = e.changedTouches[0].clientX - sx; if (Math.abs(dx) > 50) go(cur + (dx < 0 ? 1 : -1)); }, { passive: true });
  fit.addEventListener('click', function () { if (!REC) toggle(); });
  window.MVX = { go: function (i) { go(i, false); }, play: function () { playing = true; sync(); go(0); }, count: T.length, total: function () { return T.reduce(function (a, t) { return a + t.dur; }, 0); }, kind: 'explainer', ratio: RATIO };
  playing = Q.get('autoplay') === '1'; sync(); go(0);
})();
