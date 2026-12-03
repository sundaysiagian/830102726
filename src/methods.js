/* Optimisation methods (local vs global optima, constraints inside the optimiser) and control (decision layers, operating policies, plantwide procedure). */
(function (root) {
  function helpers(DATA) {
    const SRC = DATA.critSrc;
    const cite = (...k) => k.map(x => `<a class="cite" href="#sources">[${SRC[x]}]</a>`).join('');
    const fill = t => t.replace(/\{(\w+)\}/g, (_, k) => cite(k));
    return { cite, fill };
  }
  root.OPTX = function (X) {
    const { h, $, slider, toggle, reading, C, DATA, f0, f1, f2, f3 } = X;
    const { cite, fill } = helpers(DATA);
    // ============ 2. local vs global (illustrative) ============
    (function localGlobal() {
      const G = (u, a, b, s) => Math.exp(-((u[0] - a) ** 2 + (u[1] - b) ** 2) / (2 * s * s));
      const wells = [[0.72, 0.30, 0.10, 0.90], [0.25, 0.70, 0.12, 0.65], [0.70, 0.80, 0.08, 0.55]];
      const f = u => 1 - wells.reduce((s, [a, b, sg, d]) => s + d * G(u, a, b, sg), 0) + 0.25 * ((u[0] - 0.5) ** 2 + (u[1] - 0.5) ** 2);
      const grad = u => { let gx = 0.5 * (u[0] - 0.5), gy = 0.5 * (u[1] - 0.5); for (const [a, b, sg, d] of wells) { const e = d * G(u, a, b, sg) / (sg * sg); gx += e * (u[0] - a); gy += e * (u[1] - b); } return [gx, gy]; };
      const sfn = u => 1.15 - u[0] - 0.6 * u[1]; // feasible if > 0
      const clamp = v => Math.max(0.001, Math.min(0.999, v));
      function solve(u0) {
        // log-barrier interior-point idea (as in IPOPT): minimise f - mu ln(s), mu -> 0, fraction-to-boundary steps
        let u = u0.slice(); const path = [u.slice()];
        if (sfn(u) <= 0.01) { const n = Math.hypot(1, 0.6); const d = (0.02 - sfn(u)) / n; u = [clamp(u[0] - d / n), clamp(u[1] - 0.6 * d / n)]; path.push(u.slice()); }
        for (const mu of [1e-2, 3e-3, 1e-3, 1e-4, 1e-5]) {
          for (let k = 0; k < 120; k++) {
            const g = grad(u), s0 = sfn(u);
            const gb = [g[0] + mu / s0, g[1] + 0.6 * mu / s0];
            const nrm = Math.hypot(gb[0], gb[1]); if (nrm < 1e-6) break;
            let t = Math.min(0.06, 0.6 / nrm);
            const phi = v => f(v) - mu * Math.log(sfn(v));
            const p0 = phi(u);
            let un;
            for (let ls = 0; ls < 30; ls++) {
              un = [clamp(u[0] - t * gb[0]), clamp(u[1] - t * gb[1])];
              if (sfn(un) > 0.005 * s0 && phi(un) <= p0 - 1e-4 * t * nrm * nrm) break;
              t *= 0.5;
            }
            if (Math.hypot(un[0] - u[0], un[1] - u[1]) < 1e-7) break;
            u = un; path.push(u.slice());
          }
        }
        return { u, path, f: f(u) };
      }
      // find optima by clustering end points of a start grid (basins of attraction)
      const NB = 36, ends = [], basin = [];
      for (let j = 0; j < NB; j++) { basin.push([]); for (let i = 0; i < NB; i++) { const r = solve([(i + 0.5) / NB, (j + 0.5) / NB]); let k = ends.findIndex(e => Math.hypot(e.u[0] - r.u[0], e.u[1] - r.u[1]) < 0.04); if (k < 0) { ends.push({ u: r.u, f: r.f, n: 0 }); k = ends.length - 1; } ends[k].n++; basin[j].push(k); } }
      const order = ends.map((e, k) => k).sort((a, b) => ends[a].f - ends[b].f);
      const rank = []; order.forEach((k, r) => rank[k] = r);
      const fmin = ends[order[0]].f;
      const pGlobal = ends[order[0]].n / (NB * NB);
      let showBasins = false, starts = [], N = 5;
      const bar = $('#lgbar');
      toggle(bar, { label: 'Tampilkan basin of attraction', value: false, on: v => { showBasins = v; draw(); } });
      slider(bar, { label: 'Titik awal acak', min: 1, max: 20, step: 1, value: 5, on: v => { N = v; info(); } });
      const run = h('button', { class: 'btn primary', type: 'button' }, 'Jalankan multi-start'); bar.appendChild(run);
      const clr = h('button', { class: 'btn', type: 'button' }, 'Hapus'); bar.appendChild(clr);
      run.addEventListener('click', () => { starts = []; for (let i = 0; i < N; i++) { let u; do { u = [Math.random(), Math.random()]; } while (sfn(u) <= 0); starts.push(solve(u)); } draw(); info(); });
      clr.addEventListener('click', () => { starts = []; draw(); info(); });
      let fr = null;
      function draw() {
        const n = 50, xs = Array.from({ length: n }, (_, i) => (i + 0.5) / n);
        fr = C.heat($('#lgplot'), { xs, ys: xs, xlab: 'Keputusan u₁ (diskalakan)', ylab: 'Keputusan u₂ (diskalakan)', height: 460, vmin: 0, vmax: 0.9,
          cell: (i, j) => { const u = [xs[i], xs[j]]; const v = f(u) - fmin; return { v, bad: sfn(u) < 0, tip: `u = (${f2(u[0])}, ${f2(u[1])})\nloss = ${f3(v)}` }; } });
        if (showBasins) {
          const d = 1 / NB;
          basin.forEach((row, j) => row.forEach((k, i) => { const x0 = fr.x(i * d), x1 = fr.x((i + 1) * d), y0 = fr.y((j + 1) * d), y1 = fr.y(j * d); C.s('rect', { x: x0, y: y0, width: x1 - x0 + 0.4, height: y1 - y0 + 0.4, class: 'basin b' + Math.min(rank[k], 3) }, fr.plot); }));
        }
        // constraint line
        C.s('line', { x1: fr.x(0.55), y1: fr.y(1), x2: fr.x(1), y2: fr.y(0.25), class: 'cons' }, fr.plot);
        order.slice(0, 3).forEach((k, r) => { const e = ends[k]; C.s('circle', { cx: fr.x(e.u[0]), cy: fr.y(e.u[1]), r: r === 0 ? 9 : 7, class: 'opt o' + r }, fr.plot); C.s('text', { x: fr.x(e.u[0]) + 12, y: fr.y(e.u[1]) + 4, class: 'ptlab strong' }, fr.svg).textContent = r === 0 ? 'optimum global' : (sfn(e.u) < 0.02 ? 'lokal, di batas' : 'optimum lokal'); });
        starts.forEach(r => addPath(r, false));
        fr.svg.addEventListener('click', ev => {
          const pt = fr.svg.createSVGPoint(); pt.x = ev.clientX; pt.y = ev.clientY; const q = pt.matrixTransform(fr.svg.getScreenCTM().inverse());
          const u = [fr.ix(q.x), fr.iy(q.y)]; if (u[0] < 0 || u[0] > 1 || u[1] < 0 || u[1] > 1) return;
          const r = solve(u); starts.push(r); addPath(r, true); info(r);
        });
        fr.svg.classList.add('clickable');
      }
      function addPath(r, animate) {
        const pts = r.path.map(p => [fr.x(p[0]), fr.y(p[1])]);
        const pl = C.s('polyline', { points: '', class: 'nmpath lg ' + (Math.abs(r.f - fmin) < 1e-3 ? 'hit-global' : 'hit-local') }, fr.plot);
        C.s('circle', { cx: pts[0][0], cy: pts[0][1], r: 5, class: 'nmstart' }, fr.plot);
        const end = () => C.s('circle', { cx: pts[pts.length - 1][0], cy: pts[pts.length - 1][1], r: 5, class: 'nmend' }, fr.plot);
        const reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
        if (!animate || reduce) { pl.setAttribute('points', pts.map(p => p.join(',')).join(' ')); end(); return; }
        let k = 1; const step = () => { k = Math.min(pts.length, k + Math.max(1, Math.round(pts.length / 40))); pl.setAttribute('points', pts.slice(0, k).map(p => p.join(',')).join(' ')); if (k < pts.length) requestAnimationFrame(step); else end(); }; requestAnimationFrame(step);
      }
      function info(r) {
        const hits = starts.filter(s => Math.abs(s.f - fmin) < 1e-3).length;
        const pN = 1 - Math.pow(1 - pGlobal, N);
        $('#lginfo').innerHTML = (r ? `<h3>Titik awal Anda</h3>${reading('Awal', `(${f2(r.path[0][0])}, ${f2(r.path[0][1])})`, '')}${reading('Berakhir di', `(${f2(r.u[0])}, ${f2(r.u[1])})`, '')}${reading('Loss di akhir', f3(r.f - fmin), '', Math.abs(r.f - fmin) < 1e-3 ? '' : 'bad')}<p>${Math.abs(r.f - fmin) < 1e-3 ? 'Beruntung: titik awal ini ada di basin optimum global.' : 'Terjebak: solver konvergen, melaporkan sukses, tapi tidak berada di optimum global. Tidak ada keluaran solver yang memberi tahu hal ini.'}</p>` : '<h3>Klik peta</h3><p>Setiap klik menjalankan pencarian barrier (interior-point), ide yang sama dengan IPOPT: turun mengikuti J − μ ln(s), tetap di dalam batas, lalu kecilkan μ.</p>')
          + `<h3>Multi-start</h3>${reading('Persentase titik awal yang mencapai optimum global', f1(pGlobal * 100), '%')}${reading(`Peluang minimal 1 dari ${N} titik awal acak menemukannya`, f1(pN * 100), '%')}${starts.length ? reading('Run Anda yang menemukannya', `${hits} dari ${starts.length}`, '') : ''}<p class="caption">Peta basin dihitung dari grid titik awal ${NB} × ${NB}. Contour map ditambah banyak titik awal bisa menunjukkan apakah sebuah jawaban adalah optimum global. Satu titik awal tidak pernah bisa.</p>`;
      }
      $('#lglegend').innerHTML = '<span><i class="key heatkey"></i>Loss, rendah ke tinggi</span><span><i class="key b0"></i><i class="key b1"></i><i class="key b2"></i>Basin (bila ditampilkan): hijau berakhir di optimum global, ungu dan biru di optimum lokal</span><span><i class="key hatchkey"></i>Sisi batas yang tidak feasible</span><span><i class="key s-good"></i>Lintasan ke optimum global</span><span><i class="key s-badpath"></i>Lintasan yang terjebak di optimum lokal</span>';
      draw(); info();
    })();

    // ============ 3. audit afterwards vs constraint inside ============
    (function audit() {
      const A = DATA.audit; let N = 3, margin = 0.1;
      const bar = $('#aubar');
      slider(bar, { label: 'Titik tempat optimizer mengecek ΔT', min: 2, max: 40, step: 1, value: 3, note: 'Titik lebih banyak memperkecil celah, tetapi tidak pernah menutupnya.', on: v => { N = v; draw(); } });
      slider(bar, { label: 'Margin yang diminta', min: 0, max: 1, step: 0.05, value: 0.1, unit: 'K', fmt: v => v.toFixed(2), note: 'Margin standar: 0.1 K.', on: v => { margin = v; draw(); } });
      function profile(k) {
        const hot = A.hot[k], cold = A.cold[k];
        const Qmax = Math.min(hot[hot.length - 1][1], cold[cold.length - 1][1]);
        const T = (c, Q) => { for (let i = 1; i < c.length; i++) if (Q <= c[i][1] + 1e-12) { const [t0, q0] = c[i - 1], [t1, q1] = c[i]; return t0 + (t1 - t0) * (Q - q0) / Math.max(1e-12, q1 - q0); } return c[c.length - 1][0]; };
        const dT = Q => T(hot, Q) - T(cold, Q);
        const fine = []; for (let i = 0; i <= 200; i++) { const q = Qmax * i / 200; fine.push([i / 200, dT(q)]); }
        const coarse = []; for (let i = 0; i <= N; i++) { const q = Qmax * i / N; coarse.push([i / N, dT(q)]); }
        return { fine, coarse, trueMin: Math.min(...fine.map(p => p[1])), seenMin: Math.min(...coarse.map(p => p[1])) };
      }
      function draw() {
        const P = A.T3.map((t, k) => ({ t, cost: A.cost[k], ...profile(k) }));
        // optimiser: lowest cost (lowest T3 = cheapest) such that the constraint it sees holds
        const pick = key => P.filter(p => p[key] >= margin).sort((a, b) => a.cost - b.cost)[0];
        const seen = pick('seenMin'), inside = pick('trueMin');
        C.lines($('#auprof'), { xlim: [0, 1], ylim: [Math.min(-1, ...seen.fine.map(p => p[1])) - 0.2, Math.max(...seen.fine.map(p => p[1])) + 0.5], xlab: 'Posisi sepanjang subcooling exchanger (fraksi beban)', ylab: 'ΔT lokal = T_hot − T_cold (K)', height: 300,
          series: [{ pts: seen.fine, cls: 's-accent', label: 'Profil ΔT sebenarnya' }, { pts: seen.coarse, type: 'points', cls: 's-warnpt', label: 'Titik yang dicek optimizer', r: 5 }],
          annotations: [{ type: 'hline', y: margin, cls: 'limit', text: `margin ${f2(margin)} K`, tx: 0.02 }, { type: 'hline', y: 0, cls: '' }], legend: true });
        C.lines($('#aucost'), { xlim: [A.T3[0], A.T3[A.T3.length - 1]], ylim: [Math.min(...A.cost) - 3, Math.max(...A.cost) + 3], xlab: 'Keputusan: suhu NG setelah liquefaction (°C)', ylab: 'Biaya bahan bakar + CO₂ (USD/h)', height: 300,
          series: [{ pts: P.map(p => [p.t, p.cost]), cls: 's-muted' }, { pts: P.filter(p => p.trueMin >= margin).map(p => [p.t, p.cost]), cls: 's-accent', label: 'Benar-benar feasible' }, { pts: [[seen.t, seen.cost]], type: 'points', cls: 's-warnpt', r: 6, label: 'Dipilih dengan cek titik' }, { pts: [[inside.t, inside.cost]], type: 'points', cls: 's-accent', r: 6, label: 'Dipilih dengan batas di dalam model' }], legend: true });
        const bad = seen.trueMin < margin;
        $('#auinfo').innerHTML = `<div class="readings two">${reading('Cek di titik: T terpilih', f2(seen.t), '°C')}${reading('ΔT yang terlihat', f2(seen.seenMin), 'K')}${reading('ΔT minimum sebenarnya di sana', f2(seen.trueMin), 'K', bad ? 'bad' : '')}${reading('Constraint di dalam: T terpilih', f2(inside.t), '°C')}${reading('ΔT minimum sebenarnya di sana', f2(inside.trueMin), 'K')}${reading('Penghematan semu dari cek titik', f1(inside.cost - seen.cost), 'USD/h')}</div><p>${bad ? `Dengan ${N} titik cek, optimizer “menghemat” ${f1(inside.cost - seen.cost)} USD/h dengan membawa heat exchanger ke temperature cross yang tidak terlihat olehnya. Audit setelahnya akan gagal dan kasusnya harus dijalankan ulang.` : `Dengan ${N} titik, cek ini kebetulan melihat pinch. Geser slider ke bawah: pinch ada di tengah heat exchanger, jadi cek yang kasar melewatkannya.`} Bila setiap sel menjadi constraint di model optimasi, solver tidak bisa memanfaatkan celah itu, dan langkah audit tidak diperlukan lagi.</p>`;
      }
      draw();
    })();
  };
  root.CONTROL = function (X) {
    const { h, $, slider, toggle, reading, C, DATA, f0, f1, f2, f3 } = X;
    const { cite, fill } = helpers(DATA);
    // ============ 4. hierarchy ============
    (function hierarchy() {
      const L = DATA.layers;
      const W = 640, H = 420, x0 = 150, bw = 330, bh = 58, gap = 22;
      const svg = C.s('svg', { viewBox: `0 0 ${W} ${H}`, class: 'hier', role: 'img', 'aria-label': 'Hierarki kontrol' });
      const defs = C.s('defs', {}, svg); const mk = C.s('marker', { id: 'ha', viewBox: '0 0 10 10', refX: 9, refY: 5, markerWidth: 6, markerHeight: 6, orient: 'auto' }, defs); C.s('path', { d: 'M0,0L10,5L0,10z', class: 'arrowhead' }, mk);
      L.forEach((l, i) => {
        const y = 10 + i * (bh + gap);
        const g = C.s('g', { class: 'hl-layer' + (l.ours ? ' ours' : ''), tabindex: 0, role: 'button', 'data-i': i, 'aria-label': l.name }, svg);
        C.s('rect', { x: x0, y, width: bw, height: bh, rx: 8, class: 'pbox' }, g);
        C.s('text', { x: x0 + 14, y: y + 24, class: 'ptitle' }, g).textContent = l.name;
        C.s('text', { x: x0 + 14, y: y + 44, class: 'psub' }, g).textContent = l.short;
        C.s('text', { x: x0 - 12, y: y + 34, class: 'tick', 'text-anchor': 'end' }, svg).textContent = l.time;
        if (l.ours) C.s('text', { x: x0 + bw + 12, y: y + 34, class: 'ptlab strong' }, svg).textContent = 'proyek ini';
        if (i < L.length - 1) { C.s('line', { x1: x0 + bw / 2 - 20, y1: y + bh, x2: x0 + bw / 2 - 20, y2: y + bh + gap - 2, class: 'bfdln', 'marker-end': 'url(#ha)' }, svg); C.s('line', { x1: x0 + bw / 2 + 20, y1: y + bh + gap, x2: x0 + bw / 2 + 20, y2: y + bh + 2, class: 'bfdln faint', 'marker-end': 'url(#ha)' }, svg); }
        g.addEventListener('click', () => show(i)); g.addEventListener('keydown', e => { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); show(i); } });
      });
      C.s('text', { x: x0 + bw / 2 - 26, y: H - 4, class: 'bfdnote', 'text-anchor': 'end' }, svg).textContent = 'setpoint turun';
      C.s('text', { x: x0 + bw / 2 + 26, y: H - 4, class: 'bfdnote' }, svg).textContent = 'pengukuran naik';
      $('#hier').innerHTML = ''; $('#hier').appendChild(svg);
      function show(i) { svg.querySelectorAll('.hl-layer').forEach(g => g.classList.toggle('on', +g.dataset.i === i)); const l = L[i]; $('#hierinfo').innerHTML = `<h3>${l.name} <span class="muted">(${l.time})</span></h3><p>${fill(l.what)}</p><p><b>Di Hammerfest System 25.</b> ${fill(l.lng)}</p><p><b>Di proyek ini.</b> ${fill(l.us)}</p>`; }
      show(3);
      // optimisation vs RTO vs SOC
      const cols = DATA.compare;
      $('#compare').innerHTML = `<div class="compare">${cols.map(c => `<section class="cmp"><h3>${c.name}</h3><p class="cmpq">${c.q}</p><dl>${c.rows.map(([k, v]) => `<dt>${k}</dt><dd>${fill(v)}</dd>`).join('')}</dl></section>`).join('')}</div>`;
    })();

    // ============ 5. loss on the real plant ============
    (function lossPlant() {
      const G = DATA.soc; // Pms, Tsws, rows[j][i] = [cost, W, dT1..dT4, fMP, wLP, TdisLP, TsucHP, PhPR, ok]
      const Pm = G.Pms, Ts = G.Tsws, nP = Pm.length;
      let margin = 0.1, err = 0, back = 0;
      const on = { p1: true, p2: true, p3: true, p4: false, p5: true, p6: true };
      const POL = [
        ['p1', 'Pₘ konstan di optimum 11 °C', 'pol1'],
        ['p2', 'Pₘ konstan yang aman untuk laut terdingin', 'pol2'],
        ['p3', 'Porsi laju refrigeran MP konstan (kandidat CV)', 'pol3'],
        ['p4', 'Suhu discharge casing LP konstan (kandidat CV)', 'pol4'],
        ['p5', 'Feedback: kendalikan approach ΔT PCHX1 (active constraint)', 'pol5'],
        ['p6', 'RTO: optimasi ulang dari suhu air laut terukur', 'pol6']
      ];
      const bar = $('#lossbar');
      slider(bar, { label: 'Margin yang diminta ΔT_min', min: 0, max: 1, step: 0.05, value: 0.1, unit: 'K', fmt: v => v.toFixed(2), on: v => { margin = v; draw(); } });
      slider(bar, { label: 'Bias pengukuran', min: 0, max: 2, step: 0.1, value: 0, unit: 'K', fmt: v => v.toFixed(1), note: 'Pada sensor ΔT untuk feedback, pada sensor air laut untuk RTO.', on: v => { err = v; draw(); } });
      slider(bar, { label: 'Back-off yang ditambahkan ke setpoint', min: 0, max: 2, step: 0.1, value: 0, unit: 'K', fmt: v => v.toFixed(1), note: '“Squeeze and shift”: back-off ≥ error pengukuran.', on: v => { back = v; draw(); } });
      const tg = h('div', { class: 'polsel' }); bar.appendChild(tg);
      POL.forEach(([k, l, c]) => { const w = toggle(tg, { label: `<i class="key ${c}"></i>${l}`, value: on[k], on: v => { on[k] = v; draw(); } }); });

      const dTmin = v => v[2]; // PCHX1 approach; Pm does not move the other three exchangers (they stay at 0.93-1.02 K)
      const lerp = (a, b, t) => a + (b - a) * t;
      function at(j, p, idx) { // linear interpolation of field idx at Pm = p on row j
        const r = G.rows[j]; if (p <= Pm[0]) return r[0][idx]; if (p >= Pm[nP - 1]) return r[nP - 1][idx];
        const i = Math.min(nP - 2, Math.floor((p - Pm[0]) / (Pm[1] - Pm[0]))); const t = (p - Pm[i]) / (Pm[i + 1] - Pm[i]);
        const a = idx === 'dT' ? dTmin(r[i]) : r[i][idx], b = idx === 'dT' ? dTmin(r[i + 1]) : r[i + 1][idx]; return lerp(a, b, t);
      }
      function solveFor(j, idx, target) { // Pm where field = target (scan, then bisect); assumes one crossing
        let prev = at(j, Pm[0], idx);
        for (let i = 1; i < nP; i++) { const v = at(j, Pm[i], idx); if ((prev - target) * (v - target) <= 0) { let a = Pm[i - 1], b = Pm[i]; for (let k = 0; k < 30; k++) { const m = (a + b) / 2; ((at(j, a, idx) - target) * (at(j, m, idx) - target) <= 0) ? b = m : a = m; } return (a + b) / 2; } prev = v; }
        return Math.abs(at(j, Pm[0], idx) - target) < Math.abs(at(j, Pm[nP - 1], idx) - target) ? Pm[0] : Pm[nP - 1];
      }
      // optimum per season: cost falls with Pm, so J* sits where min dT = margin (largest feasible Pm)
      function opt(j, m) { let best = null; for (let i = nP - 1; i >= 0; i--) if (dTmin(G.rows[j][i]) >= m) { best = i; break; } if (best === null) return null; if (best === nP - 1) return Pm[best]; let a = Pm[best], b = Pm[best + 1]; for (let k = 0; k < 30; k++) { const c = (a + b) / 2; at(j, c, 'dT') >= m ? a = c : b = c; } return a; }
      const jOf = t => Ts.indexOf(t);
      function policies() {
        const j11 = jOf(11), pm11 = opt(j11, margin);
        const res = {};
        const pmStar = Ts.map((t, j) => opt(j, margin));
        const pmSafe = Math.min(...pmStar.filter(x => x !== null));
        const cs3 = at(j11, pm11, 6), cs4 = at(j11, pm11, 8);
        Ts.forEach((t, j) => {
          const u = {};
          u.p1 = pm11; u.p2 = pmSafe;
          u.p3 = solveFor(j, 6, cs3); u.p4 = solveFor(j, 8, cs4);
          // feedback on measured dT (sensor reads err too high): true dT = margin + back - err
          u.p5 = (() => { const target = margin + back - err; let i0 = null; for (let i = nP - 1; i >= 0; i--) if (dTmin(G.rows[j][i]) >= target) { i0 = i; break; } if (i0 === null) return Pm[0]; if (i0 === nP - 1) return Pm[i0]; let a = Pm[i0], b = Pm[i0 + 1]; for (let k = 0; k < 30; k++) { const c = (a + b) / 2; at(j, c, 'dT') >= target ? a = c : b = c; } return a; })();
          // RTO: uses seawater estimate t + err, optimises with margin + back
          u.p6 = (() => { const te = Math.min(Ts[Ts.length - 1], t + err); const jl = Math.floor(te - Ts[0]), jh = Math.min(Ts.length - 1, jl + 1); const a = opt(jl, margin + back), b = opt(jh, margin + back); return a === null || b === null ? Pm[0] : lerp(a, b, te - Ts[jl]); })();
          for (const k in u) {
            const p = u[k], c = at(j, p, 0), dt = at(j, p, 'dT');
            res[k] = res[k] || [];
            res[k].push({ t, p, loss: pmStar[j] === null ? NaN : c - at(j, pmStar[j], 0), feas: dt >= margin - 1e-6 });
          }
        });
        return { res, pmStar };
      }
      function draw() {
        const { res, pmStar } = policies();
        const Jstar = Ts.map((t, j) => pmStar[j] === null ? NaN : at(j, pmStar[j], 0));
        let vmax = 0; G.rows.forEach((row, j) => row.forEach(v => { if (dTmin(v) >= margin) vmax = Math.max(vmax, v[0] - Jstar[j]); }));
        vmax = Math.min(vmax, 120);
        const f = C.heat($('#lossmap'), { xs: Pm, ys: Ts, xlab: 'Keputusan u: tekanan menengah PR Pₘ (bar)', ylab: 'Suhu air laut d (°C)', height: 460, vmin: 0, vmax,
          cell: (i, j) => { const v = G.rows[j][i]; const ok = dTmin(v) >= margin; return { v: v[0] - Jstar[j], bad: !ok, tip: `Pm ${Pm[i]} bar, laut ${Ts[j]} °C\nbiaya ${f1(v[0])} USD/h\nloss ${ok ? f1(v[0] - Jstar[j]) : '–'} USD/h\nΔT min PCHX1 ${f2(v[2])} K` + (ok ? '' : '\ntidak feasible') }; } });
        C.s('polyline', { points: Ts.map((t, j) => pmStar[j] === null ? '' : f.x(pmStar[j]) + ',' + f.y(t)).join(' '), class: 'optline' }, f.plot);
        POL.forEach(([k, l, c]) => { if (!on[k]) return; C.s('polyline', { points: res[k].map(r => f.x(r.p) + ',' + f.y(r.t)).join(' '), class: 'polline ' + c }, f.plot); res[k].forEach(r => { if (!r.feas) C.s('circle', { cx: f.x(r.p), cy: f.y(r.t), r: 4, class: 'polbad ' + c }, f.plot); }); });
        // band of the 4-11 C test range
        C.s('rect', { x: f.m.l - 10, y: f.y(11.5), width: 6, height: f.y(3.5) - f.y(11.5), class: 'band' }, f.svg);
        $('#losslegend').innerHTML = '<span><i class="key heatkey"></i>Loss, rendah ke tinggi (USD/h)</span><span><i class="key hatchkey"></i>Approach PCHX1 di bawah margin</span><span><i class="key optkey"></i>Optimum sebenarnya Pₘ*(d)</span><span><i class="key bandkey"></i>Rentang uji 4–11 °C</span><span>Lingkaran kosong di garis kebijakan: kebijakan itu melanggar batas di sana</span>';
        // loss vs d chart
        const ser = []; let lane = 0; POL.forEach(([k, l, c]) => { if (!on[k]) return; lane++; ser.push({ pts: res[k].map(r => [r.t, r.feas ? r.loss : NaN]), cls: c, label: l }); ser.push({ pts: res[k].filter(r => !r.feas).map(r => [r.t, -2 - 2.2 * lane]), type: 'points', cls: c + ' badpt', r: 4 }); });
        const ymax = Math.max(5, ...ser.filter(s => s.type !== 'points').flatMap(s => s.pts.map(p => p[1]).filter(isFinite))) * 1.1;
        C.lines($('#losscurve'), { xlim: [Ts[0], Ts[Ts.length - 1]], ylim: [-4 - 2.2 * lane, ymax], xlab: 'Suhu air laut (°C)', ylab: 'Loss (USD/h, umpan 1 kmol/s)', height: 300, series: ser, annotations: [{ type: 'hline', y: 0, cls: '' }, { type: 'hline', y: -1.2, cls: 'thin', text: 'di bawah: musim saat kebijakan melanggar batas', tx: Ts[0], ty: -1.2 }], legend: true });
        const rng = r => r.t >= 4 && r.t <= 11;
        $('#lossinfo').innerHTML = '<h3>Air laut 4–11 °C</h3>' + POL.filter(([k]) => on[k]).map(([k, l, c]) => { const rr = res[k].filter(rng); const feas = rr.filter(r => r.feas); const bad = rr.length - feas.length; const mean = feas.length ? feas.reduce((s, r) => s + r.loss, 0) / feas.length : NaN; return `<div class="polrow"><i class="key ${c}"></i><span>${l}</span><span class="measured">${isFinite(mean) ? f1(mean) + ' USD/h' : '–'}</span><span class="chip ${bad ? 'bad' : 'ok'}">${bad ? bad + ' dari ' + rr.length + ' musim melanggar' : 'selalu feasible'}</span></div>`; }).join('') + '<p class="caption">Loss rata-rata hanya untuk musim yang feasible. Kebijakan yang melanggar batas bukan “lebih murah”, melainkan tidak feasible.</p>';
        const j4 = jOf(4), j16 = jOf(16);
        $('#losstext').innerHTML = `<h3>Apa yang ditunjukkan peta</h3><ul class="tight">
          <li><b>P<sub>m</sub> tidak punya optimum interior di sini.</b> Menaikkannya menurunkan daya kompresor sampai PCHX1 kehabisan beda suhu. Optimum P<sub>m</sub>* berada di batas itu di setiap musim. Jadi batas itu adalah <b>active constraint</b>, dan aturan pertama Skogestad berlaku: kendalikan dengan ketat ${cite('APC2', 'C1')}.</li>
          <li><b>Active constraint berpindah mengikuti musim.</b> Di bawah sekitar 9 °C, pinch ada di ujung hangat (uap refrigeran MP, pada titik embun + 10 K, harus tetap di bawah gas yang masuk). Di atasnya, pinch ada di ujung dingin (refrigeran yang mendidih harus tetap di bawah −17.3 °C). Akibatnya, P<sub>m</sub>* naik dari ${f2(pmStar[j4] ?? NaN)} bar pada 4 °C ke ${f2(pmStar[j16] ?? NaN)} bar pada 16 °C, lalu datar. Perpindahan antar-constraint adalah tugas lapisan supervisori, biasanya dengan min-selector pada kedua approach temperature.</li>
          <li><b>P<sub>m</sub> konstan</b> akan tidak feasible di musim dingin (bila diset di optimum 11 °C) atau membuang biaya di musim panas (bila diset untuk kasus terdingin).</li>
          <li><b>Kandidat CV yang ditahan konstan</b> (porsi laju, suhu discharge) tidak self-optimizing di sini karena nilai optimalnya ikut bergeser bersama d ${cite('S2000')}.</li>
          <li><b>Feedback pada ΔT</b> punya loss nol dengan sensor sempurna. Dengan bias sensor, feedback melanggar batas kecuali setpoint diberi back-off minimal sebesar bias itu: “squeeze and shift” ${cite('C1')}.</li>
          <li><b>RTO</b> juga mencapai loss nol dengan model sempurna dan pengukuran air laut yang sempurna. Namun, RTO bekerja open-loop terhadap model, jadi bias air laut membawanya ke daerah tidak feasible di musim dingin. Menurut Skogestad, tambahkan RTO hanya bila perlu, di atas feedback yang baik ${cite('APC2', 'DARBY')}.</li></ul>
          <p class="caption">Model: kasus dasar, umpan 1 kmol/s, tekanan tinggi PR ditetapkan dari kondensasi penuh, gas umpan pada suhu air laut. P<sub>m</sub> hanya menggeser PCHX1. Heat exchanger lain tetap pada approach minimum 0.93–1.02 K. ${G.rows.length * nP} solusi model. Suhu air laut dibuat 2–18 °C supaya kedua region terlihat. Statistik musiman Melkøya tidak dipakai.</p>`;
      }
      draw();
    })();
  };
})(typeof window !== 'undefined' ? window : globalThis);
