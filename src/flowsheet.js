/* Flowsheet view of one model run: every stream with its numbers, every unit with what goes in and
   out, separators, ratio controllers and automatic physical checks. Pure post-processing of MFC.run(). */
(function (root) {
  const Th = root.Thermo || require('./thermo.js');
  const K = 273.15;

  function build(r) {
    const F = r.F, Fng = r.p.ng.F, z = r.z, P = r.pts;
    const zOf = { ng: r.p.ng.z, pr: z.pr, lr: z.lr, sr: z.sr };
    const H = (key, st) => Th.stateTP(zOf[key], st.T, st.P).H; // J/mol

    // ---------- streams ----------
    const S = [
      // id, label, cycle, from, to, state key, flow (mol/s)
      ['feed', 'Gas umpan', 'ng', 'Pretreatment (gas kering dan sweet)', 'NG precooler, seksi MP', 'feed', Fng],
      ['ng1', 'NG di antara level PR', 'ng', 'NG precooler, seksi MP', 'NG precooler, seksi LP', 'ng1', Fng],
      ['ng2', 'NG hasil precooling', 'ng', 'NG precooler', 'Liquefaction SWHE (tube)', 'ng2', Fng],
      ['ng3', 'NG cair', 'ng', 'Liquefaction SWHE', 'Subcooling SWHE (tube)', 'ng3', Fng],
      ['ng4', 'Produk LNG', 'ng', 'Subcooling SWHE', 'Batas model (end flash, NRU, storage)', 'ng4', Fng],
      ['prDis', 'Discharge kompresor PR', 'pr', 'Casing HP kompresor PR', 'Kondensor air laut PR', 'prDis', F.pr],
      ['prLiq', 'PR terkondensasi', 'pr', 'Kondensor air laut PR + akumulator', 'Precooler, seksi MP', 'prLiq', F.pr],
      ['prSub1', 'PR cair setelah seksi MP', 'pr', 'Precooler, seksi MP', 'Katup MP (F_MP) dan seksi LP (F_LP)', 'prSub1', F.pr],
      ['prMPliq', 'PR cair ke katup MP', 'pr', 'Split setelah seksi MP', 'Katup level MP', 'prSub1', F.pr1],
      ['prLPliq', 'PR cair ke seksi LP', 'pr', 'Split setelah seksi MP', 'Refrigerant precooler, seksi LP', 'prSub1', F.pr2],
      ['prSub2', 'PR cair setelah seksi LP', 'pr', 'Precooler, seksi LP', 'Katup LP', 'prSub2', F.pr2],
      ['prJT1', 'PR setelah katup MP', 'pr', 'Katup level MP', 'Thermosiphon drum MP', 'prJT1', F.pr1],
      ['prJT2', 'PR setelah katup LP', 'pr', 'Katup level LP', 'Thermosiphon drum LP', 'prJT2', F.pr2],
      ['prMPv', 'Uap PR MP', 'pr', 'Drum MP', 'Side inlet casing HP', 'prMPv', F.pr1],
      ['prLPv', 'Uap PR LP', 'pr', 'Drum LP', 'Suction casing LP', 'prLPv', F.pr2],
      ['prLPdis', 'Discharge casing LP', 'pr', 'Casing LP', 'Bercampur dengan uap MP', 'prLPdis', F.pr2],
      ['prMix', 'Suction casing HP (campuran)', 'pr', 'Titik pencampuran', 'Casing HP', 'prMix', F.pr],
      ['lrDis', 'Discharge kompresor LR', 'lr', 'Kompresor LR', 'Seawater cooler LR', 'lrDis', F.lr],
      ['lrSW', 'LR setelah air laut', 'lr', 'Seawater cooler LR', 'Refrigerant precooler', 'lrSW', F.lr],
      ['lr1', 'LR di antara level PR', 'lr', 'Refrigerant precooler, seksi MP', 'Refrigerant precooler, seksi LP', 'lr1', F.lr],
      ['lr2', 'LR hasil precooling', 'lr', 'Refrigerant precooler', 'Liquefaction SWHE (tube)', 'lr2', F.lr],
      ['lr3', 'LR cair subcooled', 'lr', 'Liquefaction SWHE (tube)', 'Katup JT LR', 'lr3', F.lr],
      ['lrJT', 'LR setelah katup JT', 'lr', 'Katup JT LR', 'Separator LR → sisi shell', 'lrJT', F.lr],
      ['lrRet', 'Uap LR, superheated', 'lr', 'Liquefaction SWHE (shell)', 'Kompresor LR', 'lrRet', F.lr],
      ['srDis1', 'Discharge SR tingkat 1', 'sr', 'Kompresor SR tingkat 1', 'Intercooler SR', 'srDis1', F.sr],
      ['srIC', 'SR setelah intercooler', 'sr', 'Intercooler SR', 'Kompresor SR tingkat 2', 'srIC', F.sr],
      ['srDis2', 'Discharge SR tingkat 2', 'sr', 'Kompresor SR tingkat 2', 'Aftercooler SR', 'srDis2', F.sr],
      ['srSW', 'SR setelah air laut', 'sr', 'Aftercooler SR', 'Refrigerant precooler', 'srSW', F.sr],
      ['sr1', 'SR di antara level PR', 'sr', 'Refrigerant precooler, seksi MP', 'Refrigerant precooler, seksi LP', 'sr1', F.sr],
      ['sr2', 'SR hasil precooling', 'sr', 'Refrigerant precooler', 'Liquefaction SWHE (tube)', 'sr2', F.sr],
      ['sr3', 'SR setelah liquefaction SWHE', 'sr', 'Liquefaction SWHE (tube)', 'Subcooling SWHE (tube)', 'sr3', F.sr],
      ['sr4', 'SR cair subcooled', 'sr', 'Subcooling SWHE (tube)', 'Expander / katup JT SR', 'sr4', F.sr],
      ['srJT', 'SR setelah ekspansi', 'sr', 'Expander / katup JT SR', 'Separator SR → sisi shell', 'srJT', F.sr],
      ['srRet', 'Uap SR, superheated', 'sr', 'Subcooling SWHE (shell)', 'Kompresor SR tingkat 1', 'srRet', F.sr]
    ].map(([id, name, cyc, from, to, key, Fl]) => {
      const st = P[key];
      const zz = zOf[cyc], MW = Th.molarMass(zz);
      return { id, name, cyc, from, to, T: st.T, P: st.P, F: Fl, phase: st.phase, vf: st.phase === 'V' ? 1 : st.phase === 'L' ? 0 : st.beta, H: H(cyc, st), z: zz, MW, m: Fl * MW / 1000 };
    });
    const s = id => S.find(x => x.id === id);

    // ---------- units: every unit with its streams, result and the balance written out with numbers ----------
    const hx = id => r.hx.find(x => x.id === id) || r.pc.find(x => x.id === id);
    const kJ = v => (v / 1e3).toFixed(2), MWf = v => (v / 1e6).toFixed(3), n0 = v => Math.round(v).toLocaleString('en-US');
    const U = [];
    const add = (o) => U.push(o);
    const duty = (ids, sign = 1) => ids.map(([i, o, Fl]) => { const a = s(i), b = s(o), Fx = Fl ?? a.F; return { a, b, F: Fx, Q: sign * Fx * (a.H - b.H) }; });
    const dutyLines = parts => parts.map(p => `${p.a.name} → ${p.b.name}: ${n0(p.F)} mol/s × (${kJ(p.a.H)} − (${kJ(p.b.H)})) kJ/mol = ${MWf(p.Q)} MW`);

    // compressors
    const compDef = { pr1: ['Kompresor PR, casing LP', 'prLPv', 'prLPdis', 'pr'], pr2: ['Kompresor PR, casing HP', 'prMix', 'prDis', 'pr'], lr: ['Kompresor LR', 'lrRet', 'lrDis', 'lr'], sr1: ['Kompresor SR, tingkat 1', 'srRet', 'srDis1', 'sr'], sr2: ['Kompresor SR, tingkat 2', 'srIC', 'srDis2', 'sr'] };
    for (const [k, [name, i, o, cyc]] of Object.entries(compDef)) {
      const c = r.comp[k], a = s(i), b = s(o), eta = r.p.eta, h2s = a.H + eta * (b.H - a.H);
      const Tdew = Th.satT(zOf[cyc], a.P, 'dew');
      add({ id: k, kind: 'compressor', name, ins: [i], outs: [o], W: c.W, ratio: c.P2 / c.P1,
        calc: [
          `Rasio tekanan P₂/P₁ = ${(b.P / 1e5).toFixed(2)} / ${(a.P / 1e5).toFixed(2)} = ${(c.P2 / c.P1).toFixed(2)}`,
          isFinite(Tdew) ? `Superheat suction = T₁ − T_dew(P₁) = ${(a.T - K).toFixed(1)} − (${(Tdew - K).toFixed(1)}) = ${(a.T - Tdew).toFixed(1)} K` : `Suction di atas titik embun (hanya uap)`,
          `Keluaran isentropik h₂ₛ = ${kJ(h2s)} kJ/mol. Keluaran nyata h₂ = h₁ + (h₂ₛ − h₁)/η = ${kJ(a.H)} + (${kJ(h2s)} − (${kJ(a.H)}))/${eta} = ${kJ(b.H)} kJ/mol`,
          `W = F(h₂ − h₁) = ${n0(a.F)} mol/s × (${kJ(b.H)} − (${kJ(a.H)})) kJ/mol = ${MWf(c.W)} MW`,
          `Suhu discharge dari flash P–H pada ${(b.P / 1e5).toFixed(2)} bar: ${(b.T - K).toFixed(1)} °C`
        ], param: [['η (isentropik)', eta], ['Laju massa', a.m.toFixed(1) + ' kg/s']] });
    }
    // PR mixer before the HP casing
    { const a = s('prLPdis'), b = s('prMPv'), m = s('prMix');
      add({ id: 'mixPR', kind: 'drum', name: 'Titik pencampuran PR (suction casing HP)', ins: ['prLPdis', 'prMPv'], outs: ['prMix'],
        calc: [`Massa: ${n0(a.F)} + ${n0(b.F)} = ${n0(m.F)} mol/s`, `Energi: (${n0(a.F)} × ${kJ(a.H)} + ${n0(b.F)} × ${kJ(b.H)}) / ${n0(m.F)} = ${kJ(m.H)} kJ/mol → ${(m.T - K).toFixed(1)} °C pada ${(m.P / 1e5).toFixed(2)} bar`] }); }
    // seawater coolers
    const swDef = [['swPR', 'Kondensor air laut PR (2 seri)', 'prDis', 'prLiq', r.swDuty.pr], ['swLR', 'Seawater cooler LR', 'lrDis', 'lrSW', r.swDuty.lr], ['swSRic', 'Intercooler SR', 'srDis1', 'srIC', r.swDuty.srIC], ['swSRac', 'Aftercooler SR', 'srDis2', 'srSW', r.swDuty.srAC]];
    for (const [id, name, i, o, Q] of swDef) { const a = s(i), b = s(o);
      add({ id, kind: 'swcooler', name, ins: [i], outs: [o], Q,
        calc: [`Q = F(h_in − h_out) = ${n0(a.F)} mol/s × (${kJ(a.H)} − (${kJ(b.H)})) kJ/mol = ${MWf(Q)} MW ke air laut`, `Keluar ${(b.T - K).toFixed(1)} °C (air laut + approach), pressure drop ${((a.P - b.P) / 1e5).toFixed(2)} bar`, id === 'swPR' ? `Fraksi uap keluar ${(b.vf * 100).toFixed(1)} %: PR keluar terkondensasi` : `Keluaran berupa ${b.phase === 'V' ? 'uap' : b.phase === 'L' ? 'cairan' : (b.vf * 100).toFixed(1) + ' % uap'}`] }); }
    add({ id: 'acc', kind: 'drum', name: 'Akumulator PR', ins: ['prLiq'], outs: ['prLiq'], calc: [`Menampung inventori PR yang terkondensasi. Pada steady state masuk = keluar = ${n0(F.pr)} mol/s (${s('prLiq').m.toFixed(1)} kg/s). Level tidak berubah (dM/dt = 0).`] });
    // precooling cores
    const core = (x) => {
      const isNG = x.unit === 'NG precooler', mp = x.level === 'MP';
      const hot = isNG ? (mp ? [['feed', 'ng1']] : [['ng1', 'ng2']]) : (mp ? [['lrSW', 'lr1'], ['srSW', 'sr1'], ['prLiq', 'prSub1']] : [['lr1', 'lr2'], ['sr1', 'sr2'], ['prLPliq', 'prSub2', F.pr2]]);
      const cin = s(mp ? 'prJT1' : 'prJT2'), cout = s(mp ? 'prMPv' : 'prLPv');
      const parts = duty(hot);
      const Qh = parts.reduce((t, p) => t + p.Q, 0), Qc = x.Fc * (cout.H - cin.H);
      return { id: x.id, kind: 'pfhe', name: `${x.unit}, PR pada ${x.level} (${mp ? '6.45' : '2.0'} bar)`, ins: hot.map(h => h[0]), outs: hot.map(h => h[1]), cold: [cin.id, cout.id], Fc: x.Fc, Q: Qh, dTmin: x.dTmin,
        calc: [...dutyLines(parts), `Total Q sisi panas = ${MWf(Qh)} MW`, `Sisi dingin: F_PR = Q / (h_out − h_in) = ${MWf(Qh)} MW / (${kJ(cout.H)} − (${kJ(cin.H)})) kJ/mol = ${n0(x.Fc)} mol/s`, `Cek: ${n0(x.Fc)} × (${kJ(cout.H)} − (${kJ(cin.H)})) = ${MWf(Qc)} MW`, `Approach minimum sepanjang core: ${x.dTmin.toFixed(2)} K`] };
    };
    for (const x of r.pc) add(core(x));
    // main SWHEs
    const swhe = (id, name, hot, cin, cout, Fl) => {
      const parts = duty(hot); const Qh = parts.reduce((t, p) => t + p.Q, 0); const a = s(cin), b = s(cout);
      return { id, kind: id === 'LCHX' ? 'lchx' : 'schx', name, ins: hot.map(h => h[0]), outs: hot.map(h => h[1]), cold: [cin, cout], Fc: Fl, Q: Qh, dTmin: hx(id).dTmin,
        calc: [...dutyLines(parts), `Total Q sisi tube = ${MWf(Qh)} MW`, `Sisi shell: ${n0(Fl)} mol/s × (${kJ(b.H)} − (${kJ(a.H)})) kJ/mol = ${MWf(Fl * (b.H - a.H))} MW`, `Approach minimum: ${hx(id).dTmin.toFixed(2)} K. Refrigeran keluar pada ${(b.T - K).toFixed(1)} °C = titik embun + 10 K`] };
    };
    add(swhe('LCHX', 'Liquefaction SWHE', [['ng2', 'ng3'], ['lr2', 'lr3'], ['sr2', 'sr3']], 'lrJT', 'lrRet', F.lr));
    add(swhe('SCHX', 'Subcooling SWHE', [['ng3', 'ng4'], ['sr3', 'sr4']], 'srJT', 'srRet', F.sr));
    // valves
    for (const [id, name, i, o] of [['lvMP', 'Katup level PR, MP', 'prMPliq', 'prJT1'], ['lvLP', 'Katup level PR, LP', 'prSub2', 'prJT2'], ['jtLR', 'Katup JT LR', 'lr3', 'lrJT'], ['jtSR', 'Katup JT SR', 'sr4', 'srJT']]) {
      const a = s(i), b = s(o);
      add({ id, kind: 'jtvalve', name, ins: [i], outs: [o], calc: [`Isentalpik: h_out = h_in = ${kJ(a.H)} kJ/mol`, `Tekanan ${(a.P / 1e5).toFixed(2)} → ${(b.P / 1e5).toFixed(2)} bar. Flash P–H menghasilkan ${(b.T - K).toFixed(1)} °C dan β = ${(b.vf * 100).toFixed(1)} % uap`, `Suhu turun ${(a.T - b.T).toFixed(1)} K tanpa kerja dan tanpa panas`] });
    }
    // ---------- flash separators (vapour/liquid split and where each phase goes) ----------
    const sep = (id, name, feed, Fl, vapTo, liqTo, note) => { const st = s(feed); const f = Th.flashTP(st.z, st.T, st.P); const b = st.vf; return { id, name, feed, beta: b, V: b * Fl, L: (1 - b) * Fl, T: st.T, P: st.P, vapTo, liqTo, note, y: f.y || st.z, x: f.x || st.z, z: st.z, F: Fl }; };
    const SEP = [
      sep('sepLR', 'Separator LR (setelah katup JT)', 'lrJT', F.lr, 'Sisi shell liquefaction SWHE (distributor uap)', 'Sisi shell liquefaction SWHE (distributor cair)', 'Dengan dipisah lebih dulu, distributor di sisi shell bisa menyebar uap dan cairan secara merata ke bundel tube. Kedua fasa mendidih dan memanas bersama, lalu keluar sebagai uap superheated.'),
      sep('sepSR', 'Separator SR (setelah expander / JT)', 'srJT', F.sr, 'Sisi shell subcooling SWHE', 'Sisi shell subcooling SWHE', 'Sama seperti LR. Liquid expander sebagai pengganti katup JT menurunkan fraksi uap di sini.'),
      sep('drMP', 'Thermosiphon drum PR, MP', 'prJT1', F.pr1, 'Side inlet casing HP (bersama boil-off)', 'Kanal MP precooler (loop thermosiphon)', 'Uap flash langsung menuju kompresor. Cairan bersirkulasi lewat precooler dan mendidih.'),
      sep('drLP', 'Thermosiphon drum PR, LP', 'prJT2', F.pr2, 'Suction casing LP (bersama boil-off)', 'Kanal LP precooler (loop thermosiphon)', 'Sama seperti MP.')
    ];

    const pct = z => z.map(v => (v * 100).toFixed(1)).join(' / ');
    for (const p of SEP) add({ id: p.id, kind: 'drum', name: p.name, ins: [p.feed], outs: [], sep: p,
      calc: [`Total: F = V + L → ${n0(p.F)} = ${n0(p.V)} + ${n0(p.L)} mol/s (β = ${(p.beta * 100).toFixed(1)} %)`, `Umpan z (N₂/C₁/C₂/C₃ %): ${pct(p.z)}`, `Uap y: ${pct(p.y)} → ${p.vapTo}`, `Cair x: ${pct(p.x)} → ${p.liqTo}`, `Cek komponen, C₁: ${n0(p.F)}×${p.z[1].toFixed(3)} = ${n0(p.V)}×${p.y[1].toFixed(3)} + ${n0(p.L)}×${p.x[1].toFixed(3)} = ${(p.V * p.y[1] + p.L * p.x[1]).toFixed(1)} mol/s`] });
    for (const [id, name, st] of [['sdMP', 'Uap PR MP ke casing HP', 'prMPv'], ['sdLP', 'Suction drum PR LP', 'prLPv'], ['sdLR', 'Suction drum LR', 'lrRet'], ['sdSR', 'Suction drum SR', 'srRet']]) { const a = s(st);
      add({ id, kind: 'drum', name, ins: [st], outs: [st], calc: [`Knock-out drum: ${n0(a.F)} mol/s ${a.phase === 'V' ? 'uap kering' : 'fluida dua fasa'} pada ${(a.T - K).toFixed(1)} °C, ${(a.P / 1e5).toFixed(2)} bar melewatinya. Cairan yang dikeluarkan = 0 di titik desain`] }); }

    // ---------- ratio controllers (one valve per flow: the make-up line) ----------
    const mk = r.p.makeup;
    const RC = [
      { id: 'FF-1', at: 'masukan liquefaction SWHE', wild: 'Sirkulasi LR F_LR', from: 'NG di masukan liquefaction SWHE (NG hasil precooling)', to: 'loop LR', r: mk.lr, z: r.p.ng.z, valve: 'Katup make-up di jalur take-off NG' },
      { id: 'FF-2', at: 'masukan subcooling SWHE', wild: 'Sirkulasi SR F_SR', from: 'NG di masukan subcooling SWHE (NG cair)', to: 'loop SR', r: mk.sr, z: r.p.ng.z, valve: 'Katup make-up di jalur take-off NG' },
      { id: 'FF-3', at: 'jalur precooling', wild: 'Sirkulasi PR F_PR', from: 'System 27 (nitrogen removal): produk cair tanpa N₂', to: 'loop PR', r: mk.pr, z: r.p.zS27, valve: 'Katup make-up di jalur System 27' }
    ];

    // ---------- automatic checks ----------
    const C = [];
    const chk = (group, text, ok, val) => C.push({ group, text, ok, val });
    const retName = { pr1: 'PR MP', pr2: 'PR LP', lr: 'LR', sr: 'SR' };
    for (const [k, c] of Object.entries(r.cold)) chk('Suction kompresor', `Superheat di return ${retName[k]} ≥ 10 K`, c.Tout - c.Tdew >= 10 - 1e-6, (c.Tout - c.Tdew).toFixed(1) + ' K');
    for (const id of ['prLPv', 'prMix', 'lrRet', 'srRet', 'srIC']) chk('Suction kompresor', `${s(id).name}: hanya uap (tidak ada cairan ke impeller)`, s(id).phase === 'V', s(id).phase);
    for (const id of ['prSub1', 'prSub2', 'lr3', 'sr4']) chk('Masukan katup / expander', `${s(id).name}: hanya cair (tidak ada uap sebelum ekspansi)`, s(id).vf <= 1e-3, (s(id).vf * 100).toFixed(1) + ' % uap');
    chk('Keluaran kondensor', 'PR keluar dari kondensor air laut sebagai cairan (uap ≤ 1 %)', s('prLiq').vf <= 0.01, (s('prLiq').vf * 100).toFixed(1) + ' % uap');
    for (const x of r.hx.concat(r.pc)) chk('Heat exchanger', `${x.id}: approach minimum > 0 (panas mengalir dari panas → dingin di semua titik)`, x.dTmin > 0, x.dTmin.toFixed(2) + ' K');
    chk('Produk', 'Produk LNG cair pada ≤ −155 °C', s('ng4').phase === 'L' && s('ng4').T <= -155 + K + 0.05, (s('ng4').T - K).toFixed(1) + ' °C');
    chk('Catatan', 'SR masuk liquefaction SWHE dalam dua fasa. Plant nyata butuh separator HP atau distributor dua fasa di sini', true, (s('sr2').vf * 100).toFixed(1) + ' % uap');

    // ---------- overall energy balance: heat to sea = compressor work + heat taken from the NG ----------
    const Qsw = Object.values(r.swDuty).reduce((a, b) => a + b, 0);
    const Qng = Fng * (s('feed').H - s('ng4').H);
    const bal = { Qsw, W: r.Wcomp, Qng, residual: Qsw - r.Wcomp - Qng };

    return { streams: S, units: U, separators: SEP, ratio: RC, checks: C, balance: bal, stream: s };
  }

  root.FS = { build };
  if (typeof module !== 'undefined') module.exports = root.FS;
})(typeof window !== 'undefined' ? window : globalThis);
