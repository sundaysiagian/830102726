// SRK vs Peng-Robinson: property values from src/thermo.js for tools/eos_compare.py (stdin JSON -> stdout JSON)
const path = require('path');
require(path.join(__dirname, '../src/thermo.js'));
const Th = globalThis.Thermo;
const M = require(path.join(__dirname, '../src/model.js'));
const q = JSON.parse(require('fs').readFileSync(0, 'utf8'));
const out = {};
for (const eos of ['SRK', 'PR']) {
  Th.setEOS(eos);
  const o = out[eos] = { pure: [], dh: [], dew: [], bub: [], rho: [] };
  for (const [i, T, Pref] of q.pure) {           // pure saturation: fugacity equality by bisection on ln P
    const x = [0, 0, 0, 0]; x[i] = 1;
    let lo = Math.log(0.3 * Pref), hi = Math.log(Math.min(1.5 * Pref, Th.Pc[i] * 0.999)), ok = false; // bracket around the reference pressure
    const f = lnP => { const P = Math.exp(lnP), L = Th.props(x, T, P, 'L'), V = Th.props(x, T, P, 'V'); return { d: L.lnphi[i] - V.lnphi[i], L, V, P }; };
    let r;
    // below Psat the liquid fugacity is the larger one (d > 0): move up
    for (let k = 0; k < 200; k++) { const mid = (lo + hi) / 2; r = f(mid); if (Math.abs(r.L.Z - r.V.Z) < 1e-9) { hi = mid; continue; } if (r.d > 0) lo = mid; else hi = mid; ok = true; }
    const MWk = Th.MW[i] / 1000;
    o.pure.push({ i, T, Psat: r.P, rhoL: MWk / r.L.v, dHvap: (r.V.Hdep - r.L.Hdep) });
  }
  for (const [z, T1, P1, T2, P2] of q.dh) o.dh.push(Th.stateTP(z, T1, P1).H - Th.stateTP(z, T2, P2).H);
  for (const [z, P] of q.dew) o.dew.push(Th.satT(z, P, 'dew'));
  for (const [z, P] of q.bub) o.bub.push(Th.satT(z, P, 'bub'));
  for (const [z, T, P] of q.rho) { const p = Th.props(Th.norm(z), T, P, 'L'); o.rho.push(Th.molarMass(z) / 1000 / p.v); }
  const r = M.run(M.clone(M.BASE));
  o.plant = { W: r.Wcomp / 1e6, F: r.F, dTmin: Object.fromEntries(r.hx.map(h => [h.id, h.dTmin])), ok: r.ok,
    Wc: Object.fromEntries(Object.entries(r.comp).map(([k, c]) => [k, c.W / 1e6])), Tdew: Object.fromEntries(Object.entries(r.cold).map(([k, c]) => [k, c.Tdew])) };
}
Th.setEOS('SRK');
process.stdout.write(JSON.stringify(out));
