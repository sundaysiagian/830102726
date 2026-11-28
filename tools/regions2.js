require('./src/thermo.js'); const M = require('./src/model.js'); const fs = require('fs');
const margin = 0.1;
const solve = (t, pm) => { try { return M.run(Object.assign(M.clone(M.BASE), { condensePR: true, Tsw: t, ng: Object.assign({}, M.NOMINAL.ng, { T: t }), pr: Object.assign({}, M.NOMINAL.pr, { Pm: pm }) })); } catch (e) { return null; } };
function opt(t) { let a = 4.5, b = 9.0; for (let k = 0; k < 26; k++) { const m = (a + b) / 2; const r = solve(t, m); if (r && r.hx[0].dTmin >= margin) a = m; else b = m; } const r = solve(t, a); return { pm: a, W: r.Wcomp / 1e6, end: r.hx[0].Qpinch / r.hx[0].Qhot > 0.5 ? 'warm' : 'cold', r }; }
// bisection on which end pinches, between 7 and 11 C
let lo = 7, hi = 11, nopt = 0; const trace = [];
for (let k = 0; k < 8; k++) { const m = (lo + hi) / 2; const o = opt(m); nopt++; trace.push([+m.toFixed(4), o.end]); if (o.end === 'warm') lo = m; else hi = m; }
console.log('switch between', lo, hi, 'optimisations', nopt, JSON.stringify(trace));
const R = JSON.parse(fs.readFileSync('regions.json'));
R.switchT = +((lo + hi) / 2).toFixed(2); R.switchSolves = nopt; R.switchTrace = trace;
const o11 = opt(11); R.Wnom = +o11.W.toFixed(5);
for (const t of [4, 7, 11]) { const o = opt(t); console.log('T', t, 'pm', o.pm.toFixed(3), 'W', o.W.toFixed(3), o.end, 'feedmax@cap100', (100 * R.Wnom / o.W).toFixed(1)); }
// which end pinches: check warm/cold meaning by printing PCHX1 profile ends at t=4 and 16
for (const t of [4, 16]) { const o = opt(t); const h = o.r.hx[0]; console.log(t, 'Qpinch/Qhot', (h.Qpinch / h.Qhot).toFixed(3), 'keys', Object.keys(h).join(',')); }
fs.writeFileSync('regions.json', JSON.stringify(R));
