require('./src/thermo.js'); const M=require('./src/model.js'); const fs=require('fs');
const out={T3:[],cost:[],hot:[],cold:[],dT:[]};
for(let t=-78;t<=-73.0001;t+=0.125){ const T3=+t.toFixed(3);
  const r=M.run(Object.assign(M.clone(M.BASE),{Tng:[-17.3,-51.5,T3,-155]})); const e=M.econ(r); const h=r.hx[3];
  out.T3.push(T3); out.cost.push(+(e.costFuel+e.costCO2).toFixed(3)); out.dT.push(+h.dTmin.toFixed(4));
  out.hot.push(h.hot.map(([T,Q])=>[+(T-273.15).toFixed(3),+(Q/1e6).toFixed(5)])); out.cold.push(h.cold.map(([T,Q])=>[+(T-273.15).toFixed(3),+(Q/1e6).toFixed(5)])); }
fs.writeFileSync('audit_grid.json',JSON.stringify(out)); console.log(out.T3.length, out.dT.slice(0,5), out.dT.slice(-3));
