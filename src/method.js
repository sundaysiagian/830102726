/* Method page: Skogestad's plantwide procedure applied to System 25, and the active-constraint region map. */
(function (root) {
  root.METHOD = function (X) {
    const { h, $, slider, toggle, reading, C, DATA, f0, f1, f2 } = X;
    const SRC = DATA.critSrc;
    const cite = (...k) => k.map(x => `<a class="cite" href="#sources">[${SRC[x]}]</a>`).join('');
    const fill = t => t.replace(/\{(\w+)\}/g, (_, k) => cite(k));
    const M = DATA.method;

    // ============ procedure ============
    (function procedure() {
      const S = M.steps;
      const W = 1100, H = 196, bw = 122, gap = 14, y0 = 40, bh = 96;
      const svg = C.s('svg', { viewBox: `0 0 ${W} ${H}`, class: 'proc', role: 'img', 'aria-label': 'Plantwide control procedure, steps S1 to S7' });
      const defs = C.s('defs', {}, svg); const mk = C.s('marker', { id: 'ma', viewBox: '0 0 10 10', refX: 9, refY: 5, markerWidth: 6, markerHeight: 6, orient: 'auto' }, defs); C.s('path', { d: 'M0,0L10,5L0,10z', class: 'arrowhead' }, mk);
      const split = S.findIndex(s => s.n === 'S5');
      const xOf = i => 8 + i * (bw + gap) + (i >= split ? 18 : 0);
      C.s('text', { x: xOf(0), y: 22, class: 'ptlab strong' }, svg).textContent = 'Top-down: economics';
      C.s('text', { x: xOf(split), y: 22, class: 'ptlab strong' }, svg).textContent = 'Bottom-up: control layers';
      C.s('line', { x1: xOf(split) - 16, x2: xOf(split) - 16, y1: 30, y2: y0 + bh + 6, class: 'procsep' }, svg);
      S.forEach((st, i) => {
        const x = xOf(i);
        const g = C.s('g', { class: 'hl-layer', tabindex: 0, role: 'button', 'data-i': i, 'aria-label': `${st.n} ${st.t}` }, svg);
        C.s('rect', { x, y: y0, width: bw, height: bh, rx: 8, class: 'pbox' }, g);
        C.s('text', { x: x + 10, y: y0 + 22, class: 'ptitle' }, g).textContent = st.n;
        wrap(g, st.t, x + 10, y0 + 42, bw - 16, 'psub');
        if (i < S.length - 1) C.s('line', { x1: x + bw, y1: y0 + bh / 2, x2: xOf(i + 1) - 2, y2: y0 + bh / 2, class: 'bfdln', 'marker-end': 'url(#ma)' }, svg);
        g.addEventListener('click', () => show(i)); g.addEventListener('keydown', e => { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); show(i); } });
      });
      C.s('text', { x: 8, y: H - 14, class: 'bfdnote' }, svg).textContent = 'Click a step. Each step answers one question and hands a defined result to the next.';
      $('#proc').innerHTML = ''; $('#proc').appendChild(svg);
      function show(i) {
        svg.querySelectorAll('.hl-layer').forEach(g => g.classList.toggle('on', +g.dataset.i === i));
        const st = S[i];
        $('#procinfo').innerHTML = `<h3>${st.n}. ${st.t}</h3><dl class="procdl"><dt>Question</dt><dd>${st.q}</dd><dt>Method</dt><dd>${fill(st.how)}</dd><dt>System 25</dt><dd>${fill(st.plant)}</dd><dt>Result</dt><dd>${st.out}</dd><dt>In this file</dt><dd>${st.go.map(([p, l]) => `<a href="#${p}">${l}</a>`).join(', ')}</dd></dl>`;
      }
      show(3);
    })();
    function wrap(g, text, x, y, w, cls) {
      const words = text.split(' '); let line = '', yy = y; const maxc = Math.floor(w / 7.0);
      for (const wd of words) { if ((line + ' ' + wd).trim().length > maxc) { C.s('text', { x, y: yy, class: cls }, g).textContent = line.trim(); line = wd; yy += 16; } else line += ' ' + wd; }
      if (line.trim()) C.s('text', { x, y: yy, class: cls }, g).textContent = line.trim();
    }

    // ============ region map ============
    (function regions() {
      const R = M.regions, rows = R.rows.filter(r => !r.fail);
      const Ts = rows.map(r => r.t), sw = R.switchT, Wn = R.Wnom;
      const Wat = t => { if (t <= Ts[0]) return rows[0].W; if (t >= Ts[Ts.length - 1]) return rows[rows.length - 1].W; const i = rows.findIndex(r => r.t >= t); const a = rows[i - 1], b = rows[i]; return a.W + (b.W - a.W) * (t - a.t) / (b.t - a.t); };
      const PmAt = t => { const i = Math.max(1, rows.findIndex(r => r.t >= t)); const a = rows[i - 1], b = rows[i]; return a.pm + (b.pm - a.pm) * (t - a.t) / (b.t - a.t); };
      const TEST = []; [4, 7, 11].forEach(t => [90, 100, 110].forEach(f => TEST.push([t, f])));
      const REG = M.regionText;
      let cap = 100, showReg = true, showTest = true, picked = null;
      const bar = $('#rgbar');
      slider(bar, { label: 'Available compressor power', min: 85, max: 105, step: 1, value: 100, unit: '%', fmt: v => v.toFixed(0), note: 'Share of the power needed at 11 °C and 100 % feed. The test plan uses 90, 95 and 100 %.', on: v => { cap = v; draw(); } });
      toggle(bar, { label: 'Show regions', value: true, on: v => { showReg = v; draw(); } });
      toggle(bar, { label: 'Show test conditions', value: true, on: v => { showTest = v; draw(); } });
      const fmax = t => 100 * (cap / 100) * Wn / Wat(t); // feed % at which power reaches the cap
      const regionOf = (t, f) => { const warm = t < sw; const lim = f > fmax(t) + 0.05; return warm ? (lim ? 2 : 0) : (lim ? 3 : 1); };
      const onBorder = (t, f) => Math.abs(f - fmax(t)) <= 0.05;
      const ylim = [85, 115], xlim = [2, 18];
      function draw() {
        const f = C.frame($('#rgmap'), { xlim, ylim, xlab: 'Disturbance 1: seawater temperature (°C)', ylab: 'Disturbance 2: feed rate (% of nominal)', height: 420 });
        const T = []; for (let t = xlim[0]; t <= xlim[1] + 1e-9; t += 0.25) T.push(+t.toFixed(2));
        const clampY = v => Math.max(ylim[0], Math.min(ylim[1], v));
        const poly = (ts, upper, cls) => { const top = ts.map(t => [t, upper ? ylim[1] : clampY(fmax(t))]); const bot = ts.slice().reverse().map(t => [t, upper ? clampY(fmax(t)) : ylim[0]]); C.s('polygon', { points: top.concat(bot).map(p => f.x(p[0]) + ',' + f.y(p[1])).join(' '), class: 'rgfill ' + cls + (showReg ? '' : ' off') }, f.plot); };
        const Tw = T.filter(t => t <= sw).concat([sw]), Tc = [sw].concat(T.filter(t => t >= sw));
        poly(Tw, false, 'rg0'); poly(Tc, false, 'rg1'); poly(Tw, true, 'rg2'); poly(Tc, true, 'rg3');
        if (showReg) {
          C.s('line', { x1: f.x(sw), x2: f.x(sw), y1: f.m.t, y2: f.m.t + f.ph, class: 'rgline' }, f.plot);
          C.s('polyline', { points: T.map(t => f.x(t) + ',' + f.y(clampY(fmax(t)))).join(' '), class: 'rgline cap' }, f.plot);
          const lab = (t, y, txt) => { if (y > ylim[0] + 2 && y < ylim[1] - 2) C.s('text', { x: f.x(t), y: f.y(y), class: 'rglab', 'text-anchor': 'middle' }, f.plot).textContent = txt; };
          lab((xlim[0] + sw) / 2, (ylim[0] + clampY(fmax((xlim[0] + sw) / 2))) / 2, 'I'); lab((sw + xlim[1]) / 2, (ylim[0] + clampY(fmax((sw + xlim[1]) / 2))) / 2, 'II');
          lab((xlim[0] + sw) / 2, (ylim[1] + clampY(fmax((xlim[0] + sw) / 2))) / 2, 'III'); lab((sw + xlim[1]) / 2, (ylim[1] + clampY(fmax((sw + xlim[1]) / 2))) / 2, 'IV');
          C.s('text', { x: f.x(sw) + 6, y: f.m.t + 14, class: 'annlab' }, f.svg).textContent = `${f2(sw)} °C`;
        }
        if (showTest) TEST.forEach(([t, fe]) => { const c = C.s('circle', { cx: f.x(t), cy: f.y(fe), r: 6, class: 'tpt' + (onBorder(t, fe) ? ' edge' : '') }, f.plot); C.s('title', {}, c).textContent = `${t} °C, ${fe} % feed: ${onBorder(t, fe) ? 'on the power border' : 'region ' + ['I', 'II', 'III', 'IV'][regionOf(t, fe)]}`; });
        if (picked) C.s('circle', { cx: f.x(picked[0]), cy: f.y(picked[1]), r: 5, class: 'pickpt' }, f.plot);
        const hit = C.s('rect', { x: f.m.l, y: f.m.t, width: f.pw, height: f.ph, class: 'hitarea' }, f.svg);
        hit.addEventListener('click', ev => { const pt = f.svg.createSVGPoint(); pt.x = ev.clientX; pt.y = ev.clientY; const p = pt.matrixTransform(f.svg.getScreenCTM().inverse()); picked = [f.ix(p.x), f.iy(p.y)]; draw(); });
        info();
        curve();
      }
      function info() {
        const counts = [0, 0, 0, 0]; let edge = 0; TEST.forEach(([t, fe]) => onBorder(t, fe) ? edge++ : counts[regionOf(t, fe)]++);
        let html = '';
        if (picked) { const k = regionOf(picked[0], picked[1]); const r = REG[k]; html += `<h3>Region ${['I', 'II', 'III', 'IV'][k]}: ${r.name}</h3><p class="caption">${f1(picked[0])} °C, ${f0(picked[1])} % feed</p><dl class="procdl"><dt>Active</dt><dd>${r.active}</dd><dt>Control</dt><dd>${r.cv}</dd><dt>Throughput</dt><dd>${r.tpm}</dd></dl>`; }
        else html += '<h3>Click the map</h3><p>Each region has its own set of active constraints, and therefore its own control structure.</p>';
        html += `<h3>Border search versus test grid</h3>${reading('Warm/cold border, root search', f2(sw), '°C')}${reading('Optimisations to locate it', `${R.switchSolves} (±0.01 K)`, '')}${reading('Border seen by the test grid', 'between 7 and 11', '°C')}`;
        html += `<h3>Power border at ${f0(cap)} %</h3>${[4, 7, 11].map(t => reading(`Largest feed at ${t} °C`, f1(fmax(t)), '%')).join('')}`;
        html += `<h3>Test conditions per region</h3>${reading('I / II / III / IV', counts.join(' / '), '')}${reading('On the power border', edge, '')}`;
        html += `<p class="caption">Always active in every region: superheat at the suctions, T<sub>LNG</sub> = −155 °C, minimum suction pressure, maximum seawater cooling ${cite('JS2009')}.</p>`;
        $('#rginfo').innerHTML = html;
      }
      function curve() {
        const pts = rows.map(r => [r.t, r.pm]);
        const tp = [4, 7, 11].map(t => [t, PmAt(t), `${t} °C`]);
        C.lines($('#rgcurve'), { xlim, ylim: [5.2, 7.1], xlab: 'Seawater temperature (°C)', ylab: 'Optimal Pₘ* (bar)', height: 260, series: [{ pts, cls: 's-accent', label: 'Pₘ*(d), border search' }, { pts: tp, type: 'points', cls: 's-ink', r: 5, label: 'Test-grid points' }], annotations: [{ type: 'vline', x: sw, cls: 'thin', text: 'region border', tx: sw, ty: 5.35 }].concat(tp.map(q => ({ text: q[2], tx: q[0], ty: q[1] - 0.22 }))), legend: true });
      }
      $('#rglegend').innerHTML = ['I: warm end pinches', 'II: cold end pinches', 'III: warm end + power limit', 'IV: cold end + power limit'].map((l, i) => `<span><i class="key rgk${i}"></i>${l}</span>`).join('') + '<span><i class="key tptkey"></i>Test condition (filled: on the power border)</span>';
      draw();
    })();

    $('#scentable').innerHTML = `<table class="tbl"><thead><tr><th>Step</th><th>Question</th><th>Tool that answers it</th><th>Role of a scenario set</th></tr></thead><tbody>${M.roles.map(r => `<tr><td>${r[0]}</td><td>${r[1]}</td><td>${fill(r[2])}</td><td>${fill(r[3])}</td></tr>`).join('')}</tbody></table>`;
  };
})(typeof window !== 'undefined' ? window : globalThis);
