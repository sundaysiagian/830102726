// Active-constraint data for the Method page: optimal PR medium pressure Pm*(Tsw), power W*(Tsw) and which end of PCHX1 pinches.
require('./src/thermo.js'); const M = require('./src/model.js'); const fs = require('fs');
const margin = 0.1;
function solve(t, pm) {
  try { const r = M.run(Object.assign(M.clone(M.BASE), { condensePR: true, Tsw: t, ng: Object.assign({}, M.NOMINAL.ng, { T: t }), pr: Object.assign({}, M.NOMINAL.pr, { Pm: pm }) })); return r; } catch (e) { return null; }
}
const out = { margin, rows: [] };
for (let t = 2; t <= 18.0001; t += 0.5) {
  let a = 4.5, b = 9.0; // dT1 decreases with Pm
  const ra = solve(t, a); if (!ra || ra.hx[0].dTmin < margin) { out.rows.push({ t, fail: true }); continue; }
  const rb = solve(t, b); let r = rb;
  if (rb && rb.hx[0].dTmin >= margin) { a = b; r = rb; }
  else { for (let k = 0; k < 26; k++) { const m = (a + b) / 2; const rm = solve(t, m); if (rm && rm.hx[0].dTmin >= margin) a = m; else b = m; } r = solve(t, a); }
  const h = r.hx[0];
  out.rows.push({ t: +t.toFixed(2), pm: +a.toFixed(4), W: +(r.Wcomp / 1e6).toFixed(5), dT1: +h.dTmin.toFixed(3), qp: +(h.Qpinch / h.Qhot).toFixed(4), dT: r.hx.map(x => +x.dTmin.toFixed(3)), at: r.hx.map(x => x.at !== undefined ? x.at : null) });
}
fs.writeFileSync('regions.json', JSON.stringify(out));
out.rows.forEach(r => console.log(JSON.stringify(r)));
