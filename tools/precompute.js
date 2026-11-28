// Precompute optimisation slices (contour maps) and multi-start local searches for the HTML.
require('./src/thermo.js');
const M = require('./src/model.js');
const fs = require('fs');
const N = Object.assign({}, M.NOMINAL, M.BASE);
const K = 273.15;

const slices = {
  A: {
    title: 'NG temperature after PCHX2 vs after LCHX',
    xlab: 'T NG after PCHX2 (°C)', ylab: 'T NG after LCHX (°C)',
    xs: lin(-60, -40, 21), ys: lin(-86, -64, 23), nom: [-51.5, -74.9], js: [-51.5, -77.1],
    set: (x, y) => ({ Tng: [-17.3, x, y, -155] })
  },
  B: {
    title: 'LR composition: methane vs propane (ethane balances), bounds ±0.1 around nominal',
    xlab: 'LR methane mole fraction', ylab: 'LR propane mole fraction',
    xs: lin(0.0, 0.145, 16), ys: lin(0.0, 0.195, 21), nom: [0.045, 0.095], js: [0.0402, 0.1302],
    set: (x, y) => ({ lr: Object.assign({}, N.lr, { z: [0, x, 1 - x - y, y] }) })
  },
  C: {
    title: 'PR composition vs PR medium pressure',
    xlab: 'PR ethane mole fraction', ylab: 'PR medium pressure Pm (bar)',
    xs: lin(0.277, 0.477, 21), ys: lin(4.5, 9.5, 21), nom: [0.377, 6.45], js: [0.377, 6.45],
    set: (x, y) => ({ pr: Object.assign({}, N.pr, { z: [0, 0, x, 1 - x], Pm: y }) })
  }
};
function lin(a, b, n) { return Array.from({ length: n }, (_, i) => +(a + (b - a) * i / (n - 1)).toFixed(5)); }

function evalPt(over) {
  try {
    const r = M.run(Object.assign({}, M.BASE, over));
    const e = M.econ(r);
    const F = r.F;
    const okF = ['sr', 'lr', 'pr1', 'pr2'].every(k => F[k] > 0 && isFinite(F[k]));
    return { W: r.Wcomp / 1e6, J: e.J, cost: e.costFuel + e.costCO2, dT: r.hx.map(h => +h.dTmin.toFixed(3)), okF };
  } catch (err) { return { W: NaN, J: NaN, cost: NaN, dT: [NaN, NaN, NaN, NaN], okF: false }; }
}

const out = {};
const t0 = Date.now();
for (const [key, s] of Object.entries(slices)) {
  const grid = [];
  for (const y of s.ys) {
    const row = [];
    for (const x of s.xs) { const v = evalPt(s.set(x, y)); row.push([+v.cost.toFixed(2), +v.W.toFixed(5), v.dT, v.okF ? 1 : 0]); }
    grid.push(row);
  }
  // multi-start Nelder-Mead with exterior penalty on approach temperature (dTmin >= dTlim)
  const dTlim = 0.5;
  const xr = [s.xs[0], s.xs[s.xs.length - 1]], yr = [s.ys[0], s.ys[s.ys.length - 1]];
  const sx = xr[1] - xr[0], sy = yr[1] - yr[0];
  const f = (u) => {
    const x = xr[0] + u[0] * sx, y = yr[0] + u[1] * sy;
    if (u[0] < 0 || u[0] > 1 || u[1] < 0 || u[1] > 1) return 1e9;
    const v = evalPt(s.set(x, y));
    if (!v.okF || !isFinite(v.cost)) return 1e9;
    const viol = v.dT.reduce((a, d) => a + Math.max(0, dTlim - d) ** 2, 0);
    return v.cost + 2000 * viol;
  };
  const starts = [[0.15, 0.15], [0.85, 0.15], [0.15, 0.85], [0.85, 0.85], [0.5, 0.5], [0.3, 0.7]];
  const paths = starts.map(st => nelder(f, st, 0.12, 45).map(u => [+(xr[0] + u[0] * sx).toFixed(5), +(yr[0] + u[1] * sy).toFixed(5)]));
  out[key] = { title: s.title, xlab: s.xlab, ylab: s.ylab, xs: s.xs, ys: s.ys, nom: s.nom, js: s.js, grid, paths, dTlim };
  console.log(key, 'done', ((Date.now() - t0) / 1000).toFixed(1), 's');
}
fs.writeFileSync('contours.json', JSON.stringify(out));

function nelder(f, x0, step, maxIt) {
  let simplex = [x0, [x0[0] + step, x0[1]], [x0[0], x0[1] + step]].map(x => ({ x, f: f(x) }));
  const path = [x0.slice()];
  for (let it = 0; it < maxIt; it++) {
    simplex.sort((a, b) => a.f - b.f);
    path.push(simplex[0].x.slice());
    const c = [(simplex[0].x[0] + simplex[1].x[0]) / 2, (simplex[0].x[1] + simplex[1].x[1]) / 2];
    const w = simplex[2];
    const refl = [c[0] + (c[0] - w.x[0]), c[1] + (c[1] - w.x[1])]; const fr = f(refl);
    if (fr < simplex[0].f) {
      const exp = [c[0] + 2 * (c[0] - w.x[0]), c[1] + 2 * (c[1] - w.x[1])]; const fe = f(exp);
      simplex[2] = fe < fr ? { x: exp, f: fe } : { x: refl, f: fr };
    } else if (fr < simplex[1].f) simplex[2] = { x: refl, f: fr };
    else {
      const con = [c[0] + 0.5 * (w.x[0] - c[0]), c[1] + 0.5 * (w.x[1] - c[1])]; const fc = f(con);
      if (fc < w.f) simplex[2] = { x: con, f: fc };
      else { const b = simplex[0].x; simplex = simplex.map((s, i) => i === 0 ? s : (x => ({ x, f: f(x) }))([b[0] + 0.5 * (s.x[0] - b[0]), b[1] + 0.5 * (s.x[1] - b[1])])); }
    }
    const spread = Math.hypot(simplex[2].x[0] - simplex[0].x[0], simplex[2].x[1] - simplex[0].x[1]);
    if (spread < 2e-3) break;
  }
  simplex.sort((a, b) => a.f - b.f); path.push(simplex[0].x.slice());
  return path;
}
