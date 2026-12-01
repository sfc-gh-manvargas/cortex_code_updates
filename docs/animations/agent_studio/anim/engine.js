// Shared motion engine for the agent_studio clips. Every animated element names a beat from
// the page's BEATS block via data attributes, so all timing stays in each file's TIMING block.
//   data-in="beat"              fade + rise in at BEATS[beat]
//   data-draw="beat"            SVG path draws in at BEATS[beat]
//   data-type="beat" data-text  typewriter from BEATS[beat] to BEATS[beat+'End']
//   data-bar="beat" data-to=%   bar width grows to data-to percent
//   data-count="beat" data-from data-to data-dec   number counts between values
(function () {
  const clamp = (v, lo = 0, hi = 1) => Math.min(hi, Math.max(lo, v));
  const seg = (t, a, b) => clamp((t - a) / (b - a));
  const lerp = (a, b, p) => a + (b - a) * p;
  function bezier(x1, y1, x2, y2) {
    const at = (a, b, u) => 3 * a * u * (1 - u) ** 2 + 3 * b * u * u * (1 - u) + u ** 3;
    return p => { if (p <= 0) return 0; if (p >= 1) return 1; let lo = 0, hi = 1; for (let i = 0; i < 40; i++) { const m = (lo + hi) / 2; at(x1, x2, m) < p ? lo = m : hi = m; } return at(y1, y2, (lo + hi) / 2); };
  }
  const arrive = bezier(0.05, 0, 0, 1);
  const inOut = p => p < 0.5 ? 4 * p * p * p : 1 - Math.pow(-2 * p + 2, 3) / 2;

  window.setupScene = function (DURATION, OUTRO, BEATS) {
    const q = s => [...document.querySelectorAll(s)];
    const beat = (el, attr) => { const b = BEATS[el.getAttribute(attr)]; if (b === undefined) console.warn('missing beat', el.getAttribute(attr)); return b ?? 0; };
    function renderAt(t) {
      t = clamp(t, 0, DURATION);
      for (const el of q('[data-in]')) {
        const p = seg(t, beat(el, 'data-in'), beat(el, 'data-in') + 0.55);
        el.style.opacity = clamp(p / 0.6);
        el.style.transform = `translateY(${lerp(18, 0, arrive(p))}px)`;
      }
      for (const el of q('[data-draw]')) {
        const len = el.getTotalLength();
        el.style.strokeDasharray = len;
        el.style.strokeDashoffset = len * (1 - inOut(seg(t, beat(el, 'data-draw'), beat(el, 'data-draw') + 0.45)));
      }
      for (const el of q('[data-type]')) {
        const k = el.getAttribute('data-type'), txt = el.getAttribute('data-text');
        el.textContent = txt.slice(0, Math.floor(txt.length * seg(t, BEATS[k], BEATS[k + 'End'])));
      }
      for (const el of q('[data-bar]')) {
        el.style.width = lerp(0, Number(el.dataset.to), arrive(seg(t, beat(el, 'data-bar'), beat(el, 'data-bar') + 0.8))) + '%';
      }
      for (const el of q('[data-count]')) {
        const v = lerp(Number(el.dataset.from), Number(el.dataset.to), inOut(seg(t, beat(el, 'data-count'), beat(el, 'data-count') + 0.7)));
        el.textContent = v.toFixed(Number(el.dataset.dec || 2));
      }
      const out = inOut(seg(t, DURATION - OUTRO, DURATION));
      document.getElementById('content').style.opacity = String(1 - out);
    }
    window.renderAt = renderAt;
    window.__duration = DURATION;
    window.__beats = BEATS;
    document.fonts.ready.then(() => renderAt(0));
  };
})();
