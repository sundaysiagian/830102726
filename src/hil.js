/* Alat uji HIL: kotak, pelat depan, ventilasi. One geometry table drives the 3D view, the drawings and the checks. mm everywhere. */
(function () {
  'use strict';
  const A = '[ASUMSI]';
  // Box: x = left→right seen from the front, y = front→rear, z = bottom→top (feet below z = 0).
  const B = { W: 250, D: 190, H: 80, t: 3, lid: 3, feet: 10 };
  const IN = { x0: 3, x1: 247, y0: 3, y1: 187, z0: 3, z1: 77 };
  const STAND = 6; // standoff height [ASUMSI]
  const HOLE = 5, PITCH = 8;

  // Internal blocks (plain bounding boxes; no PCB detail).
  const PARTS = [
    { id: 'jetson', name: 'Jetson Orin Nano Super Dev Kit', role: 'M2 papan kilang', x: 137, y: 85, z: IN.z0 + STAND, dx: 100, dy: 79, dz: 21, col: 0x2f3b33, src: 'ukuran 100 × 79 × 21 mm [29]; dudukan 6 mm ' + A, ex: [0, 45, 0] },
    { id: 'esp32', name: 'ESP32-DevKitC V4', role: 'M3 papan pengendali', x: 15, y: 150, z: IN.z0 + STAND, dx: 54.4, dy: 27.9, dz: 13, col: 0x22324a, src: '54,4 × 27,9 mm, tinggi dengan soket 13 mm ' + A, ex: [0, 35, 0] },
    { id: 'm4', name: 'PCB M4 rantai sinyal (ADC/DAC)', role: 'placeholder 100 cm², sisi masuk udara', x: 8, y: 34, z: IN.z0 + STAND, dx: 100, dy: 100, dz: 16, col: 0x5f8f5a, pcb: true, src: '100 × 100 mm = 100 cm² [BOM]; tinggi komponen 16 mm ' + A, ex: [0, 28, 0] },
    { id: 'm5', name: 'PCB M5 panel gangguan', role: 'placeholder 100 cm², tegak di belakang pelat depan', x: 55, y: 15, z: 4, dx: 140, dy: 12, dz: 71.4, col: 0x5f8f5a, pcb: true, src: '140 × 71,4 mm = 100 cm² [BOM]; tebal dengan komponen 12 mm ' + A, ex: [0, 0, 45] }
  ];
  const P = Object.fromEntries(PARTS.map(p => [p.id, p]));

  // Front panel (pelat depan): x from the left edge, z from the bottom edge, seen from the front.
  const OLED = { w: 26, h: 15, mod: 27, mh: 11.5, mhd: 2.2 }; // window, module, M2 hole offset, hole Ø (all [ASUMSI])
  const FP = [
    { id: 'D1', k: 'oled', x: 27.5, z: 60, t: 'LAYAR KILANG', en: 'OLED 0.96" (M2)' },
    { id: 'D2', k: 'oled', x: 222.5, z: 60, t: 'LAYAR PENGENDALI', en: 'OLED 0.96" (M3)' },
    { id: 'S1', k: 'pwr', x: 38, z: 36, d: 12, t: 'DAYA', en: 'main power switch' },
    { id: 'L1', k: 'led', x: 14, z: 36, d: 5, t: 'DAYA', en: 'power LED', c: 0x2fa84f },
    { id: 'B1', k: 'btn', x: 15, z: 14, d: 12, t: 'MULAI', en: 'start', c: 0x2f8f4f },
    { id: 'B2', k: 'btn', x: 40, z: 14, d: 12, t: 'BERHENTI', en: 'stop', c: 0xc0392b },
    { id: 'T1', k: 'tog', x: 70, z: 60, d: 6.2, t: 'PUTUS AI1', en: 'open circuit' },
    { id: 'T2', k: 'tog', x: 86, z: 60, d: 6.2, t: 'PUTUS AI2', en: 'open circuit' },
    { id: 'T3', k: 'tog', x: 102, z: 60, d: 6.2, t: 'PUTUS AI3', en: 'open circuit' },
    { id: 'T4', k: 'tog', x: 118, z: 60, d: 6.2, t: 'PUTUS AI4', en: 'open circuit' },
    { id: 'T5', k: 'tog', x: 142, z: 60, d: 6.2, t: 'DERAU', en: 'noise' },
    { id: 'T6', k: 'tog', x: 158, z: 60, d: 6.2, t: 'KATUP MACET', en: 'stuck valve' },
    { id: 'T7', k: 'tog', x: 174, z: 60, d: 6.2, t: 'PUTUS RS-485', en: 'RS-485 disconnect' },
    { id: 'R1', k: 'rot', x: 88, z: 24, d: 9.5, t: 'BIAS', en: 'rotary 5 posisi, ±150 mV' },
    { id: 'R2', k: 'rot', x: 132, z: 24, d: 9.5, t: 'SALURAN', en: 'channel selector AI1–AI4' },
    { id: 'L2', k: 'led', x: 205, z: 42, d: 5, t: 'INIT', en: 'status', c: 0xe0b100 },
    { id: 'L3', k: 'led', x: 222, z: 42, d: 5, t: 'MANUAL', en: 'status', c: 0xf2f2f2 },
    { id: 'L4', k: 'led', x: 239, z: 42, d: 5, t: 'AUTO', en: 'status', c: 0x2fa84f },
    { id: 'L5', k: 'led', x: 205, z: 28, d: 5, t: 'BACKUP', en: 'status', c: 0xe67e22 },
    { id: 'L6', k: 'led', x: 222, z: 28, d: 5, t: 'FAULT', en: 'status', c: 0xd62c1a },
    { id: 'L7', k: 'led', x: 239, z: 28, d: 5, t: 'GANGGUAN', en: 'fault injection active', c: 0x3b7dd8 },
    { id: 'B3', k: 'btn', x: 210, z: 14, d: 12, t: 'MODE', en: 'mode', c: 0x7f8c8d },
    { id: 'B4', k: 'btn', x: 235, z: 14, d: 12, t: 'PILIH', en: 'select', c: 0x7f8c8d }
  ];
  const KIND = { oled: 'jendela OLED 26 × 15 + 4 × Ø2,2 (M2)', pwr: 'Ø12 toggle', led: 'Ø5 LED 5 mm', btn: 'Ø12 tombol tekan', tog: 'Ø6,2 toggle mini', rot: 'Ø9,5 sakelar putar' };
  const ZONES = [{ x0: 3, x1: 52, t: 'KILANG (plant)' }, { x0: 55, x1: 195, t: 'PANEL GANGGUAN (fault panel)' }, { x0: 198, x1: 247, t: 'PENGENDALI (controller)' }];
  const DEPTH_FP = 25; // deepest front-panel part behind the panel [ASUMSI]

  // Wall connectors. Rear: u = x. Right: u = y.
  const CONN = [
    { id: 'J1', wall: 'rear', x: 210, z: 30, d: 11, depth: 15, t: '19 V DC masuk', en: 'barrel jack 5,5/2,5, ke M2', col: 0x222222 },
    { id: 'J2', wall: 'rear', x: 60, z: 30, w: 10, h: 4, sh: 12.5, shd: 3.2, depth: 15, t: '5 V DC masuk', en: 'USB-C panel mount, ke M3', col: 0x555555 },
    { id: 'J3', wall: 'right', y: 45, z: 52, d: 20, depth: 30, t: 'ANALOG 12 kawat', en: '6 sinyal + 6 kawat balik, bundar berkunci', col: 0x8a8f96 },
    { id: 'J4', wall: 'right', y: 78, z: 52, d: 12, depth: 25, t: 'RS-485', en: 'bundar berkunci 4 pin', col: 0x8a8f96 }
  ];
  const FEET = [[15, 15], [235, 15], [15, 175], [235, 175]];

  // Vent arrays (Ø5, pitch 8). Each entry: surface, list of points.
  const grid = (a0, na, b0, nb) => { const o = []; for (let i = 0; i < na; i++) for (let j = 0; j < nb; j++) o.push([a0 + i * PITCH, b0 + j * PITCH]); return o; };
  const VENTS = {
    floor: { side: 'in', pts: grid(116, 16, 34, 7), t: 'lantai', pat: '16 × 7' },        // x, y
    left: { side: 'in', pts: grid(34, 17, 10, 2), t: 'dinding kiri, bawah', pat: '17 × 2' }, // y, z
    right: { side: 'in', pts: grid(34, 17, 10, 2), t: 'dinding kanan, bawah', pat: '17 × 2' },
    lid: { side: 'out', pts: grid(139, 13, 89, 10), t: 'tutup, di atas papan kilang', pat: '13 × 10' }, // x, y
    rear: { side: 'out', pts: grid(29, 25, 62, 2), t: 'dinding belakang, atas', pat: '25 × 2' }    // x, z
  };
  const holeA = Math.PI * (HOLE / 2) ** 2;
  const ventArea = s => Object.values(VENTS).filter(v => v.side === s).reduce((a, v) => a + v.pts.length, 0) * holeA;
  const ventN = s => Object.values(VENTS).filter(v => v.side === s).reduce((a, v) => a + v.pts.length, 0);

  const MASS = [['Jetson Orin Nano Super Dev Kit dengan pendingin', 250], ['ESP32-DevKitC', 10], ['2 PCB rantai sinyal dan panel', 80], ['Modul ADC, DAC, RS-485, OLED', 40], ['Sakelar, tombol, LED, konektor', 130], ['Kotak ABS 250 × 190 × 80 mm dan pelat depan', 500], ['Kabel dan dudukan', 100]];

  // ---------- derived numbers ----------
  const f = (v, d = 1) => (+v).toFixed(d).replace('.', ',');
  const rectGap = (a, b) => { const dx = Math.max(a.x - (b.x + b.dx), b.x - (a.x + a.dx), 0), dy = Math.max(a.y - (b.y + b.dy), b.y - (a.y + a.dy), 0); return Math.hypot(dx, dy); };
  function thermal() {
    const P = 26.2, Aw = 2 * (0.25 * 0.19 + 0.25 * 0.08 + 0.19 * 0.08), h = 5.5, rho = 1.09, c = 1005, g = 9.81, T = 298.15, Hs = (B.H) / 1000, Cd = 0.6;
    const Av = ventArea('in') / 1e6;
    const Vneed = P / (rho * c * 10);
    const Q = dT => Cd * Av * Math.sqrt(g * Hs * dT / T); // two equal openings in series
    let lo = 0, hi = 60; for (let i = 0; i < 60; i++) { const m = (lo + hi) / 2; (h * Aw * m + rho * c * Q(m) * m > P) ? hi = m : lo = m; }
    return { P, Aw, closed: P / (h * Aw), Vneed, vel: Vneed / Av, Qnat10: Q(10), dTnat: lo };
  }
  function checks() {
    const J = P.jetson, th = thermal();
    const headroom = IN.z1 - (J.z + J.dz), deck59 = B.H - J.dz;
    const fpDepth = IN.y0 + DEPTH_FP;
    const fp = FP.filter(o => o.k !== 'oled');
    let minFP = 1e9;
    for (let i = 0; i < fp.length; i++) for (let j = i + 1; j < fp.length; j++) { const a = fp[i], b = fp[j]; minFP = Math.min(minFP, Math.hypot(a.x - b.x, a.z - b.z) - a.d / 2 - b.d / 2); }
    const r = CONN.filter(c => c.wall === 'right'), rr = CONN.filter(c => c.wall === 'rear');
    const rightGap = Math.abs(r[0].y - r[1].y) - r[0].d / 2 - r[1].d / 2;
    const rearGap = Math.abs(rr[0].x - rr[1].x) - rr[0].d / 2 - (rr[1].w / 2 + rr[1].sh);
    const connToVent = Math.min(...r.map(c => c.z - c.d / 2 - (Math.max(...VENTS.right.pts.map(p => p[1])) + HOLE / 2)));
    return { th, headroom, deck59, fpDepth, minFP, rightGap, rearGap, connToVent,
      gapM4: rectGap(J, P.m4), gapM5: J.y - (P.m5.y + P.m5.dy), gapESP: rectGap(J, P.esp32), gapM4FP: P.m4.y - fpDepth, rearCable: IN.y1 - (J.y + J.dy),
      web: PITCH - HOLE, mass: MASS.reduce((a, m) => a + m[1], 0),
      shell: (2 * (B.W * B.D + B.W * B.H + B.D * B.H) * B.t - (ventN('in') + ventN('out')) * holeA * B.t) / 1000 * 1.05 };
  }

  // ---------- SVG helpers ----------
  const NS = 'http://www.w3.org/2000/svg';
  function s(tag, attrs, parent, text) { const e = document.createElementNS(NS, tag); for (const k in attrs) e.setAttribute(k, attrs[k]); if (text !== undefined) e.textContent = text; if (parent) parent.appendChild(e); return e; }
  function sheet(el, w, h, m, title) {
    const svg = s('svg', { viewBox: `${-m[3]} ${-m[0]} ${w + m[1] + m[3]} ${h + m[0] + m[2]}`, class: 'dwg', role: 'img', 'aria-label': title, 'data-w': w + m[1] + m[3], 'data-h': h + m[0] + m[2] });
    s('style', {}, svg, DWG_CSS.replace(/(^|\})([^{]+)\{/g, (m, a, sel) => a + sel.split(',').map(x => '.dwg ' + x).join(',') + '{'));
    el.innerHTML = ''; el.appendChild(svg); return svg;
  }
  function dimH(g, x0, x1, y, txt, off = 0) { // horizontal dimension at drawing-y
    s('line', { x1: x0, x2: x1, y1: y, y2: y, class: 'dim', 'marker-start': 'url(#arr)', 'marker-end': 'url(#arr)' }, g);
    s('text', { x: (x0 + x1) / 2 + off, y: y - 1.5, class: 'dimt', 'text-anchor': 'middle' }, g, txt);
  }
  function dimV(g, x, y0, y1, txt) {
    s('line', { x1: x, x2: x, y1: y0, y2: y1, class: 'dim', 'marker-start': 'url(#arr)', 'marker-end': 'url(#arr)' }, g);
    s('text', { x: x - 1.5, y: (y0 + y1) / 2, class: 'dimt', 'text-anchor': 'middle', transform: `rotate(-90 ${x - 1.5} ${(y0 + y1) / 2})` }, g, txt);
  }
  function defs(svg) {
    const d = s('defs', {}, svg);
    const mk = s('marker', { id: 'arr', viewBox: '0 0 6 6', refX: 3, refY: 3, markerWidth: 4, markerHeight: 4, orient: 'auto-start-reverse' }, d); s('path', { d: 'M0,0L6,3L0,6z', class: 'arrh' }, mk);
    const fi = s('marker', { id: 'flowin', viewBox: '0 0 6 6', refX: 3, refY: 3, markerWidth: 3.5, markerHeight: 3.5, orient: 'auto' }, d); s('path', { d: 'M0,0L6,3L0,6z', class: 'fin' }, fi);
    const fo = s('marker', { id: 'flowout', viewBox: '0 0 6 6', refX: 3, refY: 3, markerWidth: 3.5, markerHeight: 3.5, orient: 'auto' }, d); s('path', { d: 'M0,0L6,3L0,6z', class: 'fout' }, fo);
    const ht = s('pattern', { id: 'hatch', width: 3, height: 3, patternUnits: 'userSpaceOnUse', patternTransform: 'rotate(45)' }, d); s('line', { x1: 0, y1: 0, x2: 0, y2: 3, class: 'hatchl' }, ht);
  }
  const cross = (g, x, y, r) => { s('line', { x1: x - r - 1.5, x2: x + r + 1.5, y1: y, y2: y, class: 'cl' }, g); s('line', { x1: x, x2: x, y1: y - r - 1.5, y2: y + r + 1.5, class: 'cl' }, g); };
  function datum(g, x, y) { s('circle', { cx: x, cy: y, r: 1.6, class: 'datum' }, g); s('text', { x: x - 2, y: y + 5.5, class: 'lbl', 'text-anchor': 'end' }, g, '(0,0)'); }

  // ---------- drawings ----------
  function drawFront(el) {
    const W = B.W, H = B.H, svg = sheet(el, W, H, [22, 8, 26, 22], 'Templat bor pelat depan'); defs(svg);
    const Y = z => H - z; const g = s('g', {}, svg);
    s('rect', { x: 0, y: 0, width: W, height: H, class: 'outl' }, g);
    s('line', { x1: 0, x2: W, y1: Y(IN.z1), y2: Y(IN.z1), class: 'hid' }, g);
    s('text', { x: W - 1, y: Y(IN.z1) - 1, class: 'lbl', 'text-anchor': 'end' }, g, 'tepi tutup, z = 77');
    ZONES.forEach(zn => { s('rect', { x: zn.x0, y: Y(76), width: zn.x1 - zn.x0, height: 73, class: 'zone' }, g); s('text', { x: (zn.x0 + zn.x1) / 2, y: Y(74.5) + 1, class: 'zonet', 'text-anchor': 'middle' }, g, zn.t); });
    FP.forEach(o => {
      if (o.k === 'oled') {
        s('rect', { x: o.x - OLED.w / 2, y: Y(o.z + OLED.h / 2), width: OLED.w, height: OLED.h, class: 'cut' }, g);
        s('rect', { x: o.x - OLED.mod / 2, y: Y(o.z + OLED.mod / 2), width: OLED.mod, height: OLED.mod, class: 'hid' }, g);
        [[-1, -1], [1, -1], [-1, 1], [1, 1]].forEach(([a, b]) => s('circle', { cx: o.x + a * OLED.mh, cy: Y(o.z + b * OLED.mh), r: OLED.mhd / 2, class: 'cut' }, g));
        cross(g, o.x, Y(o.z), 3);
        s('text', { x: o.x, y: Y(o.z) + 1.2, class: 'idt', 'text-anchor': 'middle' }, g, o.id);
      } else {
        s('circle', { cx: o.x, cy: Y(o.z), r: o.d / 2, class: 'cut' }, g); cross(g, o.x, Y(o.z), o.d / 2);
        s('text', { x: o.x + o.d / 2 + 0.8, y: Y(o.z) - o.d / 2 - 0.3, class: 'idt' }, g, o.id);
        s('text', { x: o.x, y: Y(o.z) + o.d / 2 + 3.2, class: 'lbl', 'text-anchor': 'middle' }, g, o.t);
      }
    });
    datum(g, 0, H);
    dimH(g, 0, W, H + 18, '250');
    dimV(g, -12, 0, H, '80');
    // ordinate ticks along the bottom for each x used
    const xs = [...new Set(FP.map(o => o.x))].sort((a, b) => a - b);
    xs.forEach(x => { s('line', { x1: x, x2: x, y1: H + 2, y2: H + 6, class: 'tick' }, g); s('text', { x: x, y: H + 11, class: 'ord', 'text-anchor': 'end', transform: `rotate(-90 ${x} ${H + 11})` }, g, f(x, 1).replace(',0', '')); });
    const zs = [...new Set(FP.map(o => o.z))].sort((a, b) => a - b);
    zs.forEach(z => { s('line', { x1: -2, x2: -6, y1: Y(z), y2: Y(z), class: 'tick' }, g); s('text', { x: -7, y: Y(z) + 1, class: 'ord', 'text-anchor': 'end' }, g, String(z)); });
    s('text', { x: 0, y: -14, class: 'ttl' }, g, 'Pelat depan (front panel), dilihat dari depan · datum (0,0) kiri-bawah · mm');
    s('text', { x: 0, y: -8, class: 'lbl' }, g, 'Koordinat X dari tepi kiri, Z dari tepi bawah kotak (tanpa kaki). Pusat ke pusat. Ukuran lubang bertanda [ASUMSI] di tabel.');
  }
  function holeTable(el) {
    const rows = FP.map(o => `<tr><td>${o.id}</td><td>${o.t} <span class="muted">(${o.en})</span></td><td class="num">${f(o.x).replace(',0', '')}</td><td class="num">${o.z}</td><td>${KIND[o.k]}</td><td><span class="chip part">ASUMSI</span></td></tr>`).join('');
    el.innerHTML = `<table class="tbl dense"><thead><tr><th>ID</th><th>Fungsi</th><th class="num">X</th><th class="num">Z</th><th>Lubang</th><th>Ukuran lubang</th></tr></thead><tbody>${rows}</tbody></table>`;
  }
  function drawTop(el) {
    const W = B.W, D = B.D, svg = sheet(el, W, D, [22, 34, 24, 26], 'Tata letak dalam, tampak atas'); defs(svg);
    const Y = y => D - y; const g = s('g', {}, svg);
    s('rect', { x: 0, y: 0, width: W, height: D, class: 'outl' }, g);
    s('rect', { x: IN.x0, y: Y(IN.y1), width: IN.x1 - IN.x0, height: IN.y1 - IN.y0, class: 'inner' }, g);
    s('rect', { x: IN.x0, y: Y(IN.y0 + DEPTH_FP), width: IN.x1 - IN.x0, height: DEPTH_FP, fill: 'url(#hatch)', class: 'keep' }, g);
    s('text', { x: 200, y: Y(IN.y0 + DEPTH_FP) + 4.5, class: 'lbl' }, g, 'pelat depan, dalam 25 ' + A);
    FEET.forEach(([x, y]) => s('circle', { cx: x, cy: Y(y), r: 10, class: 'hid' }, g));
    VENTS.floor.pts.forEach(([x, y]) => s('circle', { cx: x, cy: Y(y), r: HOLE / 2, class: 'vin' }, g));
    const J = P.jetson;
    { const x0 = Math.max(IN.x0, J.x - 20), x1 = Math.min(IN.x1, J.x + J.dx + 20), y0 = Math.max(IN.y0, J.y - 20), y1 = Math.min(IN.y1, J.y + J.dy + 20); s('rect', { x: x0, y: Y(y1), width: x1 - x0, height: y1 - y0, class: 'keepout' }, g); }
    PARTS.forEach(p => {
      s('rect', { x: p.x, y: Y(p.y + p.dy), width: p.dx, height: p.dy, class: p.pcb ? 'pcb' : 'board' }, g);
      const lx = p.x + p.dx / 2, ly = Y(p.y + p.dy / 2);
      if (p.id === 'm5') s('text', { x: p.x + p.dx / 2, y: Y(p.y + p.dy) - 1.5, class: 'blbl', 'text-anchor': 'middle' }, g, 'M5 panel gangguan (tegak) 140 × 12');
      else { s('text', { x: lx, y: ly - 1, class: 'blbl', 'text-anchor': 'middle' }, g, p.id === 'jetson' ? 'M2 Jetson Orin Nano' : p.id === 'esp32' ? 'M3 ESP32' : 'M4 rantai sinyal'); s('text', { x: lx, y: ly + 4, class: 'lbl', 'text-anchor': 'middle' }, g, `${f(p.dx).replace(',0', '')} × ${f(p.dy).replace(',0', '')} @ (${p.x}, ${p.y})`); }
    });
    VENTS.lid.pts.forEach(([x, y]) => s('circle', { cx: x, cy: Y(y), r: HOLE / 2, class: 'vout' }, g));
    // connectors on walls
    CONN.forEach(c => {
      if (c.wall === 'rear') { const w = c.d || c.w; s('rect', { x: c.x - w / 2, y: Y(B.D) - 1, width: w, height: 1 + c.depth, class: 'conn' }, g); s('text', { x: c.x, y: -3, class: 'lbl', 'text-anchor': 'middle' }, g, `${c.id} ${c.t}`); }
      else { s('rect', { x: B.W - c.depth, y: Y(c.y + c.d / 2), width: c.depth + 1, height: c.d, class: 'conn' }, g); s('text', { x: B.W + 3, y: Y(c.y) + 1, class: 'lbl' }, g, c.id); }
    });
    const C = checks();
    dimH(g, P.m4.x + P.m4.dx, J.x, Y(120), f(C.gapM4, 0));
    dimV(g, 205, Y(P.m5.y + P.m5.dy), Y(J.y), f(C.gapM5, 0));
    dimV(g, 100, Y(IN.y0 + DEPTH_FP), Y(P.m4.y), '');
    s('text', { x: 101.5, y: Y(31) + 1, class: 'dimt' }, g, f(C.gapM4FP, 0));
    dimV(g, 230, Y(J.y + J.dy), Y(IN.y1), f(C.rearCable, 0));
    datum(g, 0, D);
    dimH(g, 0, W, D + 16, '250'); dimV(g, -12, 0, D, '190');
    s('text', { x: 0, y: -14, class: 'ttl' }, g, 'Tata letak dalam, tampak atas (top internal layout) · belakang di atas, depan di bawah · mm');
    s('text', { x: 0, y: -8.5, class: 'lbl' }, g, 'Biru: lubang masuk di lantai. Merah putus-putus: lubang keluar di tutup. Garis putus hijau: zona 20 mm di sekitar papan kilang.');
    s('text', { x: W / 2, y: D + 22, class: 'lbl', 'text-anchor': 'middle' }, g, 'pelat depan (front panel)');
  }
  function drawSide(el) {
    const D = B.D, H = B.H, svg = sheet(el, D, H, [24, 40, 26, 24], 'Potongan samping A–A'); defs(svg);
    const Y = z => H - z; const g = s('g', {}, svg);
    // walls in section (x = 187)
    const sec = (x, z, w, h) => s('rect', { x, y: Y(z + h), width: w, height: h, class: 'sect' }, g);
    sec(0, 0, B.t, IN.z1); sec(B.D - B.t, 0, B.t, IN.z1); // front, rear
    // floor with holes at x = 188 column
    const floorYs = VENTS.floor.pts.filter(p => p[0] === 188).map(p => p[1]).sort((a, b) => a - b);
    let y0 = B.t; floorYs.forEach(y => { sec(y0, 0, y - HOLE / 2 - y0, B.t); y0 = y + HOLE / 2; }); sec(y0, 0, B.D - B.t - y0, B.t);
    const lidYs = VENTS.lid.pts.filter(p => p[0] === 187).map(p => p[1]).sort((a, b) => a - b);
    let l0 = 0; lidYs.forEach(y => { sec(l0, IN.z1, y - HOLE / 2 - l0, B.lid); l0 = y + HOLE / 2; }); sec(l0, IN.z1, B.D - l0, B.lid);
    // rear wall holes as gaps: overdraw white
    [...new Set(VENTS.rear.pts.map(p => p[1]))].forEach(z => s('rect', { x: B.D - B.t - 0.2, y: Y(z + HOLE / 2), width: B.t + 0.4, height: HOLE, class: 'gap' }, g));
    // far (left) wall holes seen through the section
    VENTS.left.pts.forEach(([y, z]) => s('circle', { cx: y, cy: Y(z), r: HOLE / 2, class: 'vin' }, g));
    FEET.filter(p => p[0] === 235).forEach(([, y]) => s('rect', { x: y - 10, y: Y(0), width: 20, height: B.feet, class: 'foot' }, g));
    const J = P.jetson, M5 = P.m5;
    s('rect', { x: J.y, y: Y(J.z + J.dz), width: J.dy, height: J.dz, class: 'board' }, g);
    s('text', { x: J.y + J.dy / 2, y: Y(J.z + J.dz / 2) + 1.5, class: 'blbl light', 'text-anchor': 'middle' }, g, 'M2 papan kilang 79 × 21');
    [J.y + 6, J.y + J.dy - 6].forEach(y => s('rect', { x: y - 2, y: Y(J.z), width: 4, height: STAND, class: 'stand' }, g));
    s('rect', { x: J.y, y: Y(J.z + J.dz + 15), width: J.dy, height: 15, class: 'clear' }, g);
    s('text', { x: J.y + J.dy / 2, y: Y(J.z + J.dz + 7.5) + 1.3, class: 'lbl', 'text-anchor': 'middle' }, g, '≥ 15 mm bebas di atas kipas');
    s('rect', { x: M5.y, y: Y(M5.z + M5.dz), width: M5.dy, height: M5.dz, class: 'pcb' }, g);
    s('text', { x: M5.y + M5.dy / 2, y: Y(40), class: 'blbl', 'text-anchor': 'middle', transform: `rotate(-90 ${M5.y + M5.dy / 2} ${Y(40)})` }, g, 'M5 tegak');
    const C = checks();
    dimV(g, J.y + J.dy + 8, Y(IN.z1), Y(J.z + J.dz), f(C.headroom, 0));
    dimV(g, B.D + 8, Y(IN.z1), Y(IN.z0), '74 dalam');
    dimV(g, B.D + 22, 0, Y(0), '80');
    dimV(g, -10, Y(0), Y(-B.feet), '10');
    dimV(g, J.y - 6, Y(J.z), Y(IN.z0), '6');
    s('text', { x: J.y + J.dy + 11, y: Y(40), class: 'lbl' }, g, '80 − 21 = 59');
    s('text', { x: J.y + J.dy + 11, y: Y(40) + 3, class: 'lbl' }, g, 'dari tinggi luar');
    // airflow
    const flow = (d, cls) => s('path', { d, class: cls, 'marker-end': cls === 'flin' ? 'url(#flowin)' : 'url(#flowout)' }, g);
    flow(`M60,${Y(-9)} L60,${Y(2)}`, 'flin'); flow(`M76,${Y(-9)} L76,${Y(2)}`, 'flin');
    flow(`M70,${Y(6)} C 90,${Y(20)} 110,${Y(45)} 125,${Y(70)}`, 'flin');
    flow(`M125,${Y(70)} L125,${Y(92)}`, 'flout'); flow(`M150,${Y(70)} L150,${Y(92)}`, 'flout');
    flow(`M175,${Y(66)} L${B.D + 6},${Y(66)}`, 'flout');
    s('text', { x: 40, y: Y(-B.feet) + 6, class: 'lbl' }, g, 'masuk: lantai + dinding samping bawah');
    s('text', { x: 120, y: Y(92) - 2, class: 'lbl' }, g, 'keluar: tutup + dinding belakang atas');
    datum(g, 0, H);
    dimH(g, 0, D, H + 20, '190');
    s('text', { x: 0, y: -16, class: 'ttl' }, g, 'Potongan A–A di x = 187 (melalui papan kilang), dilihat dari kanan · depan di kiri · mm');
    s('text', { x: 0, y: -10, class: 'lbl' }, g, 'Tebal dinding, lantai, dan tutup 3 mm (ABS). Lingkaran biru: lubang masuk di dinding kiri di balik potongan.');
  }
  function drawWalls(el) {
    // rear wall seen from behind (u = 250 − x), right wall seen from the right (u = y), lid from above (x, y)
    const svg = sheet(el, 250 + 20 + 190, 80, [22, 6, 22, 16], 'Templat dinding belakang dan kanan'); defs(svg);
    const H = B.H, Y = z => H - z, g = s('g', {}, svg);
    // rear
    s('rect', { x: 0, y: 0, width: 250, height: H, class: 'outl' }, g);
    VENTS.rear.pts.forEach(([x, z]) => s('circle', { cx: 250 - x, cy: Y(z), r: HOLE / 2, class: 'vout' }, g));
    CONN.filter(c => c.wall === 'rear').forEach(c => {
      const u = 250 - c.x;
      if (c.d) { s('circle', { cx: u, cy: Y(c.z), r: c.d / 2, class: 'cut' }, g); cross(g, u, Y(c.z), c.d / 2); }
      else { s('rect', { x: u - c.w / 2, y: Y(c.z + c.h / 2), width: c.w, height: c.h, class: 'cut' }, g); [-1, 1].forEach(k => s('circle', { cx: u + k * c.sh, cy: Y(c.z), r: c.shd / 2, class: 'cut' }, g)); cross(g, u, Y(c.z), 3); }
      s('text', { x: u, y: Y(c.z) + 11, class: 'lbl', 'text-anchor': 'middle' }, g, `${c.id} ${c.t} (${f(u).replace(',0', '')}, ${c.z})`);
    });
    s('text', { x: 125, y: Y(66) - 8, class: 'lbl', 'text-anchor': 'middle' }, g, 'keluar 25 × 2, Ø5, pitch 8; u = 29…221, z = 62 dan 70');
    datum(g, 0, H); dimH(g, 0, 250, H + 14, '250');
    s('text', { x: 0, y: -14, class: 'ttl' }, g, 'Dinding belakang, dilihat dari belakang · u = 250 − x');
    // right
    const o = 270; s('rect', { x: o, y: 0, width: 190, height: H, class: 'outl' }, g);
    VENTS.right.pts.forEach(([y, z]) => s('circle', { cx: o + y, cy: Y(z), r: HOLE / 2, class: 'vin' }, g));
    CONN.filter(c => c.wall === 'right').forEach(c => { s('circle', { cx: o + c.y, cy: Y(c.z), r: c.d / 2, class: 'cut' }, g); cross(g, o + c.y, Y(c.z), c.d / 2); s('text', { x: o + c.y, y: Y(c.z) - c.d / 2 - 2, class: 'lbl', 'text-anchor': 'middle' }, g, `${c.id} ${c.t} (${c.y}, ${c.z})`); });
    s('text', { x: o + 98, y: Y(26), class: 'lbl', 'text-anchor': 'middle' }, g, 'masuk 17 × 2, Ø5, pitch 8; u = 34…162, z = 10 dan 18 (kiri sama)');
    datum(g, o, H); dimH(g, o, o + 190, H + 14, '190');
    s('text', { x: o, y: -14, class: 'ttl' }, g, 'Dinding kanan, dilihat dari kanan · u = y, depan di kiri');
    s('text', { x: 0, y: -8, class: 'lbl' }, g, 'Tutup: keluar 13 × 10, Ø5, pitch 8, x = 139…235, y = 89…161 (tampak atas). Lantai: masuk 16 × 7, x = 116…236, y = 34…82.');
  }

  function download(el, name) {
    const svg = el.querySelector('svg'); if (!svg) return;
    const c = svg.cloneNode(true); c.setAttribute('xmlns', NS); c.setAttribute('width', c.dataset.w + 'mm'); c.setAttribute('height', c.dataset.h + 'mm');
    const a = document.createElement('a'); a.href = URL.createObjectURL(new Blob([c.outerHTML], { type: 'image/svg+xml' })); a.download = name; a.click(); setTimeout(() => URL.revokeObjectURL(a.href), 1000);
  }
  const DWG_CSS = `.outl{fill:#fff;stroke:#111;stroke-width:.5}.inner{fill:none;stroke:#111;stroke-width:.25}.hid{fill:none;stroke:#777;stroke-width:.2;stroke-dasharray:1.2 .8}.zone{fill:none;stroke:#bbb;stroke-width:.2;stroke-dasharray:2 1}.zonet{font:2.2px sans-serif;fill:#888}.cut{fill:#fff;stroke:#111;stroke-width:.35}.cl{stroke:#c33;stroke-width:.12}.idt{font:2.4px sans-serif;fill:#c33}.lbl{font:2.3px sans-serif;fill:#333}.ttl{font:3.2px sans-serif;fill:#111}.ord{font:2.2px sans-serif;fill:#333}.tick{stroke:#333;stroke-width:.15}.dim{stroke:#333;stroke-width:.18}.dimt{font:2.6px sans-serif;fill:#111}.arrh{fill:#333}.datum{fill:#c33}.vin{fill:none;stroke:#2b6cb0;stroke-width:.25}.vout{fill:none;stroke:#c0392b;stroke-width:.25;stroke-dasharray:.8 .5}.board{fill:#b9c2bb;stroke:#111;stroke-width:.3}.pcb{fill:#cfe3c9;stroke:#3d6b38;stroke-width:.3}.blbl{font:2.8px sans-serif;fill:#111}.blbl.light{fill:#111}.keep{stroke:none}.hatchl{stroke:#bbb;stroke-width:.3}.keepout{fill:none;stroke:#2f8f4f;stroke-width:.25;stroke-dasharray:1.5 1}.conn{fill:#999;stroke:#333;stroke-width:.2}.sect{fill:#999;stroke:#333;stroke-width:.15}.gap{fill:#fff}.foot{fill:#333}.stand{fill:#888}.clear{fill:#dff0e0;stroke:#2f8f4f;stroke-width:.2;stroke-dasharray:1 .6}.flin,.flout{fill:none;stroke-width:.6}.flin{stroke:#2b6cb0}.flout{stroke:#c0392b}.fin{fill:#2b6cb0}.fout{fill:#c0392b}`;

  // ---------- checks tab ----------
  function renderChecks(el) {
    const C = checks(), T = C.th, ok = '<span class="chip ok">memenuhi</span>', part = (t) => `<span class="chip part">${t}</span>`, bad = (t) => `<span class="chip bad">${t}</span>`;
    const outer = `${B.W} × ${B.D} × ${B.H} (+ kaki ${B.feet} = ${B.H + B.feet})`;
    const S = [
      ['S39', 'Daya listrik total di semua masukan DC', '≤ 30 W (≤ 20 W)', '26,2 W maks., 10,6 W tipikal', ok + ' TA', 'Ideal hanya pada mode 15 W papan kilang'],
      ['S40', 'Ukuran luar p × l × t', '≤ 350 × 250 × 120 (≤ 300 × 200 × 80)', outer, ok + ' TA', B.H + B.feet > 80 ? 'Ideal: badan 80 mm memenuhi, dengan kaki 90 mm melebihi 80' : ''],
      ['S41', 'Massa tanpa adaptor', '≤ 2,5 kg (≤ 1,5 kg)', `≈ ${f(C.mass / 1000, 2)} kg`, ok + ' TA dan Ideal', 'anggaran massa di bawah; ditimbang di B400'],
      ['S42', 'Masukan catu DC dari luar kotak', '≤ 2 (1)', '2: J1 19 V barrel, J2 5 V USB-C', ok + ' TA', 'beda jenis konektor, tidak dapat tertukar'],
      ['S43', 'Tegangan tertinggi di dalam kotak', '≤ 20 V DC', '19 V ± 5 % = 19,95 V', ok, 'hanya rel 19 V, 5 V, 3,3 V; adaptor di luar kotak'],
      ['S44', 'Rentang suhu ruang operasi', '20–30 °C (15–35 °C)', 'uji fungsi di kedua ujung', part('diuji B500'), 'termometer ruang + log'],
      ['S45', 'Kenaikan suhu udara di dalam kotak, daya maks.', '≤ 15 K (≤ 10 K)', `tertutup ≈ ${f(T.closed, 0)} K; konveksi alami lewat lubang ≈ ${f(T.dTnat, 0)} K`, bad('bergantung kipas'), `ΔT 10 K butuh ${f(T.Vneed * 3600, 1)} m³/jam; tarikan cerobong alami hanya ≈ ${f(T.Qnat10 * 3600, 1)} m³/jam pada ΔT 10 K`]
    ];
    const K = [
      ['Tebal dinding, lantai, tutup', '3 mm ABS', '3 mm', ok],
      ['Tinggi bebas di atas papan kilang', '≥ 15 mm di atas kipas', `${f(C.headroom, 0)} mm (lantai 3 + dudukan 6 + papan 21; tutup 3)`, ok],
      ['Tinggi bebas versi salindia (80 − 21)', 'pembanding', `${f(C.deck59, 0)} mm, belum dikurangi lantai, dudukan, tutup`, part('lihat catatan 2')],
      ['Jarak PCB M4 ke papan kilang', '≥ 20 mm', `${f(C.gapM4, 0)} mm`, C.gapM4 >= 20 ? ok : bad('kurang')],
      ['Jarak PCB M5 (sisi komponen) ke papan kilang', '≥ 20 mm', `${f(C.gapM5, 0)} mm`, C.gapM5 >= 20 ? ok : bad('kurang')],
      ['Jarak ESP32 ke papan kilang', 'tidak ditetapkan', `${f(C.gapESP, 0)} mm`, ok],
      ['Jarak PCB M4 ke komponen pelat depan', '≥ 5 mm ' + A, `${f(C.gapM4FP, 0)} mm`, C.gapM4FP >= 5 ? ok : bad('kurang')],
      ['Ruang kabel di belakang papan kilang', '≥ 20 mm ' + A, `${f(C.rearCable, 0)} mm`, C.rearCable >= 20 ? ok : bad('kurang')],
      ['Jarak tepi ke tepi antarlubang pelat depan', '≥ 5 mm ' + A, `${f(C.minFP, 1)} mm terkecil`, C.minFP >= 5 ? ok : bad('kurang')],
      ['Jarak J3 ke J4 (dinding kanan), tepi ke tepi', '≥ 15 mm untuk jari ' + A, `${f(C.rightGap, 0)} mm`, C.rightGap >= 15 ? ok : bad('kurang')],
      ['Jarak J1 ke J2 (dinding belakang), tepi ke tepi', '≥ 15 mm ' + A, `${f(C.rearGap, 1)} mm`, C.rearGap >= 15 ? ok : bad('kurang')],
      ['Jarak konektor ke lubang ventilasi', '≥ 5 mm ' + A, `${f(C.connToVent, 1)} mm`, C.connToVent >= 5 ? ok : bad('kurang')],
      ['Lubang masuk (lantai 112 + samping 2 × 34)', '≈ 35 cm²', `${ventN('in')} × Ø5 = ${f(ventArea('in') / 100, 1)} cm²`, ok],
      ['Lubang keluar (tutup 130 + belakang 50)', '≈ 35 cm²', `${ventN('out')} × Ø5 = ${f(ventArea('out') / 100, 1)} cm²`, ok],
      ['Lebar sekat antarlubang (pitch 8 − Ø5)', '≥ tebal dinding ' + A, `${C.web} mm`, ok],
      ['Kecepatan udara di lubang pada 8,6 m³/jam', 'informasi', `${f(T.vel, 2)} m/s`, ok],
      ['Proteksi sentuh IP20', 'jari Ø12,5 tidak masuk', 'lubang terbesar di dinding Ø20 berisi konektor; ventilasi Ø5', ok],
      ['Kaki karet', '≥ 10 mm', '4 × Ø20 × 10 ' + A, ok]
    ];
    const tr = r => `<tr>${r.map(c => `<td>${c}</td>`).join('')}</tr>`;
    const cal = [
      ['Papan kilang: tinggi total dengan kipas, pola lubang dudukan, letak port', 'ukuran 100 × 79 × 21 mm bersumber [29]; pola lubang belum'],
      ['ESP32-DevKitC V4: panjang, lebar, tinggi dengan soket, letak USB', 'cara pasang di soket header'],
      ['OLED 0,96": ukuran modul, area kaca, jarak lubang M2', 'jendela 26 × 15, lubang ±11,5 mm'],
      ['Tombol tekan: diameter bushing dan mur', 'Ø12'],
      ['Toggle mini: diameter bushing, tab anti-putar', 'Ø6,2'],
      ['Sakelar putar 5 posisi dan pemilih saluran: bushing, pin penahan, diameter kenop', 'Ø9,5, kenop Ø20'],
      ['LED 5 mm atau dudukan LED', 'Ø5'],
      ['Sakelar daya utama', 'Ø12'],
      ['Barrel jack 19 V: diameter ulir panel', 'Ø11'],
      ['USB-C panel mount: potongan dan jarak sekrup', '10 × 4, sekrup Ø3,2 di ±12,5'],
      ['Konektor analog 12 pin dan RS-485 4 pin: diameter ulir, kunci, kedalaman badan', 'Ø20 dan Ø12; dalam 30 dan 25'],
      ['Kedalaman komponen pelat depan di balik pelat', '25 mm'],
      ['Dudukan (standoff) dan tebal ABS kotak jadi', '6 mm; 3 mm'],
      ['Ukuran luar kotak ABS jadi (bila memakai kotak siap beli)', '250 × 190 × 80']
    ];
    const M = MASS.map(([a, b]) => `<tr><td>${a}</td><td class="num">${b}</td></tr>`).join('');
    el.innerHTML = `
      <h2>Catatan sumber</h2>
      <ol class="tight">
        <li><b>Ukuran kotak 250 × 190 × 80 mm.</b> Angka ini dipakai di tabel daya dan termal serta di perhitungan luas permukaan: 2(0,25·0,19 + 0,25·0,08 + 0,19·0,08) = ${f(T.Aw, 3)} m². Label "tampak atas, 350 × 250 mm" pada sketsa Lampiran H adalah batas S40 TA (350 × 250 × 120), bukan ukuran kotak. Semua gambar di sini memakai 250 × 190 × 80.</li>
        <li><b>Tinggi bebas di atas papan kilang.</b> 80 − 21 = 59 mm dihitung dari tinggi luar. Dengan lantai 3 mm, dudukan 6 mm ${A}, dan tutup 3 mm, ruang bebas nyata ${f(C.headroom, 0)} mm. Keduanya jauh di atas syarat 15 mm.</li>
        <li><b>Letak PCB M5.</b> Di posisi sketsa (depan-kanan, di depan papan kilang), PCB datar hanya punya kedalaman ${P.jetson.y - 20 - (IN.y0 + DEPTH_FP)} mm di antara komponen pelat depan dan zona 20 mm, jadi 100 cm² tidak muat bersama M4. M5 berdiri tegak di belakang sakelar panel gangguan, yang memang terpasang padanya.</li>
        <li><b>Termal.</b> ${f(T.Vneed * 3600, 1)} m³/jam untuk ΔT 10 K tidak tercapai oleh tarikan cerobong alami setinggi kotak (≈ ${f(T.Qnat10 * 3600, 1)} m³/jam, C<sub>d</sub> 0,6 ${A}). Tanpa aliran paksa, keseimbangan dinding + lubang memberi ≈ ${f(T.dTnat, 0)} K, di atas S45 TA 15 K. Kipas papan kilang harus mendorong udara lewat lubang tutup; arahnya diperiksa dengan uji benang atau asap saat uji S45.</li>
        <li><b>Penugasan 7 LED</b> (DAYA, INIT, MANUAL, AUTO, BACKUP, FAULT, GANGGUAN) mengikuti keadaan mesin keadaan M3.5; LED GANGGUAN menyala bila ada sakelar panel gangguan yang aktif ${A}.</li>
      </ol>
      <h2>Spesifikasi S39–S45</h2>
      <table class="tbl dense"><thead><tr><th>ID</th><th>Besaran</th><th>TA (Ideal)</th><th>Desain</th><th>Status</th><th>Catatan</th></tr></thead><tbody>${S.map(tr).join('')}</tbody></table>
      <h2>Ruang bebas dan jarak</h2>
      <table class="tbl dense"><thead><tr><th>Pemeriksaan</th><th>Syarat</th><th>Nilai</th><th>Status</th></tr></thead><tbody>${K.map(tr).join('')}</tbody></table>
      <div class="hilpair">
        <div><h2>Anggaran massa</h2>
          <table class="tbl dense"><thead><tr><th>Bagian</th><th class="num">g</th></tr></thead><tbody>${M}<tr><td><b>Total</b> ${A}</td><td class="num"><b>${f(C.mass, 0)}</b></td></tr></tbody></table>
          <p class="caption">Cek kotak: luas luar ${f(T.Aw * 1e4, 0)} cm² × 3 mm × 1,05 g/cm³ (ABS ${A}) dikurangi ${ventN('in') + ventN('out')} lubang = ${f(C.shell, 0)} g, sesuai anggaran 500 g.</p></div>
        <div><h2>Ukur dengan jangka sorong sebelum mengebor</h2>
          <table class="tbl dense"><thead><tr><th>Yang diukur</th><th>Nilai di gambar ${A}</th></tr></thead><tbody>${cal.map(([a, b]) => `<tr><td>${a}</td><td>${b}</td></tr>`).join('')}</tbody></table></div>
      </div>
      <p class="caption">Sumber: B200 S39–S45, B300 subbab 3.7 dan Lampiran H, daftar bahan, [29] NVIDIA Jetson Orin Nano Developer Kit. Perhitungan termal memakai h = 5,5 W/m²K, ρ udara Bandung 1,09 kg/m³, c<sub>p</sub> 1005 J/kgK, udara ruang 25 °C, tinggi cerobong 80 mm ${A}.</p>`;
  }

  // ---------- 3D ----------
  const THREE_URL = 'https://cdn.jsdelivr.net/npm/three@0.187.0/build/three.module.js';
  let V = null;
  async function render3D(root) {
    if (V) { V.resize(); return; }
    const host = root.querySelector('#hil3d'), info = root.querySelector('#hilinfo'), msg = root.querySelector('#hil3dmsg');
    let T;
    try { T = await import(THREE_URL); } catch (e) { msg.hidden = false; msg.textContent = 'Pratinjau 3D memuat Three.js dari cdn.jsdelivr.net dan koneksi itu gagal. Gambar berukuran dan tabel tetap tersedia.'; return; }
    msg.hidden = true;
    const scene = new T.Scene(); scene.background = new T.Color(0xf4f2ee);
    const cam = new T.PerspectiveCamera(32, 1, 1, 5000);
    const ren = new T.WebGLRenderer({ antialias: true }); ren.setPixelRatio(Math.min(2, window.devicePixelRatio || 1));
    host.appendChild(ren.domElement);
    scene.add(new T.HemisphereLight(0xffffff, 0xb8b2a8, 1.6));
    const dl = new T.DirectionalLight(0xffffff, 1.6); dl.position.set(300, 500, 400); scene.add(dl);
    const dl2 = new T.DirectionalLight(0xffffff, 0.5); dl2.position.set(-300, 200, -300); scene.add(dl2);
    const v3 = (x, y, z) => new T.Vector3(x - B.W / 2, z - B.H / 2, B.D / 2 - y);
    const ABS = c => new T.MeshStandardMaterial({ color: c, roughness: 0.92, metalness: 0 });
    const edgeM = new T.LineBasicMaterial({ color: 0x5a5650, transparent: true, opacity: 0.55 });
    const groups = {}; const G = (id, ex) => { const g = new T.Group(); g.userData.ex = ex || [0, 0, 0]; scene.add(g); groups[id] = g; return g; };
    const box = (g, x, y, z, dx, dy, dz, mat, edges = true) => { const m = new T.Mesh(new T.BoxGeometry(dx, dz, dy), mat); m.position.copy(v3(x + dx / 2, y + dy / 2, z + dz / 2)); g.add(m); if (edges) { const e = new T.LineSegments(new T.EdgesGeometry(m.geometry), edgeM); e.position.copy(m.position); g.add(e); } return m; };
    const pick = []; const info3 = {};
    // shell
    const shellMat = ABS(0xd8d4cc), wallMat = ABS(0xd2cec6);
    const base = G('base');
    box(base, 0, 0, 0, B.W, B.D, B.t, shellMat);
    box(base, 0, 0, 0, B.t, B.D, IN.z1, wallMat); box(base, B.W - B.t, 0, 0, B.t, B.D, IN.z1, wallMat); box(base, 0, B.D - B.t, 0, B.W, B.t, IN.z1, wallMat);
    FEET.forEach(([x, y]) => { const m = new T.Mesh(new T.CylinderGeometry(10, 10, B.feet, 28), ABS(0x2b2b2b)); m.position.copy(v3(x, y, -B.feet / 2)); base.add(m); });
    // front panel with printed labels
    const panel = G('panel', [0, 0, 70]);
    const cv = document.createElement('canvas'), PX = 8; cv.width = B.W * PX; cv.height = IN.z1 * PX; const cx = cv.getContext('2d');
    cx.fillStyle = '#d9d5cd'; cx.fillRect(0, 0, cv.width, cv.height);
    cx.strokeStyle = '#a8a39a'; cx.lineWidth = 3; ZONES.forEach(z => { cx.strokeRect(z.x0 * PX, 2 * PX, (z.x1 - z.x0) * PX, (IN.z1 - 4) * PX); });
    cx.fillStyle = '#4a463f'; cx.textAlign = 'center'; cx.font = `500 ${2.6 * PX}px sans-serif`;
    ZONES.forEach(z => cx.fillText(z.t.split(' (')[0], (z.x0 + z.x1) / 2 * PX, (IN.z1 - 4.6) * PX));
    cx.font = `${2.3 * PX}px sans-serif`; cx.fillStyle = '#2d2a25';
    FP.forEach(o => { if (o.k !== 'oled') cx.fillText(o.t, o.x * PX, (IN.z1 - (o.z - (o.k === 'rot' ? 13 : o.d / 2 + 3.4))) * PX); });
    cx.font = `${1.9 * PX}px sans-serif`; cx.fillStyle = '#6b665d'; cx.fillText('Konsep, bukan data kilang. Tidak untuk keputusan operasi.', 125 * PX, (IN.z1 - 3.2) * PX);
    const tex = new T.CanvasTexture(cv); tex.colorSpace = T.SRGBColorSpace; tex.anisotropy = 4;
    const pm = [wallMat, wallMat, wallMat, wallMat, new T.MeshStandardMaterial({ map: tex, roughness: 0.9 }), wallMat];
    const pmesh = new T.Mesh(new T.BoxGeometry(B.W, IN.z1, B.t), pm); pmesh.position.copy(v3(B.W / 2, B.t / 2, IN.z1 / 2)); panel.add(pmesh);
    const pe = new T.LineSegments(new T.EdgesGeometry(pmesh.geometry), edgeM); pe.position.copy(pmesh.position); panel.add(pe);
    const front = (x, z, d = 0) => v3(x, -d, z);
    const cyl = (r, h, c, seg = 24) => { const m = new T.Mesh(new T.CylinderGeometry(r, r, h, seg), ABS(c)); m.rotation.x = Math.PI / 2; return m; };
    FP.forEach(o => {
      let m;
      if (o.k === 'oled') {
        const oc = document.createElement('canvas'); oc.width = 256; oc.height = 148; const c2 = oc.getContext('2d'); c2.fillStyle = '#05070c'; c2.fillRect(0, 0, 256, 148); c2.fillStyle = '#7fd6ff'; c2.font = '22px monospace'; c2.fillText(o.id === 'D1' ? 'KILANG  t=0' : 'MODE AUTO', 14, 40); c2.fillText(o.id === 'D1' ? 'J 18259' : 'FF-1 0.62', 14, 80); c2.fillText(o.id === 'D1' ? 'AI1 2.41 V' : 'AO2 1.86 V', 14, 120);
        const ot = new T.CanvasTexture(oc); ot.colorSpace = T.SRGBColorSpace;
        m = new T.Mesh(new T.PlaneGeometry(OLED.w, OLED.h), new T.MeshBasicMaterial({ map: ot })); m.position.copy(front(o.x, o.z, 0.25));
        const mod = box(panel, o.x - OLED.mod / 2, B.t, o.z - OLED.mod / 2, OLED.mod, 4, OLED.mod, ABS(0x1f4f8a));
        mod.userData = { kind: 'part', id: o.id }; pick.push(mod);
      } else if (o.k === 'btn') { m = cyl(o.d / 2 - 0.5, 7, o.c); m.position.copy(front(o.x, o.z, 3.5)); const r = cyl(o.d / 2 + 1, 2, 0x333333); r.position.copy(front(o.x, o.z, 1)); panel.add(r); }
      else if (o.k === 'led') { m = new T.Mesh(new T.SphereGeometry(2.5, 16, 12), new T.MeshStandardMaterial({ color: o.c, emissive: o.c, emissiveIntensity: 0.35, roughness: 0.4 })); m.position.copy(front(o.x, o.z, 0.8)); }
      else if (o.k === 'tog' || o.k === 'pwr') {
        m = new T.Group(); const bu = cyl(o.d / 2 + 0.6, 6, 0xb0b0b0); bu.position.z = 3; m.add(bu);
        const lv = new T.Mesh(new T.CylinderGeometry(o.k === 'pwr' ? 1.6 : 1, o.k === 'pwr' ? 1.6 : 1, o.k === 'pwr' ? 16 : 12, 12), ABS(0xe0e0e0)); lv.rotation.x = Math.PI / 2 - 0.45; lv.position.set(0, 2.6, 9); m.add(lv);
        m.position.copy(front(o.x, o.z, 0));
      } else if (o.k === 'rot') {
        m = new T.Group(); const k = cyl(10, 14, 0x1d1d1d, 32); k.position.z = 7; m.add(k);
        const ptr = new T.Mesh(new T.BoxGeometry(1.4, 7, 0.6), ABS(0xffffff)); ptr.position.set(0, 4.5, 14.2); m.add(ptr);
        m.position.copy(front(o.x, o.z, 0));
      }
      m.traverse(c => { if (c.isMesh) { c.userData = { kind: 'part', id: o.id }; pick.push(c); } });
      panel.add(m);
      info3[o.id] = { name: `${o.id} ${o.t}`, role: `pelat depan, ${o.en}`, size: KIND[o.k], pos: `X ${o.x}, Z ${o.z} dari kiri-bawah pelat depan`, src: 'ukuran lubang ' + A, at: v3(o.x, -2, o.z + (o.k === 'oled' ? 9 : 8)), grp: 'panel' };
    });
    const pi = { name: 'Pelat depan (front panel)', role: 'ABS 3 mm, 250 × 77 mm; zona kilang, panel gangguan, pengendali', size: '250 × 3 × 77', pos: 'y = 0…3', src: '[B300 3.7]', at: v3(125, -2, 80), grp: 'panel' };
    pmesh.userData = { kind: 'part', id: 'panel' }; pick.push(pmesh); info3.panel = pi;
    // lid
    const lid = G('lid', [0, 80, 0]); const lidMat = ABS(0xdcd8d0); lidMat.transparent = true;
    const lidMesh = box(lid, 0, 0, IN.z1, B.W, B.D, B.lid, lidMat); lidMesh.userData = { kind: 'part', id: 'lid' }; pick.push(lidMesh);
    info3.lid = { name: 'Tutup (lid)', role: 'ABS 3 mm, lubang keluar 13 × 10 di atas papan kilang', size: '250 × 190 × 3', pos: 'z = 77…80', src: 'IP20 [33]', at: v3(60, 95, 82), grp: 'lid' };
    // vent discs
    const holeMat = new T.MeshBasicMaterial({ color: 0x1c1a17, side: T.DoubleSide, transparent: true });
    const lidHoleMat = holeMat.clone();
    const disc = new T.CircleGeometry(HOLE / 2, 18);
    const inst = (g, pts, place, mat) => { const im = new T.InstancedMesh(disc, mat, pts.length); const o = new T.Object3D(); pts.forEach((p, i) => { place(o, p); o.updateMatrix(); im.setMatrixAt(i, o.matrix); }); g.add(im); return im; };
    inst(base, VENTS.floor.pts, (o, [x, y]) => { o.position.copy(v3(x, y, -0.1)); o.rotation.set(Math.PI / 2, 0, 0); }, holeMat);
    inst(base, VENTS.floor.pts, (o, [x, y]) => { o.position.copy(v3(x, y, B.t + 0.1)); o.rotation.set(-Math.PI / 2, 0, 0); }, holeMat);
    inst(base, VENTS.left.pts, (o, [y, z]) => { o.position.copy(v3(-0.1, y, z)); o.rotation.set(0, -Math.PI / 2, 0); }, holeMat);
    inst(base, VENTS.right.pts, (o, [y, z]) => { o.position.copy(v3(B.W + 0.1, y, z)); o.rotation.set(0, Math.PI / 2, 0); }, holeMat);
    inst(base, VENTS.rear.pts, (o, [x, z]) => { o.position.copy(v3(x, B.D + 0.1, z)); o.rotation.set(0, Math.PI, 0); }, holeMat);
    inst(lid, VENTS.lid.pts, (o, [x, y]) => { o.position.copy(v3(x, y, B.H + 0.1)); o.rotation.set(-Math.PI / 2, 0, 0); }, lidHoleMat);
    // connectors
    CONN.forEach(c => {
      const g = new T.Group(); let m;
      if (c.d) { m = new T.Mesh(new T.CylinderGeometry(c.d / 2 + 1.5, c.d / 2 + 1.5, 9, 28), ABS(c.col)); const n = new T.Mesh(new T.CylinderGeometry(c.d / 2 - 1, c.d / 2 - 1, 10, 6), ABS(0x666666)); g.add(n); }
      else { m = new T.Mesh(new T.BoxGeometry(c.w + 2 * c.sh + 6, 4, c.h + 6), ABS(c.col)); m.rotation.x = 0; }
      g.add(m);
      if (c.wall === 'rear') { g.rotation.x = Math.PI / 2; g.position.copy(v3(c.x, B.D + 4, c.z)); }
      else { g.rotation.z = Math.PI / 2; g.position.copy(v3(B.W + 4, c.y, c.z)); }
      g.traverse(x => { if (x.isMesh) { x.userData = { kind: 'part', id: c.id }; pick.push(x); } });
      base.add(g);
      info3[c.id] = { name: `${c.id} ${c.t}`, role: c.en, size: c.d ? `lubang Ø${f(c.d).replace(',0', '')}` : `potongan ${c.w} × ${c.h} + 2 × Ø${f(c.shd)}`, pos: c.wall === 'rear' ? `dinding belakang, x ${c.x}, z ${c.z}` : `dinding kanan, y ${c.y}, z ${c.z}`, src: 'ukuran ' + A, at: c.wall === 'rear' ? v3(c.x, B.D + 12, c.z + 10) : v3(B.W + 12, c.y, c.z + 14), grp: 'base' };
    });
    // internal blocks
    PARTS.forEach(p => {
      const g = G(p.id, p.ex);
      const mat = p.pcb ? new T.MeshStandardMaterial({ color: p.col, roughness: 0.7, transparent: true, opacity: 0.85 }) : ABS(p.col);
      const m = box(g, p.x, p.y, p.z, p.dx, p.dy, p.dz, mat); m.userData = { kind: 'part', id: p.id }; pick.push(m);
      info3[p.id] = { name: p.name, role: p.role, size: `${f(p.dx).replace(',0', '')} × ${f(p.dy).replace(',0', '')} × ${f(p.dz).replace(',0', '')}`, pos: `(${p.x}, ${p.y}, ${p.z})`, src: p.src, at: v3(p.x + p.dx / 2, p.y + p.dy / 2, p.z + p.dz + 6), grp: p.id };
    });
    info3.esp32.role += '; OLED kedua papan terpasang di pelat depan, kabel I2C';
    // standoffs
    [[P.jetson, 6], [P.m4, 5], [P.esp32, 4]].forEach(([p, k]) => [[k, k], [p.dx - k, k], [k, p.dy - k], [p.dx - k, p.dy - k]].forEach(([a, b]) => { const m = new T.Mesh(new T.CylinderGeometry(2.5, 2.5, STAND, 10), ABS(0xb9a46a)); m.position.copy(v3(p.x + a, p.y + b, IN.z0 + STAND / 2)); groups[p.id].add(m); }));
    // clearance zones
    const clr = new T.Group(); scene.add(clr);
    const J = P.jetson;
    const zone = new T.Mesh(new T.BoxGeometry(J.dx, 15, J.dy), new T.MeshBasicMaterial({ color: 0x2f8f4f, transparent: true, opacity: 0.14, depthWrite: false }));
    zone.position.copy(v3(J.x + J.dx / 2, J.y + J.dy / 2, J.z + J.dz + 7.5)); clr.add(zone);
    const ze = new T.LineSegments(new T.EdgesGeometry(zone.geometry), new T.LineBasicMaterial({ color: 0x2f8f4f })); ze.position.copy(zone.position); clr.add(ze);
    const ko = [[J.x - 20, J.y - 20], [J.x + J.dx + 20, J.y - 20], [J.x + J.dx + 20, J.y + J.dy + 20], [J.x - 20, J.y + J.dy + 20]].map(([x, y]) => v3(Math.max(IN.x0, Math.min(IN.x1, x)), Math.max(IN.y0, Math.min(IN.y1, y)), IN.z0 + 0.5));
    clr.add(new T.LineLoop(new T.BufferGeometry().setFromPoints(ko), new T.LineDashedMaterial({ color: 0x2f8f4f, dashSize: 4, gapSize: 3 }))); clr.children[clr.children.length - 1].computeLineDistances();
    // airflow
    const air = new T.Group(); scene.add(air);
    const arrow = (from, dir, col, len = 34) => air.add(new T.ArrowHelper(dir.clone().normalize(), from, len, col, 8, 5));
    const up = new T.Vector3(0, 1, 0), BLUE = 0x2b6cb0, RED = 0xc0392b;
    [[140, 45], [190, 45], [230, 75], [160, 75]].forEach(([x, y]) => arrow(v3(x, y, -B.feet - 30), up, BLUE, 30));
    [[60], [130]].forEach(([y]) => { arrow(v3(-40, y, 14), new T.Vector3(1, 0, 0), BLUE); arrow(v3(B.W + 40, y, 14), new T.Vector3(-1, 0, 0), BLUE); });
    [[150, 100], [200, 100], [170, 150], [225, 150]].forEach(([x, y]) => arrow(v3(x, y, B.H + 4), up, RED, 30));
    [[60], [125], [190]].forEach(([x]) => arrow(v3(x, B.D + 4, 66), new T.Vector3(0, 0, -1), RED, 30));

    // labels
    const ov = root.querySelector('#hillabels');
    const LBL = ['jetson', 'esp32', 'm4', 'm5', 'panel', 'lid', 'D1', 'D2', 'R1', 'T1', 'J1', 'J2', 'J3', 'J4'];
    const short = { jetson: 'M2 Jetson', esp32: 'M3 ESP32', m4: 'M4 PCB', m5: 'M5 PCB', panel: 'Pelat depan', lid: 'Tutup', D1: 'OLED kilang', D2: 'OLED pengendali', R1: 'Bias 5 posisi', T1: 'Putus AI1–AI4', J1: '19 V DC', J2: '5 V USB-C', J3: 'Analog 12 kawat', J4: 'RS-485' };
    const lbl = {}; LBL.forEach(id => { const b = document.createElement('button'); b.type = 'button'; b.className = 'hlbl'; b.textContent = short[id]; b.addEventListener('click', () => select(id)); ov.appendChild(b); lbl[id] = b; });
    let sel = null; const occ = new T.Raycaster(); const shellM = base.children.filter(m => m.isMesh && !m.isInstancedMesh);
    function select(id) {
      sel = id; const d = info3[id];
      info.innerHTML = d ? `<h3>${d.name}</h3><dl class="kv"><dt>Fungsi</dt><dd>${d.role}</dd><dt>Ukuran (mm)</dt><dd class="measured">${d.size}</dd><dt>Posisi (mm)</dt><dd class="measured">${d.pos}</dd><dt>Sumber</dt><dd>${d.src}</dd></dl>` : '';
      Object.entries(lbl).forEach(([k, b]) => b.classList.toggle('on', k === id));
      pick.forEach(m => { const e = m.material && m.material.emissive; if (!e) return; if (m.userData.e0 === undefined) m.userData.e0 = e.getHex(); e.setHex(m.userData.id === id ? 0x6a4b00 : m.userData.e0); });
      draw();
    }
    // controls
    const st = { th: 0.72, ph: 1.0, r: 540, tgt: new T.Vector3(0, -5, 0), lidOp: 0.45, ex: 0 };
    function place() { const r = st.r * (1 + 0.4 * st.ex), ty = st.tgt.y + 25 * st.ex; cam.position.set(st.tgt.x + r * Math.sin(st.ph) * Math.sin(st.th), ty + r * Math.cos(st.ph), st.tgt.z + r * Math.sin(st.ph) * Math.cos(st.th)); cam.lookAt(st.tgt.x, ty, st.tgt.z); }
    function apply() {
      for (const g of Object.values(groups)) { const [a, b, c] = g.userData.ex; g.position.set(a * st.ex, b * st.ex, c * st.ex); }
      clr.position.copy(groups.jetson.position);
      lidMat.opacity = st.lidOp; lidMat.depthWrite = st.lidOp > 0.98; lidHoleMat.opacity = Math.max(0.15, st.lidOp); lidMesh.visible = st.lidOp > 0.02;
    }
    let raf = 0; function draw() { if (raf) return; raf = requestAnimationFrame(() => { raf = 0; place(); apply(); ren.render(scene, cam); labels(); }); }
    function labels() {
      const w = host.clientWidth, h = host.clientHeight, show = root.querySelector('#hilshowlbl').checked;
      LBL.forEach(id => { const d = info3[id], b = lbl[id]; if (!d || !show) { b.hidden = true; return; } const p = d.at.clone().add(groups[d.grp] ? groups[d.grp].position : new T.Vector3()); p.project(cam); const wp = d.at.clone().add(groups[d.grp] ? groups[d.grp].position : new T.Vector3()); const dist = cam.position.distanceTo(wp); occ.set(cam.position, wp.clone().sub(cam.position).normalize()); const hit = occ.intersectObjects(pick.concat(shellM).filter(m => m.visible && !(m === lidMesh && st.lidOp < 0.6)), false)[0]; b.classList.toggle('behind', !!hit && hit.distance < dist - 4 && hit.object.userData.id !== id); b.hidden = p.z > 1; b.style.transform = `translate(${(p.x + 1) / 2 * w}px, ${(1 - p.y) / 2 * h}px) translate(-50%, -100%)`; });
    }
    function resize() { const w = host.clientWidth, h = host.clientHeight; if (!w || !h) return; ren.setSize(w, h, false); cam.aspect = w / h; cam.updateProjectionMatrix(); draw(); }
    const ptrs = new Map(); let moved = 0, pinch0 = 0;
    ren.domElement.addEventListener('pointerdown', e => { ren.domElement.setPointerCapture(e.pointerId); ptrs.set(e.pointerId, [e.clientX, e.clientY]); moved = 0; if (ptrs.size === 2) { const [a, b] = [...ptrs.values()]; pinch0 = Math.hypot(a[0] - b[0], a[1] - b[1]); } });
    ren.domElement.addEventListener('pointermove', e => {
      if (!ptrs.has(e.pointerId)) return; const [px, py] = ptrs.get(e.pointerId); const dx = e.clientX - px, dy = e.clientY - py; ptrs.set(e.pointerId, [e.clientX, e.clientY]); moved += Math.abs(dx) + Math.abs(dy);
      if (ptrs.size === 2) { const [a, b] = [...ptrs.values()]; const d = Math.hypot(a[0] - b[0], a[1] - b[1]); if (pinch0) st.r = Math.max(250, Math.min(1600, st.r * pinch0 / d)); pinch0 = d; }
      else { st.th -= dx * 0.008; st.ph = Math.max(0.08, Math.min(Math.PI - 0.08, st.ph - dy * 0.008)); }
      draw();
    });
    const up_ = e => { ptrs.delete(e.pointerId); pinch0 = 0; if (moved < 4 && e.type === 'pointerup') clickPick(e); };
    ren.domElement.addEventListener('pointerup', up_); ren.domElement.addEventListener('pointercancel', up_);
    ren.domElement.addEventListener('wheel', e => { e.preventDefault(); st.r = Math.max(250, Math.min(1600, st.r * Math.exp(e.deltaY * 0.001))); draw(); }, { passive: false });
    const rc = new T.Raycaster();
    function clickPick(e) {
      const r = ren.domElement.getBoundingClientRect(); rc.setFromCamera(new T.Vector2((e.clientX - r.left) / r.width * 2 - 1, -(e.clientY - r.top) / r.height * 2 + 1), cam);
      const hits = rc.intersectObjects(pick.filter(m => m.visible && !(m === lidMesh && st.lidOp < 0.6)), false);
      if (hits.length) select(hits[0].object.userData.id);
    }
    root.querySelector('#hillid').addEventListener('input', e => { st.lidOp = +e.target.value / 100; root.querySelector('#hillidv').textContent = e.target.value + ' %'; draw(); });
    root.querySelector('#hilex').addEventListener('input', e => { st.ex = +e.target.value / 100; draw(); });
    root.querySelector('#hilexbtn').addEventListener('click', () => { const t0 = performance.now(), a = st.ex, b = st.ex > 0.5 ? 0 : 1; const sl = root.querySelector('#hilex'); (function step(t) { const k = Math.min(1, (t - t0) / 500); st.ex = a + (b - a) * (1 - Math.pow(1 - k, 3)); sl.value = Math.round(st.ex * 100); draw(); if (k < 1) requestAnimationFrame(step); })(t0); });
    root.querySelector('#hilair').addEventListener('change', e => { air.visible = e.target.checked; draw(); });
    root.querySelector('#hilclr').addEventListener('change', e => { clr.visible = e.target.checked; draw(); });
    root.querySelector('#hilshowlbl').addEventListener('change', draw);
    const VIEWS = { iso: [0.72, 1.0], depan: [0, Math.PI / 2], atas: [0, 0.08], kanan: [Math.PI / 2, Math.PI / 2], belakang: [Math.PI, 1.15] };
    root.querySelectorAll('[data-view]').forEach(b => b.addEventListener('click', () => { const [t, p] = VIEWS[b.dataset.view]; st.th = t; st.ph = p; st.r = b.dataset.view === 'iso' ? 540 : 470; draw(); }));
    new ResizeObserver(resize).observe(host);
    V = { resize, select }; resize(); select('jetson');
  }

  // ---------- public ----------
  let drawn = false;
  window.HIL = {
    tab(name) {
      const root = document.getElementById('page-hil');
      const map = { hil: 'sec-hil', hilgambar: 'sec-hilgambar', hilcek: 'sec-hilcek' };
      Object.entries(map).forEach(([k, id]) => { document.getElementById(id).hidden = k !== name; });
      root.querySelectorAll('[data-hiltab]').forEach(a => a.setAttribute('aria-selected', String(a.dataset.hiltab === name)));
      document.querySelectorAll('[data-navsub]').forEach(a => { if (a.dataset.navsub === name) a.setAttribute('aria-current', 'true'); else a.removeAttribute('aria-current'); });
      if (name === 'hil') render3D(root);
      if (name === 'hilgambar' && !drawn) {
        drawn = true;
        drawFront(document.getElementById('dwgfront')); holeTable(document.getElementById('dwgholes')); drawTop(document.getElementById('dwgtop')); drawSide(document.getElementById('dwgside')); drawWalls(document.getElementById('dwgwalls'));
        root.querySelectorAll('[data-dl]').forEach(b => b.addEventListener('click', () => download(document.getElementById(b.dataset.dl), b.dataset.dl.replace('dwg', 'kotak-') + '-1to1.svg')));
      }
      if (name === 'hilcek' && !document.getElementById('hilchecks').innerHTML) renderChecks(document.getElementById('hilchecks'));
    },
    get view() { return V; },
    checks, thermal, VENTS, FP, PARTS, CONN, B
  };
})();
