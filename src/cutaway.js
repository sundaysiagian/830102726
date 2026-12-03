/* Cutaway drawings of each equipment type, drawn from the live model numbers.
   Each drawing returns { svg, hs: [{ n, x, y, t, b }] } in a 440 x 290 viewBox; hs are the numbered
   parts explained beside the drawing. Colour of a fluid follows its temperature (blue cold, red hot). */
(function (root) {
  const f = (v, d = 1) => (v == null || !isFinite(v)) ? '–' : v.toFixed(d);
  const STOPS = [[-165, [36, 70, 190]], [-90, [62, 136, 214]], [-30, [128, 182, 226]], [10, [178, 184, 196]], [45, [232, 160, 70]], [90, [204, 64, 46]]];
  const mix = (T, k) => { let i = 0; while (i < STOPS.length - 2 && T > STOPS[i + 1][0]) i++; const [t0, a] = STOPS[i], [t1, b] = STOPS[i + 1]; const u = Math.max(0, Math.min(1, (T - t0) / (t1 - t0))); return 'rgb(' + a.map((v, j) => Math.round((v + (b[j] - v) * u) * k)).join(',') + ')'; };
  const tcol = T => mix(T, 1), tdark = T => mix(T, 0.7);
  const INK = 'var(--color-ink)', MUT = 'var(--color-muted)', STEEL = 'var(--color-paper-3)', STEEL2 = 'var(--color-rule)', PAPER = 'var(--color-paper)';
  const CY = { ng: 'var(--s-lng)', pr: 'var(--s-pr)', lr: 'var(--s-lr)', sr: 'var(--s-sr)', sw: 'var(--s-sw)', feed: 'var(--s-feed)', acc: 'var(--color-accent)' };
  let uid = 0;
  const ar = (id, c) => `<marker id="${id}" viewBox="0 0 10 10" refX="7" refY="5" markerUnits="userSpaceOnUse" markerWidth="12" markerHeight="12" orient="auto"><path d="M0 0L10 5L0 10z" style="fill:${c}"/></marker>`;
  const tag = (x, y, l1, l2, c = INK, anchor = 'middle') => {
    const w = Math.max(l1.length, (l2 || '').length) * 6.2 + 14, hh = l2 ? 32 : 19, x0 = anchor === 'middle' ? x - w / 2 : anchor === 'end' ? x - w : x;
    return `<g><rect x="${x0}" y="${y}" width="${w}" height="${hh}" rx="5" style="fill:${PAPER};stroke:${c}" stroke-width="1.2"/><text x="${x0 + w / 2}" y="${y + 13}" text-anchor="middle" font-size="11" font-weight="600" style="fill:${c}">${l1}</text>${l2 ? `<text x="${x0 + w / 2}" y="${y + 26}" text-anchor="middle" font-size="10.5" style="fill:${MUT}">${l2}</text>` : ''}</g>`;
  };
  const svg = (body, defs = '') => `<svg viewBox="0 0 440 290" xmlns="http://www.w3.org/2000/svg" class="cwsvg" role="img"><defs>${defs}</defs>${body}</svg>`;
  const bubbles = (x0, x1, y0, y1, n, c = '#fff', cls = 'cw-bub', r = 2.4) => { let s = ''; for (let i = 0; i < n; i++) { const x = x0 + (x1 - x0) * (((i * 61) % 97) / 97), y = y0 + (y1 - y0) * (((i * 37) % 89) / 89); s += `<circle class="${cls}" style="animation-delay:${((i * 0.29) % 2.2).toFixed(2)}s;fill:${c}" cx="${x.toFixed(1)}" cy="${y.toFixed(1)}" r="${(r + (i % 3) * 0.7).toFixed(1)}"/>`; } return s; };
  const pipe = (pts, c, w = 12, cls = '') => { const d = pts.map(p => p.join(',')).join(' ');
    return `<polyline points="${d}" fill="none" style="stroke:${INK}" stroke-width="${w + 2.5}" stroke-linejoin="round" stroke-linecap="round" opacity=".8"/><polyline points="${d}" fill="none" style="stroke:${c}" stroke-width="${w}" stroke-linejoin="round" stroke-linecap="round"/><polyline class="cw-flow ${cls}" points="${d}" fill="none" stroke="#fff" stroke-width="2" stroke-dasharray="3 11" stroke-linecap="round" opacity=".8"/>`; };
  const thermo = (x, y, T, label) => { const h = 46, fill = Math.max(0.08, Math.min(1, (T + 165) / 250)) * (h - 10);
    return `<g><rect x="${x - 5}" y="${y}" width="10" height="${h}" rx="5" style="fill:${PAPER};stroke:${INK}" stroke-width="1.2"/><rect x="${x - 2.5}" y="${y + h - 4 - fill}" width="5" height="${fill}" rx="2.5" style="fill:${tcol(T)}"/><circle cx="${x}" cy="${y + h + 3}" r="7" style="fill:${tcol(T)};stroke:${INK}" stroke-width="1.2"/><text x="${x + 12}" y="${y + 20}" font-size="11.5" font-weight="600" style="fill:${INK}">${f(T)} °C</text>${label ? `<text x="${x + 12}" y="${y + 34}" font-size="10.5" style="fill:${MUT}">${label}</text>` : ''}</g>`; };
  const gauge = (x, y, P, Pmax, label) => { const a = Math.PI * (1 - Math.min(1, P / Pmax)); const nx = x + 17 * Math.cos(a), ny = y - 17 * Math.sin(a);
    return `<g><path d="M${x - 22} ${y} A 22 22 0 0 1 ${x + 22} ${y}" style="fill:${PAPER};stroke:${INK}" stroke-width="1.2"/><line x1="${x}" y1="${y}" x2="${nx.toFixed(1)}" y2="${ny.toFixed(1)}" style="stroke:var(--color-bad)" stroke-width="2.2" stroke-linecap="round"/><circle cx="${x}" cy="${y}" r="3" style="fill:${INK}"/><text x="${x}" y="${y + 14}" text-anchor="middle" font-size="11" font-weight="600" style="fill:${INK}">${f(P, 1)} bar</text>${label ? `<text x="${x}" y="${y + 26}" text-anchor="middle" font-size="10" style="fill:${MUT}">${label}</text>` : ''}</g>`; };
  const grad = (id, a, b, vert) => `<linearGradient id="${id}" x1="0" y1="${vert ? 1 : 0}" x2="${vert ? 0 : 1}" y2="0"><stop offset="0" style="stop-color:${a}"/><stop offset="1" style="stop-color:${b}"/></linearGradient>`;

  // ---------------- compressor ----------------
  function compressor(d) {
    const cx = 230, cy = 150, spd = Math.max(0.35, 2.4 / Math.pow(d.ratio, 0.6)), u = 'c' + (++uid);
    const blades = Array.from({ length: 10 }, (_, i) => `<path d="M0 -10 Q 20 -22 40 -14" style="stroke:${INK};fill:${d.color}" stroke-width="1.2" fill-opacity=".8" transform="rotate(${i * 36})"/>`).join('');
    const body = `
      <rect x="40" y="118" width="70" height="64" rx="8" style="fill:${STEEL};stroke:${INK}" stroke-width="1.8"/>${Array.from({ length: 6 }, (_, i) => `<line x1="${50 + i * 10}" y1="122" x2="${50 + i * 10}" y2="178" style="stroke:${STEEL2}" stroke-width="2"/>`).join('')}
      <text x="75" y="156" text-anchor="middle" font-size="16" font-weight="700" style="fill:${INK}">M</text>
      <rect x="110" y="144" width="52" height="12" style="fill:${STEEL2};stroke:${INK}" stroke-width="1.2"/>
      <path d="M ${cx} ${cy - 92} A 92 92 0 1 1 ${cx - 70} ${cy + 60} L ${cx - 52} ${cy + 38} A 66 66 0 1 0 ${cx} ${cy - 66} Z" style="fill:${STEEL};stroke:${INK}" stroke-width="1.8"/>
      <path d="M ${cx} ${cy - 92} L ${cx + 120} ${cy - 92} L ${cx + 120} ${cy - 62} L ${cx + 18} ${cy - 64}" style="fill:${STEEL};stroke:${INK}" stroke-width="1.8"/>
      <circle cx="${cx}" cy="${cy}" r="64" style="fill:${PAPER};stroke:${INK}" stroke-width="1.4"/>
      <circle cx="${cx}" cy="${cy}" r="64" fill="none" stroke-width="8" stroke-dasharray="4 6" opacity=".5" class="cw-spin" style="stroke:${tcol((d.Tin + d.Tout) / 2)};transform-origin:${cx}px ${cy}px;animation-duration:${(spd * 2).toFixed(2)}s"/>
      <g class="cw-spin" style="transform-origin:${cx}px ${cy}px;animation-duration:${spd.toFixed(2)}s"><g transform="translate(${cx} ${cy})">${blades}</g></g>
      <circle cx="${cx}" cy="${cy}" r="13" style="fill:${tcol(d.Tin)};stroke:${INK}" stroke-width="1.8"/>
      ${pipe([[20, 70], [100, 70], [100, 100], [cx - 30, 100], [cx - 8, cy - 8]], tcol(d.Tin), 11)}
      ${pipe([[cx + 120, cy - 77], [425, cy - 77]], tcol(d.Tout), 13)}
      ${tag(62, 22, 'masuk ' + f(d.Tin) + ' °C', f(d.Pin, 2) + ' bar · uap', tdark(d.Tin))}
      ${tag(378, 18, 'keluar ' + f(d.Tout) + ' °C', f(d.Pout, 2) + ' bar', tdark(d.Tout))}
      ${tag(378, 215, 'W = ' + f(d.W, 2) + ' MW', 'rasio ' + f(d.ratio, 2) + ' · η ' + f(d.eta, 2), INK)}
      ${d.stage ? tag(75, 215, d.stage, d.stage2 || '', INK) : ''}`;
    return { svg: svg(body), hs: [
      { n: 1, x: 120, y: 98, t: 'Suction dan impeller eye', b: `Uap masuk secara aksial pada ${f(d.Tin)} °C. Semuanya harus uap, minimal 10 K di atas titik embunnya, karena tetesan cairan yang menabrak sudu berputar ribuan rpm akan mengikisnya.` },
      { n: 2, x: cx + 30, y: cy + 24, t: 'Impeller', b: 'Sudu memutar gas dan menaikkan kecepatan tangensialnya. Energi yang diberikan per kg = u₂c<sub>θ2</sub> − u₁c<sub>θ1</sub> (persamaan turbomesin Euler). Gambar berputar lebih cepat pada rasio tekanan yang lebih rendah.' },
      { n: 3, x: cx - 72, y: cy - 30, t: 'Diffuser', b: 'Cincin yang melebar di sekitar impeller. Gas melambat dan energi kinetiknya berubah menjadi tekanan.' },
      { n: 4, x: cx + 84, y: cy + 30, t: 'Volute', b: 'Casing spiral dengan penampang yang makin besar. Volute mengumpulkan gas dari seluruh keliling menuju nozzle discharge.' },
      { n: 5, x: 400, y: cy - 52, t: 'Discharge', b: `Gas keluar pada ${f(d.Tout)} °C. Dengan η<sub>s</sub> < 1 entropi naik, jadi T₂ di atas T₂ₛ isentropik. Kerja = F(h₂ − h₁) = ${f(d.W, 3)} MW.` },
      { n: 6, x: 75, y: 112, t: 'Motor listrik', b: 'Penggerak, dicatu oleh generator gas turbine. Kecepatan motor adalah pegangan pengendali tekanan suction (PC di P&ID).' }] };
  }

  // ---------------- seawater cooler ----------------
  function swcooler(d) {
    const u = 'w' + (++uid);
    const tubes = [112, 132, 152, 172].map(y => `<line x1="70" y1="${y}" x2="370" y2="${y}" style="stroke:${CY.sw}" stroke-width="6" stroke-linecap="round"/><line class="cw-flow rev" x1="70" y1="${y}" x2="370" y2="${y}" stroke="#fff" stroke-width="2" stroke-dasharray="4 10" opacity=".8"/>`).join('');
    const baffles = [130, 200, 270, 340].map((x, i) => `<rect x="${x}" y="${i % 2 ? 98 : 120}" width="5" height="90" style="fill:${STEEL2};stroke:${INK}" stroke-width="1"/>`).join('');
    const drops = d.condense ? Array.from({ length: 16 }, (_, i) => `<circle class="cw-drop" style="animation-delay:${(i * 0.13).toFixed(2)}s;fill:${tcol(d.Tout)}" cx="${84 + i * 18}" cy="${116 + (i % 4) * 18}" r="3" stroke="#fff" stroke-width=".8"/>`).join('') : '';
    const body = `
      <rect x="55" y="88" width="330" height="124" rx="10" style="fill:url(#${u})"/>
      <rect x="55" y="88" width="330" height="124" rx="10" fill="none" style="stroke:${INK}" stroke-width="2"/>
      <ellipse cx="55" cy="150" rx="18" ry="62" style="fill:${STEEL};stroke:${INK}" stroke-width="1.8"/><ellipse cx="385" cy="150" rx="18" ry="62" style="fill:${STEEL2};stroke:${INK}" stroke-width="1.8"/>
      ${d.condense ? `<path d="M70 198 Q 220 190 372 198 L 372 206 Q 220 214 70 206 Z" style="fill:${tcol(d.Tout)}" opacity=".85"/>` : ''}
      ${tubes}${baffles}${drops}
      ${pipe([[110, 30], [110, 86]], tcol(d.Tin), 13)}${pipe([[330, 214], [330, 268]], tcol(d.Tout), 13)}
      ${pipe([[436, 150], [404, 150]], CY.sw, 10, 'rev')}${pipe([[37, 150], [6, 150]], CY.sw, 10, 'rev')}
      ${tag(200, 22, 'masuk ' + f(d.Tin) + ' °C', 'uap panas dari kompresor', tdark(d.Tin))}
      ${tag(232, 245, 'keluar ' + f(d.Tout) + ' °C', d.condense ? f(100 - d.vfOut * 100, 1) + ' % cair' : 'uap, tanpa kondensasi', tdark(d.Tout), 'end')}
      ${tag(395, 245, 'Q = ' + f(d.Q, 2) + ' MW', 'ke air laut', CY.sw)}`;
    return { svg: svg(body, `<linearGradient id="${u}" x1="0" y1="0" x2="1" y2="0"><stop offset="0" style="stop-color:${tcol(d.Tin)}" stop-opacity=".3"/><stop offset="1" style="stop-color:${tcol(d.Tout)}" stop-opacity=".3"/></linearGradient>`),
      hs: [
        { n: 1, x: 140, y: 60, t: 'Masukan refrigeran (sisi shell)', b: `Uap panas ${f(d.Tin)} °C dari kompresor mengalir di sekeliling tube.` },
        { n: 2, x: 250, y: 132, t: 'Tube air laut', b: 'Air laut mengalir di dalam tube, berlawanan arah dengan refrigeran. Suhu keluar refrigeran = suhu air laut + approach.' },
        { n: 3, x: 200, y: 98, t: 'Baffle', b: 'Pelat yang membelokkan aliran sisi shell bolak-balik melintasi tube, sehingga kecepatan dan koefisien perpindahan panasnya naik.' },
        d.condense ? { n: 4, x: 110, y: 200, t: 'Kondensat', b: 'PR mengembun di permukaan tube yang dingin (panas laten). Supaya keluar sebagai cairan penuh, tekanan PR minimal harus sama dengan tekanan gelembungnya pada suhu keluar.' }
          : { n: 4, x: 110, y: 200, t: 'Hanya pendinginan sensibel', b: 'Titik embun LR dan SR pada tekanannya berada di bawah suhu air laut, jadi tidak ada yang mengembun di sini.' },
        { n: 5, x: 360, y: 235, t: 'Keluaran', b: `Refrigeran keluar pada ${f(d.Tout)} °C menuju ${d.next}.` }] };
  }

  // ---------------- plate-fin precooler ----------------
  function platefin(d) {
    const dx = 26, dy = -16, n = d.layers.length, top = 66, gap = n > 4 ? 40 : 46, u = 'p' + (++uid);
    let body = '';
    d.layers.slice().reverse().forEach((L, ri) => {
      const i = n - 1 - ri, y = top + i * gap, x = 122;
      const face = `M${x} ${y} L ${x + 170} ${y} L ${x + 170 + dx} ${y + dy} L ${x + dx} ${y + dy} Z`;
      const fin = Array.from({ length: 17 }, (_, k) => `${x + 5 + k * 10},${y + (k % 2 ? 4 : 16)}`).join(' ');
      body += `<path d="${face}" style="fill:${L.boil ? 'var(--color-cool-soft)' : PAPER};stroke:${INK}" stroke-width="1.2"/><rect x="${x}" y="${y}" width="170" height="20" style="fill:url(#${u}g${i});stroke:${INK}" stroke-width="1.4"/><path d="M${x + 170} ${y} L ${x + 170 + dx} ${y + dy} L ${x + 170 + dx} ${y + dy + 20} L ${x + 170} ${y + 20} Z" style="fill:${STEEL2};stroke:${INK}" stroke-width="1.2"/>
        <polyline points="${fin}" fill="none" style="stroke:${INK}" stroke-width="1" opacity=".5"/>
        ${L.boil ? bubbles(x + 8, x + 162, y + 4, y + 17, Math.round(8 + L.vf * 300), CY.pr, 'cw-bubx', 1.6) : ''}
        <line x1="${L.boil ? 350 : 84}" y1="${y + 10}" x2="${L.boil ? 322 : 116}" y2="${y + 10}" style="stroke:${L.color}" stroke-width="5" marker-end="url(#${u}m${i})"/>
        <text x="${L.boil ? 354 : 80}" y="${y + 7}" text-anchor="${L.boil ? 'start' : 'end'}" font-size="11.5" font-weight="600" style="fill:${L.color}">${L.name}</text>
        <text x="${L.boil ? 354 : 80}" y="${y + 21}" text-anchor="${L.boil ? 'start' : 'end'}" font-size="10" style="fill:${MUT}">${f(L.Tin)} → ${f(L.Tout)} °C</text>`;
    });
    const defs = d.layers.map((L, i) => grad(u + 'g' + i, tcol(L.Tin), tcol(L.Tout)) + ar(u + 'm' + i, L.color)).join('');
    body += tag(220, 16, d.title, 'Q = ' + f(d.Q, 2) + ' MW · ΔT min ' + f(d.dT, 2) + ' K', d.dT > 0 ? INK : 'var(--color-bad)');
    return { svg: svg(body, defs), hs: [
      { n: 1, x: 300, y: top + 10, t: 'Lapisan (kanal)', b: 'Core adalah tumpukan lapisan aluminium yang di-brazing. Setiap aliran punya lapisannya sendiri. Lapisan panas dan lapisan PR yang mendidih bergantian.' },
      { n: 2, x: 150, y: top + gap + 10, t: 'Fin', b: 'Fin bergelombang di dalam setiap lapisan melipatgandakan luas perpindahan panas (ratusan m² per m³) dan ikut menahan tekanan.' },
      { n: 3, x: 250, y: top + gap * (n - 1) + 10, t: 'PR mendidih', b: `PR datang dari katup sebagai cairan dengan sedikit uap (${f(d.vfIn * 100, 1)} %) dan mendidih dengan glide suhu dari ${f(d.TcIn)} °C ke ${f(d.TcOut)} °C (superheat 10 K di ujungnya). Jumlah gelembung mengikuti fraksi uap.` },
      { n: 4, x: 128, y: top - 18, t: 'Parting sheet', b: 'Pelat datar di antara lapisan. Panas melewatinya, tapi fluidanya tidak pernah bercampur.' },
      { n: 5, x: 404, y: top + gap * (n - 1) + 34, t: 'Aliran berlawanan arah', b: `Aliran panas (kiri → kanan) dan PR (kanan → kiri) mengalir berlawanan, jadi beda suhu bisa tetap kecil sepanjang core. Approach tersempit ${f(d.dT, 2)} K.` }] };
  }

  // ---------------- spiral-wound heat exchanger ----------------
  function swhe(d) {
    const x0 = 160, w = 120, y0 = 30, h = 230, u = 's' + (++uid);
    let coils = '', defs = grad(u + 'sh', tcol(d.shell.Tout), tcol(d.shell.Tin), true);
    d.tubes.forEach((t, i) => {
      defs += `<linearGradient id="${u}t${i}" x1="0" y1="1" x2="0" y2="0"><stop offset="0" style="stop-color:${tcol(t.Tin)}"/><stop offset="1" style="stop-color:${tcol(t.Tout)}"/></linearGradient>`;
      let p = ''; for (let k = 0; k <= 60; k++) { const yy = y0 + h - 18 - k * (h - 50) / 60, xx = x0 + w / 2 + Math.sin(k * 0.75 + i * 2.1) * (22 + i * 13); p += (k ? 'L' : 'M') + xx.toFixed(1) + ' ' + yy.toFixed(1); }
      coils += `<path d="${p}" style="stroke:${INK}" stroke-width="5.5" fill="none" opacity=".55"/><path d="${p}" style="stroke:url(#${u}t${i})" stroke-width="3.6" fill="none"/>`;
    });
    const drops = Array.from({ length: Math.round(10 + d.shell.F / 40) }, (_, i) => `<circle class="cw-fall" style="animation-delay:${((i * 0.19) % 2.4).toFixed(2)}s;fill:${d.shell.color}" cx="${x0 + 12 + (i * 29) % (w - 24)}" cy="${y0 + 26}" r="2.4"/>`).join('');
    const legend = d.tubes.map((t, i) => tag(352, 86 + i * 38, t.name + ' ' + f(t.Tin) + ' → ' + f(t.Tout) + ' °C', '', t.color)).join('');
    const body = `
      <rect x="${x0}" y="${y0}" width="${w}" height="${h}" rx="44" style="fill:url(#${u}sh);stroke:${INK}" fill-opacity=".28" stroke-width="2"/>
      <rect x="${x0 + w / 2 - 5}" y="${y0 + 30}" width="10" height="${h - 60}" style="fill:${STEEL2};stroke:${INK}" stroke-width="1"/>
      ${coils}
      <rect x="${x0 + 10}" y="${y0 + 18}" width="${w - 20}" height="8" rx="3" style="fill:${d.shell.color}" opacity=".8"/>${drops}
      ${pipe([[x0 + w / 2, 288], [x0 + w / 2, y0 + h + 2]], tcol(d.tubes[0].Tin), 10)}${pipe([[x0 + w / 2, y0 - 2], [x0 + w / 2, 4]], tcol(d.tubes[0].Tout), 10)}
      ${pipe([[x0 + w + 2, y0 + 22], [x0 + w + 40, y0 + 22]], tcol(d.shell.Tin), 7, 'rev')}
      <polygon points="${x0 + w + 46},${y0 + 14} ${x0 + w + 46},${y0 + 30} ${x0 + w + 58},${y0 + 22}" style="fill:${PAPER};stroke:${INK}" stroke-width="1.4"/><polygon points="${x0 + w + 70},${y0 + 14} ${x0 + w + 70},${y0 + 30} ${x0 + w + 58},${y0 + 22}" style="fill:${PAPER};stroke:${INK}" stroke-width="1.4"/>
      <text x="${x0 + w + 58}" y="${y0 + 46}" text-anchor="middle" font-size="11" font-weight="600" style="fill:${INK}">JT</text>
      ${pipe([[x0 - 2, y0 + h - 30], [70, y0 + h - 30]], tcol(d.shell.Tout), 9)}
      ${thermo(40, 40, d.shell.Tin, 'shell, top')}${thermo(40, 150, d.shell.Tout, 'shell, outlet')}
      ${legend}
      ${tag(352, 86 + d.tubes.length * 38 + 4, 'Q = ' + f(d.Q, 2) + ' MW', 'ΔT min ' + f(d.dT, 2) + ' K', d.dT > 0 ? INK : 'var(--color-bad)')}`;
    return { svg: svg(body, defs), hs: [
      { n: 1, x: x0 + w / 2 + 32, y: y0 + h - 40, t: 'Bundel tube spiral', b: 'Ribuan tube kecil dililit berbentuk heliks di sekeliling inti. Aliran proses naik di dalam tube. Warnanya berubah dari suhu masuk (bawah) ke suhu keluar (atas).' },
      { n: 2, x: x0 + w / 2, y: y0 + 120, t: 'Mandrel (pipa inti)', b: 'Pipa tengah tempat tube dililit. Lilitan heliks memuat tube yang sangat panjang ke dalam shell yang ringkas dan tahan terhadap kontraksi termal.' },
      { n: 3, x: x0 + 22, y: y0 + 24, t: 'Distributor sisi shell', b: 'Menyebar refrigeran dari katup JT secara merata ke bundel. Distribusi yang tidak merata menimbulkan pinch lokal.' },
      { n: 4, x: x0 + w + 58, y: y0 + 8, t: 'Katup JT di puncak', b: `Refrigeran yang sudah didinginkan di tube-nya sendiri diekspansi sampai sekitar ${f(d.shell.P, 1)} bar. ${f(d.shell.vf * 100, 1)} % langsung ter-flash, sisanya mendidih di sisi shell.` },
      { n: 5, x: 92, y: y0 + h - 42, t: 'Uap keluar dari shell', b: `Refrigeran turun sambil mendidih dengan glide dari ${f(d.shell.Tin)} ke ${f(d.shell.Tout)} °C, lalu keluar sebagai uap 10 K di atas titik embunnya menuju kompresor.` }] };
  }

  // ---------------- valve ----------------
  function valve(d) {
    const nb = Math.min(60, Math.round(6 + d.vf * 700));
    const body = `
      <path d="M30 120 L 160 120 L 185 88 L 255 88 L 280 120 L 410 120 L 410 190 L 280 190 L 255 222 L 185 222 L 160 190 L 30 190 Z" style="fill:${STEEL};stroke:${INK}" stroke-width="2"/>
      <rect x="38" y="128" width="150" height="54" style="fill:${tcol(d.Tin)}" opacity=".9"/>
      <rect x="244" y="128" width="158" height="54" style="fill:${tcol(d.Tout)}" opacity=".55"/>
      <path d="M188 128 Q 220 150 244 128 L 244 182 Q 220 160 188 182 Z" style="fill:${tcol(d.Tout)}" opacity=".5"/>
      <path d="M206 88 L 234 88 L 234 140 L 220 156 L 206 140 Z" style="fill:${STEEL2};stroke:${INK}" stroke-width="1.8"/>
      <rect x="214" y="30" width="12" height="58" style="fill:${STEEL2};stroke:${INK}" stroke-width="1.2"/><rect x="190" y="18" width="60" height="16" rx="5" style="fill:${PAPER};stroke:${INK}" stroke-width="1.6"/>
      ${bubbles(250, 398, 132, 178, nb, '#fff', 'cw-bub', 2)}
      <line class="cw-flow" x1="44" y1="155" x2="180" y2="155" stroke="#fff" stroke-width="2" stroke-dasharray="6 10"/>
      ${gauge(95, 80, d.Pin, 60, 'in')}${gauge(345, 80, d.Pout, 60, 'out')}
      ${thermo(60, 220, d.Tin, 'subcooled liquid')}${thermo(300, 220, d.Tout, f(d.vf * 100, 1) + ' % vapour')}`;
    return { svg: svg(body), hs: [
      { n: 1, x: 220, y: 146, t: 'Plug dan seat (throat)', b: 'Celah sempit antara plug dan seat. Aktuator mengatur bukaannya. Model steady state hanya membutuhkan h<sub>out</sub> = h<sub>in</sub> dan P<sub>out</sub>.' },
      { n: 2, x: 110, y: 168, t: 'Cairan subcooled', b: `Masuk pada ${f(d.Tin)} °C dan ${f(d.Pin, 1)} bar, di bawah titik didihnya pada tekanan ini. Jadi 100 % cair.` },
      { n: 3, x: 330, y: 168, t: 'Zona flash', b: `Pada ${f(d.Pout, 2)} bar titik didihnya jauh lebih rendah. ${f(d.vf * 100, 1)} % cairan langsung ter-flash. Panas latennya diambil dari cairan itu sendiri, yang suhunya turun ke ${f(d.Tout)} °C. Jumlah gelembung mengikuti fraksi ini.` },
      { n: 4, x: 220, y: 24, t: 'Aktuator dan stem', b: 'Menggerakkan plug. Di plant, aktuator digerakkan oleh pengendali superheat (SH) atau level drum.' }] };
  }

  // ---------------- drum / separator / suction drum ----------------
  function drum(d) {
    const x0 = 160, w = 110, y0 = 34, h = 220, u = 'd' + (++uid);
    const liqFrac = d.mode === 'suction' ? 0.06 : d.mode === 'thermo' ? 0.55 : d.mode === 'acc' ? 0.5 : 0.42;
    const ly = y0 + h - 14 - liqFrac * (h - 40);
    const body = `
      <rect x="${x0}" y="${y0}" width="${w}" height="${h}" rx="44" style="fill:${STEEL};stroke:${INK}" stroke-width="2"/>
      <path d="M ${x0 + 3} ${ly} Q ${x0 + 30} ${ly - 6} ${x0 + 55} ${ly} T ${x0 + w - 3} ${ly} L ${x0 + w - 3} ${y0 + h - 30} Q ${x0 + w / 2} ${y0 + h + 4} ${x0 + 3} ${y0 + h - 30} Z" style="fill:${tcol(d.T)}" opacity=".75"/>
      ${d.mode !== 'suction' ? bubbles(x0 + 12, x0 + w - 12, ly + 8, y0 + h - 22, 12, '#fff') : ''}
      ${d.mode !== 'suction' ? bubbles(x0 + 14, x0 + w - 14, y0 + 40, ly - 12, Math.round(4 + d.beta * 120), d.color, 'cw-rise', 2) : ''}
      <rect x="${x0 + 12}" y="${y0 + 26}" width="${w - 24}" height="12" style="fill:url(#${u});stroke:${MUT}"/>
      ${pipe([[x0 + w / 2, y0 - 2], [x0 + w / 2, 4]], tcol(d.T), 9)}
      ${d.mode !== 'suction' ? pipe([[x0 + w / 2, y0 + h + 2], [x0 + w / 2, 288]], tcol(d.T), 9) : ''}
      ${pipe([[20, y0 + 110], [x0 - 2, y0 + 110]], tcol(d.T), 10)}
      ${d.mode === 'thermo' ? pipe([[x0 + w + 2, y0 + h - 40], [380, y0 + h - 40], [380, y0 + 70], [x0 + w + 2, y0 + 70]], tcol(d.T), 7) + `<rect x="362" y="${y0 + 95}" width="36" height="80" style="fill:var(--color-cool-soft);stroke:${INK}" stroke-width="1.4"/><text x="380" y="${y0 + 140}" text-anchor="middle" font-size="10" font-weight="600" style="fill:${INK}">HX</text>` : ''}
      ${d.mode === 'suction' ? `<g transform="translate(360 170)"><path d="M-40 0 A 40 40 0 0 1 40 0" style="fill:${PAPER};stroke:${INK}" stroke-width="1.4"/><path d="M-40 0 A 40 40 0 0 1 -12.4 -38" fill="none" style="stroke:var(--color-bad-soft)" stroke-width="7"/><line x1="0" y1="0" x2="${(32 * Math.cos(Math.PI * (1 - Math.min(1, d.SH / 20)))).toFixed(1)}" y2="${(-32 * Math.sin(Math.PI * (1 - Math.min(1, d.SH / 20)))).toFixed(1)}" style="stroke:var(--color-bad)" stroke-width="3" stroke-linecap="round"/><circle r="4" style="fill:${INK}"/><text y="18" text-anchor="middle" font-size="12" font-weight="700" style="fill:${INK}">${f(d.SH, 1)} K</text><text y="32" text-anchor="middle" font-size="10" style="fill:${MUT}">superheat (batas 10)</text></g>` : ''}
      ${tag(70, 238, f(d.T) + ' °C · ' + f(d.P, 2) + ' bar', d.mode === 'suction' ? 'uap kering' : d.mode === 'acc' ? 'inventori cair' : f(d.beta * 100, 1) + ' % uap', tdark(d.T))}`;
    const defs = `<pattern id="${u}" width="6" height="6" patternUnits="userSpaceOnUse"><path d="M0 0L6 6M6 0L0 6" style="stroke:${MUT}" stroke-width=".8"/></pattern>`;
    const hs = [
      { n: 1, x: 70, y: y0 + 98, t: 'Masukan', b: d.mode === 'suction' ? 'Uap superheated yang kembali dari sisi dingin heat exchanger.' : d.mode === 'acc' ? 'PR terkondensasi dari kondensor air laut.' : `Campuran dua fasa dari katup: ${f(d.beta * 100, 1)} % uap.` },
      { n: 2, x: x0 + w / 2 + 34, y: y0 + 32, t: 'Demister (mesh pad)', b: 'Jaring kawat yang menangkap tetesan halus yang terbawa uap, jadi yang keluar dari atas hanya uap.' },
      { n: 3, x: x0 + 24, y: ly + 18, t: d.mode === 'suction' ? 'Drain' : 'Level cairan', b: d.mode === 'suction' ? 'Di titik desain tidak ada cairan yang datang. Saat transien, cairan yang tertangkap dibuang di sini sehingga tidak sampai ke kompresor.' : d.mode === 'acc' ? 'Masuk = keluar pada steady state (dM/dt = 0). Level hanya bergerak saat transien, dan saat itu level dikendalikan.' : 'Gravitasi memisahkan fasa: cairan yang lebih berat di bawah, uap di atas. Uap lebih kaya komponen ringan (K > 1).' },
      { n: 4, x: x0 + w / 2 + 24, y: 14, t: 'Keluaran uap', b: d.mode === 'suction' ? 'Menuju suction kompresor.' : d.mode === 'thermo' ? 'Uap flash langsung menuju kompresor PR.' : d.mode === 'acc' ? 'Ruang uap di atas cairan. Tekanannya adalah tekanan kondensasi PR.' : 'Uap dan cairan diumpankan terpisah ke distributor sisi shell SWHE.' }];
    if (d.mode === 'thermo') hs.push({ n: 5, x: 400, y: y0 + 70, t: 'Loop thermosiphon', b: 'Cairan turun ke kanal precooler karena beratnya sendiri, mendidih, lalu campuran dua fasa yang lebih ringan naik kembali ke drum. Tanpa pompa.' });
    if (d.mode === 'suction') hs.push({ n: 5, x: 360, y: 120, t: 'Superheat', b: 'Selisih suhu uap di atas titik embunnya pada tekanan suction. Batasnya 10 K, dan di optimum nilainya tepat di batas itu.' });
    return { svg: svg(body, defs), hs };
  }

  // ---------------- liquid expander ----------------
  function expander(d) {
    const on = d.on;
    const blades = Array.from({ length: 9 }, (_, i) => `<path d="M0 -8 Q 18 4 34 -2" style="stroke:${INK};fill:${CY.sr}" stroke-width="1.2" fill-opacity="${on ? .8 : .3}" transform="rotate(${i * 40})"/>`).join('');
    const body = `<circle cx="150" cy="150" r="74" style="fill:${STEEL};stroke:${INK}" stroke-width="2"/><circle cx="150" cy="150" r="56" style="fill:${PAPER};stroke:${INK}"/>
      <g class="${on ? 'cw-spin rev' : ''}" style="transform-origin:150px 150px;animation-duration:.6s"><g transform="translate(150 150)">${blades}</g></g><circle cx="150" cy="150" r="11" style="fill:${INK}"/>
      <rect x="224" y="143" width="50" height="14" style="fill:${STEEL2};stroke:${INK}"/>
      <rect x="274" y="105" width="110" height="90" rx="10" style="fill:${on ? 'var(--color-accent-soft)' : STEEL};stroke:${INK}" stroke-width="1.8"/>
      <text x="329" y="146" text-anchor="middle" font-size="22" font-weight="700" style="fill:${INK}">G</text><text x="329" y="170" text-anchor="middle" font-size="12" font-weight="600" style="fill:${INK}">${f(d.W * 1000, 0)} kW</text>
      ${pipe([[20, 60], [100, 96]], tcol(d.Tin), 11)}${pipe([[150, 226], [150, 286]], tcol(d.Tout), 11)}
      ${tag(70, 20, 'SR cair ' + f(d.Tin) + ' °C', f(d.Pin, 1) + ' bar', CY.sr)}${tag(290, 240, 'keluar ' + f(d.Tout) + ' °C', 'flash ' + f(d.vfOn * 100, 1) + ' % (katup saja ' + f(d.vfOff * 100, 1) + ' %)', CY.sr)}`;
    return { svg: svg(body), hs: [
      { n: 1, x: 150, y: 110, t: 'Runner', b: 'Cairan bertekanan tinggi menggerakkan sudu runner. Kerja diambil dari fluida, jadi ekspansinya mendekati isentropik (η ≈ 0.80).' },
      { n: 2, x: 329, y: 112, t: 'Generator', b: 'Mengubah kerja poros menjadi listrik dan mengurangi daya yang harus dipasok gas turbine.' },
      { n: 3, x: 150, y: 250, t: 'Keluaran', b: 'Entalpinya lebih rendah daripada setelah katup, jadi lebih dingin dan flash lebih sedikit. Katup JT setelah expander mengambil sisa pressure drop.' }] };
  }

  // ---------------- ratio controller ----------------
  function ratio(d) {
    const nP = Math.round(4 + d.r * 80);
    const parts = Array.from({ length: nP }, (_, i) => `<circle class="cw-mv" style="animation-delay:${(i * 0.15).toFixed(2)}s;fill:${d.src_color}" cx="40" cy="232" r="3"/>`).join('');
    const body = `${pipe([[20, 80], [420, 80]], d.color, 14)}
      <circle cx="120" cy="80" r="20" style="fill:${PAPER};stroke:${INK}" stroke-width="1.8"/><text x="120" y="85" text-anchor="middle" font-size="12" font-weight="700" style="fill:${INK}">FT</text>
      <line x1="120" y1="100" x2="120" y2="140" style="stroke:${INK}" stroke-dasharray="4 3" stroke-width="1.4"/>
      <rect x="85" y="140" width="70" height="36" rx="6" style="fill:${PAPER};stroke:${INK}" stroke-width="1.8"/><text x="120" y="164" text-anchor="middle" font-size="14" font-weight="700" style="fill:${INK}">× ${f(d.r, 2)}</text>
      <line x1="155" y1="158" x2="215" y2="158" style="stroke:${INK}" stroke-dasharray="4 3" stroke-width="1.4"/>
      <circle cx="235" cy="158" r="20" style="fill:${PAPER};stroke:${INK}" stroke-width="1.8"/><text x="235" y="163" text-anchor="middle" font-size="12" font-weight="700" style="fill:${INK}">FFC</text>
      <line x1="235" y1="178" x2="235" y2="218" style="stroke:${INK}" stroke-dasharray="4 3" stroke-width="1.4"/>
      ${pipe([[20, 232], [330, 232], [330, 96]], d.src_color, 9)}${parts}
      <polygon points="222,222 222,242 235,232" style="fill:${PAPER};stroke:${INK}" stroke-width="1.4"/><polygon points="248,222 248,242 235,232" style="fill:${PAPER};stroke:${INK}" stroke-width="1.4"/>
      ${tag(110, 18, 'loop ' + d.loop, f(d.Floop, 0) + ' mol/s', d.color)}${tag(110, 256, 'make-up ' + f(d.r * d.Floop, 1) + ' mol/s', 'dari ' + d.src, INK)}`;
    return { svg: svg(body), hs: [
      { n: 1, x: 152, y: 62, t: 'Flow transmitter (FT)', b: 'Mengukur sirkulasi refrigeran, yaitu laju “wild” yang tidak dimanipulasi pengendali ini.' },
      { n: 2, x: 168, y: 140, t: 'Ratio station', b: 'Setpoint make-up = r × laju loop. Mengubah r adalah cara plant menggeser komposisi refrigeran.' },
      { n: 3, x: 262, y: 222, t: 'Katup make-up', b: 'Satu-satunya katup di loop ini. Flow controller (FFC) menggerakkannya supaya make-up mengikuti setpoint-nya.' },
      { n: 4, x: 350, y: 120, t: 'Titik injeksi', b: 'Make-up bergabung ke loop: z<sub>loop</sub> = (1 − r) z<sub>loop,0</sub> + r z<sub>source</sub>. Setiap batas fasa loop ikut bergeser.' }] };
  }

  // ---------------- gas-turbine generator ----------------
  function gtg(d) {
    const sc = 0.6 + Math.min(1.2, d.fuel / 120);
    const puffs = Array.from({ length: Math.round(3 + d.co2 * 1.5) }, (_, i) => `<circle class="cw-puff" style="animation-delay:${(i * .35).toFixed(2)}s;fill:${MUT}" cx="${300 + (i % 3) * 10}" cy="60" r="${6 + (i % 3) * 2}" opacity=".5"/>`).join('');
    const body = `<polygon points="40,90 130,112 130,188 40,210" style="fill:${STEEL};stroke:${INK}" stroke-width="1.8"/>
      <rect x="130" y="112" width="80" height="76" style="fill:var(--color-accent-soft);stroke:${INK}" stroke-width="1.8"/>
      <g class="cw-flame" style="transform-origin:170px 178px;transform:scale(${sc.toFixed(2)})"><path d="M150 178 Q 160 130 172 178 Q 182 146 192 178 Z" style="fill:var(--color-accent)"/><path d="M160 178 Q 168 150 176 178 Z" style="fill:var(--s-feed)"/></g>
      <polygon points="210,112 300,90 300,210 210,188" style="fill:${STEEL};stroke:${INK}" stroke-width="1.8"/>
      <rect x="300" y="143" width="36" height="14" style="fill:${STEEL2};stroke:${INK}"/><rect x="336" y="110" width="88" height="80" rx="10" style="fill:${PAPER};stroke:${INK}" stroke-width="1.8"/><text x="380" y="150" text-anchor="middle" font-size="22" font-weight="700" style="fill:${INK}">G</text><text x="380" y="172" text-anchor="middle" font-size="12" font-weight="600" style="fill:${INK}">${f(d.Wel, 2)} MW</text>
      ${pipe([[170, 30], [170, 110]], CY.feed, 9)}${pipe([[300, 96], [320, 64]], MUT, 10)}${puffs}
      ${tag(110, 14, 'fuel gas ' + f(d.fuel, 1) + ' MMBtu/h', '≈ ' + f(d.cost, 0) + ' USD/h', INK)}${tag(372, 20, 'CO₂ ' + f(d.co2, 2) + ' t/h', '≈ ' + f(d.costCO2, 0) + ' USD/h', MUT)}
      ${tag(85, 236, 'kompresor udara', '', INK)}${tag(255, 236, 'turbin', '', INK)}`;
    return { svg: svg(body), hs: [
      { n: 1, x: 85, y: 100, t: 'Kompresor udara', b: 'Mengompresi udara pembakaran. Kompresor ini memakai sebagian besar kerja turbin.' },
      { n: 2, x: 170, y: 124, t: 'Combustor', b: 'Membakar gas milik plant sendiri. Bahan bakar = W<sub>el</sub> / η<sub>GT</sub> (0.40 LHV), HHV = 1.109 × LHV. Nyala api membesar mengikuti laju bahan bakar.' },
      { n: 3, x: 255, y: 100, t: 'Turbin', b: 'Gas panas berekspansi melewati turbin, yang menggerakkan kompresor udara dan generator.' },
      { n: 4, x: 312, y: 56, t: 'Exhaust', b: 'CO₂ = 53.06 kg per MMBtu HHV, dihargai dengan harga allowance EU ETS di fungsi objektif.' },
      { n: 5, x: 380, y: 120, t: 'Generator', b: 'Listrik untuk lima motor kompresor. Pasokan grid daratan = 0 di kasus dasar.' }] };
  }

  root.CUT = { tcol, compressor, swcooler, platefin, swhe, valve, drum, expander, ratio, gtg };
})(typeof window !== 'undefined' ? window : globalThis);
