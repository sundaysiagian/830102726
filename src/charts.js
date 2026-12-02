/* Minimal SVG charting: line/scatter plots, bars, contour heat maps. Colours come from CSS classes. */
(function (root) {
  const NS = 'http://www.w3.org/2000/svg';
  function s(tag, attrs = {}, parent) {
    const e = document.createElementNS(NS, tag);
    for (const k in attrs) if (attrs[k] !== undefined && attrs[k] !== null) e.setAttribute(k, attrs[k]);
    if (parent) parent.appendChild(e);
    return e;
  }
  function niceTicks(a, b, n = 5) {
    if (!isFinite(a) || !isFinite(b) || a === b) return [a];
    const span = b - a, step0 = span / n, mag = Math.pow(10, Math.floor(Math.log10(step0)));
    const step = [1, 2, 2.5, 5, 10].map(m => m * mag).find(st => span / st <= n + 0.5) || mag * 10;
    const t = []; for (let v = Math.ceil(a / step) * step; v <= b + 1e-9 * span; v += step) t.push(+v.toFixed(10));
    return t;
  }
  function fmt(v) { const a = Math.abs(v); return a >= 1000 ? v.toFixed(0) : a >= 10 ? (+v.toFixed(1)).toString() : a >= 1 ? (+v.toFixed(2)).toString() : (+v.toFixed(3)).toString(); }

  function frame(el, o) {
    el.innerHTML = '';
    const cw = el.clientWidth || 0; const W = o.width || (cw > 200 ? Math.min(cw, 1100) : 640), H = o.height || 360, m = Object.assign({ l: 64, r: 16, t: 16, b: 52 }, o.margin || {});
    const svg = s('svg', { viewBox: `0 0 ${W} ${H}`, class: 'chart', role: 'img', 'aria-label': o.title || o.ylab || 'chart' }, el);
    const pw = W - m.l - m.r, ph = H - m.t - m.b;
    const logY = !!o.logY;
    const ty = v => logY ? Math.log10(v) : v;
    const x = v => m.l + (v - o.xlim[0]) / (o.xlim[1] - o.xlim[0]) * pw;
    const y = v => m.t + ph - (ty(v) - ty(o.ylim[0])) / (ty(o.ylim[1]) - ty(o.ylim[0])) * ph;
    const g = s('g', { class: 'axes' }, svg);
    const xt = o.xticks || niceTicks(o.xlim[0], o.xlim[1], o.nx || 6);
    let yt = o.yticks || (logY ? [0.5, 1, 2, 5, 10, 20, 50, 100].filter(v => v >= o.ylim[0] && v <= o.ylim[1]) : niceTicks(o.ylim[0], o.ylim[1], o.ny || 5));
    for (const v of xt) { s('line', { x1: x(v), x2: x(v), y1: m.t, y2: m.t + ph, class: 'grid' }, g); s('text', { x: x(v), y: m.t + ph + 18, class: 'tick', 'text-anchor': 'middle' }, g).textContent = o.xfmt ? o.xfmt(v) : fmt(v); }
    for (const v of yt) { s('line', { x1: m.l, x2: m.l + pw, y1: y(v), y2: y(v), class: 'grid' }, g); s('text', { x: m.l - 8, y: y(v) + 4, class: 'tick', 'text-anchor': 'end' }, g).textContent = o.yfmt ? o.yfmt(v) : fmt(v); }
    s('rect', { x: m.l, y: m.t, width: pw, height: ph, class: 'plotframe' }, g);
    if (o.xlab) s('text', { x: m.l + pw / 2, y: H - 10, class: 'axlab', 'text-anchor': 'middle' }, g).textContent = o.xlab;
    if (o.ylab) s('text', { x: 16, y: m.t + ph / 2, class: 'axlab', 'text-anchor': 'middle', transform: `rotate(-90 16 ${m.t + ph / 2})` }, g).textContent = o.ylab;
    const clip = 'c' + Math.random().toString(36).slice(2);
    const cp = s('clipPath', { id: clip }, s('defs', {}, svg)); s('rect', { x: m.l, y: m.t, width: pw, height: ph }, cp);
    const plot = s('g', { 'clip-path': `url(#${clip})` }, svg);
    const ix = px => o.xlim[0] + (px - m.l) / pw * (o.xlim[1] - o.xlim[0]);
    const iy = py => o.ylim[0] + (m.t + ph - py) / ph * (o.ylim[1] - o.ylim[0]);
    return { svg, plot, x, y, ix, iy, m, pw, ph, W, H };
  }

  function lines(el, o) {
    const f = frame(el, o);
    for (const se of o.series || []) {
      const pts = se.pts.filter(p => isFinite(p[0]) && isFinite(p[1]) && (!o.logY || p[1] > 0));
      if (!pts.length) continue;
      if (se.type === 'points') {
        for (const p of pts) {
          const c = s('circle', { cx: f.x(p[0]), cy: f.y(p[1]), r: se.r || 4, class: 'pt ' + (se.cls || '') }, f.plot);
          if (p[2]) { const t = s('title', {}, c); t.textContent = p[2]; }
        }
        if (se.labels) pts.forEach(p => { if (p[2]) { const left = p[3] === 'L'; s('text', { x: f.x(p[0]) + (left ? -8 : 7), y: f.y(p[1]) + (left ? 15 : -6), class: 'ptlab', 'text-anchor': left ? 'end' : 'start' }, f.svg).textContent = p[2]; } });
      } else {
        // break the line where values are missing
        const segs = []; let cur = [];
        for (const p of se.pts) { if (isFinite(p[0]) && isFinite(p[1]) && (!o.logY || p[1] > 0)) cur.push(p); else if (cur.length) { segs.push(cur); cur = []; } }
        if (cur.length) segs.push(cur);
        for (const sg of segs) s('polyline', { points: sg.map(p => f.x(p[0]) + ',' + f.y(p[1])).join(' '), class: 'ln ' + (se.cls || '') }, f.plot);
      }
    }
    for (const a of o.annotations || []) {
      if (a.type === 'vline') s('line', { x1: f.x(a.x), x2: f.x(a.x), y1: f.m.t, y2: f.m.t + f.ph, class: 'ann ' + (a.cls || '') }, f.plot);
      if (a.type === 'hline') s('line', { x1: f.m.l, x2: f.m.l + f.pw, y1: f.y(a.y), y2: f.y(a.y), class: 'ann ' + (a.cls || '') }, f.plot);
      if (a.type === 'seg') s('line', { x1: f.x(a.x1), x2: f.x(a.x2), y1: f.y(a.y1), y2: f.y(a.y2), class: 'ann ' + (a.cls || '') }, f.plot);
      if (a.text) s('text', { x: f.x(a.tx ?? a.x ?? a.x2) + 6, y: f.y(a.ty ?? a.y ?? a.y2) - 6, class: 'annlab' }, f.svg).textContent = a.text;
    }
    if (o.legend) legend(el, o.series.filter(x => x.label));
    return f;
  }

  function legend(el, series) {
    const d = document.createElement('div'); d.className = 'legend';
    for (const se of series) { const i = document.createElement('span'); i.innerHTML = `<i class="key ${se.cls || ''} ${se.type === 'points' ? 'dot' : ''}"></i>${se.label}`; d.appendChild(i); }
    el.appendChild(d);
  }

  function bars(el, o) {
    // grouped bars: o.groups = [label], o.series = [{label, cls, vals}]
    const n = o.groups.length, k = o.series.length;
    const vmax = o.ymax || Math.max(...o.series.flatMap(se => se.vals.filter(isFinite))) * 1.12;
    const f = frame(el, Object.assign({}, o, { xlim: [0, n], ylim: [0, vmax], xticks: [], nx: 0 }));
    const bw = f.pw / n * 0.8 / k;
    o.groups.forEach((gname, i) => {
      s('text', { x: f.x(i + 0.5), y: f.m.t + f.ph + 18, class: 'tick', 'text-anchor': 'middle' }, f.svg).textContent = gname;
      o.series.forEach((se, j) => {
        const v = se.vals[i]; if (!isFinite(v)) return;
        const x0 = f.x(i + 0.1) + j * bw;
        const r = s('rect', { x: x0, y: f.y(v), width: bw - 2, height: f.y(0) - f.y(v), class: 'bar ' + (se.cls || '') }, f.plot);
        s('title', {}, r).textContent = `${se.label}: ${fmt(v)}`;
        if (o.valueLabels) s('text', { x: x0 + (bw - 2) / 2, y: f.y(v) - 4, class: 'barlab', 'text-anchor': 'middle' }, f.svg).textContent = o.lfmt ? o.lfmt(v) : fmt(v);
      });
    });
    legend(el, o.series);
    return f;
  }

  // heat map over a grid. cell(i,j) -> {v, bad}. Colour by v in [vmin,vmax] (green -> red); bad cells hatched.
  function heat(el, o) {
    const xs = o.xs, ys = o.ys;
    const dx = (xs[1] - xs[0]) / 2, dy = (ys[1] - ys[0]) / 2;
    const f = frame(el, Object.assign({}, o, { xlim: [xs[0] - dx, xs[xs.length - 1] + dx], ylim: [ys[0] - dy, ys[ys.length - 1] + dy] }));
    const defs = f.svg.querySelector('defs');
    const pat = s('pattern', { id: 'hatch', width: 6, height: 6, patternUnits: 'userSpaceOnUse', patternTransform: 'rotate(45)' }, defs);
    s('rect', { width: 6, height: 6, class: 'hatchbg' }, pat); s('line', { x1: 0, y1: 0, x2: 0, y2: 6, class: 'hatchln' }, pat);
    ys.forEach((yv, j) => xs.forEach((xv, i) => {
      const c = o.cell(i, j);
      const x0 = f.x(xv - dx), x1 = f.x(xv + dx), y0 = f.y(yv + dy), y1 = f.y(yv - dy);
      const r = s('rect', { x: x0, y: y0, width: x1 - x0 + 0.5, height: y1 - y0 + 0.5, class: 'cell' + (c.bad ? ' bad' : '') }, f.plot);
      if (c.bad) r.setAttribute('fill', 'url(#hatch)'); else r.style.fill = ramp((c.v - o.vmin) / (o.vmax - o.vmin));
      s('title', {}, r).textContent = c.tip || '';
    }));
    return f;
  }
  function ramp(t) {
    // low loss -> high loss, three token stops mixed in oklab
    t = Math.max(0, Math.min(1, isFinite(t) ? t : 1));
    if (t < 0.5) return `color-mix(in oklab, var(--heat-mid) ${(t * 200).toFixed(1)}%, var(--heat-lo))`;
    return `color-mix(in oklab, var(--heat-hi) ${((t - 0.5) * 200).toFixed(1)}%, var(--heat-mid))`;
  }

  root.Charts = { s, frame, lines, bars, heat, legend, niceTicks, fmt, ramp };
})(typeof window !== 'undefined' ? window : globalThis);
