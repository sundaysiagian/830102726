/* Steady-state MFC (mixed fluid cascade) model, three refrigeration cycles.
   Structure follows Jensen dan Skogestad (ESCAPE-16, 2006): PCHX1/PCHX2 (precooling, two pressure levels),
   LCHX (liquefaction), SCHX (subcooling). Each refrigerant evaporates in its own exchanger(s);
   all hot streams (NG + condensed/cooled refrigerants) pass through every colder exchanger they reach.
   Refrigerant flows follow from the exchanger energy balances; cold outlet = dew point + superheat.
   Optional "real-plant" items (Hammerfest System 25): LNG liquid expander + end flash, SR liquid expander,
   refrigerant make-up taken from NG streams with a ratio controller. */
(function (root) {
  const Th = root.Thermo || require('./thermo.js');
  const K = 273.15;

  const NOMINAL = {
    ng: { z: [0.0275, 0.888, 0.057, 0.0275], F: 1000, T: 11, P: 61.5 },
    Tsw: 11, // refrigerant outlet temperature of every seawater cooler, degC
    Tng: [-17.3, -51.5, -77.1, -155], // NG after PCHX1, PCHX2, LCHX, SCHX
    pr: { z: [0, 0, 0.377, 0.623], Ph: 15.03, Pm: 6.45, Pl: 2.0 },
    lr: { z: [0, 0.0402, 0.8296, 0.1302], Ph: 20.58, Pl: 2.0 },
    sr: { z: [0.0455, 0.5299, 0.4245, 0], Ph: 56.99, Pm: 28.38, Pl: 2.0 },
    dTsup: 10, eta: 0.9, dPhot: 0.5, dPcold: 0.2, dPsw: 0.5,
    condensePR: false, // if true: PR high pressure set so PR leaves the SW condenser as saturated liquid
    lngExpander: false, etaExp: 0.8, Pflash: 1.3,
    product: 'schx', // model boundary ends at the subcooling SWHE outlet (scrub column and NRU outside the model)
    srExpander: false,
    // ratio-controlled make-up, as the fraction r of each loop inventory replaced at steady state:
    // LR from NG at the liquefaction SWHE inlet, SR from NG at the subcooling SWHE inlet, PR from System 27
    makeup: { pr: 0, lr: 0, sr: 0 },
    zS27: [0, 0.9131, 0.0586, 0.0283] // System 27 = nitrogen removal: liquefied product without N2 (feed composition with N2 taken out)
  };

  // Feasible base case used by this project: Jensen dan Skogestad data with LR and SR compositions and the
  // LCHX outlet temperature moved (all within +-0.1 mole fraction) so that every exchanger has dTmin > 0
  // with our SRK model. Found by a penalty Nelder-Mead search from the published point.
  const BASE = {
    lr: { z: [0, 0.045, 0.860, 0.095], Ph: 20.58, Pl: 2.0 },
    sr: { z: [0.062, 0.506, 0.432, 0], Ph: 56.99, Pm: 28.38, Pl: 2.0 },
    Tng: [-17.3, -51.5, -74.9, -155]
  };

  function clone(o) { return JSON.parse(JSON.stringify(o)); }

  // bubble pressure at T (Pa): highest pressure at which the mixture still splits into two phases
  function bubbleP(z, T) {
    const N = 60, Pmax = 150e5, Pmin = 0.3e5;
    let prev = Pmax, found = null;
    for (let k = 1; k <= N; k++) {
      const P = Pmax * Math.pow(Pmin / Pmax, k / N);
      if (Th.flashTP(z, T, P).phase === '2P') { found = [P, prev]; break; }
      prev = P;
    }
    if (!found) return NaN;
    let [lo, hi] = found;
    for (let i = 0; i < 40; i++) { const mid = Math.sqrt(lo * hi); if (Th.flashTP(z, T, mid).phase === '2P') lo = mid; else hi = mid; }
    const f = Th.flashTP(z, T, lo * 0.999);
    return f.beta < 0.5 ? lo : NaN; // dew-side (retrograde) boundary is not a bubble point
  }

  function mixComp(zRef, zSrc, r) { return Th.norm(zRef.map((v, i) => (1 - r) * v + r * zSrc[i])); }

  // cooling curve of a set of streams between Ta and Tb (K) -> array of [T, cumulative Q from cold end]
  function curve(streams, Tcold, Thot, N = 24) {
    const pts = [];
    for (let k = 0; k <= N; k++) {
      const T = Tcold + (Thot - Tcold) * k / N;
      let H = 0;
      for (const s of streams) {
        const Tc = Math.max(s.Tlo, Math.min(s.Thi, T));
        const P = s.Pa + (s.Pb - s.Pa) * (Tc - s.Tlo) / Math.max(1e-9, s.Thi - s.Tlo);
        H += s.F * Th.stateTP(s.z, Tc, P).H;
      }
      pts.push([T, H]);
    }
    const H0 = pts[0][1];
    return pts.map(([T, H]) => [T, H - H0]);
  }
  function interpT(c, Q) {
    for (let i = 1; i < c.length; i++) if (Q <= c[i][1] + 1e-9) {
      const [T0, Q0] = c[i - 1], [T1, Q1] = c[i];
      return T0 + (T1 - T0) * (Q - Q0) / Math.max(1e-12, Q1 - Q0);
    }
    return c[c.length - 1][0];
  }

  function run(pIn) {
    const p = Object.assign(clone(NOMINAL), pIn ? clone(pIn) : {});
    const warn = [];
    const ng = p.ng;
    const Tng = [ng.T, ...p.Tng].map(t => t + K);
    const sw = p.Tsw + K;
    // NG states at each exchanger outlet (NG1..NG4)
    const Png = k => (ng.P - p.dPhot * k) * 1e5;
    const ngS = Tng.map((T, k) => Th.stateTP(ng.z, T, Png(k)));

    // refrigerant compositions with ratio-controlled make-up (System 27 -> PR, NG -> LR, NG -> SR)
    const zPR = mixComp(p.pr.z, p.zS27, p.makeup.pr);
    const zLR = mixComp(p.lr.z, ng.z, p.makeup.lr);
    const zSR = mixComp(p.sr.z, ng.z, p.makeup.sr);

    // PR high pressure: given, or set by full condensation at seawater temperature
    let PhPR = p.pr.Ph;
    if (p.condensePR) { const pb = bubbleP(zPR, sw); if (isFinite(pb)) PhPR = pb / 1e5 + p.dPsw; else warn.push('PR tidak bisa terkondensasi penuh pada suhu air laut ini'); }

    // hot-side pressures entering PCHX1 (after SW cooler)
    const hotP0 = { pr: PhPR - p.dPsw, lr: p.lr.Ph - p.dPsw, sr: p.sr.Ph - p.dPsw };
    const hp = (key, k) => (hotP0[key] - p.dPhot * k) * 1e5;
    const zz = { pr: zPR, lr: zLR, sr: zSR };
    const Tb = k => k === 0 ? sw : Tng[k]; // refrigerants leave the SW coolers at Tsw; NG enters at its feed temperature
    const hs = (key, k) => Th.stateTP(zz[key], Tb(k), hp(key, k)); // hot refrigerant at exchanger boundary k
    const dhHot = (key, k) => hs(key, k).H - hs(key, k + 1).H; // released between boundary k and k+1 (J/mol)
    const dhNG = k => ngS[k].H - ngS[k + 1].H;

    // cold side: valve from hot outlet of its exchanger to evaporation pressure, leave at dew + superheat
    function coldSide(key, kHotOut, Pl, Tlimit, id) {
      const z = zz[key];
      const Pin = hp(key, kHotOut), Pv = (Pl + p.dPcold) * 1e5;
      let hIn = Th.stateTP(z, Tb(kHotOut), Pin).H, expW = 0;
      if (key === 'sr' && p.srExpander) {
        const e = Th.expand(z, Tb(kHotOut), Pin, Pv, p.etaExp); hIn = e.out.H; expW = e.w;
      }
      const vout = Th.flashPH(z, Pv, hIn);
      const Tdew = Th.satT(z, Pl * 1e5, 'dew');
      const Tout = Tdew + (typeof p.dTsup === 'object' ? p.dTsup[id] : p.dTsup); // superheat: one value, or one per cold stream {pr1, pr2, lr, sr}
      const out = Th.stateTP(z, Tout, Pl * 1e5);
      return { z, Pin, Pv, vout, Tdew, Tout, out, dh: out.H - vout.H, expW, crossWarmEnd: Tout > Tlimit };
    }
    const cSR = coldSide('sr', 4, p.sr.Pl, Tng[3], 'sr');
    const cLR = coldSide('lr', 3, p.lr.Pl, Tng[2], 'lr');
    const cPR2 = coldSide('pr', 2, p.pr.Pl, Tng[1], 'pr2');
    const cPR1 = coldSide('pr', 1, p.pr.Pm, Math.min(Tng[0], sw), 'pr1');

    // energy balances, coldest first
    const F = {};
    F.sr = ng.F * dhNG(3) / (cSR.dh - dhHot('sr', 3));
    F.lr = (ng.F * dhNG(2) + F.sr * dhHot('sr', 2)) / (cLR.dh - dhHot('lr', 2));
    F.pr2 = (ng.F * dhNG(1) + F.sr * dhHot('sr', 1) + F.lr * dhHot('lr', 1)) / (cPR2.dh - dhHot('pr', 1));
    F.pr1 = (ng.F * dhNG(0) + F.sr * dhHot('sr', 0) + F.lr * dhHot('lr', 0) + F.pr2 * dhHot('pr', 0)) / (cPR1.dh - dhHot('pr', 0));
    F.pr = F.pr1 + F.pr2;
    for (const k of ['sr', 'lr', 'pr1', 'pr2']) if (!(F[k] > 0)) warn.push('Tidak ada laju refrigeran positif yang memenuhi neraca energi ' + k.toUpperCase());

    // compressors
    const comp = {};
    const c = (key, z, T1, P1, P2, flow) => { const r = Th.compress(z, T1, P1 * 1e5, P2 * 1e5, p.eta); return { W: flow * r.w, T1, P1, P2, T2: r.out.T, flow, in: r.in, out: r.out }; };
    comp.pr1 = c('pr', zPR, cPR2.Tout, p.pr.Pl, p.pr.Pm, F.pr2); // LP stage
    const hmix = (F.pr2 * comp.pr1.out.H + F.pr1 * cPR1.out.H) / F.pr;
    const mixS = Th.flashPH(zPR, p.pr.Pm * 1e5, hmix);
    comp.pr2 = c('pr', zPR, mixS.T, p.pr.Pm, PhPR, F.pr);
    comp.lr = c('lr', zLR, cLR.Tout, p.lr.Pl, p.lr.Ph, F.lr);
    comp.sr1 = c('sr', zSR, cSR.Tout, p.sr.Pl, p.sr.Pm, F.sr);
    comp.sr2 = c('sr', zSR, sw, p.sr.Pm - p.dPsw, p.sr.Ph, F.sr);
    const Wcomp = Object.values(comp).reduce((s, x) => s + x.W, 0);

    // SW cooler duties (W): from compressor outlet to Tsw
    const swDuty = {
      pr: F.pr * (comp.pr2.out.H - Th.stateTP(zPR, sw, (PhPR - p.dPsw) * 1e5).H),
      lr: F.lr * (comp.lr.out.H - Th.stateTP(zLR, sw, (p.lr.Ph - p.dPsw) * 1e5).H),
      srIC: F.sr * (comp.sr1.out.H - Th.stateTP(zSR, sw, (p.sr.Pm - p.dPsw) * 1e5).H),
      srAC: F.sr * (comp.sr2.out.H - Th.stateTP(zSR, sw, (p.sr.Ph - p.dPsw) * 1e5).H)
    };

    // exchanger cooling curves and minimum approach
    const HX = [
      { id: 'PCHX1', k: 0, hot: [['ng', ng.F], ['pr', F.pr], ['lr', F.lr], ['sr', F.sr]], cold: cPR1, Fc: F.pr1 },
      { id: 'PCHX2', k: 1, hot: [['ng', ng.F], ['pr', F.pr2], ['lr', F.lr], ['sr', F.sr]], cold: cPR2, Fc: F.pr2 },
      { id: 'LCHX', k: 2, hot: [['ng', ng.F], ['lr', F.lr], ['sr', F.sr]], cold: cLR, Fc: F.lr },
      { id: 'SCHX', k: 3, hot: [['ng', ng.F], ['sr', F.sr]], cold: cSR, Fc: F.sr }
    ];
    function exch(id, hot, Tlo, cs, Fc) {
      const Thi = Math.max(...hot.map(s => s.Thi));
      const hc = curve(hot, Tlo, Thi);
      // cold curve: from valve outlet (Tv) to Tout, pressure from Pv to Pl
      const Tv = cs.vout.T, To = cs.Tout;
      const cc = [];
      const N = 24; const Hv = cs.vout.H;
      for (let k = 0; k <= N; k++) {
        const T = Tv + (To - Tv) * k / N;
        const P = cs.Pv + (cs.out.P - cs.Pv) * k / N;
        let H = k === 0 ? Hv : Th.stateTP(cs.z, T, P).H;
        cc.push([T, Fc * (H - Hv)]);
      }
      // make monotone (numerical noise near phase boundaries)
      for (let k = 1; k < cc.length; k++) if (cc[k][1] < cc[k - 1][1]) cc[k][1] = cc[k - 1][1];
      for (let k = 1; k < hc.length; k++) if (hc[k][1] < hc[k - 1][1]) hc[k][1] = hc[k - 1][1];
      const Qh = hc[hc.length - 1][1], Qc = cc[cc.length - 1][1];
      let dTmin = Infinity, Qpinch = 0;
      const M = 60;
      for (let k = 0; k <= M; k++) {
        const Q = Math.min(Qh, Qc) * k / M;
        const d = interpT(hc, Q) - interpT(cc, Q);
        if (d < dTmin) { dTmin = d; Qpinch = Q; }
      }
      return { id, hot: hc, cold: cc, Qhot: Qh, Qcold: Qc, dTmin, Qpinch, superheat: cs.Tout - cs.Tdew, Tdew: cs.Tdew, Tout: cs.Tout, Tvalve: cs.vout.T, vfValve: cs.vout.beta, Fc };
    }
    const hotSpec = (key, Fl, k) => key === 'ng'
      ? { z: ng.z, F: Fl, Tlo: Tng[k + 1], Thi: Tng[k], Pa: Png(k + 1), Pb: Png(k) }
      : { z: zz[key], F: Fl, Tlo: Tng[k + 1], Thi: Tb(k), Pa: hp(key, k + 1), Pb: hp(key, k) };
    const hxOut = HX.map(h => exch(h.id, h.hot.map(([key, Fl]) => hotSpec(key, Fl, h.k)), Tng[h.k + 1], h.cold, h.Fc));

    // Hammerfest layout: precooling is two plate-fin exchangers, one for NG and one for LR + SR (+ PR liquid),
    // each with PR boiling at MP and at LP. Same outlet temperatures, so the PR flow splits by duty.
    const pcSplit = [];
    [[0, cPR1, F.pr1, F.pr, 'MP'], [1, cPR2, F.pr2, F.pr2, 'LP']].forEach(([k, cs, Ftot, Fprhot, lev]) => {
      const dQ = (key, Fl) => Fl * (key === 'ng' ? dhNG(k) : dhHot(key, k));
      const Qng = dQ('ng', ng.F), Qref = dQ('lr', F.lr) + dQ('sr', F.sr) + dQ('pr', Fprhot);
      const Fng = Ftot * Qng / (Qng + Qref);
      pcSplit.push(Object.assign(exch('NGPC-' + lev, [hotSpec('ng', ng.F, k)], Tng[k + 1], cs, Fng), { level: lev, unit: 'NG precooler', Q: Qng }));
      pcSplit.push(Object.assign(exch('RPC-' + lev, [hotSpec('lr', F.lr, k), hotSpec('sr', F.sr, k), hotSpec('pr', Fprhot, k)], Tng[k + 1], cs, Ftot - Fng), { level: lev, unit: 'Refrigerant precooler', Q: Qref }));
    });

    // product side (real-plant option): LNG expander then end flash at Pflash
    let lng = { F: ng.F, z: ng.z, T: Tng[4], P: Png(4), W: 0, flashFrac: 0 };
    if (p.product === 'schx') { /* product is the subcooled liquid leaving the subcooling SWHE */ }
    else if (p.lngExpander) {
      const e = Th.expand(ng.z, Tng[4], Png(4), p.Pflash * 1e5, p.etaExp);
      lng = { F: ng.F * (1 - e.out.beta), z: e.out.x, T: e.out.T, P: p.Pflash * 1e5, W: ng.F * e.w, flashFrac: e.out.beta, gas: e.out.y };
    } else {
      const v = Th.flashPH(ng.z, p.Pflash * 1e5, ngS[4].H);
      lng = { F: ng.F * (1 - v.beta), z: v.x, T: v.T, P: p.Pflash * 1e5, W: 0, flashFrac: v.beta, gas: v.y };
    }
    const Wexp = lng.W + (p.srExpander ? F.sr * cSR.expW : 0);

    // named stream states for the P&ID (T in K, P in Pa)
    const st = (o) => ({ T: o.T, P: o.P, phase: o.phase, beta: o.beta });
    const pts = {
      feed: st(ngS[0]), ng1: st(ngS[1]), ng2: st(ngS[2]), ng3: st(ngS[3]), ng4: st(ngS[4]),
      lng: { T: lng.T, P: lng.P, phase: 'L', beta: 0 },
      prLiq: st(hs('pr', 0)), prSub1: st(hs('pr', 1)), prSub2: st(hs('pr', 2)),
      prMPv: st(cPR1.out), prLPv: st(cPR2.out), prJT1: st(cPR1.vout), prJT2: st(cPR2.vout),
      prLPdis: st(comp.pr1.out), prMix: st(mixS), prDis: st(comp.pr2.out),
      lrSW: st(hs('lr', 0)), lr1: st(hs('lr', 1)), lr2: st(hs('lr', 2)), lr3: st(hs('lr', 3)), lrJT: st(cLR.vout), lrRet: st(cLR.out), lrDis: st(comp.lr.out),
      srSW: st(hs('sr', 0)), sr1: st(hs('sr', 1)), sr2: st(hs('sr', 2)), sr3: st(hs('sr', 3)), sr4: st(hs('sr', 4)), srJT: st(cSR.vout), srRet: st(cSR.out),
      srDis1: st(comp.sr1.out), srIC: st(comp.sr2.in), srDis2: st(comp.sr2.out)
    };

    return {
      p, warn, F, comp, pts, Wcomp, Wexp, swDuty, hx: hxOut, pc: pcSplit, ng: ngS, PhPR,
      z: zz, cold: { pr1: cPR1, pr2: cPR2, lr: cLR, sr: cSR }, lng,
      ok: warn.length === 0 && hxOut.every(h => h.dTmin > 0)
    };
  }

  /* Economics: compressors run on electricity from on-site gas-turbine generators
     burning the plant's own gas; mainland grid power set to zero for now. */
  const ECON = {
    pGas: 9.0,        // USD/MMBtu (project assumption)
    mmbtuPerMWh: 3.412142, // 1 MWh = 3.412142 MMBtu
    etaGT: 0.40,      // LM6000-class simple-cycle efficiency, LHV (GE data: 39-41 %)
    hhvLhv: 1.109,    // natural gas HHV/LHV (54.0/48.7 MJ/kg, Engineering ToolBox)
    efCO2: 53.06,     // kg CO2 per MMBtu HHV (US EPA emission factors hub)
    pCO2eur: 86.69,   // EUR/t, EU ETS Dec-26 EUA, Platts assessment 6 Nov 2026
    usdPerEur: 1.10,  // mid-Nov 2026
    etaDrive: 1.0,    // motor + drive efficiency (1 = losses not included)
    etaGen: 1.0,      // expander generator efficiency
    Pgrid: 0          // mainland power, MW (zero in the base case)
  };
  function econ(r, e) {
    e = Object.assign({}, ECON, e || {});
    const Wshaft = r.Wcomp / 1e6; // MW
    const Wrec = r.Wexp / 1e6 * e.etaGen;
    const Wel = Math.max(0, Wshaft / e.etaDrive - Wrec - e.Pgrid);
    const QfuelLHV = Wel / e.etaGT; // MW thermal
    const QfuelHHV = QfuelLHV * e.hhvLhv;
    const mmbtuH = QfuelHHV * e.mmbtuPerMWh; // MMBtu/h
    const costFuel = mmbtuH * e.pGas; // USD/h
    const co2 = mmbtuH * e.efCO2 / 1000; // t/h
    const costCO2 = co2 * e.pCO2eur * e.usdPerEur; // USD/h
    // LNG product energy (HHV), MMBtu/h
    const lngMMBtu = r.lng.F * Th.hhvMolar(r.lng.z) / 1e6 * 3600 / 1055.056;
    const revenue = lngMMBtu * e.pGas;
    return { Wshaft, Wrec, Wel, QfuelLHV, QfuelHHV, mmbtuH, costFuel, co2, costCO2, lngMMBtu, revenue, J: costFuel + costCO2 - revenue, e };
  }

  root.MFC = { NOMINAL, BASE, run, econ, ECON, bubbleP, clone, K };
  if (typeof module !== 'undefined') module.exports = root.MFC;
})(typeof window !== 'undefined' ? window : globalThis);
