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
      ['feed', 'Feed gas', 'ng', 'Pretreatment (dry, sweet gas)', 'NG precooler, MP section', 'feed', Fng],
      ['ng1', 'NG between PR levels', 'ng', 'NG precooler, MP section', 'NG precooler, LP section', 'ng1', Fng],
      ['ng2', 'Precooled NG', 'ng', 'NG precooler', 'Liquefaction SWHE (tube)', 'ng2', Fng],
      ['ng3', 'Liquefied NG', 'ng', 'Liquefaction SWHE', 'Subcooling SWHE (tube)', 'ng3', Fng],
      ['ng4', 'LNG product', 'ng', 'Subcooling SWHE', 'Model boundary (end flash, NRU, storage)', 'ng4', Fng],
      ['prDis', 'PR compressor discharge', 'pr', 'PR compressor HP casing', 'PR seawater condensers', 'prDis', F.pr],
      ['prLiq', 'Condensed PR', 'pr', 'PR seawater condensers + accumulator', 'Precoolers, MP section', 'prLiq', F.pr],
      ['prSub1', 'PR liquid after MP section', 'pr', 'Precoolers, MP section', 'MP valves (F_MP) and LP section (F_LP)', 'prSub1', F.pr],
      ['prMPliq', 'PR liquid to MP valves', 'pr', 'Split after MP section', 'MP level valves', 'prSub1', F.pr1],
      ['prLPliq', 'PR liquid to LP section', 'pr', 'Split after MP section', 'Refrigerant precooler, LP section', 'prSub1', F.pr2],
      ['prSub2', 'PR liquid after LP section', 'pr', 'Precoolers, LP section', 'LP valves', 'prSub2', F.pr2],
      ['prJT1', 'PR after MP valve', 'pr', 'MP level valves', 'MP thermosiphon drums', 'prJT1', F.pr1],
      ['prJT2', 'PR after LP valve', 'pr', 'LP level valves', 'LP thermosiphon drums', 'prJT2', F.pr2],
      ['prMPv', 'MP PR vapour', 'pr', 'MP drums', 'HP casing side inlet', 'prMPv', F.pr1],
      ['prLPv', 'LP PR vapour', 'pr', 'LP drums', 'LP casing suction', 'prLPv', F.pr2],
      ['prLPdis', 'LP casing discharge', 'pr', 'LP casing', 'Mixing with MP vapour', 'prLPdis', F.pr2],
      ['prMix', 'HP casing suction (mixed)', 'pr', 'Mixing point', 'HP casing', 'prMix', F.pr],
      ['lrDis', 'LR compressor discharge', 'lr', 'LR compressor', 'LR seawater cooler', 'lrDis', F.lr],
      ['lrSW', 'LR after seawater', 'lr', 'LR seawater cooler', 'Refrigerant precooler', 'lrSW', F.lr],
      ['lr1', 'LR between PR levels', 'lr', 'Refrigerant precooler, MP section', 'Refrigerant precooler, LP section', 'lr1', F.lr],
      ['lr2', 'Precooled LR', 'lr', 'Refrigerant precooler', 'Liquefaction SWHE (tube)', 'lr2', F.lr],
      ['lr3', 'Subcooled LR liquid', 'lr', 'Liquefaction SWHE (tube)', 'LR JT valve', 'lr3', F.lr],
      ['lrJT', 'LR after JT valve', 'lr', 'LR JT valve', 'LR separator → shell side', 'lrJT', F.lr],
      ['lrRet', 'LR vapour, superheated', 'lr', 'Liquefaction SWHE (shell)', 'LR compressor', 'lrRet', F.lr],
      ['srDis1', 'SR stage 1 discharge', 'sr', 'SR compressor stage 1', 'SR intercooler', 'srDis1', F.sr],
      ['srIC', 'SR after intercooler', 'sr', 'SR intercooler', 'SR compressor stage 2', 'srIC', F.sr],
      ['srDis2', 'SR stage 2 discharge', 'sr', 'SR compressor stage 2', 'SR aftercooler', 'srDis2', F.sr],
      ['srSW', 'SR after seawater', 'sr', 'SR aftercooler', 'Refrigerant precooler', 'srSW', F.sr],
      ['sr1', 'SR between PR levels', 'sr', 'Refrigerant precooler, MP section', 'Refrigerant precooler, LP section', 'sr1', F.sr],
      ['sr2', 'Precooled SR', 'sr', 'Refrigerant precooler', 'Liquefaction SWHE (tube)', 'sr2', F.sr],
      ['sr3', 'SR after liquefaction SWHE', 'sr', 'Liquefaction SWHE (tube)', 'Subcooling SWHE (tube)', 'sr3', F.sr],
      ['sr4', 'Subcooled SR liquid', 'sr', 'Subcooling SWHE (tube)', 'SR expander / JT valve', 'sr4', F.sr],
      ['srJT', 'SR after expansion', 'sr', 'SR expander / JT valve', 'SR separator → shell side', 'srJT', F.sr],
      ['srRet', 'SR vapour, superheated', 'sr', 'Subcooling SWHE (shell)', 'SR compressor stage 1', 'srRet', F.sr]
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
    const compDef = { pr1: ['PR compressor, LP casing', 'prLPv', 'prLPdis', 'pr'], pr2: ['PR compressor, HP casing', 'prMix', 'prDis', 'pr'], lr: ['LR compressor', 'lrRet', 'lrDis', 'lr'], sr1: ['SR compressor, stage 1', 'srRet', 'srDis1', 'sr'], sr2: ['SR compressor, stage 2', 'srIC', 'srDis2', 'sr'] };
    for (const [k, [name, i, o, cyc]] of Object.entries(compDef)) {
      const c = r.comp[k], a = s(i), b = s(o), eta = r.p.eta, h2s = a.H + eta * (b.H - a.H);
      const Tdew = Th.satT(zOf[cyc], a.P, 'dew');
      add({ id: k, kind: 'compressor', name, ins: [i], outs: [o], W: c.W, ratio: c.P2 / c.P1,
        calc: [
          `Pressure ratio P₂/P₁ = ${(b.P / 1e5).toFixed(2)} / ${(a.P / 1e5).toFixed(2)} = ${(c.P2 / c.P1).toFixed(2)}`,
          isFinite(Tdew) ? `Suction superheat = T₁ − T_dew(P₁) = ${(a.T - K).toFixed(1)} − (${(Tdew - K).toFixed(1)}) = ${(a.T - Tdew).toFixed(1)} K` : `Suction is above the dew point (vapour only)`,
          `Isentropic outlet h₂ₛ = ${kJ(h2s)} kJ/mol; real outlet h₂ = h₁ + (h₂ₛ − h₁)/η = ${kJ(a.H)} + (${kJ(h2s)} − (${kJ(a.H)}))/${eta} = ${kJ(b.H)} kJ/mol`,
          `W = F(h₂ − h₁) = ${n0(a.F)} mol/s × (${kJ(b.H)} − (${kJ(a.H)})) kJ/mol = ${MWf(c.W)} MW`,
          `Discharge temperature from a P–H flash at ${(b.P / 1e5).toFixed(2)} bar: ${(b.T - K).toFixed(1)} °C`
        ], param: [['η (isentropic)', eta], ['Mass flow', a.m.toFixed(1) + ' kg/s']] });
    }
    // PR mixer before the HP casing
    { const a = s('prLPdis'), b = s('prMPv'), m = s('prMix');
      add({ id: 'mixPR', kind: 'drum', name: 'PR mixing point (HP casing suction)', ins: ['prLPdis', 'prMPv'], outs: ['prMix'],
        calc: [`Mass: ${n0(a.F)} + ${n0(b.F)} = ${n0(m.F)} mol/s`, `Energy: (${n0(a.F)} × ${kJ(a.H)} + ${n0(b.F)} × ${kJ(b.H)}) / ${n0(m.F)} = ${kJ(m.H)} kJ/mol → ${(m.T - K).toFixed(1)} °C at ${(m.P / 1e5).toFixed(2)} bar`] }); }
    // seawater coolers
    const swDef = [['swPR', 'PR seawater condensers (2 in series)', 'prDis', 'prLiq', r.swDuty.pr], ['swLR', 'LR seawater cooler', 'lrDis', 'lrSW', r.swDuty.lr], ['swSRic', 'SR intercooler', 'srDis1', 'srIC', r.swDuty.srIC], ['swSRac', 'SR aftercooler', 'srDis2', 'srSW', r.swDuty.srAC]];
    for (const [id, name, i, o, Q] of swDef) { const a = s(i), b = s(o);
      add({ id, kind: 'swcooler', name, ins: [i], outs: [o], Q,
        calc: [`Q = F(h_in − h_out) = ${n0(a.F)} mol/s × (${kJ(a.H)} − (${kJ(b.H)})) kJ/mol = ${MWf(Q)} MW to seawater`, `Outlet ${(b.T - K).toFixed(1)} °C (seawater + approach), pressure drop ${((a.P - b.P) / 1e5).toFixed(2)} bar`, id === 'swPR' ? `Outlet vapour fraction ${(b.vf * 100).toFixed(1)} %: PR leaves condensed` : `Outlet is ${b.phase === 'V' ? 'vapour' : b.phase === 'L' ? 'liquid' : (b.vf * 100).toFixed(1) + ' % vapour'}`] }); }
    add({ id: 'acc', kind: 'drum', name: 'PR accumulator', ins: ['prLiq'], outs: ['prLiq'], calc: [`Holds the condensed PR inventory; at steady state in = out = ${n0(F.pr)} mol/s (${s('prLiq').m.toFixed(1)} kg/s). Level does not change (dM/dt = 0).`] });
    // precooling cores
    const core = (x) => {
      const isNG = x.unit === 'NG precooler', mp = x.level === 'MP';
      const hot = isNG ? (mp ? [['feed', 'ng1']] : [['ng1', 'ng2']]) : (mp ? [['lrSW', 'lr1'], ['srSW', 'sr1'], ['prLiq', 'prSub1']] : [['lr1', 'lr2'], ['sr1', 'sr2'], ['prLPliq', 'prSub2', F.pr2]]);
      const cin = s(mp ? 'prJT1' : 'prJT2'), cout = s(mp ? 'prMPv' : 'prLPv');
      const parts = duty(hot);
      const Qh = parts.reduce((t, p) => t + p.Q, 0), Qc = x.Fc * (cout.H - cin.H);
      return { id: x.id, kind: 'pfhe', name: `${x.unit}, PR at ${x.level} (${mp ? '6.45' : '2.0'} bar)`, ins: hot.map(h => h[0]), outs: hot.map(h => h[1]), cold: [cin.id, cout.id], Fc: x.Fc, Q: Qh, dTmin: x.dTmin,
        calc: [...dutyLines(parts), `Hot side total Q = ${MWf(Qh)} MW`, `Cold side: F_PR = Q / (h_out − h_in) = ${MWf(Qh)} MW / (${kJ(cout.H)} − (${kJ(cin.H)})) kJ/mol = ${n0(x.Fc)} mol/s`, `Check: ${n0(x.Fc)} × (${kJ(cout.H)} − (${kJ(cin.H)})) = ${MWf(Qc)} MW`, `Minimum approach along the core: ${x.dTmin.toFixed(2)} K`] };
    };
    for (const x of r.pc) add(core(x));
    // main SWHEs
    const swhe = (id, name, hot, cin, cout, Fl) => {
      const parts = duty(hot); const Qh = parts.reduce((t, p) => t + p.Q, 0); const a = s(cin), b = s(cout);
      return { id, kind: id === 'LCHX' ? 'lchx' : 'schx', name, ins: hot.map(h => h[0]), outs: hot.map(h => h[1]), cold: [cin, cout], Fc: Fl, Q: Qh, dTmin: hx(id).dTmin,
        calc: [...dutyLines(parts), `Tube side total Q = ${MWf(Qh)} MW`, `Shell side: ${n0(Fl)} mol/s × (${kJ(b.H)} − (${kJ(a.H)})) kJ/mol = ${MWf(Fl * (b.H - a.H))} MW`, `Minimum approach: ${hx(id).dTmin.toFixed(2)} K; refrigerant leaves ${(b.T - K).toFixed(1)} °C = dew point + 10 K`] };
    };
    add(swhe('LCHX', 'Liquefaction SWHE', [['ng2', 'ng3'], ['lr2', 'lr3'], ['sr2', 'sr3']], 'lrJT', 'lrRet', F.lr));
    add(swhe('SCHX', 'Subcooling SWHE', [['ng3', 'ng4'], ['sr3', 'sr4']], 'srJT', 'srRet', F.sr));
    // valves
    for (const [id, name, i, o] of [['lvMP', 'PR level valves, MP', 'prMPliq', 'prJT1'], ['lvLP', 'PR level valves, LP', 'prSub2', 'prJT2'], ['jtLR', 'LR JT valve', 'lr3', 'lrJT'], ['jtSR', 'SR JT valve', 'sr4', 'srJT']]) {
      const a = s(i), b = s(o);
      add({ id, kind: 'jtvalve', name, ins: [i], outs: [o], calc: [`Isenthalpic: h_out = h_in = ${kJ(a.H)} kJ/mol`, `Pressure ${(a.P / 1e5).toFixed(2)} → ${(b.P / 1e5).toFixed(2)} bar; P–H flash gives ${(b.T - K).toFixed(1)} °C and β = ${(b.vf * 100).toFixed(1)} % vapour`, `Temperature drop ${(a.T - b.T).toFixed(1)} K with no work and no heat`] });
    }
    // ---------- flash separators (vapour/liquid split and where each phase goes) ----------
    const sep = (id, name, feed, Fl, vapTo, liqTo, note) => { const st = s(feed); const f = Th.flashTP(st.z, st.T, st.P); const b = st.vf; return { id, name, feed, beta: b, V: b * Fl, L: (1 - b) * Fl, T: st.T, P: st.P, vapTo, liqTo, note, y: f.y || st.z, x: f.x || st.z, z: st.z, F: Fl }; };
    const SEP = [
      sep('sepLR', 'LR separator (after JT valve)', 'lrJT', F.lr, 'Shell side of the liquefaction SWHE (vapour distributor)', 'Shell side of the liquefaction SWHE (liquid distributor)', 'Separating first lets the shell-side distributors spread vapour and liquid evenly over the tube bundle; both phases boil/heat up together and leave as superheated vapour.'),
      sep('sepSR', 'SR separator (after expander / JT)', 'srJT', F.sr, 'Shell side of the subcooling SWHE', 'Shell side of the subcooling SWHE', 'Same as LR. A liquid expander in place of the JT valve lowers the vapour fraction here.'),
      sep('drMP', 'PR thermosiphon drums, MP', 'prJT1', F.pr1, 'HP casing side inlet (with the boil-off)', 'Precooler MP passages (thermosiphon loop)', 'Flash vapour goes straight to the compressor; liquid circulates through the precooler and boils.'),
      sep('drLP', 'PR thermosiphon drums, LP', 'prJT2', F.pr2, 'LP casing suction (with the boil-off)', 'Precooler LP passages (thermosiphon loop)', 'As MP.')
    ];

    const pct = z => z.map(v => (v * 100).toFixed(1)).join(' / ');
    for (const p of SEP) add({ id: p.id, kind: 'drum', name: p.name, ins: [p.feed], outs: [], sep: p,
      calc: [`Total: F = V + L → ${n0(p.F)} = ${n0(p.V)} + ${n0(p.L)} mol/s (β = ${(p.beta * 100).toFixed(1)} %)`, `Feed z (N₂/C₁/C₂/C₃ %): ${pct(p.z)}`, `Vapour y: ${pct(p.y)} → ${p.vapTo}`, `Liquid x: ${pct(p.x)} → ${p.liqTo}`, `Component check, C₁: ${n0(p.F)}×${p.z[1].toFixed(3)} = ${n0(p.V)}×${p.y[1].toFixed(3)} + ${n0(p.L)}×${p.x[1].toFixed(3)} = ${(p.V * p.y[1] + p.L * p.x[1]).toFixed(1)} mol/s`] });
    for (const [id, name, st] of [['sdMP', 'PR MP vapour to the HP casing', 'prMPv'], ['sdLP', 'PR LP suction drum', 'prLPv'], ['sdLR', 'LR suction drum', 'lrRet'], ['sdSR', 'SR suction drum', 'srRet']]) { const a = s(st);
      add({ id, kind: 'drum', name, ins: [st], outs: [st], calc: [`Knock-out drum: ${n0(a.F)} mol/s of ${a.phase === 'V' ? 'dry vapour' : 'two-phase fluid'} at ${(a.T - K).toFixed(1)} °C, ${(a.P / 1e5).toFixed(2)} bar passes through; liquid drained = 0 at the design point`] }); }

    // ---------- ratio controllers (one valve per flow: the make-up line) ----------
    const mk = r.p.makeup;
    const RC = [
      { id: 'FF-1', at: 'Liquefaction SWHE inlet', wild: 'LR circulation F_LR', from: 'NG at the liquefaction SWHE inlet (precooled NG)', to: 'LR loop', r: mk.lr, z: r.p.ng.z, valve: 'Make-up valve on the NG take-off line' },
      { id: 'FF-2', at: 'Subcooling SWHE inlet', wild: 'SR circulation F_SR', from: 'NG at the subcooling SWHE inlet (liquefied NG)', to: 'SR loop', r: mk.sr, z: r.p.ng.z, valve: 'Make-up valve on the NG take-off line' },
      { id: 'FF-3', at: 'Precooling line', wild: 'PR circulation F_PR', from: 'System 27 (nitrogen removal): liquefied product without N₂', to: 'PR loop', r: mk.pr, z: r.p.zS27, valve: 'Make-up valve on the System 27 line' }
    ];

    // ---------- automatic checks ----------
    const C = [];
    const chk = (group, text, ok, val) => C.push({ group, text, ok, val });
    const retName = { pr1: 'PR MP', pr2: 'PR LP', lr: 'LR', sr: 'SR' };
    for (const [k, c] of Object.entries(r.cold)) chk('Compressor suction', `Superheat at ${retName[k]} return ≥ 10 K`, c.Tout - c.Tdew >= 10 - 1e-6, (c.Tout - c.Tdew).toFixed(1) + ' K');
    for (const id of ['prLPv', 'prMix', 'lrRet', 'srRet', 'srIC']) chk('Compressor suction', `${s(id).name}: vapour only (no liquid to the impeller)`, s(id).phase === 'V', s(id).phase);
    for (const id of ['prSub1', 'prSub2', 'lr3', 'sr4']) chk('Valve / expander inlet', `${s(id).name}: liquid only (no vapour before expansion)`, s(id).vf <= 1e-3, (s(id).vf * 100).toFixed(1) + ' % vapour');
    chk('Condenser outlet', 'PR leaves the seawater condensers as liquid (vapour ≤ 1 %)', s('prLiq').vf <= 0.01, (s('prLiq').vf * 100).toFixed(1) + ' % vapour');
    for (const x of r.hx.concat(r.pc)) chk('Heat exchanger', `${x.id}: minimum approach > 0 (heat flows hot → cold everywhere)`, x.dTmin > 0, x.dTmin.toFixed(2) + ' K');
    chk('Product', 'LNG product liquid at ≤ −155 °C', s('ng4').phase === 'L' && s('ng4').T <= -155 + K + 0.05, (s('ng4').T - K).toFixed(1) + ' °C');
    chk('Note', 'SR enters the liquefaction SWHE two-phase: real plant needs a HP separator or two-phase distributor here', true, (s('sr2').vf * 100).toFixed(1) + ' % vapour');

    // ---------- overall energy balance: heat to sea = compressor work + heat taken from the NG ----------
    const Qsw = Object.values(r.swDuty).reduce((a, b) => a + b, 0);
    const Qng = Fng * (s('feed').H - s('ng4').H);
    const bal = { Qsw, W: r.Wcomp, Qng, residual: Qsw - r.Wcomp - Qng };

    return { streams: S, units: U, separators: SEP, ratio: RC, checks: C, balance: bal, stream: s };
  }

  root.FS = { build };
  if (typeof module !== 'undefined') module.exports = root.FS;
})(typeof window !== 'undefined' ? window : globalThis);
