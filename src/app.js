/* LNG Control explainer: routing, live model, pages. */
(function () {
  'use strict';
  const Th = window.Thermo, M = window.MFC, C = window.Charts, PID = window.PID, CT = window.CONTENT, DATA = window.APPDATA;
  const K = 273.15;
  const HOVER = window.matchMedia && matchMedia('(hover: hover) and (pointer: fine)').matches; // touch screens: no hover handlers (iOS would swallow the first tap)
  const $ = (q, el = document) => el.querySelector(q);
  const h = (tag, attrs = {}, html) => { const e = document.createElement(tag); for (const k in attrs) { if (k === 'class') e.className = attrs[k]; else if (k.startsWith('on')) e.addEventListener(k.slice(2), attrs[k]); else e.setAttribute(k, attrs[k]); } if (html !== undefined) e.innerHTML = html; return e; };
  const f1 = v => (+v).toFixed(1), f2 = v => (+v).toFixed(2), f3 = v => (+v).toFixed(3), f0 = v => Math.round(+v).toLocaleString('en-US');
  const tC = T => f1(T - K) + ' °C';
  const pB = P => f2(P / 1e5) + ' bar';
  const phaseName = s => s.phase === '2P' ? `two-phase, ${f1(s.beta * 100)} % vapour` : s.phase === 'L' ? 'liquid / dense liquid' : 'vapour / dense gas';

  // ---------------- state ----------------
  const S = {
    caseKey: 'base',
    over: {},          // user overrides (Tsw, Tng, toggles, compositions)
    econ: {},          // user economics overrides
    r: null, e: null,
    scale: 127 // MW Hammerfest compressor power (OGJ 2007)
  };
  function params() {
    const eo = DATA.eo && DATA.eo.stages.find(x => x.key === (S.caseKey === 'lb' ? 'sr' : 'op'));
    const base = S.caseKey === 'base' ? M.clone(M.BASE) : (S.caseKey === 'opt' || S.caseKey === 'lb') && eo ? Object.assign(M.clone(M.BASE), M.clone(eo.params)) : {};
    return Object.assign(base, M.clone(S.over));
  }
  function recompute() {
    try { S.r = M.run(params()); S.e = M.econ(S.r, S.econ); }
    catch (err) { S.r = null; S.e = null; console.error(err); }
    status();
  }
  function status() {}
  const listeners = [];
  function onChange(fn) { listeners.push(fn); }
  let pending = null;
  function changed() {
    clearTimeout(pending);
    pending = setTimeout(() => { recompute(); listeners.forEach(fn => { try { fn(); } catch (e) { console.error(e); } }); }, 60);
  }

  // ---------------- routing ----------------
  const pages = ['overview', 'plant', 'model', 'method', 'plan', 'sources'];
  const PARTS = { overview: ['goal', 'problem'], plant: ['plant', 'streams', 'equipment'], model: ['phase', 'model'], method: ['method', 'optimize', 'control'], plan: ['plan'], sources: ['sources'] };
  const ALIAS = {}; for (const [pg, parts] of Object.entries(PARTS)) parts.forEach(pt => { ALIAS[pt] = pg; });
  const rendered = {};
  function route() {
    const [key, sub] = (location.hash.slice(1) || 'overview').split('/');
    const page = pages.includes(key) ? key : ALIAS[key] || 'overview';
    const part = PARTS[page].includes(key) ? key : null;
    document.querySelectorAll('.page').forEach(p => p.hidden = p.dataset.page !== page);
    document.querySelectorAll('[data-nav]').forEach(a => { if (a.dataset.nav === page) a.setAttribute('aria-current', 'page'); else a.removeAttribute('aria-current'); });
    if (!rendered[page]) { rendered[page] = true; PARTS[page].forEach(pt => { try { R[pt] && R[pt](pt === key ? sub : undefined); } catch (e) { console.error(e); } }); }
    else if (key === 'equipment' && sub) R.equipment(sub);
    if (key === 'plant' && sub) highlightEq(sub);
    $('#sidenav').classList.remove('open'); $('#menubtn').setAttribute('aria-expanded', 'false');
    const target = part && part !== PARTS[page][0] ? document.getElementById('sec-' + part) : null;
    if (target) requestAnimationFrame(() => target.scrollIntoView({ block: 'start' })); else window.scrollTo(0, 0);
  }

  // ---------------- input widgets ----------------
  function slider(parent, o) {
    const id = 'in' + Math.random().toString(36).slice(2);
    const w = h('div', { class: 'field' });
    w.innerHTML = `<label for="${id}">${o.label}</label><div class="fieldrow"><input type="range" id="${id}" min="${o.min}" max="${o.max}" step="${o.step}" value="${o.value}"><output class="measured" for="${id}"></output></div>${o.note ? `<p class="fieldnote">${o.note}</p>` : ''}`;
    const inp = $('input', w), out = $('output', w);
    const show = () => { out.textContent = (o.fmt ? o.fmt(+inp.value) : inp.value) + (o.unit ? ' ' + o.unit : ''); };
    inp.addEventListener('input', () => { show(); o.on(+inp.value); });
    show(); parent.appendChild(w);
    return { set: v => { inp.value = v; show(); }, el: inp };
  }
  function toggle(parent, o) {
    const id = 'tg' + Math.random().toString(36).slice(2);
    const w = h('div', { class: 'field check' });
    w.innerHTML = `<input type="checkbox" id="${id}" ${o.value ? 'checked' : ''}><label for="${id}">${o.label}</label>${o.note ? `<p class="fieldnote">${o.note}</p>` : ''}`;
    $('input', w).addEventListener('change', e => o.on(e.target.checked));
    parent.appendChild(w); return w;
  }
  function number(parent, o) {
    const id = 'nm' + Math.random().toString(36).slice(2);
    const w = h('div', { class: 'field num' });
    w.innerHTML = `<label for="${id}">${o.label}</label><input type="number" id="${id}" value="${o.value}" step="${o.step || 'any'}" ${o.disabled ? 'disabled' : ''}><span class="unit">${o.unit || ''}</span>${o.src ? `<p class="fieldnote">${o.src}</p>` : ''}`;
    $('input', w).addEventListener('change', e => { const v = parseFloat(e.target.value); if (isFinite(v)) o.on(v); });
    parent.appendChild(w); return w;
  }
  function reading(label, value, unit, cls = '') { return `<div class="reading ${cls}"><span class="rl">${label}</span><span class="rv measured">${value}</span><span class="ru">${unit || ''}</span></div>`; }

  const R = {};

  // ================= GOAL =================
  R.goal = function () {
    const box = $('#econinputs');
    const E = M.ECON;
    const items = [
      ['pGas', 'Gas price p_gas', 'USD/MMBtu', 'Project assumption'],
      ['etaGT', 'Gas turbine efficiency η_GT (LHV)', '–', 'GE LM6000 data: 39–41 % LHV simple cycle, ISO [6]'],
      ['hhvLhv', 'HHV / LHV of natural gas', '–', '54.0 / 48.7 MJ/kg, Engineering ToolBox [8]'],
      ['efCO2', 'CO₂ emission factor', 'kg/MMBtu (HHV)', 'US EPA GHG emission factors hub [9]'],
      ['pCO2eur', 'CO₂ price p_CO₂', 'EUR/t', 'EU ETS Dec-26 EUA, Platts 6 Nov 2026 [10]'],
      ['usdPerEur', 'Exchange rate', 'USD per EUR', 'mid-November 2026 [11]'],
      ['etaDrive', 'Motor + drive efficiency', '–', 'Assumption: 1 means drive losses are ignored'],
      ['mmbtuPerMWh', 'Energy conversion', 'MMBtu per MWh', '1 Btu = 1055.056 J']
    ];
    for (const [k, label, unit, src] of items) number(box, { label, unit, value: S.econ[k] ?? E[k], src, on: v => { S.econ[k] = v; changed(); } });
    number(box, { label: 'Mainland grid power P_grid', unit: 'MW', value: 0, src: 'Base case: no mainland supply', disabled: true, on: () => {} });
    const draw = () => {
      if (!S.e) return;
      const e = S.e;
      chain($('#convchain'), e);
      $('#econmodel').innerHTML = reading('Compressor shaft power', f3(e.Wshaft), 'MW') + reading('Fuel gas', f1(e.mmbtuH), 'MMBtu/h') + reading('Fuel cost', f0(e.costFuel), 'USD/h') + reading('CO₂', f2(e.co2), 't/h') + reading('CO₂ cost', f0(e.costCO2), 'USD/h') + reading('LNG value', f0(e.revenue), 'USD/h') + reading('J (negative = net value created)', f0(e.J), 'USD/h', 'lead');
      const k = S.scale / e.Wshaft;
      const yearH = 8000;
      $('#econplant').innerHTML = reading('Compressor power', f0(S.scale), 'MW') + reading('Fuel gas', f0(e.mmbtuH * k), 'MMBtu/h') + reading('Fuel cost', f0(e.costFuel * k), 'USD/h') + reading('CO₂', f1(e.co2 * k), 't/h') + reading('CO₂ cost', f0(e.costCO2 * k), 'USD/h') + reading('Fuel + CO₂ per year (8000 h)', f0((e.costFuel + e.costCO2) * k * yearH / 1e6), 'million USD');
      $('#econcheck').textContent = `Cross-check: compressors alone emit about ${f0(e.co2 * k * yearH / 1000)} kt CO₂ per year at ${f0(yearH)} h. Equinor expects electrification to cut about 850 kt per year for the whole plant, which also includes other power users and process heat, so the compressors are roughly ${f0(e.co2 * k * yearH / 1000 / 850 * 100)} % of it.`;
    };
    onChange(draw); draw();
  };
  function chain(el, e) {
    const steps = [
      ['Shaft power', f3(e.Wshaft) + ' MW', '÷ η_drive'],
      ['Electric power', f3(e.Wel) + ' MW', '÷ η_GT'],
      ['Fuel, LHV', f2(e.QfuelLHV) + ' MW', '× HHV/LHV'],
      ['Fuel, HHV', f2(e.QfuelHHV) + ' MW', '× 3.412'],
      ['Fuel', f1(e.mmbtuH) + ' MMBtu/h', '× $9'],
      ['Fuel cost', '$' + f0(e.costFuel) + ' /h', '']
    ];
    let html = '<ol class="chain">';
    steps.forEach(([a, b, op], i) => { html += `<li><span class="cl">${a}</span><span class="cv measured">${b}</span>${op ? `<span class="op">${op}</span>` : ''}</li>`; });
    html += `</ol><ol class="chain sub"><li><span class="cl">Fuel</span><span class="cv measured">${f1(e.mmbtuH)} MMBtu/h</span><span class="op">× ${f2(e.e.efCO2)} kg/MMBtu</span></li><li><span class="cl">CO₂</span><span class="cv measured">${f2(e.co2)} t/h</span><span class="op">× €${f2(e.e.pCO2eur)} × ${f2(e.e.usdPerEur)}</span></li><li><span class="cl">CO₂ cost</span><span class="cv measured">$${f0(e.costCO2)} /h</span></li></ol>`;
    el.innerHTML = html;
  }

  // ================= PROBLEM =================
  R.problem = function () {
    bfd($('#bfd'));
    const el = $('#swcurve'); el.innerHTML = '<p class="loading">Computing 9 operating points…</p>';
    setTimeout(() => {
      const pts = [], php = [];
      for (let t = 2; t <= 18; t += 2) {
        const r = M.run(Object.assign(M.clone(M.BASE), { condensePR: true, Tsw: t }));
        pts.push([t, r.Wcomp / 1e6]); php.push([t, r.PhPR]);
      }
      C.lines(el, { xlim: [2, 18], ylim: [Math.min(...pts.map(p => p[1])) * 0.98, Math.max(...pts.map(p => p[1])) * 1.02], xlab: 'Seawater cooler outlet temperature (°C)', ylab: 'Total compressor power (MW)', series: [{ pts, cls: 's-accent' }, { pts: pts.map((p, i) => [p[0], p[1], i % 2 === 0 ? f1(php[i][1]) + ' bar' : '']), type: 'points', cls: 's-accent', labels: true }], height: 300 });
    }, 50);
    $('#difftable').innerHTML = `<table class="tbl cmp"><thead><tr><th></th><th>Hammerfest System 25</th><th>Jensen &amp; Skogestad (2006)</th><th>Our model</th></tr></thead><tbody>${DATA.diffs.map(d => `<tr><td>${d[0]}</td><td>${d[1]}</td><td>${d[2]}</td><td>${d[3]}</td></tr>`).join('')}</tbody></table>`;
  };
  function bfd(el) {
    const W = 1080, H = 430, bw = 222, bh = 56, gx = 44, gy = 44, x0 = 30, y0 = 16;
    const svg = C.s('svg', { viewBox: `0 0 ${W} ${H}`, class: 'bfd', role: 'img', 'aria-label': 'Block flow diagram of Hammerfest LNG' });
    const defs = C.s('defs', {}, svg); const mk = C.s('marker', { id: 'bfdarr', viewBox: '0 0 10 10', refX: 9, refY: 5, markerWidth: 7, markerHeight: 7, orient: 'auto-start-reverse' }, defs); C.s('path', { d: 'M0,0L10,5L0,10z', class: 'arrowhead' }, mk);
    const pos = (c, r) => [x0 + c * (bw + gx), y0 + r * (bh + gy)];
    const path = (pts, cls) => C.s('path', { d: 'M' + pts.map(p => p.join(',')).join('L'), class: 'bfdln ' + (cls || ''), fill: 'none', 'marker-end': 'url(#bfdarr)' }, svg);
    const rows = [
      [['Inlet, slug catcher', 'out'], ['CO₂ removal', 'out'], ['Dehydration', 'out'], ['Mercury removal', 'out']],
      [['Precooling to −50 °C', 'pr'], ['Scrub column', 'out'], ['Liquefaction to −80 °C', 'lr'], ['Subcooling to −155 °C', 'sr']],
      [['LNG expander', 'out'], ['N₂ removal column', 'out'], ['LNG storage, export', 'out'], ['End-flash gas to fuel', 'out']],
      [['Fractionation, make-up', 'out'], ['Seawater heat sink', 'sw'], ['Compressor motors 127 MW', 'gt'], ['5 gas-turbine generators', 'gt']]
    ];
    for (let r = 0; r < 3; r++) for (let c = 0; c < 3; c++) { if (r === 2 && c === 2) continue; const [x, y] = pos(c, r); path([[x + bw, y + bh / 2], [x + bw + gx - 2, y + bh / 2]]); }
    for (let r = 0; r < 2; r++) { const [x, y] = pos(3, r); const [x1] = pos(0, r + 1); path([[x + bw / 2, y + bh], [x + bw / 2, y + bh + gy / 2], [x1 + bw / 2, y + bh + gy / 2], [x1 + bw / 2, y + bh + gy - 2]]); }
    { const [x, y] = pos(1, 2); const [x3] = pos(3, 2); path([[x + bw / 2, y], [x + bw / 2, y - 8], [x3 + bw / 2, y - 8], [x3 + bw / 2, y - 2]], 'fuel'); }
    { const [x, y] = pos(3, 2); path([[x + bw / 2, y + bh], [x + bw / 2, y + bh + gy - 2]], 'fuel'); }
    { const [x, y] = pos(3, 3); path([[x, y + bh / 2], [x - gx + 2, y + bh / 2]], 'gt'); }
    rows.forEach((row, r) => row.forEach(([t, cls], c) => { const [x, y] = pos(c, r); C.s('rect', { x, y, width: bw, height: bh, rx: 6, class: 'bfdbox ' + cls }, svg); C.s('text', { x: x + 12, y: y + bh / 2 + 5, class: 'bfdtx' }, svg).textContent = t; }));
    C.s('text', { x: x0, y: H - 8, class: 'bfdnote' }, svg).textContent = 'Coloured blocks: System 25 and its utilities. Dashed grey: outside our scope. 4.3 Mt LNG per year; 234 kWh per tonne of LNG.';
    el.innerHTML = ''; el.appendChild(svg);
  }

  // ================= PLANT (P&ID) =================
  let pidSvg = null;
  R.plant = function (sub) {
    const bar = $('#pidbar');
    const layers = [['pr', 'Precooling (blue)'], ['lr', 'Liquefaction (purple)'], ['sr', 'Subcooling (red)'], ['gas', 'Feed gas and LNG'], ['to', 'Ratio controls (FF) and System 27'], ['ctl', 'Control structure (CV ↔ MV)']];
    layers.forEach(([k, lab]) => toggle(bar, { label: lab, value: true, on: v => pidSvg && pidSvg.classList.toggle('hide-' + k, !v) }));
    toggle(bar, { label: 'Stream T and P on the lines', value: false, on: v => pidSvg && pidSvg.classList.toggle('show-num', v) });
    toggle(bar, { label: 'Animate flow', value: false, on: v => pidSvg && pidSvg.classList.toggle('anim', v) });
    drawPID($('#pid'));
    const zb = h('div', { class: 'zoombar' });
    const zoom = f => { const vb = pidView; const cx = vb.x + vb.w / 2, cy = vb.y + vb.h / 2; vb.w = Math.min(PID.W, Math.max(300, vb.w * f)); vb.h = vb.w * PID.H / PID.W; vb.x = cx - vb.w / 2; vb.y = cy - vb.h / 2; applyView(); };
    [['Zoom in', () => zoom(0.75)], ['Zoom out', () => zoom(1 / 0.75)], ['Fit sheet', () => { Object.assign(pidView, { x: 0, y: 0, w: PID.W, h: PID.H }); applyView(); }]].forEach(([t, fn]) => { const b = h('button', { class: 'btn', type: 'button' }, t); b.addEventListener('click', fn); zb.appendChild(b); });
    zb.appendChild(h('span', { class: 'fieldnote' }, 'Drag the drawing to pan.'));
    bar.appendChild(zb);
    $('#pidlegend').innerHTML = [['feed', 'Feed gas (yellow)'], ['lng', 'NG after liquefaction, LNG (gold)'], ['pr', 'Precooling refrigerant (PR)'], ['lr', 'Liquefaction refrigerant (LR)'], ['sr', 'Subcooling refrigerant (SR)'], ['s27', 'From System 27 (make-up, own composition)'], ['sw', 'Seawater']].map(([c, l]) => `<span><i class="key s-${c}"></i>${l}</span>`).join('') + '<span><i class="tagkey act"></i>Active constraint: CV held at its limit</span><span><i class="tagkey soc"></i>Unconstrained DOF: self-optimizing CV to select</span><span><i class="tagkey ratio"></i>Ratio controller (FF)</span>';
    pidInfo(null);
    onChange(() => pidInfo(currentInfo));
    if (sub) highlightEq(sub);
  };
  let currentInfo = null, dragMoved = false;
  const pidView = { x: 0, y: 0, w: 0, h: 0 };
  function applyView() { if (pidSvg) pidSvg.setAttribute('viewBox', `${pidView.x} ${pidView.y} ${pidView.w} ${pidView.h}`); }
  function drawPID(el) {
    Object.assign(pidView, { x: 0, y: 0, w: PID.W, h: PID.H });
    const svg = C.s('svg', { viewBox: `0 0 ${PID.W} ${PID.H}`, class: 'pidsvg', role: 'img', 'aria-label': 'System 25 flowsheet' });
    const defs = C.s('defs', {}, svg);
    ['feed', 'lng', 'pr', 'lr', 'sr', 's27', 'sig'].forEach(c => { const mk = C.s('marker', { id: 'ar-' + c, viewBox: '0 0 10 10', refX: 8, refY: 5, markerWidth: 5, markerHeight: 5, orient: 'auto' }, defs); C.s('path', { d: 'M0,0L10,5L0,10z', class: 'mk s-' + c }, mk); });
    // shaded precooling area and boundary frames like the original
    C.s('rect', { x: 200, y: 480, width: 575, height: 300, class: 'zone' }, svg);
    C.s('rect', { x: 540, y: 790, width: 1250, height: 330, class: 'zone' }, svg);
    C.s('rect', { x: 20, y: 40, width: 1780, height: 1290, class: 'sheet' }, svg);
    const lay = { feed: 'gas', lng: 'gas', fuel: 'gas', pr: 'pr', lr: 'lr', sr: 'sr', s27: 'to', sig: 'to' };
    for (const l of PID.L) {
      if (l.hidden) continue;
      const d = 'M' + l.pts.map(p => p.join(',')).join('L');
      const g = C.s('g', { class: 'ln-g layer-' + lay[l.cls] }, svg);
      C.s('path', { d, class: 'pl s-' + l.cls + (l.thin ? ' thin' : ''), 'marker-end': l.arrow ? `url(#ar-${l.cls})` : null }, g);
      const hit = C.s('path', { d, class: 'hit', tabindex: 0 }, g);
      const info = { kind: 'line', l };
      if (HOVER) hit.addEventListener('mouseenter', () => pidInfo(info)); hit.addEventListener('focus', () => pidInfo(info));
      hit.addEventListener('click', () => { if (!dragMoved) pidInfo(info, true); });
    }
    for (const e of PID.E) {
      const layer = { comp: 0 }[e.type];
      const cls = e.type === 'takeoff' || e.id.startsWith('rv-') ? 'to' : e.id.startsWith('pr') || e.id.startsWith('td') || e.id.startsWith('lv') || e.id.startsWith('pc') ? 'pr' : e.id.startsWith('lr') || e.id === 'lchx' ? 'lr' : e.id.startsWith('sr') || e.id === 'schx' ? 'sr' : e.type === 'hhc' || ['reflux', 'refluxpump', 'reboiler', 'botpump'].includes(e.id) ? 'hhc' : e.type === 'takeoff' ? 'to' : 'gas';
      const g = C.s('g', { class: `eq eq-${e.type} layer-${cls}`, tabindex: 0, role: 'button', 'aria-label': e.name, 'data-id': e.id }, svg);
      if (e.type !== 'gtgbox') C.s('circle', { cx: e.type === 'pfhe' || e.type === 'swhe' ? e.x + (e.w || 0) / 2 : e.x, cy: e.type === 'pfhe' || e.type === 'swhe' ? e.y + (e.h || 0) / 2 : e.y, r: e.type === 'pfhe' || e.type === 'swhe' ? Math.max(e.w, e.h) * 0.6 : 30, class: 'eqhit' }, g);
      drawEq(g, e);
      const info = { kind: 'eq', e };
      if (HOVER) g.addEventListener('mouseenter', () => pidInfo(info)); g.addEventListener('focus', () => pidInfo(info));
      g.addEventListener('click', () => { if (!dragMoved) pidInfo(info, true); });
      g.addEventListener('keydown', ev => { if (ev.key === 'Enter') location.hash = 'equipment/' + e.eq; });
      g.addEventListener('dblclick', () => { location.hash = 'equipment/' + e.eq; });
    }
    for (const l of PID.L) {
      if (l.hidden || !l.st || !S.r || !S.r.pts[l.st]) continue;
      let best = 0, bi = 0; for (let i = 1; i < l.pts.length; i++) { const d = Math.hypot(l.pts[i][0] - l.pts[i - 1][0], l.pts[i][1] - l.pts[i - 1][1]); if (d > best) { best = d; bi = i; } }
      if (best < 60) continue;
      const [x0, y0] = l.pts[bi - 1], [x1, y1] = l.pts[bi], st = S.r.pts[l.st];
      const t = C.s('text', { x: (x0 + x1) / 2 + (x0 === x1 ? 8 : 0), y: (y0 + y1) / 2 - (y0 === y1 ? 6 : 0), class: 'stlab' }, svg);
      t.textContent = `${f1(st.T - K)} °C · ${f1(st.P / 1e5)} bar`;
    }
    for (const t of PID.G || []) {
      const g = C.s('g', { class: `ctag ${t.kind} layer-ctl`, tabindex: 0, role: 'button', 'aria-label': `${t.t}: ${t.cv}` }, svg);
      C.s('line', { x1: t.x, y1: t.y, x2: t.ax, y2: t.ay, class: 'ctlead' }, g);
      C.s('circle', { cx: t.x, cy: t.y, r: 13, class: 'ctbub' }, g);
      const tt = C.s('text', { x: t.x, y: t.y + 4, class: 'cttx', 'text-anchor': 'middle' }, g); tt.textContent = t.t;
      const info = { kind: 'tag', t };
      if (HOVER) g.addEventListener('mouseenter', () => pidInfo(info)); g.addEventListener('focus', () => pidInfo(info)); g.addEventListener('click', () => { if (!dragMoved) pidInfo(info, true); });
    }
    for (const t of PID.T) { const tx = C.s('text', { x: t.x, y: t.y, class: 'pidtx' + (t.small ? ' small' : '') }, svg); tx.textContent = t.s; }
    // title block
    C.s('rect', { x: 1430, y: 1230, width: 360, height: 90, class: 'tblock' }, svg);
    const tb = C.s('text', { x: 1445, y: 1265, class: 'pidtx' }, svg); tb.textContent = 'Snøhvit, System 25 (LNG)';
    const tb2 = C.s('text', { x: 1445, y: 1298, class: 'pidtx small' }, svg); tb2.textContent = 'Statoil, SAT a.s, rev 0, rebuilt';
    el.innerHTML = ''; el.appendChild(svg); pidSvg = svg;
    const ptrs = new Map(); let drag = null, pinch = null;
    const toSvg = (cx, cy) => { const r = svg.getBoundingClientRect(); return [pidView.x + (cx - r.left) / r.width * pidView.w, pidView.y + (cy - r.top) / r.height * pidView.h]; };
    svg.addEventListener('pointerdown', ev => {
      if (ev.pointerType === 'mouse' && ev.button !== 0) return;
      ptrs.set(ev.pointerId, [ev.clientX, ev.clientY]); dragMoved = false;
      if (ptrs.size === 1) drag = { x: ev.clientX, y: ev.clientY, vx: pidView.x, vy: pidView.y };
      if (ptrs.size === 2) { const [a, b] = [...ptrs.values()]; pinch = { d: Math.hypot(a[0] - b[0], a[1] - b[1]), w: pidView.w, c: toSvg((a[0] + b[0]) / 2, (a[1] + b[1]) / 2) }; drag = null; }
    });
    window.addEventListener('pointermove', ev => {
      if (!ptrs.has(ev.pointerId)) return; ptrs.set(ev.pointerId, [ev.clientX, ev.clientY]);
      if (pinch && ptrs.size >= 2) {
        const [a, b] = [...ptrs.values()]; const d = Math.hypot(a[0] - b[0], a[1] - b[1]);
        const w = Math.min(PID.W, Math.max(250, pinch.w * pinch.d / Math.max(d, 1))); const hgt = w * PID.H / PID.W;
        const fx = (pinch.c[0] - pidView.x) / pidView.w, fy = (pinch.c[1] - pidView.y) / pidView.h;
        Object.assign(pidView, { x: pinch.c[0] - fx * w, y: pinch.c[1] - fy * hgt, w, h: hgt }); dragMoved = true; applyView(); return;
      }
      if (!drag) return;
      const k = pidView.w / svg.getBoundingClientRect().width; const dx = ev.clientX - drag.x, dy = ev.clientY - drag.y;
      if (Math.abs(dx) + Math.abs(dy) > 6) dragMoved = true;
      if (dragMoved) { pidView.x = drag.vx - dx * k; pidView.y = drag.vy - dy * k; applyView(); }
    });
    const up = ev => { ptrs.delete(ev.pointerId); if (ptrs.size < 2) pinch = null; if (!ptrs.size) drag = null; };
    window.addEventListener('pointerup', up); window.addEventListener('pointercancel', up);
  }
  function drawEq(g, e) {
    const S_ = C.s;
    const lab = (x, y, t, a = 'middle') => { const tx = S_('text', { x, y, class: 'eqlab', 'text-anchor': a }, g); tx.textContent = t; };
    switch (e.type) {
      case 'cooler': case 'cooler2':
        S_('circle', { cx: e.x, cy: e.y, r: 18, class: 'eqbody' }, g);
        S_('path', { d: `M${e.x - 11},${e.y}l5,-8l6,16l6,-16l5,8`, class: 'eqline sw' }, g);
        if (e.type === 'cooler') S_('path', { d: `M${e.x - 34},${e.y + 1}L${e.x + 34},${e.y + 1}`, class: 'pl s-sw thin', 'marker-end': 'url(#ar-pr)' }, g);
        break;
      case 'pfhe': S_('rect', { x: e.x, y: e.y, width: e.w, height: e.h, class: 'eqbody hxbox' }, g); lab(e.x + e.w / 2, e.y + e.h / 2 + 7, e.id === 'pc-ng' ? 'NG' : 'LR + SR'); break;
      case 'swhe': {
        S_('rect', { x: e.x, y: e.y, width: e.w, height: e.h, class: 'eqbody hxbox' }, g);
        const n = e.coils.length; e.coils.forEach((c, i) => { const cx = e.x + 15 + i * ((e.w - 30) / Math.max(1, n - 1)); let d = `M${cx},${e.y + e.h - 4}`; for (let k = 0; k < 6; k++) d += `l${k % 2 ? -7 : 7},-${(e.h - 8) / 6}`; S_('path', { d, class: 'pl thin s-' + c }, g); });
        lab(e.x + e.w / 2, e.y + e.h + 16, e.id === 'lchx' ? 'Liquefaction SWHE' : 'Subcooling SWHE'); break;
      }
      case 'drumV': { const hh = e.h || 56; S_('rect', { x: e.x - 12, y: e.y - hh / 2, width: 24, height: hh, rx: 10, class: 'eqbody' }, g); break; }
      case 'drumH': S_('rect', { x: e.x - 40, y: e.y - 14, width: 80, height: 28, rx: 13, class: 'eqbody' }, g); break;
      case 'auxhx': S_('rect', { x: e.x - 36, y: e.y - 14, width: 22, height: 28, class: 'eqbody' }, g); S_('rect', { x: e.x - 12, y: e.y - 30, width: 22, height: 60, rx: 9, class: 'eqbody' }, g); break;
      case 'comp': S_('path', { d: `M${e.x - 16},${e.y - 18}L${e.x + 16},${e.y - 8}L${e.x + 16},${e.y + 8}L${e.x - 16},${e.y + 18}z`, class: 'eqbody' }, g); g.appendChild(S_('title')).textContent = e.name; { const t = S_('text', { x: e.x, y: e.below ? e.y + 44 : e.y - 26, class: 'eqlab pw', 'text-anchor': 'middle', 'data-pw': e.pw }, g); t.textContent = ''; } break;
      case 'motor': S_('circle', { cx: e.x, cy: e.y, r: 13, class: 'eqbody' }, g); lab(e.x, e.y + 5, 'M'); break;
      case 'valve': { const v = e.v; const d = v ? `M${e.x - 8},${e.y - 10}L${e.x + 8},${e.y - 10}L${e.x - 8},${e.y + 10}L${e.x + 8},${e.y + 10}z` : `M${e.x - 10},${e.y - 8}L${e.x - 10},${e.y + 8}L${e.x + 10},${e.y - 8}L${e.x + 10},${e.y + 8}z`; S_('path', { d, class: 'eqbody' }, g); break; }
      case 'turb': S_('path', { d: `M${e.x - 18},${e.y - 30}L${e.x + 6},${e.y - 12}L${e.x + 6},${e.y + 12}L${e.x - 18},${e.y + 34}z`, class: 'eqbody' }, g); S_('line', { x1: e.x + 6, y1: e.y, x2: e.x + 36, y2: e.y, class: 'eqline' }, g); S_('circle', { cx: e.x + 54, cy: e.y, r: 18, class: 'eqbody' }, g); lab(e.x + 54, e.y + 5, 'G'); break;
      case 'column': S_('rect', { x: e.x - 18, y: e.y - 100, width: 36, height: 200, rx: 14, class: 'eqbody' }, g); S_('path', { d: `M${e.x - 18},${e.y - 70}L${e.x + 18},${e.y - 30}M${e.x + 18},${e.y - 70}L${e.x - 18},${e.y - 30}`, class: 'eqline' }, g); lab(e.x + 30, e.y + 70, 'NRU, 1.3 bar', 'start'); break;
      case 'hhc': S_('rect', { x: e.x - 15, y: e.y - 95, width: 30, height: 190, rx: 12, class: 'eqbody' }, g); for (let k = 0; k < 7; k++) S_('line', { x1: e.x - 15, x2: e.x + 15, y1: e.y - 70 + k * 22, y2: e.y - 70 + k * 22, class: 'eqline' }, g); lab(e.x - 22, e.y + 110, 'Scrub column', 'start'); break;
      case 'pump': S_('circle', { cx: e.x, cy: e.y, r: 12, class: 'eqbody' }, g); break;
      case 'exch': case 'exch2': S_('rect', { x: e.x - 30, y: e.y - 17, width: 60, height: 34, class: 'eqbody' }, g); break;
      case 'takeoff': S_('circle', { cx: e.x, cy: e.y, r: 16, class: 'eqbody takeoff' }, g); lab(e.x, e.y + 5, e.id.startsWith('ff-') ? 'FF' : 'FF'); break;
      case 'boundary': S_('path', { d: `M${e.x - 12},${e.y - 10}L${e.x + 12},${e.y - 10}L${e.x},${e.y + 10}z`, class: 'eqbody' }, g); break;
      case 'gtgbox': S_('rect', { x: e.x - 70, y: e.y - 40, width: 200, height: 80, rx: 8, class: 'eqbody gtg' }, g); lab(e.x + 30, e.y - 8, 'Power island'); lab(e.x + 30, e.y + 14, '5 × GTG, fuel = own gas'); break;
    }
  }
  function stateOf(key) { return S.r && key ? S.r.pts[key] : null; }
  function pidInfo(info, sticky) {
    const el = $('#pidinfo'); if (!el) return;
    if (sticky) currentInfo = info;
    if (!info) { el.innerHTML = '<p class="muted">' + (HOVER ? 'Hover a line, a unit or a tag; click to keep it here.' : 'Tap a line, a unit or a tag. Drag to pan, pinch to zoom.') + '</p>'; updatePw(); return; }
    if (info.kind === 'tag') {
      const t = info.t, kindName = { act: 'Active constraint', soc: 'Unconstrained degree of freedom', reg: 'Regulatory loop' }[t.kind];
      el.innerHTML = `<h3>${t.t}: ${kindName}</h3>${reading('Controlled variable (CV)', t.cv, '')}${reading('Manipulated variable (MV)', t.mv, '')}<p class="caption">${t.note.replace('[JS2006]', `<a class="cite" href="#sources">[${DATA.critSrc.JS2006}]</a>`)}</p><p class="caption">Jensen &amp; Skogestad count 26 MVs, 12 active constraints and 13 unconstrained DOF, of which 4 remain in operation when compositions are fixed.</p>`;
      updatePw(); return;
    }
    if (info.e && /^(ff-|rv-)/.test(info.e.id)) {
      const n = info.e.id.endsWith('27') || info.e.id === 'ff-3' ? 3 : +info.e.id.slice(-1);
      const rc = window.FS.build(S.r).ratio[n - 1];
      el.innerHTML = `<h3>${rc.id}: ratio control, ${rc.at}</h3>${reading('Measured (wild) flow', rc.wild, '')}${reading('Make-up from', rc.from, '')}${reading('Into', rc.to, '')}${reading('Manipulated', rc.valve, '')}${reading('Make-up ratio r (base case)', f2(rc.r), '')}<p class="caption">FF = flow-fraction (ratio) controller: setpoint F<sub>make-up</sub> = r · F<sub>wild</sub>. One valve, on the make-up line. At steady state the make-up only replaces losses; changing r is how the loop composition is moved. ${n === 3 ? 'System 27 is the nitrogen-removal system: this stream is liquefied product without N₂ (C₁ 91.3 %, C₂ 5.9 %, C₃ 2.8 %).' : ''}</p><p><a href="#equipment/takeoff">Open the ratio-control page</a></p>`;
      updatePw(); return;
    }
    if (info.kind === 'line') {
      const st = stateOf(info.l.st);
      el.innerHTML = `<h3>${info.l.name}</h3>` + (st ? reading('Temperature', f1(st.T - K), '°C') + reading('Pressure', f2(st.P / 1e5), 'bar') + `<p class="phase">${phaseName(st)}</p><p class="caption">Model state <code>${info.l.st}</code>, base case.</p>` : '<p class="muted">No model state for this line (outside the model boundary or a local loop).</p>');
    } else {
      const e = info.e, c = CT.EQ[e.eq];
      let extra = '';
      if (e.pw && S.r) { const cp = S.r.comp[e.pw]; extra = reading('Shaft power', f3(cp.W / 1e6), 'MW') + reading('Suction', `${f1(cp.T1 - K)} °C, ${f2(cp.P1)}`, 'bar') + reading('Discharge', `${f1(cp.T2 - K)} °C, ${f2(cp.P2)}`, 'bar'); }
      if ((e.id === 'lchx' || e.id === 'schx' || e.id.startsWith('pc-')) && S.r) {
        const ids = e.id === 'lchx' ? ['LCHX'] : e.id === 'schx' ? ['SCHX'] : ['PCHX1', 'PCHX2'];
        extra = ids.map(id => { const x = S.r.hx.find(q => q.id === id); return reading(id + ' duty', f2(x.Qhot / 1e6), 'MW') + reading(id + ' min ΔT', f2(x.dTmin), 'K', x.dTmin > 0 ? '' : 'bad'); }).join('');
      }
      const map = { 'pr-k1': ['pr1'], 'pr-k2': ['pr2'], 'lr-k': ['lr'], 'sr-k1': ['sr1'], 'sr-k2': ['sr2'], 'pr-c1': ['swPR'], 'pr-c2': ['swPR'], 'lr-c': ['swLR'], 'sr-ic': ['swSRic'], 'sr-ac': ['swSRac'], 'pc-ng': ['NGPC-MP', 'NGPC-LP'], 'pc-ref': ['RPC-MP', 'RPC-LP'], lchx: ['LCHX'], schx: ['SCHX'], 'lng-out': ['SCHX'], lv1: ['lvMP'], lv3: ['lvMP'], lv2: ['lvLP'], lv4: ['lvLP'], 'lr-jt': ['jtLR'], 'sr-byp': ['jtSR'], 'lr-drum': ['sepLR'], 'sr-drum': ['sepSR'], td1: ['drMP'], td3: ['drMP'], td2: ['drLP'], td4: ['drLP'], 'pr-acc': ['acc'], 'pr-sd-mp': ['sdMP'], 'pr-sd-lp': ['sdLP'], 'lr-sd': ['sdLR'], 'sr-sd': ['sdSR'] };
      let sheet = '';
      if (S.r && map[e.id]) { const fs = window.FS.build(S.r); sheet = map[e.id].map(id => fs.units.find(u => u.id === id)).filter(Boolean).map(u => unitSheet(u, fs)).join(''); }
      el.innerHTML = `<h3>${e.name}</h3>${sheet || `<p>${c ? c.what.split('. ')[0] + '.' : ''}</p>${extra}`}<p><a href="#equipment/${e.eq}">Open the ${c ? c.title.toLowerCase() : 'equipment'} page</a></p>`;
    }
    updatePw();
  }
  function updatePw() { if (!pidSvg || !S.r) return; pidSvg.querySelectorAll('[data-pw]').forEach(t => { const c = S.r.comp[t.dataset.pw]; t.textContent = c ? f2(c.W / 1e6) + ' MW' : ''; }); }
  function highlightEq(eqKey) {
    if (!pidSvg) return;
    pidSvg.querySelectorAll('.eq').forEach(g => g.classList.remove('hl'));
    PID.E.filter(e => e.eq === eqKey || e.id === eqKey).forEach(e => { const g = pidSvg.querySelector(`[data-id="${e.id}"]`); if (g) g.classList.add('hl'); });
  }

  // ================= EQUIPMENT =================
  R.equipment = function (sub) {
    const key = CT.EQ[sub] ? sub : CT.ORDER[0];
    const menu = $('#eqmenu');
    menu.innerHTML = CT.ORDER.map(k => `<a href="#equipment/${k}" ${k === key ? 'aria-current="page"' : ''}>${CT.EQ[k].title}</a>`).join('');
    const c = CT.EQ[key];
    const body = $('#eqbody');
    body.innerHTML = `<h2>${c.title}</h2><p class="count">${c.count}</p><p class="lead">${c.what}</p>
      <div id="cut"></div>
      <h3>How it works</h3><ul class="tight">${c.physics.map(x => `<li>${x}</li>`).join('')}</ul>
      <div class="cols2"><div><h3>Inputs</h3><ul class="tight">${c.inputs.map(x => `<li>${x}</li>`).join('')}</ul></div><div><h3>Outputs</h3><ul class="tight">${c.outputs.map(x => `<li>${x}</li>`).join('')}</ul></div></div>
      <h3>Constraints, and why they exist</h3><ol class="cons">${c.constraints.map(([a, b]) => `<li><b>${a}</b><span>${b}</span></li>`).join('')}</ol>
      <h3>Phase behaviour</h3><p>${c.phase}</p>
      <div id="eqx"></div>
      <p><a href="#plant/${key}">Show these units on the P&amp;ID</a></p>
      <div id="eqcalc"></div>`;
    eqxRender($('#eqx'), key);
    cutRender($('#cut'), key);
    if (c.calc) calcWidget($('#eqcalc'), c.calc);
  };
  // ---------- cutaway drawings (src/cutaway.js): one drawing per unit, numbers from the current case ----------
  const CUTV = (() => {
    const CC = { ng: 'var(--s-lng)', pr: 'var(--s-pr)', lr: 'var(--s-lr)', sr: 'var(--s-sr)', feed: 'var(--s-feed)', s27: 'var(--s-s27)' };
    const cmp = (c, a, b, W, stage, stage2, color) => window.CUT.compressor({ color, Tin: c.T(a), Tout: c.T(b), Pin: c.P(a), Pout: c.P(b), W, ratio: c.P(b) / c.P(a), eta: c.r.p.eta, stage, stage2 });
    const dew = (z, Pbar) => Th.satT(z, Pbar * 1e5, 'dew') - K;
    return {
      compressor: [
        { name: 'PR, LP + HP casing', pic: c => cmp(c, 'prLPv', 'prDis', (c.r.comp.pr1.W + c.r.comp.pr2.W) / 1e6, '2 casings', `LP ${f2(c.r.comp.pr1.W / 1e6)} + HP ${f2(c.r.comp.pr2.W / 1e6)} MW`, CC.pr),
          steps: c => [`LP vapour (${f0(c.F('prLPv'))} mol/s, ${f1(c.T('prLPv'))} °C, ${f2(c.P('prLPv'))} bar) enters the LP casing and leaves at ${f2(c.P('prLPdis'))} bar and ${f1(c.T('prLPdis'))} °C.`,
            `Between the casings it mixes with the colder MP vapour (${f0(c.F('prMPv'))} mol/s at ${f1(c.T('prMPv'))} °C), so the HP casing takes in ${f1(c.T('prMix'))} °C instead of ${f1(c.T('prLPdis'))} °C.`,
            `The HP casing compresses all ${f0(c.F('prMix'))} mol/s to ${f2(c.P('prDis'))} bar; it leaves at ${f1(c.T('prDis'))} °C for the seawater condensers.`,
            'The MP vapour is compressed only from the middle pressure: part of the load is taken at a warmer, cheaper level. That is the gain of two pressure levels.'],
          why: 'PR power rises with seawater temperature: the condensing pressure must follow the bubble pressure at the cooler outlet, so the HP casing ratio rises.',
          path: { cyc: 'pr', pairs: [['prLPv', 'prLPdis', 'LP in', 'LP out'], ['prMix', 'prDis', 'HP in', 'HP out']] } },
        { name: 'LR', pic: c => cmp(c, 'lrRet', 'lrDis', c.r.comp.lr.W / 1e6, '1 casing', '', CC.lr),
          steps: c => [`Superheated LR vapour from the liquefaction SWHE shell (${f1(c.T('lrRet'))} °C, ${f2(c.P('lrRet'))} bar) enters through the suction drum.`,
            `One casing, pressure ratio ${f2(c.P('lrDis') / c.P('lrRet'))}: the gas heats to ${f1(c.T('lrDis'))} °C from the work of compression.`,
            'The hot vapour goes to the seawater cooler, then to the refrigerant precooler.'],
          why: 'The LR flow follows from the energy balance of the liquefaction SWHE, so LR power is set by the load on that exchanger, not chosen directly.',
          path: { cyc: 'lr', pairs: [['lrRet', 'lrDis', 'in', 'out']] } },
        { name: 'SR, two stages', pic: c => cmp(c, 'srRet', 'srDis2', (c.r.comp.sr1.W + c.r.comp.sr2.W) / 1e6, '2 stages + intercooler', `st. 1 ${f2(c.r.comp.sr1.W / 1e6)} + st. 2 ${f2(c.r.comp.sr2.W / 1e6)} MW`, CC.sr),
          steps: c => [`Cold SR vapour from the subcooling SWHE shell (${f1(c.T('srRet'))} °C, ${f2(c.P('srRet'))} bar) is compressed in stage 1 to ${f2(c.P('srDis1'))} bar, ${f1(c.T('srDis1'))} °C.`,
            `The seawater intercooler takes it back to ${f1(c.T('srIC'))} °C. Compression work grows with suction temperature, so this saves stage-2 power.`,
            `Stage 2 compresses to ${f2(c.P('srDis2'))} bar (${f1(c.T('srDis2'))} °C); the aftercooler returns it to ${f1(c.T('srSW'))} °C.`,
            `Overall ratio ${f1(c.P('srDis2') / c.P('srRet'))}: in one stage the discharge temperature would exceed the material limit.`],
          why: c => `Heat at ${f0(c.T('ng4'))} °C has to be lifted to seawater temperature. The minimum work per unit of heat, (T<sub>H</sub> − T<sub>L</sub>)/T<sub>L</sub>, is ${f2((c.r.p.Tsw - c.T('ng4')) / (c.T('ng4') + K))} here, far more than at the precooling level.`,
          path: { cyc: 'sr', pairs: [['srRet', 'srDis1', 'st. 1 in', 'st. 1 out'], ['srIC', 'srDis2', 'st. 2 in', 'st. 2 out']] } }],
      swcooler: [
        { name: 'PR condensers', pic: c => window.CUT.swcooler({ Tin: c.T('prDis'), Tout: c.T('prLiq'), condense: true, vfOut: c.vf('prLiq'), Q: (c.U('swPR').Q || 0) / 1e6, next: 'accumulator and precoolers' }),
          steps: c => [`PR vapour at ${f1(c.T('prDis'))} °C is first cooled to its dew point, ${f1(dew(c.r.z.pr, c.P('prLiq')))} °C at ${f2(c.P('prLiq'))} bar (desuperheating).`,
            'It then condenses over a temperature glide, from the dew point down to the bubble point. This latent heat is most of the duty.',
            `PR leaves at ${f1(c.T('prLiq'))} °C with ${f1(c.vf('prLiq') * 100)} % vapour, ${f2((c.U('swPR').Q || 0) / 1e6)} MW to the sea.`,
            'Condition: the PR pressure is at least its bubble pressure at the outlet temperature. Warmer seawater raises that pressure.'],
          why: 'Seawater to power: warmer seawater → higher PR bubble pressure → higher PR discharge pressure → higher HP casing ratio → more power.',
          path: { cyc: 'pr', pairs: [['prDis', 'prLiq', 'in', 'out']] } },
        { name: 'LR cooler', pic: c => window.CUT.swcooler({ Tin: c.T('lrDis'), Tout: c.T('lrSW'), condense: false, vfOut: 1, Q: (c.U('swLR').Q || 0) / 1e6, next: 'refrigerant precooler' }),
          steps: c => [`LR vapour at ${f1(c.T('lrDis'))} °C is cooled to ${f1(c.T('lrSW'))} °C without a phase change.`,
            `Its dew point at ${f2(c.P('lrSW'))} bar is ${f1(dew(c.r.z.lr, c.P('lrSW')))} °C, below the outlet temperature, so it condenses only later, in the refrigerant precooler.`],
          why: 'Cooling as far as seawater allows always pays, so the 11 °C outlet is an active constraint.',
          path: { cyc: 'lr', pairs: [['lrDis', 'lrSW', 'in', 'out']] } },
        { name: 'SR intercooler + aftercooler', pic: c => window.CUT.swcooler({ Tin: c.T('srDis1'), Tout: c.T('srIC'), condense: false, vfOut: 1, Q: ((c.U('swSRic').Q || 0) + (c.U('swSRac').Q || 0)) / 1e6, next: 'stage 2, then through the aftercooler to the refrigerant precooler' }),
          steps: c => [`Intercooler: ${f1(c.T('srDis1'))} → ${f1(c.T('srIC'))} °C at ${f2(c.P('srIC'))} bar.`, `Aftercooler: ${f1(c.T('srDis2'))} → ${f1(c.T('srSW'))} °C at ${f2(c.P('srSW'))} bar.`,
            'SR does not condense against seawater: the critical temperatures of N₂ (−147 °C) and CH₄ (−82.6 °C) are far below it.'],
          why: 'The intercooler lowers stage-2 work and keeps the discharge temperature below its limit.',
          path: { cyc: 'sr', pairs: [['srDis1', 'srIC', 'ic in', 'ic out'], ['srDis2', 'srSW', 'ac in', 'ac out']] } }],
      pfhe: [
        { name: 'NG precooler', pic: c => { const a = c.U('NGPC-MP'), b = c.U('NGPC-LP'); return window.CUT.platefin({ title: 'NG precooler', Q: ((a.Q || 0) + (b.Q || 0)) / 1e6, dT: Math.min(a.dTmin ?? 99, b.dTmin ?? 99), vfIn: c.vf('prJT1'), TcIn: c.T('prJT2'), TcOut: c.T('prMPv'),
            layers: [{ name: 'NG (MP)', color: CC.ng, Tin: c.T('feed'), Tout: c.T('ng1') }, { name: `PR ${f2(c.P('prMPv'))} bar`, color: CC.pr, Tin: c.T('prJT1'), Tout: c.T('prMPv'), boil: true, vf: c.vf('prJT1') }, { name: 'NG (LP)', color: CC.ng, Tin: c.T('ng1'), Tout: c.T('ng2') }, { name: `PR ${f2(c.P('prLPv'))} bar`, color: CC.pr, Tin: c.T('prJT2'), Tout: c.T('prLPv'), boil: true, vf: c.vf('prJT2') }] }); },
          steps: c => [`MP section: NG ${f1(c.T('feed'))} → ${f1(c.T('ng1'))} °C. PR boils from ${f1(c.T('prJT1'))} °C and leaves as vapour at ${f1(c.T('prMPv'))} °C.`,
            `LP section: NG ${f1(c.T('ng1'))} → ${f1(c.T('ng2'))} °C. The heavy part of the gas starts to condense: ${f1(c.vf('ng2') * 100)} % vapour leaves.`,
            'NG and PR flow against each other, so the temperature difference can be kept small along the whole core.',
            `At every point the NG must be warmer than the PR. Narrowest approach: MP ${f2(c.U('NGPC-MP').dTmin)} K, LP ${f2(c.U('NGPC-LP').dTmin)} K.`],
          why: 'The NG temperature after each section is a decision variable: colder means less work in the colder cycles, until the pinch closes. See the loss map on the Method page.' },
        { name: 'Refrigerant precooler', pic: c => { const a = c.U('RPC-MP'), b = c.U('RPC-LP'); return window.CUT.platefin({ title: 'Refrigerant precooler', Q: ((a.Q || 0) + (b.Q || 0)) / 1e6, dT: Math.min(a.dTmin ?? 99, b.dTmin ?? 99), vfIn: c.vf('prJT1'), TcIn: c.T('prJT2'), TcOut: c.T('prMPv'),
            layers: [{ name: 'LR', color: CC.lr, Tin: c.T('lrSW'), Tout: c.T('lr2') }, { name: `PR ${f2(c.P('prMPv'))} bar`, color: CC.pr, Tin: c.T('prJT1'), Tout: c.T('prMPv'), boil: true, vf: c.vf('prJT1') }, { name: 'SR', color: CC.sr, Tin: c.T('srSW'), Tout: c.T('sr2') }, { name: 'PR liquid', color: CC.pr, Tin: c.T('prLiq'), Tout: c.T('prSub2') }, { name: `PR ${f2(c.P('prLPv'))} bar`, color: CC.pr, Tin: c.T('prJT2'), Tout: c.T('prLPv'), boil: true, vf: c.vf('prJT2') }] }); },
          steps: c => [`LR leaves the MP section at ${f1(c.T('lr1'))} °C with ${f1(c.vf('lr1') * 100)} % vapour, and the LP section at ${f1(c.T('lr2'))} °C with ${f1(c.vf('lr2') * 100)} %.`,
            `SR condenses only partly: ${f1(c.vf('sr1') * 100)} % vapour after MP, ${f1(c.vf('sr2') * 100)} % after LP. It finishes condensing in the liquefaction SWHE.`,
            `PR cools its own liquid: all of it to ${f1(c.T('prSub1'))} °C; ${f0(c.F('prMPliq'))} mol/s go to the MP valves, the remaining ${f0(c.F('prLPliq'))} mol/s are cooled further to ${f1(c.T('prSub2'))} °C for the LP valves.`,
            'Every refrigerant reaches its valve already cold, so little flashes in the valve and most of the liquid boils inside an exchanger.'],
          why: 'The PR load is gas + LR + SR. If the PR does not cool enough, LR and SR enter the SWHEs warmer and need more power.' }],
      lchx: [{ name: 'Liquefaction SWHE', pic: c => { const h = c.hx('LCHX'); return window.CUT.swhe({ Q: h.Qhot / 1e6, dT: h.dTmin, tubes: [{ name: 'NG', color: CC.ng, Tin: c.T('ng2'), Tout: c.T('ng3') }, { name: 'LR', color: CC.lr, Tin: c.T('lr2'), Tout: c.T('lr3') }, { name: 'SR', color: CC.sr, Tin: c.T('sr2'), Tout: c.T('sr3') }], shell: { color: CC.lr, Tin: c.T('lrJT'), Tout: c.T('lrRet'), vf: c.vf('lrJT'), F: c.r.F.lr, P: c.P('lrJT') } }); },
        steps: c => [`NG, LR and SR rise in the tubes and leave at the top at the same temperature, ${f1(c.T('ng3'))} °C.`,
          `At the top the LR liquid expands through its JT valve to ${f2(c.P('lrJT'))} bar (${f1(c.vf('lrJT') * 100)} % flashes, ${f1(c.T('lrJT'))} °C), is spread over the shell and falls while boiling.`,
          'LR first cools itself in its own tubes before it is used as the coolant on the shell side.',
          `LR leaves the bottom as vapour at ${f1(c.T('lrRet'))} °C (dew point + 10 K) to the LR compressor.`],
        why: 'The tube outlet temperature (NG after the liquefaction SWHE) splits the load between the LR and SR cycles: moving it trades LR power against SR power.' }],
      schx: [{ name: 'Subcooling SWHE', pic: c => { const h = c.hx('SCHX'); return window.CUT.swhe({ Q: h.Qhot / 1e6, dT: h.dTmin, tubes: [{ name: 'LNG', color: CC.ng, Tin: c.T('ng3'), Tout: c.T('ng4') }, { name: 'SR', color: CC.sr, Tin: c.T('sr3'), Tout: c.T('sr4') }], shell: { color: CC.sr, Tin: c.T('srJT'), Tout: c.T('srRet'), vf: c.vf('srJT'), F: c.r.F.sr, P: c.P('srJT') } }); },
        steps: c => [`LNG and SR rise in the tubes; the LNG leaves at ${f1(c.T('ng4'))} °C, the product specification and an active constraint.`,
          `SR expands at the top to ${f2(c.P('srJT'))} bar and boils on the shell side with a wide glide, ${f1(c.T('srJT'))} → ${f1(c.T('srRet'))} °C.`,
          'That wide glide lets the SR curve follow the LNG curve over a range of about 80 K.',
          `Nitrogen in the SR (${f1(c.r.z.sr[0] * 100)} %) keeps its bubble point at low pressure cold enough; less N₂ and the pinch closes.`],
        why: 'Subcooling keeps the LNG liquid when its pressure is let down to the tanks. Cooling further than the specification only adds SR power.' }],
      jtvalve: [
        { name: 'PR level valves', pic: c => window.CUT.valve({ Tin: c.T('prSub2'), Tout: c.T('prJT2'), Pin: c.P('prSub2'), Pout: c.P('prJT2'), vf: c.vf('prJT2') }),
          steps: c => [`Cold PR liquid is forced through a restriction: pressure drops (MP to ${f2(c.P('prJT1'))} bar, LP to ${f2(c.P('prJT2'))} bar), enthalpy stays the same.`,
            `The boiling point at the new pressure is just below the liquid temperature, so only ${f1(c.vf('prJT1') * 100)} % (MP) and ${f1(c.vf('prJT2') * 100)} % (LP) flash.`,
            `The temperature drops by only ${f1(c.T('prMPliq') - c.T('prJT1'))} K (MP) and ${f1(c.T('prSub2') - c.T('prJT2'))} K (LP), because the liquid was subcooled before the valve. The drawing shows the LP valve.`],
          why: 'The valve opening holds the superheat (SH on the P&ID) or the thermosiphon drum level.',
          path: { cyc: 'pr', pairs: [['prMPliq', 'prJT1', 'MP in', 'MP out'], ['prSub2', 'prJT2', 'LP in', 'LP out']] } },
        { name: 'LR JT valve', pic: c => window.CUT.valve({ Tin: c.T('lr3'), Tout: c.T('lrJT'), Pin: c.P('lr3'), Pout: c.P('lrJT'), vf: c.vf('lrJT') }),
          steps: c => [`Subcooled LR at ${f1(c.T('lr3'))} °C and ${f2(c.P('lr3'))} bar enters at the top of the liquefaction SWHE.`,
            `It drops to ${f2(c.P('lrJT'))} bar: ${f1(c.vf('lrJT') * 100)} % flashes and the temperature falls to ${f1(c.T('lrJT'))} °C.`,
            'This cold two-phase mixture boils on the shell side while cooling the tubes.'],
          why: 'The colder the LR before the valve, the less flashes and the more cooling each mole of LR delivers in the exchanger.',
          path: { cyc: 'lr', pairs: [['lr3', 'lrJT', 'in', 'out']] } },
        { name: 'SR JT valve', pic: c => window.CUT.valve({ Tin: c.T('sr4'), Tout: c.T('srJT'), Pin: c.P('sr4'), Pout: c.P('srJT'), vf: c.vf('srJT') }),
          steps: c => { const sp = c.fs.separators.find(x => x.id === 'sepSR'); return [`Subcooled SR at ${f1(c.T('sr4'))} °C and ${f2(c.P('sr4'))} bar enters at the top of the subcooling SWHE.`,
            `It drops to ${f2(c.P('srJT'))} bar: ${f1(c.vf('srJT') * 100)} % flashes and the temperature falls to ${f1(c.T('srJT'))} °C.`,
            `The flash vapour is ${f1(sp.y[0] * 100)} % N₂: the lightest component boils off first.`]; },
          why: 'A liquid expander before this valve flashes less and produces power; see the expander page.',
          path: { cyc: 'sr', pairs: [['sr4', 'srJT', 'in', 'out']] } }],
      drum: [
        { name: 'PR thermosiphon drums', pic: c => { const d = c.fs.separators.find(x => x.id === 'drMP'); return window.CUT.drum({ mode: 'thermo', color: CC.pr, T: c.T('prJT1'), P: c.P('prJT1'), beta: d.beta }); },
          steps: c => { const a = c.fs.separators.find(x => x.id === 'drMP'), b = c.fs.separators.find(x => x.id === 'drLP'); return [`Two-phase PR from the level valves enters: ${f1(a.beta * 100)} % vapour (MP), ${f1(b.beta * 100)} % (LP). The flash vapour goes straight to the compressor.`,
            'Liquid falls by gravity into the precooler passages, boils, and the lighter mixture rises back to the drum.',
            `The flash vapour is richer in ethane (${f1(a.y[2] * 100)} % at MP) than the liquid (${f1(a.x[2] * 100)} %).`]; },
          why: 'The drum level sets how much of the precooler passage is wetted by liquid, and so how much load the precooler can take.', sep: ['drMP', 'drLP'] },
        { name: 'LR and SR separators', pic: c => { const d = c.fs.separators.find(x => x.id === 'sepSR'); return window.CUT.drum({ mode: 'sep', color: CC.sr, T: c.T('srJT'), P: c.P('srJT'), beta: d.beta }); },
          steps: c => { const a = c.fs.separators.find(x => x.id === 'sepLR'), b = c.fs.separators.find(x => x.id === 'sepSR'); return [`The mixture after each JT valve is split into vapour and liquid: LR ${f1(a.beta * 100)} % vapour, SR ${f1(b.beta * 100)} % vapour (drawn).`,
            'Both phases enter the shell through separate distributors so the tube bundle is wetted evenly, then boil together.',
            `SR vapour is rich in N₂ (${f1(b.y[0] * 100)} %); LR vapour is rich in CH₄ (${f1(a.y[1] * 100)} %).`]; },
          why: 'Uneven distribution leaves some tubes uncooled, and a local pinch appears sooner than the model predicts.', sep: ['sepLR', 'sepSR'] },
        { name: 'Suction drums', pic: c => window.CUT.drum({ mode: 'suction', color: CC.sr, T: c.T('srRet'), P: c.P('srRet'), beta: 1, SH: c.r.cold.sr.Tout - c.r.cold.sr.Tdew }),
          steps: () => ['At the design point the flow is dry vapour 10 K above its dew point; no liquid is drained.', 'In a transient (a sudden load drop, say) the superheat can disappear. The liquid then falls out in the drum instead of reaching the impeller.', 'Drum pressure = low pressure of the cycle, held by the pressure controller (PC) through the compressor. The drawing shows the SR suction drum.'],
          why: 'The four superheats are active constraints in the base case and at the optimum: this limit always shapes operation.', sh: true },
        { name: 'PR accumulator', pic: c => window.CUT.drum({ mode: 'acc', color: CC.pr, T: c.T('prLiq'), P: c.P('prLiq'), beta: 0 }),
          steps: c => [`Condensed PR from the seawater condensers: ${f0(c.F('prLiq'))} mol/s in and out at steady state (dM/dt = 0).`, 'The level moves only in transients; a dynamic model controls it, the steady-state model does not need it.', 'Make-up from System 27 (FF-3) adds to the inventory and moves the PR composition.'],
          why: 'The amount and composition of the stored PR set the PR composition, and the composition sets every PR phase boundary.' }],
      takeoff: [0, 1, 2].map(i => ({ name: ['FF-1, LR', 'FF-2, SR', 'FF-3, PR'][i],
        pic: c => { const q = c.fs.ratio[i], loop = ['lr', 'sr', 'pr'][i]; return window.CUT.ratio({ r: 0.05, Floop: c.r.F[loop], loop: loop.toUpperCase(), color: CC[loop], src: i === 2 ? 'System 27' : 'NG', src_color: i === 2 ? CC.s27 : CC.feed }); },
        steps: c => { const q = c.fs.ratio[i]; return [`Measured (wild) flow: ${q.wild}.`, `Make-up from ${q.from}, into the ${q.to}.`, 'Setpoint F<sub>make-up</sub> = r · F<sub>wild</sub>; one valve, on the make-up line. The drawing uses r = 0.05.', 'Make-up moves the loop composition toward that of its source, and every phase boundary (superheat, pinch) moves with it.']; },
        why: 'Compositions are 9 of the 13 degrees of freedom in Jensen & Skogestad; the ratio controllers are the plant\'s handle on them.' })),
      expander: [{ name: 'SR liquid expander', pic: c => { const a = c.st('sr4'), b = c.st('srJT'); const x = Th.expand(c.r.z.sr, a.T, a.P, b.P, 0.8); return window.CUT.expander({ on: true, Tin: c.T('sr4'), Pin: c.P('sr4'), Tout: x.out.T - K, W: c.r.F.sr * x.w / 1e6, vfOn: x.out.beta, vfOff: c.vf('srJT') }); },
        steps: () => ['High-pressure SR liquid turns a turbine; the generator takes the energy as electricity.', 'Because work leaves the fluid, the outlet enthalpy is lower than after a valve: colder, and less flash.', 'The base case uses the JT valve alone, as Jensen & Skogestad do; the drawing shows the expander in service at η = 0.80.'],
        why: 'With an expander the SR flash drops, the subcooling SWHE approach widens and the compressor power falls.' }],
      gtg: [{ name: 'Power island', pic: () => { const e = S.e; return window.CUT.gtg({ fuel: e.mmbtuH, cost: e.costFuel, co2: e.co2, costCO2: e.costCO2, Wel: e.Wel }); },
        steps: () => ['Electric power = sum of compressor powers (motor losses ignored) minus expander power.', 'Fuel = power / gas-turbine efficiency (0.40, LM6000 class).', 'Every MMBtu of gas burnt releases 53.06 kg CO₂, paid at the EU ETS price.'],
        why: 'This is the bridge from compressor power to cost in the objective: every MW of compression is gas burnt plus CO₂ paid for.' }]
    };
  })();
  let cutKey = null, cutSel = 0, cutHs = null, cutHooked = false;
  function cutRender(el, key) {
    if (!el) return;
    const V = CUTV[key];
    if (!V || !window.CUT) { el.innerHTML = ''; return; }
    if (cutKey !== key) { cutKey = key; cutSel = 0; cutHs = null; }
    const draw = () => {
      const box = $('#cut'); if (!box || cutKey !== key || !S.r) return;
      const v = V[Math.min(cutSel, V.length - 1)];
      let c, pic;
      try { c = (() => { const r = S.r, fs = window.FS.build(r), st = fs.stream; return { r, fs, st, T: id => st(id).T - K, P: id => st(id).P / 1e5, vf: id => st(id).vf, F: id => st(id).F, U: id => fs.units.find(u => u.id === id) || {}, hx: id => r.hx.find(x => x.id === id) }; })(); pic = v.pic(c); }
      catch (err) { box.innerHTML = ''; console.error(err); return; }
      const why = typeof v.why === 'function' ? v.why(c) : v.why;
      box.innerHTML = `<h3>Inside the unit</h3>${V.length > 1 ? `<div class="cutpick" role="group" aria-label="Unit">${V.map((x, i) => `<button type="button" class="btn" aria-pressed="${i === cutSel}" data-i="${i}">${x.name}</button>`).join('')}</div>` : ''}
        <div class="cut"><div class="cutpic"><div class="cutsvg">${pic.svg}</div>${pic.hs.map(hh => `<button type="button" class="hs${cutHs === hh.n ? ' on' : ''}" data-n="${hh.n}" style="left:${(hh.x / 440 * 100).toFixed(2)}%;top:${(hh.y / 290 * 100).toFixed(2)}%" aria-label="${hh.t}">${hh.n}</button>`).join('')}</div>
        <div class="cuttext"><p class="cuttip" aria-live="polite">${HOVER ? 'Point at' : 'Tap'} a number on the drawing for that part. Colours follow temperature (blue cold, red hot); every number and the motion follow the selected case.</p><ol class="tight">${v.steps(c).map(x => `<li>${x}</li>`).join('')}</ol><p><b>For the optimisation.</b> ${why}</p></div></div>
        ${v.path || v.sep || v.sh ? '<div class="figure cutchart"></div><p class="caption cutcap"></p>' : ''}`;
      box.querySelectorAll('.cutpick .btn').forEach(b => b.addEventListener('click', () => { cutSel = +b.dataset.i; cutHs = null; draw(); }));
      const show = n => { const hh = pic.hs.find(x => x.n === n); if (!hh) return; cutHs = n; $('.cuttip', box).innerHTML = `<b>${hh.n}. ${hh.t}.</b> ${hh.b}`; box.querySelectorAll('.hs').forEach(b => b.classList.toggle('on', +b.dataset.n === n)); };
      box.querySelectorAll('.hs').forEach(b => { b.addEventListener('click', () => show(+b.dataset.n)); if (HOVER) b.addEventListener('mouseenter', () => show(+b.dataset.n)); });
      if (cutHs) show(cutHs);
      const ch = $('.cutchart', box), cap = $('.cutcap', box);
      if (v.path) {
        const pts = [], ann = [];
        v.path.pairs.forEach(([a, b, la, lb]) => { const A = c.st(a), B = c.st(b); pts.push([A.T - K, A.P / 1e5, la, 'L'], [B.T - K, B.P / 1e5, lb]); ann.push({ type: 'seg', x1: A.T - K, y1: A.P / 1e5, x2: B.T - K, y2: B.P / 1e5, cls: 'path' }); });
        envPlot(ch, c.r.z[v.path.cyc], pts, 320, true, ann);
        cap.textContent = `Path of the ${v.path.cyc.toUpperCase()} through this unit on its phase diagram (bubble and dew lines of the ${v.path.cyc.toUpperCase()} composition in the selected case). Left of the bubble line: liquid; right of the dew line: vapour; between: two-phase.`;
      } else if (v.sep) {
        const nm = ['N₂', 'C₁', 'C₂', 'C₃'], seps = v.sep.map(id => c.fs.separators.find(x => x.id === id));
        const groups = [], ys = [], xs = [];
        seps.forEach(p => nm.forEach((n, i) => { if (p.z[i] > 1e-6) { groups.push(`${p.id === 'drMP' ? 'MP' : p.id === 'drLP' ? 'LP' : p.id === 'sepLR' ? 'LR' : 'SR'} ${n}`); ys.push(p.y[i] * 100); xs.push(p.x[i] * 100); } }));
        C.bars(ch, { groups, series: [{ label: 'Vapour y (%)', cls: 's-sr', vals: ys }, { label: 'Liquid x (%)', cls: 's-pr', vals: xs }], ylab: 'Mole fraction (%)', ymax: 105, height: 280 });
        cap.textContent = 'Composition of the vapour and liquid leaving each drum. Light components (K > 1) collect in the vapour.';
      } else if (v.sh) {
        const ks = [['pr1', 'PR MP'], ['pr2', 'PR LP'], ['lr', 'LR'], ['sr', 'SR']];
        C.bars(ch, { groups: ks.map(k => k[1]), series: [{ label: 'Suction superheat (K)', cls: 's-accent', vals: ks.map(([k]) => c.r.cold[k].Tout - c.r.cold[k].Tdew) }], valueLabels: true, lfmt: x => x.toFixed(1), ylab: 'Superheat (K)', ymax: 20, height: 260 });
        cap.textContent = 'Superheat at the four compressor suctions; the limit is 10 K.';
      }
    };
    draw();
    if (!cutHooked) { cutHooked = true; onChange(() => { if ($('#cut')) draw0(); }); }
    function draw0() { const b = $('#cut'); if (b && cutKey) cutRender(b, cutKey); }
  }

  const citeTok = t => t.replace(/\[(assumed|asumsi)\]/g, '<span class="chip part">asumsi</span>').replace(/\[([A-Z0-9a-z]+)\]/g, (m, k) => DATA.critSrc[k] ? `<a class="cite" href="#sources">[${DATA.critSrc[k]}]</a>` : m);
  // ---------- unit balance sheets: inputs → unit → outputs, every number from the model ----------
  const CYC = { ng: 's-lng', pr: 's-pr', lr: 's-lr', sr: 's-sr' };
  const phaseTxt = s => s.phase === 'V' ? 'vapour' : s.phase === 'L' ? 'liquid' : f1(s.vf * 100) + ' % vapour';
  const zTxt = z => z.map(v => f1(v * 100)).join(' / ');
  function streamCard(s, Fover) {
    if (!s) return '';
    const Fl = Fover ?? s.F;
    return `<div class="sc"><i class="key ${CYC[s.cyc]}"></i><div><b>${s.name}</b><span class="scn">${f1(s.T - K)} °C · ${f2(s.P / 1e5)} bar · ${f0(Fl)} mol/s (${f1(Fl * s.MW / 1000)} kg/s) · ${phaseTxt(s)}</span><span class="scz">N₂/C₁/C₂/C₃ ${zTxt(s.z)} % · h ${f2(s.H / 1e3)} kJ/mol</span></div></div>`;
  }
  function unitSheet(u, fs) {
    const st = fs.stream;
    const head = u.W ? `<b class="measured">${f3(u.W / 1e6)} MW</b> shaft power` : u.Q ? `<b class="measured">${f2(u.Q / 1e6)} MW</b> duty` : '';
    const extra = [u.ratio ? `pressure ratio ${f2(u.ratio)}` : '', u.dTmin != null ? `min ΔT ${f2(u.dTmin)} K` : '', ...(u.param || []).map(([a, b]) => `${a} ${b}`)].filter(Boolean).join(' · ');
    let ins = u.ins.map(i => streamCard(st(i))).join(''), outs = u.outs.map(o => streamCard(st(o))).join('');
    if (u.sep) { const p = u.sep;
      outs = `<div class="sc"><i class="key ${CYC[st(p.feed).cyc]}"></i><div><b>Vapour → ${p.vapTo}</b><span class="scn">${f1(p.T - K)} °C · ${f2(p.P / 1e5)} bar · ${f0(p.V)} mol/s</span><span class="scz">y = ${zTxt(p.y)} %</span></div></div><div class="sc"><i class="key ${CYC[st(p.feed).cyc]}"></i><div><b>Liquid → ${p.liqTo}</b><span class="scn">${f1(p.T - K)} °C · ${f2(p.P / 1e5)} bar · ${f0(p.L)} mol/s</span><span class="scz">x = ${zTxt(p.x)} %</span></div></div>`; }
    const cold = u.cold ? `<div class="us-cold"><span class="uslab">Cold side</span>${streamCard(st(u.cold[0]), u.Fc)}<span class="usarr">→</span>${streamCard(st(u.cold[1]), u.Fc)}</div>` : '';
    return `<div class="us"><h4>${u.name}</h4><div class="us-row"><div class="us-io"><span class="uslab">In</span>${ins}</div><div class="us-unit"><span>${head}</span><span class="muted">${extra}</span></div><div class="us-io"><span class="uslab">Out</span>${outs}</div></div>${cold}<ol class="us-eq">${(u.calc || []).map(c => `<li>${c}</li>`).join('')}</ol></div>`;
  }
  const KIND = { compressor: u => u.kind === 'compressor', swcooler: u => u.kind === 'swcooler', pfhe: u => u.kind === 'pfhe', lchx: u => u.id === 'LCHX', schx: u => u.id === 'SCHX', jtvalve: u => u.kind === 'jtvalve', drum: u => u.kind === 'drum' };
  function specialSheets(key, fs) {
    const r = S.r, e = S.e;
    if (key === 'expander') {
      const a = fs.stream('sr4'), b = fs.stream('srJT');
      const x = Th.expand(r.z.sr, a.T, a.P, b.P, 0.8);
      const u = { name: 'SR liquid expander (option; JT valve in the base case)', ins: ['sr4'], outs: [], W: r.F.sr * x.w,
        calc: [`Isentropic: h₂ₛ from s(${f1(a.T - K)} °C, ${f2(a.P / 1e5)} bar) at ${f2(b.P / 1e5)} bar`, `h₂ = h₁ − η(h₁ − h₂ₛ), η = 0.80 → outlet ${f1(x.out.T - K)} °C, β = ${f1(x.out.beta * 100)} % (valve: ${f1(b.T - K)} °C, ${f1(b.vf * 100)} %)`, `Recovered power W = F(h₁ − h₂) = ${f0(r.F.sr)} mol/s × ${f2(x.w / 1e3)} kJ/mol = ${f3(r.F.sr * x.w / 1e6)} MW`] };
      return unitSheet(u, fs).replace('<span class="uslab">Out</span>', `<span class="uslab">Out</span><div class="sc"><i class="key s-sr"></i><div><b>SR after expander</b><span class="scn">${f1(x.out.T - K)} °C · ${f2(b.P / 1e5)} bar · ${f0(r.F.sr)} mol/s · ${f1(x.out.beta * 100)} % vapour</span></div></div>`).replace('shaft power', 'recovered by the generator');
    }
    if (key === 'gtg' && e) {
      return `<div class="us"><h4>Power island (5 gas-turbine generators)</h4><div class="us-row"><div class="us-io"><span class="uslab">In</span><div class="sc"><div><b>Fuel gas (own gas)</b><span class="scn">${f1(e.mmbtuH)} MMBtu/h HHV · ${f2(e.QfuelLHV)} MW LHV</span></div></div></div><div class="us-unit"><span><b class="measured">${f2(e.Wel)} MW</b> electric</span><span class="muted">η_GT ${e.e.etaGT} · grid ${e.e.Pgrid} MW</span></div><div class="us-io"><span class="uslab">Out</span><div class="sc"><div><b>Electricity to the compressor motors</b><span class="scn">${f2(e.Wel)} MW</span></div></div><div class="sc"><div><b>CO₂ to air</b><span class="scn">${f2(e.co2)} t/h · ${f0(e.costCO2)} USD/h</span></div></div></div></div><ol class="us-eq"><li>W_el = ΣW / η_drive − W_exp − P_grid = ${f3(e.Wshaft)} / ${e.e.etaDrive} − ${f3(e.Wrec)} − ${e.e.Pgrid} = ${f3(e.Wel)} MW</li><li>Q_fuel,LHV = W_el / η_GT = ${f3(e.Wel)} / ${e.e.etaGT} = ${f2(e.QfuelLHV)} MW; Q_fuel,HHV = ${e.e.hhvLhv} × ${f2(e.QfuelLHV)} = ${f2(e.QfuelHHV)} MW = ${f1(e.mmbtuH)} MMBtu/h</li><li>Fuel cost = ${f1(e.mmbtuH)} × ${e.e.pGas} = ${f0(e.costFuel)} USD/h; CO₂ = ${f1(e.mmbtuH)} × ${e.e.efCO2} kg = ${f2(e.co2)} t/h</li><li>At Hammerfest scale (×${f1(S.scale / (e.Wshaft))}): ${f0(S.scale)} MW compression</li></ol></div>`;
    }
    if (key === 'takeoff') {
      return fs.ratio.map((q, i) => {
        const loop = ['lr', 'sr', 'pr'][i], r1 = 0.05, z0 = r.z[loop], z1 = Th.norm(z0.map((v, j) => (1 - r1) * v + r1 * q.z[j]));
        const mk = { pr: 0, lr: 0, sr: 0 }; mk[loop] = r1; let rr = null; try { rr = M.run(Object.assign(params(), { makeup: mk })); } catch (err) {}
        const Fw = r.F[loop];
        const Pl = loop === 'pr' ? r.p.pr.Pl : r.p[loop].Pl, td0 = Th.satT(z0, Pl * 1e5, 'dew'), td1 = Th.satT(z1, Pl * 1e5, 'dew');
        return `<div class="us"><h4>${q.id}: ${q.at}</h4><div class="us-row"><div class="us-io"><span class="uslab">Measured (wild)</span><div class="sc"><div><b>${q.wild}</b><span class="scn">${f0(Fw)} mol/s</span></div></div><span class="uslab">Make-up source</span><div class="sc"><div><b>${q.from}</b><span class="scz">z = ${zTxt(q.z)} %</span></div></div></div><div class="us-unit"><span>Setpoint F<sub>make-up</sub> = r · F<sub>wild</sub></span><span class="muted">one valve, on the make-up line</span></div><div class="us-io"><span class="uslab">Example r = ${r1}</span><div class="sc"><div><b>${q.to}</b><span class="scz">z ${zTxt(z0)} → ${zTxt(z1)} %</span><span class="scn">dew point at ${Pl} bar ${f1(td0 - K)} → ${f1(td1 - K)} °C</span>${rr ? `<span class="scn">compression ${f3(r.Wcomp / 1e6)} → ${f3(rr.Wcomp / 1e6)} MW · min ΔT ${f2(Math.min(...rr.hx.map(x => x.dTmin)))} K</span>` : ''}</div></div></div></div><ol class="us-eq"><li>z<sub>loop</sub> = (1 − r) z<sub>loop,0</sub> + r z<sub>source</sub>; C₁: (1 − ${r1}) × ${f3(z0[1])} + ${r1} × ${f3(q.z[1])} = ${f3(z1[1])}</li><li>Base case r = ${f2(q.r)}: make-up only replaces losses, which the steady-state model does not need to size.</li></ol></div>`;
      }).join('');
    }
    return '';
  }
  function eqxRender(el, key) {
    const x = (window.EQX || {})[key]; if (!x) { el.innerHTML = ''; return; }
    const draw = () => {
      if (!S.r) return;
      const fs = window.FS.build(S.r);
      const sheets = KIND[key] ? fs.units.filter(KIND[key]).map(u => unitSheet(u, fs)).join('') : specialSheets(key, fs);
      el.innerHTML = `<h3>Model equations (steady state)</h3><ol class="eqlist">${x.eqs.map(e => `<li>${citeTok(e)}</li>`).join('')}</ol>
        <h3>Parameters</h3><table class="tbl eqtbl"><thead><tr><th>Parameter</th><th>Value</th><th>Source</th></tr></thead><tbody>${x.params.map(([a, b, c]) => `<tr><td>${a}</td><td>${b}</td><td>${citeTok(c)}</td></tr>`).join('')}</tbody></table>
        ${sheets ? `<h3>Every unit, in → out (base case, 1 kmol/s feed)</h3><div class="sheets">${sheets}</div>` : ''}
        <h3>Plausible in a real plant?</h3><p>${citeTok(x.plaus)}</p>`;
    };
    eqxDraw = draw; draw();
    if (!eqxHooked) { eqxHooked = true; onChange(() => eqxDraw && eqxDraw()); }
  }
  let eqxDraw = null, eqxHooked = false;

  function calcWidget(el, kind) {
    el.innerHTML = '<h3>Live calculation</h3>';
    const wrap = h('div', { class: 'cols2 wideleft' }); el.appendChild(wrap);
    const fig = h('div', { class: 'figure' }), ctl = h('div', { class: 'panel' });
    wrap.append(fig, ctl);
    if (kind === 'compressor') {
      let which = 'lr', sup = 10, eta = 0.9;
      const sel = h('div', { class: 'field' }); sel.innerHTML = '<label for="csel">Compressor</label><select id="csel"><option value="pr1">PR, LP casing</option><option value="pr2">PR, HP casing</option><option value="lr" selected>LR</option><option value="sr1">SR, stage 1</option><option value="sr2">SR, stage 2</option></select>';
      ctl.appendChild(sel);
      slider(ctl, { label: 'Suction superheat', min: 0, max: 30, step: 1, value: 10, unit: 'K', on: v => { sup = v; run(); } });
      slider(ctl, { label: 'Isentropic efficiency', min: 0.6, max: 0.95, step: 0.01, value: 0.9, fmt: v => v.toFixed(2), on: v => { eta = v; run(); } });
      const out = h('div', { class: 'readings' }); ctl.appendChild(out);
      $('#csel', sel).addEventListener('change', e => { which = e.target.value; run(); });
      function run() {
        if (!S.r) return;
        const cp = S.r.comp[which];
        const key = which.startsWith('pr') ? 'pr' : which.startsWith('lr') ? 'lr' : 'sr';
        const z = S.r.z[key];
        const P1 = cp.P1 * 1e5, P2 = cp.P2 * 1e5;
        const Td = Th.satT(z, P1, 'dew');
        const T1 = which === 'pr2' || which === 'sr2' ? cp.T1 : (isFinite(Td) ? Td + sup : cp.T1);
        const rr = Th.compress(z, T1, P1, P2, eta);
        const W = cp.flow * rr.w / 1e6;
        out.innerHTML = reading('Flow', f0(cp.flow), 'mol/s') + reading('Pressure ratio', f2(P2 / P1), '') + reading('Dew point at suction', isFinite(Td) ? f1(Td - K) : '–', '°C') + reading('Suction temperature', f1(T1 - K), '°C') + reading('Discharge temperature', f1(rr.out.T - K), '°C') + reading('Shaft power', f3(W), 'MW', 'lead') + (sup < 10 && !(which === 'pr2' || which === 'sr2') ? '<p class="warn">Superheat below 10 K: violates the suction constraint.</p>' : '');
        // W vs superheat curve
        const pts = []; for (let s = 0; s <= 30; s += 3) { const r2 = Th.compress(z, (isFinite(Td) ? Td : cp.T1) + s, P1, P2, eta); pts.push([s, cp.flow * r2.w / 1e6]); }
        C.lines(fig, { xlim: [0, 30], ylim: [Math.min(...pts.map(p => p[1])) * 0.98, Math.max(...pts.map(p => p[1])) * 1.02], xlab: 'Suction superheat (K)', ylab: 'Shaft power (MW)', series: [{ pts, cls: 's-accent' }, { pts: [[sup, W]], type: 'points', cls: 's-accent' }], annotations: [{ type: 'vline', x: 10, cls: 'limit', text: 'limit 10 K', ty: pts[0][1] }], height: 280 });
      }
      run(); onChange(run);
    } else if (kind === 'seawater') {
      ctl.innerHTML = '<p>Bubble pressure of the precooling refrigerant at the cooler outlet temperature. Below this pressure the PR would leave the condenser partly vapour.</p>';
      const out = h('div', { class: 'readings' }); ctl.appendChild(out);
      let t = 11;
      slider(ctl, { label: 'Cooler outlet temperature', min: 0, max: 25, step: 0.5, value: 11, unit: '°C', on: v => { t = v; run(); } });
      function run() {
        const z = S.r ? S.r.z.pr : M.NOMINAL.pr.z;
        const pts = []; for (let T = 0; T <= 25; T += 2.5) pts.push([T, M.bubbleP(z, T + K) / 1e5]);
        const pb = M.bubbleP(z, t + K) / 1e5;
        C.lines(fig, { xlim: [0, 25], ylim: [0, Math.max(...pts.map(p => p[1])) * 1.1], xlab: 'Cooler outlet temperature (°C)', ylab: 'Minimum PR condensing pressure (bar)', series: [{ pts, cls: 's-pr' }, { pts: [[t, pb]], type: 'points', cls: 's-accent' }], height: 280 });
        out.innerHTML = reading('Minimum condensing pressure', f2(pb), 'bar') + reading('Compressor discharge (+ 0.5 bar cooler drop)', f2(pb + 0.5), 'bar');
      }
      run(); onChange(run);
    } else if (kind.startsWith('hx:')) {
      const ids = kind.slice(3).split('|');
      let cur = ids[0];
      if (ids.length > 1) { const sel = h('div', { class: 'field' }); sel.innerHTML = `<label for="hxsel">Exchanger</label><select id="hxsel">${ids.map(i => `<option>${i}</option>`).join('')}</select>`; ctl.appendChild(sel); $('#hxsel', sel).addEventListener('change', e => { cur = e.target.value; run(); }); }
      const out = h('div', { class: 'readings' }); ctl.appendChild(out);
      ctl.appendChild(h('p', { class: 'caption' }, 'Composite curves: all hot streams together (cooling) and the boiling refrigerant (heating) against the heat transferred. The vertical gap is the local temperature difference; its minimum is the pinch.'));
      function run() { if (!S.r) return; const x = S.r.hx.find(q => q.id === cur); compositePlot(fig, x, 300); out.innerHTML = reading('Duty', f3(x.Qhot / 1e6), 'MW') + reading('Minimum ΔT (pinch)', f2(x.dTmin), 'K', x.dTmin > 0 ? '' : 'bad') + reading('Refrigerant after valve', `${f1(x.Tvalve - K)} °C, ${f1(x.vfValve * 100)} % vapour`, '') + reading('Refrigerant outlet (dew + superheat)', f1(x.Tout - K), '°C'); }
      run(); onChange(run);
    } else if (kind === 'valve') {
      let key = 'lr', Pout = 2.2;
      const sel = h('div', { class: 'field' }); sel.innerHTML = '<label for="vsel">Refrigerant</label><select id="vsel"><option value="pr">PR (from −51.5 °C)</option><option value="lr" selected>LR (from LCHX outlet)</option><option value="sr">SR (from −155 °C)</option></select>'; ctl.appendChild(sel);
      const sl = slider(ctl, { label: 'Pressure after the valve', min: 1.2, max: 10, step: 0.1, value: 2.2, unit: 'bar', on: v => { Pout = v; run(); } });
      const out = h('div', { class: 'readings' }); ctl.appendChild(out);
      $('#vsel', sel).addEventListener('change', e => { key = e.target.value; run(); });
      function run() {
        if (!S.r) return;
        const z = S.r.z[key];
        const inp = key === 'pr' ? S.r.pts.prSub2 : key === 'lr' ? S.r.pts.lr3 : S.r.pts.sr4;
        const v = Th.valve(z, inp.T, inp.P, Pout * 1e5);
        out.innerHTML = reading('Inlet', `${f1(inp.T - K)} °C, ${f2(inp.P / 1e5)} bar`, '') + reading('Outlet temperature', f1(v.out.T - K), '°C') + reading('Vapour fraction after valve', f1(v.out.beta * 100), '%');
        envPlot(fig, z, [[inp.T - K, inp.P / 1e5, 'valve inlet'], [v.out.T - K, Pout, 'after valve']], 300, true);
      }
      run(); onChange(run);
    } else if (kind === 'expander') {
      let eta = 0.8, P2 = 1.3;
      slider(ctl, { label: 'Expander efficiency', min: 0.5, max: 0.9, step: 0.01, value: 0.8, fmt: v => v.toFixed(2), note: 'Assumption, no plant data yet.', on: v => { eta = v; run(); } });
      slider(ctl, { label: 'Outlet pressure', min: 1.1, max: 5, step: 0.1, value: 1.3, unit: 'bar', note: '1.3 bar read from the NRU column on the P&ID.', on: v => { P2 = v; run(); } });
      const out = h('div', { class: 'readings' }); ctl.appendChild(out);
      function run() {
        if (!S.r) return;
        const z = S.r.p.ng.z, st = S.r.pts.ng4;
        const v = Th.valve(z, st.T, st.P, P2 * 1e5), x = Th.expand(z, st.T, st.P, P2 * 1e5, eta);
        const F = S.r.p.ng.F;
        out.innerHTML = reading('Valve: end-flash vapour', f2(v.out.beta * 100), '%') + reading('Expander: end-flash vapour', f2(x.out.beta * 100), '%') + reading('Extra LNG with expander', f1((v.out.beta - x.out.beta) * F), 'mol/s') + reading('Power recovered', f0(F * x.w / 1e3), 'kW') + reading('Outlet temperature (expander)', f1(x.out.T - K), '°C');
        C.bars(fig, { groups: ['End-flash vapour (%)', 'Outlet temperature below −150 °C (K)'], series: [{ label: 'JT valve', cls: 's-muted', vals: [v.out.beta * 100, -(v.out.T - K) - 150] }, { label: 'Liquid expander', cls: 's-accent', vals: [x.out.beta * 100, -(x.out.T - K) - 150] }], valueLabels: true, ylab: 'value', height: 260 });
      }
      run(); onChange(run);
    } else if (kind === 'takeoff') {
      let loop = 'lr', r = 0;
      const sel = h('div', { class: 'field' }); sel.innerHTML = '<label for="tsel">Refrigerant loop</label><select id="tsel"><option value="pr">FF-3: PR, make-up from System 27 (N₂-free product)</option><option value="lr" selected>FF-1: LR, make-up from NG at the liquefaction SWHE</option><option value="sr">FF-2: SR, make-up from NG at the subcooling SWHE</option></select>'; ctl.appendChild(sel);
      const sl = slider(ctl, { label: 'Make-up fraction r', min: 0, max: 0.3, step: 0.01, value: 0, fmt: v => v.toFixed(2), on: v => { r = v; run(); } });
      const out = h('div', { class: 'readings' }); ctl.appendChild(out);
      $('#tsel', sel).addEventListener('change', e => { loop = e.target.value; run(); });
      function run() {
        if (!S.r) return;
        const base = params();
        const z0 = (base[loop] || M.NOMINAL[loop]).z;
        const zg = loop === 'pr' ? S.r.p.zS27 : S.r.p.ng.z;
        const z1 = Th.norm(z0.map((v, i) => (1 - r) * v + r * zg[i]));
        const mk = { pr: 0, lr: 0, sr: 0 }; mk[loop] = r;
        const rr = M.run(Object.assign(base, { makeup: mk }));
        out.innerHTML = `<p class="fieldnote">Composition N₂ / C₁ / C₂ / C₃</p><p class="measured">${z1.map(v => f3(v)).join(' / ')}</p>` + reading('Total compressor power', f3(rr.Wcomp / 1e6), 'MW') + rr.hx.map(x => reading(x.id + ' min ΔT', f2(x.dTmin), 'K', x.dTmin > 0 ? '' : 'bad')).join('');
        envCompare(fig, z0, z1, 300);
      }
      run(); onChange(run);
    } else if (kind === 'econ') {
      ctl.innerHTML = '<p>The full calculator with sources is on the Goal page.</p><p><a href="#goal">Open the objective function</a></p>';
      const run = () => { if (S.e) chain(fig, S.e); }; run(); onChange(run);
    }
  }

  function compositePlot(el, x, height) {
    const hot = x.hot.map(([T, Q]) => [Q / 1e6, T - K]), cold = x.cold.map(([T, Q]) => [Q / 1e6, T - K]);
    const all = hot.concat(cold);
    const Qp = x.Qpinch / 1e6;
    const interp = (c, Q) => { for (let i = 1; i < c.length; i++) if (Q <= c[i][0] + 1e-12) { const [q0, t0] = c[i - 1], [q1, t1] = c[i]; return t0 + (t1 - t0) * (Q - q0) / Math.max(1e-12, q1 - q0); } return c[c.length - 1][1]; };
    C.lines(el, { xlim: [0, Math.max(...all.map(p => p[0])) * 1.02], ylim: [Math.min(...all.map(p => p[1])) - 3, Math.max(...all.map(p => p[1])) + 3], xlab: 'Heat transferred (MW)', ylab: 'Temperature (°C)', series: [{ pts: hot, cls: 's-hot', label: 'Hot composite' }, { pts: cold, cls: 's-cold', label: 'Boiling refrigerant' }], annotations: [{ type: 'seg', x1: Qp, x2: Qp, y1: interp(cold, Qp), y2: interp(hot, Qp), cls: 'limit', text: `pinch ${f2(x.dTmin)} K` }], legend: true, height });
  }

  function envelopeData(z) { return Th.envelope(z, 0.8e5, 90e5, 34); }
  function envPlot(el, z, points, height, logY = true, annotations = []) {
    const env = envelopeData(z);
    const bub = env.bub.map(([T, P]) => [T - K, P / 1e5]), dew = env.dew.map(([T, P]) => [T - K, P / 1e5]);
    const xs = bub.concat(dew).map(p => p[0]).concat(points.map(p => p[0]));
    C.lines(el, { xlim: [Math.floor(Math.min(...xs) / 10) * 10 - 5, Math.ceil(Math.max(...xs) / 10) * 10 + 30], ylim: [0.8, 90], logY, xlab: 'Temperature (°C)', ylab: 'Pressure (bar, log)', series: [{ pts: bub, cls: 's-bub', label: 'Bubble line' }, { pts: dew, cls: 's-dew', label: 'Dew line' }, { pts: points, type: 'points', cls: 's-accent', labels: true, r: 5 }], annotations, legend: true, height });
  }
  function envCompare(el, z0, z1, height) {
    const a = envelopeData(z0), b = envelopeData(z1);
    const m = arr => arr.map(([T, P]) => [T - K, P / 1e5]);
    const all = m(a.bub).concat(m(a.dew), m(b.bub), m(b.dew));
    C.lines(el, { xlim: [Math.floor(Math.min(...all.map(p => p[0])) / 10) * 10, Math.ceil(Math.max(...all.map(p => p[0])) / 10) * 10], ylim: [0.8, 90], logY: true, xlab: 'Temperature (°C)', ylab: 'Pressure (bar, log)', series: [{ pts: m(a.bub), cls: 's-bub faint', label: 'Before: bubble' }, { pts: m(a.dew), cls: 's-dew faint', label: 'Before: dew' }, { pts: m(b.bub), cls: 's-bub', label: 'After make-up: bubble' }, { pts: m(b.dew), cls: 's-dew', label: 'After make-up: dew' }], legend: true, height });
  }

  // ================= PHASE =================
  R.phase = function () {
    const ctl = $('#envctl');
    let stream = 'lr';
    const sel = h('div', { class: 'field' }); sel.innerHTML = '<label for="esel">Stream</label><select id="esel"><option value="ng">Natural gas feed</option><option value="pr">Precooling refrigerant (PR)</option><option value="lr" selected>Liquefaction refrigerant (LR)</option><option value="sr">Subcooling refrigerant (SR)</option></select>';
    ctl.appendChild(sel);
    const comps = h('div'); ctl.appendChild(comps);
    const out = h('div', { class: 'readings' }); ctl.appendChild(out);
    let z = null;
    function baseZ(s) { return s === 'ng' ? M.NOMINAL.ng.z : (params()[s] || M.NOMINAL[s]).z; }
    function setStream(s) {
      stream = s; z = baseZ(s).slice();
      comps.innerHTML = '<p class="fieldnote">Mole fractions. Methane, ethane and propane are set; nitrogen takes the rest. Moving them changes only this plot, not the plant model.</p>';
      ['C1', 'C2', 'C3'].forEach((name, i) => slider(comps, { label: Th.NAME[name], min: 0, max: 0.98, step: 0.005, value: z[i + 1], fmt: v => v.toFixed(3), on: v => { z[i + 1] = v; const s3 = z[1] + z[2] + z[3]; z[0] = Math.max(0, 1 - s3); draw(); } }));
      const rb = h('button', { class: 'btn', type: 'button' }, 'Reset to model composition'); rb.addEventListener('click', () => setStream(stream)); comps.appendChild(rb);
      draw();
    }
    function draw() {
      if (!S.r) return;
      const P = S.r.pts;
      const opPts = {
        ng: [['feed', P.feed], ['after PCHX2', P.ng2], ['after LCHX', P.ng3], ['after SCHX', P.ng4]],
        pr: [['discharge', P.prDis], ['after SW cooler', P.prLiq], ['after JT (MP)', P.prJT1], ['after JT (LP)', P.prJT2], ['MP suction', P.prMPv], ['LP suction', P.prLPv]],
        lr: [['discharge', P.lrDis], ['after SW cooler', P.lrSW], ['after precooling', P.lr2], ['after JT', P.lrJT], ['suction', P.lrRet]],
        sr: [['stage 2 discharge', P.srDis2], ['after SW cooler', P.srSW], ['after LCHX', P.sr3], ['after JT', P.srJT], ['suction', P.srRet]]
      }[stream].map(([n, s]) => [s.T - K, s.P / 1e5, n]);
      envPlot($('#envplot'), z, opPts, 420);
      const Pl = stream === 'ng' ? 61.5e5 : stream === 'pr' ? 2e5 : 2e5;
      const td = Th.satT(z, Pl, 'dew'), tb = Th.satT(z, Pl, 'bub');
      out.innerHTML = reading(`Dew point at ${f1(Pl / 1e5)} bar`, isFinite(td) ? f1(td - K) : 'none', '°C') + reading(`Bubble point at ${f1(Pl / 1e5)} bar`, isFinite(tb) ? f1(tb - K) : 'none', '°C') + (stream !== 'ng' ? reading('Bubble pressure at 11 °C', f2(M.bubbleP(z, 11 + K) / 1e5), 'bar') : '');
      $('#envlegend').textContent = 'Points are operating states from the model (base case). The dew line moves left when the mixture gets lighter. Close to the critical point the two lines are not traced to where they meet.';
    }
    $('#esel', sel).addEventListener('change', e => setStream(e.target.value));
    setStream('lr');
    onChange(draw);
    // bubble pressure curves for the three refrigerants
    const bp = $('#bubP');
    setTimeout(() => {
      const ser = ['pr', 'lr'].map(k => { const zz = (params()[k] || M.NOMINAL[k]).z; const pts = []; for (let T = 0; T <= 20; T += 2.5) pts.push([T, M.bubbleP(zz, T + K) / 1e5]); return { pts, cls: 's-' + k, label: k.toUpperCase() + ' bubble pressure' }; });
      C.lines(bp, { xlim: [0, 20], ylim: [0, Math.max(...ser.flatMap(s => s.pts.map(p => p[1]).filter(isFinite))) * 1.1], xlab: 'Temperature (°C)', ylab: 'Bubble pressure (bar)', series: ser, legend: true, height: 260 });
      bp.appendChild(h('p', { class: 'caption' }, 'LR needs far more than its 20.6 bar to condense at seawater temperature, so it leaves the cooler as vapour and condenses in precooling. SR is lighter still.'));
    }, 30);
  };

  // ================= MODEL =================
  R.model = function () {
    const ctl = $('#modelctl');
    const caseSel = h('div', { class: 'field' }); caseSel.innerHTML = '<label for="casesel">Case</label><select id="casesel"><option value="base" selected>Base case (compositions within ±0.1 of the paper, all approaches positive)</option><option value="js">Jensen &amp; Skogestad published point</option>' + (DATA.eo && DATA.eo.stages.some(x => x.key === 'op') ? '<option value="opt">Optimal operation, exchanger sizes of the plant (CasADi + IPOPT)</option>' : '') + (DATA.eo && DATA.eo.stages.some(x => x.key === 'sr') ? '<option value="lb">Lower bound, ΔTmin 0.9 K and exchanger area free</option>' : '') + '</select>';
    ctl.appendChild(caseSel);
    $('#casesel', caseSel).addEventListener('change', e => { S.caseKey = e.target.value; changed(); });
    const p0 = () => params();
    slider(ctl, { label: 'Seawater cooler outlet temperature', min: 2, max: 20, step: 0.5, value: 11, unit: '°C', on: v => { S.over.Tsw = v; changed(); } });
    toggle(ctl, { label: 'Set PR pressure by full condensation at that temperature', value: false, note: 'Active constraint: PR leaves the condenser as saturated liquid.', on: v => { S.over.condensePR = v; changed(); } });
    slider(ctl, { label: 'NG after PCHX2', min: -60, max: -42, step: 0.5, value: -51.5, unit: '°C', on: v => { S.over.Tng = [-17.3, v, (S.over.Tng || p0().Tng)[2], -155]; changed(); } });
    slider(ctl, { label: 'NG after LCHX', min: -86, max: -66, step: 0.5, value: -74.9, unit: '°C', on: v => { S.over.Tng = [-17.3, (S.over.Tng || p0().Tng)[1], v, -155]; changed(); } });
    slider(ctl, { label: 'Superheat at every compressor suction', min: 5, max: 20, step: 0.5, value: 10, unit: 'K', on: v => { S.over.dTsup = v; changed(); } });
    toggle(ctl, { label: 'LNG liquid expander (real plant)', value: false, on: v => { S.over.lngExpander = v; changed(); } });
    toggle(ctl, { label: 'SR liquid expander (real plant)', value: false, on: v => { S.over.srExpander = v; changed(); } });
    const warn = h('div', { class: 'warns' }); ctl.appendChild(warn);
    const draw = () => {
      if (!S.r) { warn.innerHTML = '<p class="warn">The model did not converge at this point.</p>'; return; }
      const cp = S.r.comp;
      C.bars($('#wbars'), { groups: ['PR LP', 'PR HP', 'LR', 'SR 1', 'SR 2'], series: [{ label: 'Shaft power (MW)', cls: 's-accent', vals: ['pr1', 'pr2', 'lr', 'sr1', 'sr2'].map(k => cp[k].W / 1e6) }], valueLabels: true, ylab: 'MW', height: 240 });
      const sm = $('#hxsmall'); sm.innerHTML = '';
      S.r.hx.forEach(x => { const d = h('div', { class: 'sm' }); sm.appendChild(d); compositePlot(d, x, 230); d.insertBefore(h('h3', {}, `${x.id}: min ΔT ${f2(x.dTmin)} K`), d.firstChild); });
      const minus = S.r.hx.filter(x => x.dTmin <= 0).map(x => x.id);
      warn.innerHTML = reading('Total shaft power', f3(S.r.Wcomp / 1e6), 'MW', 'lead') + reading('Expander power recovered', f3(S.r.Wexp / 1e6), 'MW') + reading('LNG product', `${f1(S.r.lng.T - K)} °C, ${f1(S.r.lng.P / 1e5)} bar`, '') + reading('Flows PR / LR / SR', `${f0(S.r.F.pr)} / ${f0(S.r.F.lr)} / ${f0(S.r.F.sr)}`, 'mol/s') + (minus.length ? `<p class="warn">Temperature cross in ${minus.join(', ')}: infeasible.</p>` : '') + S.r.warn.map(w => `<p class="warn">${w}</p>`).join('');
    };
    onChange(draw); draw();
    // validation
    const v = DATA.validation;
    C.bars($('#valbars'), { groups: ['PR LP', 'PR HP', 'LR', 'SR 1', 'SR 2', 'Total ÷ 4'], series: [{ label: 'Jensen & Skogestad (MW)', cls: 's-muted', vals: v.js }, { label: 'This model, same inputs (MW)', cls: 's-accent', vals: v.ours }], valueLabels: true, ylab: 'MW', height: 280 });
    $('#valtext').innerHTML = DATA.validationText;
    eoRender();
    $('#vars').innerHTML = DATA.vars;
  };

  // equation-oriented optimisation results (optim/mfc, data/eo.json)
  function eoRender() {
    const E = DATA.eo; if (!E || !E.stages.length || !$('#eoW')) return;
    const by = k => E.stages.find(x => x.key === k);
    const b = by('base'), op = by('op'), lb = by('sr');
    const cols = [['Base case', b], ['Operation, plant UA', op], ['Area free, ΔT_min', lb]].filter(c => c[1]);
    C.bars($('#eoW'), { groups: cols.map(c => c[0]), series: [{ label: 'Equation model (MW)', cls: 's-accent', vals: cols.map(c => c[1].W) }, { label: 'Sequential model, same point (MW)', cls: 's-muted', vals: cols.map(c => c[1].W_site) }], valueLabels: true, lfmt: v => v.toFixed(3), ylab: 'Total shaft power (MW)', ymax: Math.max(...cols.map(c => c[1].W)) * 1.08, height: 260 });
    $('#eoW').appendChild(h('p', { class: 'caption' }, 'Total compressor shaft power. The equation model and the sequential model agree at every point.'));
    const ser = [], ann = [];
    if (op) { const pts = [[0, b.W]].concat(op.steps.map((w, i) => [i + 1, w])); ser.push({ pts, cls: 's-accent', label: 'Optimal operation, plant UA' }, { pts, type: 'points', cls: 's-accent', r: 2.2 }); }
    if (lb) {
      const pts = [[0, b.W]]; let i = 0;
      [['PR', by('pr')], ['LR', by('lr')], ['SR', lb]].forEach(([n, y]) => { if (!y) return; ann.push({ type: 'vline', x: i + 0.5, cls: 'muted', text: n }); y.steps.forEach(w => pts.push([++i, w])); });
      ser.push({ pts, cls: 's-ink', label: 'ΔT_min only: PR, then LR, then SR free' }, { pts, type: 'points', cls: 's-ink', r: 2.2 });
    }
    const ys = ser.flatMap(s => s.pts.map(p => p[1])), ymin = Math.min(...ys), ymax = Math.max(...ys);
    ann.forEach(a => { a.ty = ymax + 0.04; });
    const xmax = Math.max(...ser.map(s => s.pts.length - 1));
    C.lines($('#eoConv'), { xlim: [0, xmax], ylim: [ymin - 0.05, ymax + 0.08], xlab: 'Accepted step', ylab: 'Total shaft power (MW)', series: ser, legend: true, annotations: ann, height: 260 });
    $('#eoConv').appendChild(h('p', { class: 'caption' }, 'Power after each accepted step, starting from the base case.'));
    const T = p => p.Tng.slice(1).map(t => t - K);
    const cell = (v, d) => `<td class="num">${typeof v === 'number' ? v.toFixed(d) : v}</td>`;
    const row = (lab, f, d = 2, u = '') => `<tr><td>${lab}</td>${cols.map(c => cell(f(c[1]), d)).join('')}<td>${u}</td></tr>`;
    let rows = '';
    ['after PCHX1', 'after PCHX2', 'after LCHX (liquefaction SWHE)', 'after SCHX (LNG)'].forEach((lab, i) => { rows += row('NG ' + lab, x => T(x.point)[i], 1, '°C'); });
    [['pr', 'Ph', 'PR high'], ['pr', 'Pm', 'PR middle'], ['pr', 'Pl', 'PR low'], ['lr', 'Ph', 'LR high'], ['lr', 'Pl', 'LR low'], ['sr', 'Ph', 'SR high'], ['sr', 'Pm', 'SR middle'], ['sr', 'Pl', 'SR low']].forEach(([c, n, lab]) => { rows += row(lab + ' pressure', x => x.point.P[c][n], 2, 'bar'); });
    ['pr', 'lr', 'sr'].forEach(c => { rows += row(`${c.toUpperCase()} composition N₂ / C₁ / C₂ / C₃`, x => x.point.z[c].map(v => v.toFixed(3)).join(' / '), 0, 'mole fraction'); });
    [['pr1', 'PR MP'], ['pr2', 'PR LP'], ['lr', 'LR'], ['sr', 'SR']].forEach(([c, lab]) => { rows += row(lab + ' flow', x => x.point.F[c], 0, 'mol/s'); });
    [['pr1', 'PR MP'], ['pr2', 'PR LP'], ['lr', 'LR'], ['sr', 'SR']].forEach(([c, lab]) => { rows += row(lab + ' superheat at the compressor', x => x.superheat[c], 1, 'K'); });
    ['PCHX1', 'PCHX2', 'LCHX', 'SCHX'].forEach(id => { rows += row(id + ' UA', x => x.UA[id], 2, 'MW/K'); });
    ['PCHX1', 'PCHX2', 'LCHX', 'SCHX'].forEach(id => { rows += row(id + ' minimum ΔT', x => x.dTmin_site[id], 2, 'K'); });
    [['pr1', 'PR LP'], ['pr2', 'PR HP'], ['lr', 'LR'], ['sr1', 'SR 1'], ['sr2', 'SR 2']].forEach(([c, lab]) => { rows += row(lab + ' compressor', x => x.Wc_site[c], 3, 'MW'); });
    rows += row('<b>Total shaft power</b>', x => x.W_site, 3, 'MW');
    const uat = x => Object.values(x.UA).reduce((a, c) => a + c, 0);
    const act = cols.slice(1).map(([n, x]) => `<b>${n}</b>: ${x.active.join('; ')}. ${(b.W_site - x.W_site).toFixed(3)} MW (${(100 * (b.W_site - x.W_site) / b.W_site).toFixed(1)} %) below the base case, with ${(uat(x) / uat(b)).toFixed(2)} times the total UA of the plant.`).join('<br>');
    $('#eotab').innerHTML = `<table class="tbl"><thead><tr><th></th>${cols.map(c => `<th class="num">${c[0]}</th>`).join('')}<th></th></tr></thead><tbody>${rows}</tbody></table><p class="caption">Active constraints. ${act}</p>`;
    const ex = $('#eoextra'); ex.innerHTML = '';
    (E.lossmaps || []).forEach(L => {
      const lab = v => v.startsWith('Tng') ? ({ Tng1: 'NG after PCHX1 (°C)', Tng2: 'NG after PCHX2 (°C)', Tng3: 'NG after LCHX (°C)' })[v] : v.replace('sr.Pm', 'SR middle pressure (bar)').replace('lr.Pl', 'LR low pressure (bar)');
      const cv = (v, a) => v.startsWith('Tng') ? a - K : a;
      const vals = Object.values(L.cells).filter(c => c.loss != null).map(c => c.loss * 1000);
      const d = h('div', { class: 'figure' }); ex.appendChild(d);
      const f = C.heat(d, { xs: L.xs.map(a => cv(L.x, a)), ys: L.ys.map(a => cv(L.y, a)), xlab: lab(L.x), ylab: lab(L.y), height: 330, vmin: 0, vmax: Math.max(1, ...vals),
        cell: (i, j) => { const c = L.cells[i + ',' + j]; const ok = c && c.loss != null; return { v: ok ? c.loss * 1000 : 0, bad: !ok, tip: ok ? `loss ${(c.loss * 1000).toFixed(1)} kW (W = ${c.W.toFixed(4)} MW)` : 'no converged operating point within the plant UA' }; } });
      Object.entries(L.cells).forEach(([k, c]) => { if (c.loss == null) return; const [i, j] = k.split(',').map(Number); C.s('text', { x: f.x(cv(L.x, L.xs[i])), y: f.y(cv(L.y, L.ys[j])) + 4, class: 'barlab', 'text-anchor': 'middle' }, f.svg).textContent = (c.loss * 1000).toFixed(0); });
      C.s('circle', { cx: f.x(cv(L.x, L.centre[0])), cy: f.y(cv(L.y, L.centre[1])), r: 5, class: 'pt s-ink' }, f.plot);
      d.appendChild(h('p', { class: 'caption' }, `Loss (kW) of the operation problem when ${lab(L.x).split(' (')[0]} and ${lab(L.y).split(' (')[0]} are held at the grid values and every other operating variable is re-optimised (compositions fixed, plant UA, LNG at −155 °C, N = ${L.N}). Dot: the optimum, W* = ${L.Wstar.toFixed(3)} MW. Hatched: no converged operating point within the plant UA, reached from the neighbouring cell.`));
    });
    if (E.sweep && E.sweep.length && lb) {
      const d = h('div', { class: 'figure' }); ex.appendChild(d);
      const sp = [[0.9, lb.W]].concat(E.sweep.map(x => [x.dTmin, x.W]));
      C.lines(d, { xlim: [0.5, Math.max(...sp.map(p => p[0])) + 0.25], ylim: [Math.min(...sp.map(p => p[1])) - 0.1, Math.max(...sp.map(p => p[1])) + 0.1], xlab: 'Minimum approach ΔT_min (K)', ylab: 'Optimal shaft power (MW)', series: [{ pts: sp, cls: 's-accent' }, { pts: sp, type: 'points', cls: 's-accent', r: 3.5 }], height: 240 });
      d.appendChild(h('p', { class: 'caption' }, 'The area-free optimum for larger approach temperatures, each point started from the one to its left.'));
    }
    if (E.multistart && E.multistart.length) {
      const ms = E.multistart;
      const d = h('div', { class: 'figure' }); ex.appendChild(d);
      C.lines(d, { xlim: [-0.5, ms.length - 0.5], xticks: ms.map((_, i) => i), xfmt: v => String(v + 1), ylim: [Math.min(...ms.map(x => x.W), lb ? lb.W : 99) - 0.15, Math.max(...ms.map(x => x.W0)) + 0.15], xlab: 'Start', ylab: 'Total shaft power (MW)', series: [{ pts: ms.map((x, i) => [i, x.W0]), type: 'points', cls: 's-muted', r: 4, label: 'at the starting point' }, { pts: ms.map((x, i) => [i, x.W]), type: 'points', cls: 's-accent', r: 4, label: 'optimum reached' }], annotations: lb ? [{ type: 'hline', y: lb.W, cls: 'muted', text: 'optimum from the base case, N = 32', tx: -0.4, ty: lb.W }] : [], legend: true, height: 240 });
      const conv = ms.filter(x => x.status === 'Solve_Succeeded'), rest = ms.filter(x => x.status !== 'Solve_Succeeded');
      const rng = a => a.length ? `${Math.min(...a.map(x => x.W)).toFixed(3)}–${Math.max(...a.map(x => x.W)).toFixed(3)} MW` : '';
      d.appendChild(h('p', { class: 'caption' }, `Multi-start of the area-free problem: ${ms.length} random working plants around the base case (NG temperatures ±8 K, pressures ±12 %, compositions ±0.05), each optimised with N = ${ms[0].N} intervals. ${conv.length} runs converge, to ${rng(conv)}, the optimum found from the base case; ${rest.length} stop early at ${rng(rest)}. No lower optimum appears.`));
    }
  }

  // ================= OPTIMISE =================
  R.optimize = function () {
    const bar = $('#optbar');
    let key = 'A', lim = 0.5;
    const sel = h('div', { class: 'field' }); sel.innerHTML = '<label for="ssel">Slice</label><select id="ssel"><option value="A">A: NG temperatures between the cycles</option><option value="B">B: LR composition (±0.1 bounds)</option><option value="C">C: PR composition and medium pressure</option></select>';
    bar.appendChild(sel);
    $('#ssel', sel).addEventListener('change', e => { key = e.target.value; draw(); });
    slider(bar, { label: 'Minimum approach ΔT_min', min: 0, max: 3, step: 0.1, value: 0.5, unit: 'K', on: v => { lim = v; draw(); } });
    function draw() {
      const s = DATA.contours[key];
      let best = null;
      const feas = (c) => c[3] === 1 && c[2].every(d => d >= lim) && isFinite(c[0]);
      s.grid.forEach((row, j) => row.forEach((c, i) => { if (feas(c) && (!best || c[0] < best.v)) best = { v: c[0], i, j }; }));
      const vals = []; s.grid.forEach(row => row.forEach(c => { if (feas(c)) vals.push(c[0]); }));
      const vmin = best ? best.v : 0, vmax = vals.length ? Math.max(...vals) : 1;
      const f = C.heat($('#contour'), {
        xs: s.xs, ys: s.ys, xlab: s.xlab, ylab: s.ylab, height: 440, vmin, vmax,
        cell: (i, j) => { const c = s.grid[j][i]; const ok = feas(c); return { v: c[0], bad: !ok, tip: `${s.xlab}: ${s.xs[i]}\n${s.ylab}: ${s.ys[j]}\nfuel + CO₂ cost: ${f0(c[0])} USD/h\nloss: ${ok ? f0(c[0] - vmin) : '–'} USD/h\nmin ΔT per exchanger: ${c[2].map(d => f2(d)).join(', ')} K` + (ok ? '' : '\ninfeasible') }; }
      });
      // paths
      s.paths.forEach((p, k) => {
        C.s('polyline', { points: p.map(q => f.x(q[0]) + ',' + f.y(q[1])).join(' '), class: 'nmpath' }, f.plot);
        C.s('circle', { cx: f.x(p[0][0]), cy: f.y(p[0][1]), r: 4, class: 'nmstart' }, f.plot);
        C.s('circle', { cx: f.x(p[p.length - 1][0]), cy: f.y(p[p.length - 1][1]), r: 5, class: 'nmend' }, f.plot);
      });
      const mark = (pt, cls, label) => { C.s('rect', { x: f.x(pt[0]) - 5, y: f.y(pt[1]) - 5, width: 10, height: 10, class: cls }, f.plot); C.s('text', { x: f.x(pt[0]) + 8, y: f.y(pt[1]) + 4, class: 'ptlab' }, f.svg).textContent = label; };
      if (s.js) mark(s.js, 'jsmark', 'J&S 2006');
      mark(s.nom, 'nommark', 'base');
      if (best) { C.s('circle', { cx: f.x(s.xs[best.i]), cy: f.y(s.ys[best.j]), r: 8, class: 'bestmark' }, f.plot); }
      $('#contlegend').innerHTML = '<span><i class="key heatkey"></i>Loss, low to high (USD/h)</span><span><i class="key hatchkey"></i>Infeasible: temperature cross or ΔT below the limit</span><span><i class="key s-path"></i>Multi-start local searches (Nelder–Mead), start ○ end ●</span><span><i class="key bestkey"></i>Best grid point</span>';
      const ends = s.paths.map(p => p[p.length - 1]);
      const spread = Math.max(...ends.map(a => Math.max(...ends.map(b => Math.hypot((a[0] - b[0]) / (s.xs[s.xs.length - 1] - s.xs[0]), (a[1] - b[1]) / (s.ys[s.ys.length - 1] - s.ys[0]))))));
      $('#conttext').innerHTML = `<h3>${s.title}</h3>` + reading('Feasible grid points', vals.length + ' of ' + s.xs.length * s.ys.length, '') + (best ? reading('Best grid point', `${s.xs[best.i]}, ${s.ys[best.j]}`, '') + reading('Its fuel + CO₂ cost', f0(best.v), 'USD/h') : '<p class="warn">No feasible point at this ΔT_min.</p>') + reading('Spread of local-search end points', f1(spread * 100), '% of the box') + `<p>${DATA.sliceText[key]}</p><p class="caption">Each cell is one full model solution (1 kmol/s feed). Colour is the loss L = J − J* inside this slice. The searches use a penalty on ΔT_min = ${s.dTlim} K (computed offline); IPOPT in CasADi replaces them in the next step. A 2-D slice cannot prove there is no other optimum in the full 13-variable problem.</p>`;
    }
    draw();
    window.OPTX({ h, $, slider, toggle, reading, C, DATA, f0, f1, f2, f3 });
  };

  // ================= METHOD =================
  R.streams = function () { window.STREAMS({ h, $, C, DATA, reading, getR: () => S.r, onChange, f0, f1, f2 }); };
  R.method = function () { window.METHOD({ h, $, slider, toggle, reading, C, DATA, f0, f1, f2, f3 }); };

  // ================= CONTROL =================
  R.control = function () { window.CONTROL({ h, $, slider, toggle, reading, C, DATA, f0, f1, f2, f3 }); };

  // ================= PLAN =================
  R.plan = function () {
    const bar = $('#ganttbar');
    let w1 = DATA.plan.w1a, w1b = DATA.plan.w1b;
    const date = (label, v, on) => { const id = 'd' + Math.random().toString(36).slice(2); const d = h('div', { class: 'field num' }); d.innerHTML = `<label for="${id}">${label}</label><input type="date" id="${id}" value="${v}">`; $('input', d).addEventListener('change', e => on(e.target.value)); bar.appendChild(d); };
    date('EL4090 week 1 starts (assumed)', w1, v => { w1 = v; draw(); });
    date('EL4091 week 1 starts (assumed)', w1b, v => { w1b = v; draw(); });
    function draw() { gantt($('#gantt'), DATA.plan.tasks, w1, w1b); }
    draw();
  };
  function gantt(el, tasks, w1, w1b) {
    const d0 = new Date(w1 + 'T00:00:00'), d1 = new Date(w1b + 'T00:00:00');
    const toDate = (sem, wk) => new Date((sem === 1 ? d0 : d1).getTime() + (wk - 1) * 7 * 864e5);
    const rows = tasks.map(t => ({ ...t, a: toDate(t.s[0], t.s[1]), b: new Date(toDate(t.e[0], t.e[1]).getTime() + 7 * 864e5) }));
    const tmin = new Date(Math.min(...rows.map(r => r.a))), tmax = new Date(Math.max(...rows.map(r => r.b)));
    const W = 1100, rowH = 26, top = 46, left = 330, H = top + rows.length * rowH + 30;
    const x = d => left + (d - tmin) / (tmax - tmin) * (W - left - 20);
    const svg = C.s('svg', { viewBox: `0 0 ${W} ${H}`, class: 'gantt', role: 'img', 'aria-label': 'Gantt chart' });
    // month grid
    const m = new Date(tmin.getFullYear(), tmin.getMonth(), 1);
    while (m <= tmax) { const xx = x(m); if (xx >= left) { C.s('line', { x1: xx, x2: xx, y1: 30, y2: H - 20, class: 'grid' }, svg); C.s('text', { x: xx + 4, y: 24, class: 'tick' }, svg).textContent = m.toLocaleString('en-GB', { month: 'short', year: 'numeric' }); } m.setMonth(m.getMonth() + 1); }
    const today = new Date('2026-11-27T00:00:00'); C.s('line', { x1: x(today), x2: x(today), y1: 30, y2: H - 20, class: 'today' }, svg); C.s('text', { x: x(today) + 4, y: H - 8, class: 'tick' }, svg).textContent = 'today, 27 Nov';
    rows.forEach((r, i) => {
      const y = top + i * rowH;
      C.s('text', { x: 10, y: y + 17, class: 'glab' + (r.grp ? ' grp' : '') }, svg).textContent = r.n;
      if (r.grp) { /* group header */ }
      else if (r.ms) { C.s('path', { d: `M${x(r.a)},${y + 4}l9,9l-9,9l-9,-9z`, class: 'ms ' + r.c }, svg); }
      else C.s('rect', { x: x(r.a), y: y + 5, width: Math.max(4, x(r.b) - x(r.a)), height: rowH - 10, rx: 3, class: 'gbar ' + r.c + (r.done ? ' done' : '') }, svg);
    });
    el.innerHTML = ''; el.appendChild(svg);
    C.legend(el, [{ label: 'Process engineering', cls: 'g-proc' }, { label: 'Control (after the plant is right)', cls: 'g-ctrl' }, { label: 'Hardware and documents', cls: 'g-doc' }, { label: 'Done', cls: 'g-proc done' }]);
  }

  R.sources = function () {
    $('#sourcelist').innerHTML = DATA.sources.map(s => `<li>${s}</li>`).join('');
    const rows = [];
    for (const [k, x] of Object.entries(window.EQX || {})) for (const [a, b, c] of x.params) if (c.includes('[assumed]') || c.includes('[asumsi]')) rows.push([CT.EQ[k] ? CT.EQ[k].title : k, a, b, k]);
    $('#assumelist').innerHTML = `<table class="tbl"><thead><tr><th>Where</th><th>Assumption</th><th>Value</th></tr></thead><tbody>${rows.map(([w, a, b, k]) => `<tr><td><a href="#equipment/${k}">${w}</a></td><td>${a}</td><td>${b}</td></tr>`).join('')}</tbody></table>`;
  };

  // ---------------- boot ----------------
  $('#menubtn').addEventListener('click', () => { const nav = $('#sidenav'); const o = nav.classList.toggle('open'); $('#menubtn').setAttribute('aria-expanded', String(o)); });
  window.addEventListener('hashchange', route);
  setTimeout(() => { recompute(); route(); }, 0);
})();
