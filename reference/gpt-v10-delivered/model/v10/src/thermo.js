/* SRK equation of state engine for N2/C1/C2/C3 mixtures.
   Used for: phase envelopes, PT/PH/PS flashes, JT valves, compressors, HX cooling curves.
   Same EoS family as Jensen & Skogestad (2006) MFC model (SRK).
   Critical constants: CoolProp 8.1 reference fluids. Ideal-gas Cp: 4th-order fit to CoolProp cp0 (70-520 K). */
(function (root) {
  const R = 8.314462618; // J/mol/K
  const COMP = ['N2', 'C1', 'C2', 'C3'];
  const NAME = { N2: 'Nitrogen', C1: 'Methane', C2: 'Ethane', C3: 'Propane' };
  const Tc = [126.192, 190.564, 305.322, 369.89];
  const Pc = [33.958e5, 45.992e5, 48.722e5, 42.512e5];
  const w = [0.0372, 0.01142, 0.099, 0.1521];
  const MW = [28.0134, 16.0428, 30.069, 44.0956]; // g/mol
  const HHV = [0, 890.6e3, 1560.7e3, 2219.2e3]; // J/mol, standard enthalpy of combustion (NIST WebBook), liquid water
  const CP0 = [
    [3.493808, 1.254076e-4, -6.994369e-7, 1.089926e-9, 6.370622e-13],
    [3.932405, 2.441908e-3, -2.681012e-5, 1.042929e-7, -9.430338e-11],
    [3.803278, 4.02889e-3, 2.395079e-6, 6.702239e-8, -8.679936e-11],
    [2.893675, 2.486669e-2, -6.177873e-5, 2.127129e-7, -2.077503e-10]
  ];
  // binary interaction parameters (SRK), N2-hydrocarbon nonzero
  const KIJ = [
    [0, 0.0311, 0.0515, 0.0852],
    [0.0311, 0, 0, 0],
    [0.0515, 0, 0, 0],
    [0.0852, 0, 0, 0]
  ];
  const T0 = 298.15, P0 = 1e5;
  const n = 4;
  // Two-parameter cubic P = RT/(v - b) - a/((v + d1 b)(v + d2 b)). SRK (default, as Jensen & Skogestad) or
  // Peng-Robinson, selected with Thermo.setEOS('SRK' | 'PR'). Same critical constants and kij for both.
  const EOS = {
    SRK: { Oa: 0.42748, Ob: 0.08664, d1: 1, d2: 0, m: x => 0.480 + 1.574 * x - 0.176 * x * x },
    PR: { Oa: 0.45724, Ob: 0.07780, d1: 1 + Math.SQRT2, d2: 1 - Math.SQRT2, m: x => 0.37464 + 1.54226 * x - 0.26992 * x * x }
  };
  let E = EOS.SRK, eosName = 'SRK';
  let m, ac, bi;
  function setEOS(name) {
    E = EOS[name]; eosName = name;
    m = w.map(E.m);
    ac = Tc.map((t, i) => E.Oa * R * R * t * t / Pc[i]);
    bi = Tc.map((t, i) => E.Ob * R * t / Pc[i]);
  }
  setEOS('SRK');
  const lnterm = (Z, B) => Math.log((Z + E.d1 * B) / (Z + E.d2 * B)) / (E.d1 - E.d2); // SRK: ln(1 + B/Z)

  function norm(z) { const s = z.reduce((a, b) => a + b, 0); return z.map(x => x / s); }

  function pure(T) {
    const a = [], da = [];
    for (let i = 0; i < n; i++) {
      const sq = Math.sqrt(T / Tc[i]);
      const al = 1 + m[i] * (1 - sq);
      a.push(ac[i] * al * al);
      da.push(-ac[i] * m[i] * al / Math.sqrt(T * Tc[i]));
    }
    return { a, da };
  }

  function mix(x, T) {
    const { a, da } = pure(T);
    let am = 0, dam = 0, bm = 0;
    const sa = new Array(n).fill(0);
    for (let i = 0; i < n; i++) {
      bm += x[i] * bi[i];
      for (let j = 0; j < n; j++) {
        const aij = Math.sqrt(a[i] * a[j]) * (1 - KIJ[i][j]);
        am += x[i] * x[j] * aij;
        sa[i] += x[j] * aij;
        const daij = 0.5 * (1 - KIJ[i][j]) * (Math.sqrt(a[j] / a[i]) * da[i] + Math.sqrt(a[i] / a[j]) * da[j]);
        dam += x[i] * x[j] * daij;
      }
    }
    return { am, dam, bm, sa };
  }

  function cubicRoots(A, B) {
    // Z^3 + c2 Z^2 + c1 Z + c0 = 0 for the selected cubic (SRK: Z^3 - Z^2 + (A - B - B^2) Z - A B)
    const s = E.d1 + E.d2, p2 = E.d1 * E.d2;
    const c2 = (s - 1) * B - 1, c1 = A + p2 * B * B - s * B * (B + 1), c0 = -(A * B + p2 * B * B * (B + 1));
    const p = c1 - c2 * c2 / 3, q = 2 * c2 * c2 * c2 / 27 - c2 * c1 / 3 + c0;
    const disc = q * q / 4 + p * p * p / 27;
    let roots = [];
    if (disc > 0) {
      const u = Math.cbrt(-q / 2 + Math.sqrt(disc)), v = Math.cbrt(-q / 2 - Math.sqrt(disc));
      roots = [u + v - c2 / 3];
    } else {
      const r = Math.sqrt(-p * p * p / 27), phi = Math.acos(Math.max(-1, Math.min(1, -q / (2 * r))));
      const t = 2 * Math.cbrt(r);
      roots = [t * Math.cos(phi / 3), t * Math.cos((phi + 2 * Math.PI) / 3), t * Math.cos((phi + 4 * Math.PI) / 3)].map(z => z - c2 / 3);
    }
    return roots.filter(z => z > B).sort((a, b) => a - b);
  }

  // phase: 'L' smallest root, 'V' largest root; Gibbs-minimum choice when ambiguous
  function props(x, T, P, phase) {
    const mm = mix(x, T);
    const A = mm.am * P / (R * R * T * T), B = mm.bm * P / (R * T);
    const roots = cubicRoots(A, B);
    let Z;
    if (roots.length === 1) Z = roots[0];
    else if (phase === 'L') Z = roots[0];
    else if (phase === 'V') Z = roots[roots.length - 1];
    else {
      const g = z => z - 1 - Math.log(z - B) - A / B * lnterm(z, B);
      Z = g(roots[0]) < g(roots[roots.length - 1]) ? roots[0] : roots[roots.length - 1];
    }
    const lnphi = [];
    for (let i = 0; i < n; i++) {
      lnphi.push(bi[i] / mm.bm * (Z - 1) - Math.log(Z - B) - A / B * (2 * mm.sa[i] / mm.am - bi[i] / mm.bm) * lnterm(Z, B));
    }
    const Hdep = R * T * (Z - 1) + (T * mm.dam - mm.am) / mm.bm * lnterm(Z, B);
    const Sdep = R * Math.log(Z - B) + mm.dam / mm.bm * lnterm(Z, B);
    return { Z, lnphi, Hdep, Sdep, v: Z * R * T / P };
  }

  function hig(x, T) { // J/mol relative to 298.15 K
    let h = 0;
    for (let i = 0; i < n; i++) {
      const c = CP0[i];
      const F = t => c[0] * t + c[1] * t * t / 2 + c[2] * t ** 3 / 3 + c[3] * t ** 4 / 4 + c[4] * t ** 5 / 5;
      h += x[i] * R * (F(T) - F(T0));
    }
    return h;
  }
  function sig(x, T, P) {
    let s = 0;
    for (let i = 0; i < n; i++) {
      const c = CP0[i];
      const F = t => c[0] * Math.log(t) + c[1] * t + c[2] * t * t / 2 + c[3] * t ** 3 / 3 + c[4] * t ** 4 / 4;
      s += x[i] * R * (F(T) - F(T0));
      if (x[i] > 1e-12) s -= R * x[i] * Math.log(x[i]);
    }
    return s - R * Math.log(P / P0);
  }

  function wilsonK(T, P) { return Tc.map((t, i) => Pc[i] / P * Math.exp(5.373 * (1 + w[i]) * (1 - t / T))); }

  function rr(z, K) {
    // Rachford-Rice; returns beta (vapour fraction) possibly outside [0,1]
    const f = b => z.reduce((s, zi, i) => s + zi * (K[i] - 1) / (1 + b * (K[i] - 1)), 0);
    const kmax = Math.max(...K), kmin = Math.min(...K);
    let lo = 1 / (1 - kmax) + 1e-12, hi = 1 / (1 - kmin) - 1e-12;
    if (kmax < 1) return -1; if (kmin > 1) return 2;
    for (let it = 0; it < 100; it++) { const mid = (lo + hi) / 2; if (f(mid) > 0) lo = mid; else hi = mid; }
    return (lo + hi) / 2;
  }

  // stability test (Michelsen tangent plane), returns true if feed is stable as single phase
  function stable(z, T, P) {
    const pz = props(z, T, P);
    const dz = z.map((zi, i) => zi > 0 ? Math.log(zi) + pz.lnphi[i] : -1e10);
    const K0 = wilsonK(T, P);
    for (const trial of ['V', 'L']) {
      let W = z.map((zi, i) => trial === 'V' ? zi * K0[i] : zi / K0[i]);
      let trivial = false, tpd = 0;
      for (let it = 0; it < 200; it++) {
        const sW = W.reduce((a, b) => a + b, 0);
        const y = W.map(x => x / sW);
        const py = props(y, T, P, trial);
        const Wn = z.map((zi, i) => zi > 0 ? Math.exp(dz[i] - py.lnphi[i]) : 0);
        let d = 0; for (let i = 0; i < n; i++) d += (Math.log(Wn[i] + 1e-300) - Math.log(W[i] + 1e-300)) ** 2;
        W = Wn;
        let r = 0; for (let i = 0; i < n; i++) r += (y[i] - z[i]) ** 2;
        if (r < 1e-10) { trivial = true; break; }
        if (d < 1e-14) break;
      }
      tpd = 1 - W.reduce((a, b) => a + b, 0);
      if (!trivial && tpd < -1e-8) return false;
    }
    return true;
  }

  // PT flash. returns {beta, x, y, phase:'V'|'L'|'2P'}
  function flashTP(zIn, T, P) {
    const z = norm(zIn);
    let K = wilsonK(T, P);
    let beta = rr(z, K);
    let x = z, y = z;
    if (beta <= 0 || beta >= 1) {
      if (stable(z, T, P)) {
        const p = props(z, T, P);
        // decide label from Z relative to pseudo-critical behaviour
        const Tpc = z.reduce((s, zi, i) => s + zi * Tc[i], 0);
        const ph = (p.Z > 0.3 || T > Tpc) ? 'V' : 'L';
        return { beta: ph === 'V' ? 1 : 0, x: z, y: z, phase: ph };
      }
      beta = 0.5;
      // re-seed K from stability direction: use Wilson both ways
    }
    for (let it = 0; it < 500; it++) {
      beta = rr(z, K);
      if (beta < 0) beta = 1e-9; if (beta > 1) beta = 1 - 1e-9;
      x = z.map((zi, i) => zi / (1 + beta * (K[i] - 1)));
      y = x.map((xi, i) => xi * K[i]);
      const sx = x.reduce((a, b) => a + b, 0), sy = y.reduce((a, b) => a + b, 0);
      x = x.map(v => v / sx); y = y.map(v => v / sy);
      const pl = props(x, T, P, 'L'), pv = props(y, T, P, 'V');
      const Kn = pl.lnphi.map((l, i) => Math.exp(l - pv.lnphi[i]));
      let d = 0; for (let i = 0; i < n; i++) d += (Kn[i] / K[i] - 1) ** 2;
      K = Kn;
      let tr = 0; for (let i = 0; i < n; i++) tr += Math.log(K[i]) ** 2;
      if (tr < 1e-8) { // trivial
        const p = props(z, T, P);
        return { beta: p.Z > 0.3 ? 1 : 0, x: z, y: z, phase: p.Z > 0.3 ? 'V' : 'L' };
      }
      if (d < 1e-13) break;
    }
    beta = rr(z, K);
    if (beta <= 0) return { beta: 0, x: z, y: z, phase: 'L' };
    if (beta >= 1) return { beta: 1, x: z, y: z, phase: 'V' };
    return { beta, x, y, phase: '2P' };
  }

  function stateTP(zIn, T, P) {
    const z = norm(zIn);
    const f = flashTP(z, T, P);
    let H, S;
    if (f.phase === '2P') {
      const pl = props(f.x, T, P, 'L'), pv = props(f.y, T, P, 'V');
      H = (1 - f.beta) * (hig(f.x, T) + pl.Hdep) + f.beta * (hig(f.y, T) + pv.Hdep);
      S = (1 - f.beta) * (sig(f.x, T, P) + pl.Sdep) + f.beta * (sig(f.y, T, P) + pv.Sdep);
    } else {
      const p = props(z, T, P, f.phase);
      H = hig(z, T) + p.Hdep; S = sig(z, T, P) + p.Sdep;
    }
    return { T, P, H, S, beta: f.beta, phase: f.phase, x: f.x, y: f.y, z };
  }

  // saturation temperature at P: type 'bub' (beta=0) or 'dew' (beta=1). Returns K or NaN.
  function satT(zIn, P, type) {
    const z = norm(zIn);
    // scan T for change in sign of g = (beta - target)
    const target = type === 'bub' ? 0 : 1;
    let Tlo = 60, Thi = 450;
    // coarse scan to bracket
    let prev = null, prevT = null, br = null;
    for (let T = Tlo; T <= Thi; T += 4) {
      const f = flashTP(z, T, P);
      const two = f.phase === '2P';
      const state = two ? 1 : 0; // inside envelope = 1
      if (prev !== null && state !== prev) {
        // bubble side: going up in T, entering 2P from L (for bub); dew side: leaving 2P into V
        if (type === 'bub' && prev === 0 && state === 1 && flashTP(z, prevT, P).phase === 'L') { br = [prevT, T]; break; }
        if (type === 'dew' && prev === 1 && state === 0) { br = [prevT, T]; }
      }
      prev = state; prevT = T;
    }
    if (!br) return NaN;
    let [a, b] = br;
    for (let it = 0; it < 40; it++) {
      const mid = (a + b) / 2, two = flashTP(z, mid, P).phase === '2P';
      if (type === 'bub') { if (two) b = mid; else a = mid; } else { if (two) a = mid; else b = mid; }
    }
    return (a + b) / 2;
  }

  function envelope(zIn, Pmin = 1e5, Pmax = 120e5, N = 40) {
    const z = norm(zIn), bub = [], dew = [];
    for (let k = 0; k <= N; k++) {
      const P = Pmin * Math.pow(Pmax / Pmin, k / N);
      const tb = satT(z, P, 'bub'), td = satT(z, P, 'dew');
      if (isFinite(tb)) bub.push([tb, P]);
      if (isFinite(td)) dew.push([td, P]);
    }
    return { bub, dew };
  }

  function flashPH(zIn, P, H, Tg) {
    const z = norm(zIn);
    let a = 60, b = 500;
    for (let it = 0; it < 60; it++) {
      const mid = (a + b) / 2; const s = stateTP(z, mid, P);
      if (s.H > H) b = mid; else a = mid;
      if (b - a < 1e-4) break;
    }
    return stateTP(z, (a + b) / 2, P);
  }
  function flashPS(zIn, P, S) {
    const z = norm(zIn);
    let a = 60, b = 700;
    for (let it = 0; it < 60; it++) {
      const mid = (a + b) / 2; const s = stateTP(z, mid, P);
      if (s.S > S) b = mid; else a = mid;
      if (b - a < 1e-4) break;
    }
    return stateTP(z, (a + b) / 2, P);
  }

  // compressor: isentropic efficiency eta. returns outlet state, specific work J/mol
  function compress(zIn, T1, P1, P2, eta) {
    const s1 = stateTP(zIn, T1, P1);
    const s2s = flashPS(zIn, P2, s1.S);
    const h2 = s1.H + (s2s.H - s1.H) / eta;
    const s2 = flashPH(zIn, P2, h2);
    return { in: s1, out: s2, w: h2 - s1.H, wIs: s2s.H - s1.H };
  }
  // liquid expander (turbine) with efficiency eta: recovers work
  function expand(zIn, T1, P1, P2, eta) {
    const s1 = stateTP(zIn, T1, P1);
    const s2s = flashPS(zIn, P2, s1.S);
    const h2 = s1.H - eta * (s1.H - s2s.H);
    return { in: s1, out: flashPH(zIn, P2, h2), w: s1.H - h2 };
  }
  function valve(zIn, T1, P1, P2) { const s1 = stateTP(zIn, T1, P1); return { in: s1, out: flashPH(zIn, P2, s1.H) }; }

  function molarMass(z) { return norm(z).reduce((s, zi, i) => s + zi * MW[i], 0); }
  function hhvMolar(z) { return norm(z).reduce((s, zi, i) => s + zi * HHV[i], 0); }

  root.Thermo = { setEOS, eos: () => eosName, R, COMP, NAME, Tc, Pc, w, MW, KIJ, norm, props, flashTP, stateTP, satT, envelope, flashPH, flashPS, compress, expand, valve, molarMass, hhvMolar, stable };
  if (typeof module !== 'undefined') module.exports = root.Thermo;
})(typeof window !== 'undefined' ? window : globalThis);
