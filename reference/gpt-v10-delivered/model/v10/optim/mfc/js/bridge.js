// Bridge from Python to the site model (src/thermo.js, src/model.js). Reads one JSON request on stdin.
// {cmd:'flash', pts:[[z,T,P],...]}  -> [{phase,beta,x,y,H,S}]
// {cmd:'run', params:{...}}         -> model run merged over BASE (states, flows, powers, exchangers)
const path = require('path');
require(path.join(__dirname, '../../../src/thermo.js'));
const Th = globalThis.Thermo;
const M = require(path.join(__dirname, '../../../src/model.js'));
function handle(q) {
  let out;
  if(q.cmd==='eos'){Th.setEOS(q.name);return Th.eos();}
  if(q.cmd==='volume')return q.pts.map(([z,t,p,ph])=>Th.props(z,t,p,ph).v);
  if(q.cmd==='expand')return q.pts.map(([z,t,p,p2,eta])=>Th.expand(z,t,p,p2,eta));
  if (q.cmd === 'flash') out = q.pts.map(([z, T, P]) => { const s = Th.stateTP(z, T, P); return { phase: s.phase, beta: s.beta, x: s.x, y: s.y, H: s.H, S: s.S }; });
  else if (q.cmd === 'ph') out = q.pts.map(([z, P, H]) => { const s = Th.flashPH(z, P, H); return { T: s.T, phase: s.phase, beta: s.beta, x: s.x, y: s.y, H: s.H }; });
  else if (q.cmd === 'dew') out = q.pts.map(([z, P]) => Th.satT(z, P, 'dew'));
  else if (q.cmd === 'bub') out = q.pts.map(([z, P]) => Th.satT(z, P, 'bub'));
  else if (q.cmd === 'compress') out = q.pts.map(([z, T1, P1, P2, eta]) => { const c = Th.compress(z, T1, P1, P2, eta); const s2s = Th.flashPS(z, P2, c.in.S); return { T2: c.out.T, T2s: s2s.T, w: c.w, h1: c.in.H }; });
  else if (q.cmd === 'run') {
    const r = M.run(Object.assign(M.clone(M.BASE), q.params || {}));
    out = { p: r.p, F: r.F, Wcomp: r.Wcomp, PhPR: r.PhPR, z: r.z, ok: r.ok, warn: r.warn,
      comp: Object.fromEntries(Object.entries(r.comp).map(([k, c]) => [k, { W: c.W, T1: c.T1, P1: c.P1, P2: c.P2, T2: c.T2, flow: c.flow }])),
      hx: r.hx.map(h => ({ id: h.id, dTmin: h.dTmin, Qhot: h.Qhot, Qcold: h.Qcold, Tdew: h.Tdew, Tout: h.Tout, Tvalve: h.Tvalve, vfValve: h.vfValve, Fc: h.Fc })),
      cold: Object.fromEntries(Object.entries(r.cold).map(([k, c]) => [k, { Tdew: c.Tdew, Tout: c.Tout, Tv: c.vout.T, Pv: c.Pv, vfv: c.vout.beta, Pin: c.Pin }])),
      split:r.pc.map(h=>({id:h.id,dTmin:h.dTmin,Q:h.Q,Fc:h.Fc})),pts: r.pts, ngT: r.ng.map(s => s.T), swDuty: r.swDuty };
  }
  return out;
}
if (process.argv[2] === '--server') {
  // one JSON request per line, one JSON answer per line
  const rl = require('readline').createInterface({ input: process.stdin });
  rl.on('line', l => { let o; try { o = handle(JSON.parse(l)); } catch (e) { o = { error: String(e) }; } process.stdout.write(JSON.stringify(o) + '\n'); });
} else {
  let buf = '';
  process.stdin.on('data', d => buf += d);
  process.stdin.on('end', () => process.stdout.write(JSON.stringify(handle(JSON.parse(buf)))));
}

