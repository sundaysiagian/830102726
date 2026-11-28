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
      ['prSub2', 'PR liquid after LP section', 'pr', 'Precoolers, LP section', 'LP valves', 'prSub2', F.pr2],
      ['prJT1', 'PR after MP valve', 'pr', 'MP level valves', 'MP thermosiphon drums', 'prJT1', F.pr1],
      ['prJT2', 'PR after LP valve', 'pr', 'LP level valves', 'LP thermosiphon drums', 'prJT2', F.pr2],
      ['prMPv', 'MP PR vapour', 'pr', 'MP drums', 'HP casing side inlet', 'prMPv', F.pr1],
      ['prLPv', 'LP PR vapour', 'pr', 'LP drums', 'LP casing suction', 'prLPv', F.pr2],
      ['prLPdis', 'LP casing discharge', 'pr', 'LP casing', 'Mixing with MP vapour', 'prLPdis', F.pr2],
      ['prMix', 'HP casing suction (mixed)', 'pr', 'Mixing point', 'HP casing', 'prMix', F.pr],
      ['lrDis', 'LR compressor discharge', 'lr', 'LR compressor', 'LR seawater cooler', 'lrDis', F.lr],
      ['lrSW', 'LR after seawater', 'lr', 'LR seawater cooler', 'Refrigerant precooler', 'lrSW', F.lr],
      ['lr2', 'Precooled LR', 'lr', 'Refrigerant precooler', 'Liquefaction SWHE (tube)', 'lr2', F.lr],
      ['lr3', 'Subcooled LR liquid', 'lr', 'Liquefaction SWHE (tube)', 'LR JT valve', 'lr3', F.lr],
      ['lrJT', 'LR after JT valve', 'lr', 'LR JT valve', 'LR separator → shell side', 'lrJT', F.lr],
      ['lrRet', 'LR vapour, superheated', 'lr', 'Liquefaction SWHE (shell)', 'LR compressor', 'lrRet', F.lr],
      ['srDis1', 'SR stage 1 discharge', 'sr', 'SR compressor stage 1', 'SR intercooler', 'srDis1', F.sr],
      ['srIC', 'SR after intercooler', 'sr', 'SR intercooler', 'SR compressor stage 2', 'srIC', F.sr],
      ['srDis2', 'SR stage 2 discharge', 'sr', 'SR compressor stage 2', 'SR aftercooler', 'srDis2', F.sr],
      ['srSW', 'SR after seawater', 'sr', 'SR aftercooler', 'Refrigerant precooler', 'srSW', F.sr],
      ['sr2', 'Precooled SR', 'sr', 'Refrigerant precooler', 'Liquefaction SWHE (tube)', 'sr2', F.sr],
      ['sr3', 'SR after liquefaction SWHE', 'sr', 'Liquefaction SWHE (tube)', 'Subcooling SWHE (tube)', 'sr3', F.sr],
      ['sr4', 'Subcooled SR liquid', 'sr', 'Subcooling SWHE (tube)', 'SR expander / JT valve', 'sr4', F.sr],
      ['srJT', 'SR after expansion', 'sr', 'SR expander / JT valve', 'SR separator → shell side', 'srJT', F.sr],
      ['srRet', 'SR vapour, superheated', 'sr', 'Subcooling SWHE (shell)', 'SR compressor stage 1', 'srRet', F.sr]
    ].map(([id, name, cyc, from, to, key, Fl]) => {
      const st = P[key];
      return { id, name, cyc, from, to, T: st.T, P: st.P, F: Fl, phase: st.phase, vf: st.phase === 'V' ? 1 : st.phase === 'L' ? 0 : st.beta, H: H(cyc, st) };
    });
    const s = id => S.find(x => x.id === id);

    // ---------- units ----------
    const hx = id => r.hx.find(x => x.id === id) || r.pc.find(x => x.id === id);
    const U = [];
    const add = (o) => U.push(o);
    const compNames = { pr1: ['PR compressor, LP casing', 'prLPv', 'prLPdis'], pr2: ['PR compressor, HP casing', 'prMix', 'prDis'], lr: ['LR compressor', 'lrRet', 'lrDis'], sr1: ['SR compressor, stage 1', 'srRet', 'srDis1'], sr2: ['SR compressor, stage 2', 'srIC', 'srDis2'] };
    for (const [k, [name, a, b]] of Object.entries(compNames)) add({ id: k, kind: 'compressor', name, ins: [a], outs: [b], W: r.comp[k].W, ratio: r.comp[k].P2 / r.comp[k].P1 });
    add({ id: 'swPR', kind: 'swcooler', name: 'PR seawater condensers', ins: ['prDis'], outs: ['prLiq'], Q: r.swDuty.pr });
    add({ id: 'swLR', kind: 'swcooler', name: 'LR seawater cooler', ins: ['lrDis'], outs: ['lrSW'], Q: r.swDuty.lr });
    add({ id: 'swSRic', kind: 'swcooler', name: 'SR intercooler', ins: ['srDis1'], outs: ['srIC'], Q: r.swDuty.srIC });
    add({ id: 'swSRac', kind: 'swcooler', name: 'SR aftercooler', ins: ['srDis2'], outs: ['srSW'], Q: r.swDuty.srAC });
    for (const x of r.pc) add({ id: x.id, kind: 'pfhe', name: `${x.unit}, PR at ${x.level}`, Q: x.Q, dTmin: x.dTmin, Fc: x.Fc,
      ins: x.unit === 'NG precooler' ? [x.level === 'MP' ? 'feed' : 'ng1'] : (x.level === 'MP' ? ['lrSW', 'srSW', 'prLiq'] : ['prSub1']),
      outs: x.unit === 'NG precooler' ? [x.level === 'MP' ? 'ng1' : 'ng2'] : (x.level === 'MP' ? ['prSub1'] : ['lr2', 'sr2', 'prSub2']),
      cold: x.level === 'MP' ? ['prJT1', 'prMPv'] : ['prJT2', 'prLPv'] });
    add({ id: 'LCHX', kind: 'lchx', name: 'Liquefaction SWHE', ins: ['ng2', 'lr2', 'sr2'], outs: ['ng3', 'lr3', 'sr3'], cold: ['lrJT', 'lrRet'], Q: hx('LCHX').Qhot, dTmin: hx('LCHX').dTmin });
    add({ id: 'SCHX', kind: 'schx', name: 'Subcooling SWHE', ins: ['ng3', 'sr3'], outs: ['ng4', 'sr4'], cold: ['srJT', 'srRet'], Q: hx('SCHX').Qhot, dTmin: hx('SCHX').dTmin });
    add({ id: 'lvMP', kind: 'jtvalve', name: 'PR level valves, MP', ins: ['prSub1'], outs: ['prJT1'] });
    add({ id: 'lvLP', kind: 'jtvalve', name: 'PR level valves, LP', ins: ['prSub2'], outs: ['prJT2'] });
    add({ id: 'jtLR', kind: 'jtvalve', name: 'LR JT valve', ins: ['lr3'], outs: ['lrJT'] });
    add({ id: 'jtSR', kind: 'jtvalve', name: 'SR JT valve (expander bypassed in the base case)', ins: ['sr4'], outs: ['srJT'] });

    // ---------- flash separators (vapour/liquid split and where each phase goes) ----------
    const sep = (id, name, feed, Fl, vapTo, liqTo, note) => { const st = s(feed); const b = st.vf; return { id, name, feed, beta: b, V: b * Fl, L: (1 - b) * Fl, T: st.T, P: st.P, vapTo, liqTo, note }; };
    const SEP = [
      sep('sepLR', 'LR separator (after JT valve)', 'lrJT', F.lr, 'Shell side of the liquefaction SWHE (vapour distributor)', 'Shell side of the liquefaction SWHE (liquid distributor)', 'Separating first lets the shell-side distributors spread vapour and liquid evenly over the tube bundle; both phases boil/heat up together and leave as superheated vapour.'),
      sep('sepSR', 'SR separator (after expander / JT)', 'srJT', F.sr, 'Shell side of the subcooling SWHE', 'Shell side of the subcooling SWHE', 'Same as LR. A liquid expander in place of the JT valve lowers the vapour fraction here.'),
      sep('drMP', 'PR thermosiphon drums, MP', 'prJT1', F.pr1, 'HP casing side inlet (with the boil-off)', 'Precooler MP passages (thermosiphon loop)', 'Flash vapour goes straight to the compressor; liquid circulates through the precooler and boils.'),
      sep('drLP', 'PR thermosiphon drums, LP', 'prJT2', F.pr2, 'LP casing suction (with the boil-off)', 'Precooler LP passages (thermosiphon loop)', 'As MP.')
    ];

    // ---------- ratio controllers (one valve per flow: the make-up line) ----------
    const mk = r.p.makeup;
    const RC = [
      { id: 'FF-1', at: 'Liquefaction SWHE inlet', wild: 'LR circulation F_LR', from: 'NG at the liquefaction SWHE inlet (precooled NG)', to: 'LR loop', r: mk.lr, z: r.p.ng.z, valve: 'Make-up valve on the NG take-off line' },
      { id: 'FF-2', at: 'Subcooling SWHE inlet', wild: 'SR circulation F_SR', from: 'NG at the subcooling SWHE inlet (liquefied NG)', to: 'SR loop', r: mk.sr, z: r.p.ng.z, valve: 'Make-up valve on the NG take-off line' },
      { id: 'FF-3', at: 'Precooling line', wild: 'PR circulation F_PR', from: 'System 27 (refrigerant make-up from fractionation)', to: 'PR loop', r: mk.pr, z: r.p.zS27, valve: 'Make-up valve on the System 27 line' }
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
