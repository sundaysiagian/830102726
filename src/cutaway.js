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
      ${tag(62, 22, 'in ' + f(d.Tin) + ' °C', f(d.Pin, 2) + ' bar · vapour', tdark(d.Tin))}
      ${tag(378, 18, 'out ' + f(d.Tout) + ' °C', f(d.Pout, 2) + ' bar', tdark(d.Tout))}
      ${tag(378, 215, 'W = ' + f(d.W, 2) + ' MW', 'ratio ' + f(d.ratio, 2) + ' · η ' + f(d.eta, 2), INK)}
      ${d.stage ? tag(75, 215, d.stage, d.stage2 || '', INK) : ''}`;
    return { svg: svg(body), hs: [
      { n: 1, x: 120, y: 98, t: 'Suction and impeller eye', b: `Vapour enters axially at ${f(d.Tin)} °C. It must be all vapour: at least 10 K above its dew point, because droplets hitting blades turning at thousands of rpm erode them.` },
      { n: 2, x: cx + 30, y: cy + 24, t: 'Impeller', b: 'The blades turn the gas and raise its tangential velocity. Energy given per kg = u₂c<sub>θ2</sub> − u₁c<sub>θ1</sub> (Euler turbomachine equation). The drawing spins faster at a lower pressure ratio.' },
      { n: 3, x: cx - 72, y: cy - 30, t: 'Diffuser', b: 'Widening ring around the impeller: the gas slows down and its kinetic energy becomes pressure.' },
      { n: 4, x: cx + 84, y: cy + 30, t: 'Volute', b: 'Spiral casing with growing cross-section that collects the gas from the whole circumference into the discharge nozzle.' },
      { n: 5, x: 400, y: cy - 52, t: 'Discharge', b: `Gas leaves at ${f(d.Tout)} °C. With η<sub>s</sub> < 1 the entropy rises, so T₂ is above the isentropic T₂ₛ; work = F(h₂ − h₁) = ${f(d.W, 3)} MW.` },
      { n: 6, x: 75, y: 112, t: 'Electric motor', b: 'Driver, fed by the gas-turbine generators. Motor speed is the handle of the suction pressure controller (PC on the P&ID).' }] };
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
      ${tag(200, 22, 'in ' + f(d.Tin) + ' °C', 'hot vapour from the compressor', tdark(d.Tin))}
      ${tag(232, 245, 'out ' + f(d.Tout) + ' °C', d.condense ? f(100 - d.vfOut * 100, 1) + ' % liquid' : 'vapour, no condensation', tdark(d.Tout), 'end')}
      ${tag(395, 245, 'Q = ' + f(d.Q, 2) + ' MW', 'to seawater', CY.sw)}`;
    return { svg: svg(body, `<linearGradient id="${u}" x1="0" y1="0" x2="1" y2="0"><stop offset="0" style="stop-color:${tcol(d.Tin)}" stop-opacity=".3"/><stop offset="1" style="stop-color:${tcol(d.Tout)}" stop-opacity=".3"/></linearGradient>`),
      hs: [
        { n: 1, x: 140, y: 60, t: 'Refrigerant inlet (shell side)', b: `Hot vapour at ${f(d.Tin)} °C from the compressor flows around the tubes.` },
        { n: 2, x: 250, y: 132, t: 'Seawater tubes', b: 'Seawater flows inside the tubes, against the refrigerant. Refrigerant outlet = seawater temperature + approach.' },
        { n: 3, x: 200, y: 98, t: 'Baffles', b: 'Plates that turn the shell-side flow back and forth across the tubes, raising its velocity and heat-transfer coefficient.' },
        d.condense ? { n: 4, x: 110, y: 200, t: 'Condensate', b: 'PR condenses on the cold tube surface (latent heat). To leave fully liquid, the PR pressure must be at least its bubble pressure at the outlet temperature.' }
          : { n: 4, x: 110, y: 200, t: 'Sensible cooling only', b: 'The dew point of LR and SR at their pressure lies below seawater temperature, so nothing condenses here.' },
        { n: 5, x: 360, y: 235, t: 'Outlet', b: `Refrigerant leaves at ${f(d.Tout)} °C towards the ${d.next}.` }] };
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
    body += tag(220, 16, d.title, 'Q = ' + f(d.Q, 2) + ' MW · min ΔT ' + f(d.dT, 2) + ' K', d.dT > 0 ? INK : 'var(--color-bad)');
    return { svg: svg(body, defs), hs: [
      { n: 1, x: 300, y: top + 10, t: 'Layers (passages)', b: 'The core is a stack of brazed aluminium layers. Each stream has its own layers; hot layers and boiling-PR layers alternate.' },
      { n: 2, x: 150, y: top + gap + 10, t: 'Fins', b: 'Corrugated fins inside each layer multiply the heat-transfer surface (hundreds of m² per m³) and carry the pressure.' },
      { n: 3, x: 250, y: top + gap * (n - 1) + 10, t: 'Boiling PR', b: `PR arrives from the valve as liquid with a little vapour (${f(d.vfIn * 100, 1)} %) and boils with a temperature glide from ${f(d.TcIn)} °C to ${f(d.TcOut)} °C (10 K superheat at the end). The number of bubbles follows the vapour fraction.` },
      { n: 4, x: 128, y: top - 18, t: 'Parting sheets', b: 'Flat plates between the layers: heat passes through them, the fluids never mix.' },
      { n: 5, x: 404, y: top + gap * (n - 1) + 34, t: 'Counter-current flow', b: `Hot streams (left → right) and PR (right → left) flow against each other, so the temperature difference can stay small along the whole core. Narrowest approach ${f(d.dT, 2)} K.` }] };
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
      ${tag(352, 86 + d.tubes.length * 38 + 4, 'Q = ' + f(d.Q, 2) + ' MW', 'min ΔT ' + f(d.dT, 2) + ' K', d.dT > 0 ? INK : 'var(--color-bad)')}`;
    return { svg: svg(body, defs), hs: [
      { n: 1, x: x0 + w / 2 + 32, y: y0 + h - 40, t: 'Spiral tube bundle', b: 'Thousands of small tubes wound in helices around the core. The process streams rise inside the tubes; their colour changes from inlet temperature (bottom) to outlet (top).' },
      { n: 2, x: x0 + w / 2, y: y0 + 120, t: 'Mandrel (core pipe)', b: 'Centre pipe the tubes are wound on. The helical winding packs a great tube length into a compact shell and tolerates thermal contraction.' },
      { n: 3, x: x0 + 22, y: y0 + 24, t: 'Shell-side distributor', b: 'Spreads the refrigerant from the JT valve evenly over the bundle. Uneven distribution creates local pinches.' },
      { n: 4, x: x0 + w + 58, y: y0 + 8, t: 'JT valve at the top', b: `The refrigerant that was cooled in its own tubes expands to about ${f(d.shell.P, 1)} bar: ${f(d.shell.vf * 100, 1)} % flashes at once, the rest boils on the shell side.` },
      { n: 5, x: 92, y: y0 + h - 42, t: 'Vapour leaves the shell', b: `The refrigerant falls while boiling with a glide from ${f(d.shell.Tin)} to ${f(d.shell.Tout)} °C and leaves as vapour 10 K above its dew point, to the compressor.` }] };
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
      { n: 1, x: 220, y: 146, t: 'Plug and seat (throat)', b: 'Narrow gap between plug and seat; the actuator sets its opening. The steady-state model only needs h<sub>out</sub> = h<sub>in</sub> and P<sub>out</sub>.' },
      { n: 2, x: 110, y: 168, t: 'Subcooled liquid', b: `Enters at ${f(d.Tin)} °C and ${f(d.Pin, 1)} bar: below its boiling point at this pressure, so 100 % liquid.` },
      { n: 3, x: 330, y: 168, t: 'Flash zone', b: `At ${f(d.Pout, 2)} bar the boiling point is far lower. ${f(d.vf * 100, 1)} % of the liquid flashes at once; its latent heat comes from the liquid itself, which drops to ${f(d.Tout)} °C. The number of bubbles follows this fraction.` },
      { n: 4, x: 220, y: 24, t: 'Actuator and stem', b: 'Moves the plug. In the plant it is driven by the superheat (SH) or drum-level controller.' }] };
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
      ${d.mode === 'suction' ? `<g transform="translate(360 170)"><path d="M-40 0 A 40 40 0 0 1 40 0" style="fill:${PAPER};stroke:${INK}" stroke-width="1.4"/><path d="M-40 0 A 40 40 0 0 1 -12.4 -38" fill="none" style="stroke:var(--color-bad-soft)" stroke-width="7"/><line x1="0" y1="0" x2="${(32 * Math.cos(Math.PI * (1 - Math.min(1, d.SH / 20)))).toFixed(1)}" y2="${(-32 * Math.sin(Math.PI * (1 - Math.min(1, d.SH / 20)))).toFixed(1)}" style="stroke:var(--color-bad)" stroke-width="3" stroke-linecap="round"/><circle r="4" style="fill:${INK}"/><text y="18" text-anchor="middle" font-size="12" font-weight="700" style="fill:${INK}">${f(d.SH, 1)} K</text><text y="32" text-anchor="middle" font-size="10" style="fill:${MUT}">superheat (limit 10)</text></g>` : ''}
      ${tag(70, 238, f(d.T) + ' °C · ' + f(d.P, 2) + ' bar', d.mode === 'suction' ? 'dry vapour' : d.mode === 'acc' ? 'liquid inventory' : f(d.beta * 100, 1) + ' % vapour', tdark(d.T))}`;
    const defs = `<pattern id="${u}" width="6" height="6" patternUnits="userSpaceOnUse"><path d="M0 0L6 6M6 0L0 6" style="stroke:${MUT}" stroke-width=".8"/></pattern>`;
    const hs = [
      { n: 1, x: 70, y: y0 + 98, t: 'Inlet', b: d.mode === 'suction' ? 'Superheated vapour returning from the cold side of the exchanger.' : d.mode === 'acc' ? 'Condensed PR from the seawater condensers.' : `Two-phase mixture from the valve: ${f(d.beta * 100, 1)} % vapour.` },
      { n: 2, x: x0 + w / 2 + 34, y: y0 + 32, t: 'Demister (mesh pad)', b: 'Wire mesh that catches fine droplets carried by the vapour, so what leaves the top is vapour only.' },
      { n: 3, x: x0 + 24, y: ly + 18, t: d.mode === 'suction' ? 'Drain' : 'Liquid level', b: d.mode === 'suction' ? 'At the design point no liquid arrives. In a transient, liquid that is caught drains here instead of reaching the compressor.' : d.mode === 'acc' ? 'In = out at steady state (dM/dt = 0). The level moves only in transients, where it is controlled.' : 'Gravity separates the phases: dense liquid below, vapour above. The vapour is richer in the light components (K > 1).' },
      { n: 4, x: x0 + w / 2 + 24, y: 14, t: 'Vapour outlet', b: d.mode === 'suction' ? 'To the compressor suction.' : d.mode === 'thermo' ? 'Flash vapour goes straight to the PR compressor.' : d.mode === 'acc' ? 'Vapour space above the liquid; its pressure is the PR condensing pressure.' : 'Vapour and liquid are fed separately to the SWHE shell-side distributor.' }];
    if (d.mode === 'thermo') hs.push({ n: 5, x: 400, y: y0 + 70, t: 'Thermosiphon loop', b: 'Liquid falls into the precooler passages under its own weight, boils, and the lighter two-phase mixture rises back to the drum. No pump.' });
    if (d.mode === 'suction') hs.push({ n: 5, x: 360, y: 120, t: 'Superheat', b: 'Distance of the vapour temperature above its dew point at suction pressure. The limit is 10 K; at the optimum it sits on the limit.' });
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
      ${tag(70, 20, 'SR liquid ' + f(d.Tin) + ' °C', f(d.Pin, 1) + ' bar', CY.sr)}${tag(290, 240, 'out ' + f(d.Tout) + ' °C', 'flash ' + f(d.vfOn * 100, 1) + ' % (valve alone ' + f(d.vfOff * 100, 1) + ' %)', CY.sr)}`;
    return { svg: svg(body), hs: [
      { n: 1, x: 150, y: 110, t: 'Runner', b: 'High-pressure liquid drives the runner blades. Work is taken out of the fluid, so the expansion is close to isentropic (η ≈ 0.80).' },
      { n: 2, x: 329, y: 112, t: 'Generator', b: 'Turns the shaft work into electricity and lowers what the gas turbines must supply.' },
      { n: 3, x: 150, y: 250, t: 'Outlet', b: 'Lower enthalpy than after a valve: colder and less flash. A JT valve after the expander takes the rest of the pressure drop.' }] };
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
      ${tag(110, 18, d.loop + ' loop', f(d.Floop, 0) + ' mol/s', d.color)}${tag(110, 256, 'make-up ' + f(d.r * d.Floop, 1) + ' mol/s', 'from ' + d.src, INK)}`;
    return { svg: svg(body), hs: [
      { n: 1, x: 152, y: 62, t: 'Flow transmitter (FT)', b: 'Measures the refrigerant circulation: the “wild” flow this controller does not manipulate.' },
      { n: 2, x: 168, y: 140, t: 'Ratio station', b: 'Make-up setpoint = r × loop flow. Changing r is how the plant moves the refrigerant composition.' },
      { n: 3, x: 262, y: 222, t: 'Make-up valve', b: 'The one valve of this loop: the flow controller (FFC) moves it so the make-up follows its setpoint.' },
      { n: 4, x: 350, y: 120, t: 'Injection point', b: 'Make-up joins the loop: z<sub>loop</sub> = (1 − r) z<sub>loop,0</sub> + r z<sub>source</sub>, and every phase boundary of the loop moves with it.' }] };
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
      ${tag(85, 236, 'air compressor', '', INK)}${tag(255, 236, 'turbine', '', INK)}`;
    return { svg: svg(body), hs: [
      { n: 1, x: 85, y: 100, t: 'Air compressor', b: 'Compresses combustion air; it takes most of the turbine work.' },
      { n: 2, x: 170, y: 124, t: 'Combustor', b: 'Burns the plant\'s own gas. Fuel = W<sub>el</sub> / η<sub>GT</sub> (0.40 LHV); HHV = 1.109 × LHV. The flame grows with the fuel rate.' },
      { n: 3, x: 255, y: 100, t: 'Turbine', b: 'Hot gas expands through the turbine, which drives the air compressor and the generator.' },
      { n: 4, x: 312, y: 56, t: 'Exhaust', b: 'CO₂ = 53.06 kg per MMBtu HHV, priced at the EU ETS allowance price in the objective.' },
      { n: 5, x: 380, y: 120, t: 'Generator', b: 'Electricity to the five compressor motors. Mainland grid supply = 0 in the base case.' }] };
  }

  root.CUT = { tcol, compressor, swcooler, platefin, swhe, valve, drum, expander, ratio, gtg };
})(typeof window !== 'undefined' ? window : globalThis);
