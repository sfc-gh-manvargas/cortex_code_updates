/*
 * review.js - hand-off player for a path B animation (index.html beside this file).
 *
 * Opened directly in a browser, it adds play/pause, a scrubber, a time readout and a marker
 * for each entry in window.__beats (keys ending in "Dur" are lengths, not times, and are
 * skipped). It drives the page only through window.renderAt(t), so what you scrub is exactly
 * what render_html.mjs captures. During capture render_html.mjs sets window.__capture and
 * this file does nothing.
 *
 * Keys: space = play/pause, left/right = step one frame (1/30 s), shift+left/right = 1 s.
 */
(() => {
  if (window.__capture) return;
  const FPS = 30;
  const start = () => {
    const D = window.__duration, render = window.renderAt;
    if (typeof D !== 'number' || typeof render !== 'function') return;
    const beats = Object.entries(window.__beats || {}).filter(([k, v]) => !/Dur$/.test(k) && typeof v === 'number' && v >= 0 && v <= D);

    const css = document.createElement('style');
    css.textContent = `
      #adp-review { font: 600 13px/1 system-ui, sans-serif; color: #0b1f33; margin: 14px 0 0; width: ${document.getElementById('stage').offsetWidth}px; user-select: none; }
      #adp-review .row { display: flex; align-items: center; gap: 12px; }
      #adp-review button { font: inherit; border: 0; border-radius: 6px; background: #29B5E8; color: #fff; padding: 8px 14px; cursor: pointer; }
      #adp-review .track { position: relative; flex: 1; height: 28px; }
      #adp-review input { width: 100%; margin: 0; position: absolute; top: 0; }
      #adp-review .mk { position: absolute; top: 18px; transform: translateX(-50%); font-size: 11px; color: #5b6b7c; white-space: nowrap; cursor: pointer; }
      #adp-review .mk::before { content: ''; display: block; width: 1px; height: 8px; background: #29B5E8; margin: -8px auto 2px; }
      #adp-review .time { font-variant-numeric: tabular-nums; min-width: 110px; text-align: right; }
      #adp-review .hint { margin-top: 26px; color: #5b6b7c; font-weight: 400; }
    `;
    document.head.appendChild(css);

    const ui = document.createElement('div');
    ui.id = 'adp-review';
    ui.innerHTML = `<div class="row"><button>Play</button><div class="track"><input type="range" min="0" max="${D}" step="${1 / FPS}" value="0"></div><span class="time"></span></div>
      <div class="hint">Review copy. Retime by editing the TIMING block in index.html, then reload. Space plays, arrow keys step frames.</div>`;
    document.getElementById('stage').after(ui);
    const btn = ui.querySelector('button'), range = ui.querySelector('input'), time = ui.querySelector('.time'), track = ui.querySelector('.track');
    for (const [name, at] of beats) {
      const m = document.createElement('span');
      m.className = 'mk'; m.textContent = name; m.style.left = `${(at / D) * 100}%`;
      m.onclick = () => seek(at);
      track.appendChild(m);
    }

    let t = 0, playing = false, last = 0;
    function seek(v) {
      t = Math.min(D, Math.max(0, v));
      render(t);
      range.value = t;
      time.textContent = `${t.toFixed(2)} / ${D.toFixed(2)} s`;
    }
    function tick(now) {
      if (!playing) return;
      t += (now - last) / 1000; last = now;
      if (t >= D) t -= D; // loop, like the GIF
      seek(t);
      requestAnimationFrame(tick);
    }
    function toggle() {
      playing = !playing; btn.textContent = playing ? 'Pause' : 'Play';
      if (playing) { last = performance.now(); requestAnimationFrame(tick); }
    }
    btn.onclick = toggle;
    range.oninput = () => { if (playing) toggle(); seek(Number(range.value)); };
    addEventListener('keydown', e => {
      if (e.code === 'Space') { e.preventDefault(); toggle(); }
      if (e.code === 'ArrowRight' || e.code === 'ArrowLeft') {
        e.preventDefault(); if (playing) toggle();
        seek(t + (e.code === 'ArrowRight' ? 1 : -1) * (e.shiftKey ? 1 : 1 / FPS));
      }
    });
    seek(0);
  };
  // Pages that lay out after font load set window.__ready; wait for it like render_html.mjs does.
  const wait = () => (!('__ready' in window) || window.__ready === true) ? start() : setTimeout(wait, 50);
  document.fonts.ready.then(() => setTimeout(wait, 0));
})();
