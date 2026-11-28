require('./src/thermo.js'); const M=require('./src/model.js');
const fs=require('fs');
const Pms=[]; for(let p=4.5;p<=9.0001;p+=0.0625) Pms.push(+p.toFixed(4));
const Tsws=[]; for(let t=2;t<=18;t++) Tsws.push(t);
const out={Pms,Tsws,keys:['cost','W','dT1','dT2','dT3','dT4','fMP','wLP','TdisLP','TsucHP','PhPR','ok'],rows:[]};
for(const t of Tsws){ const row=[];
  for(const pm of Pms){ let v;
    try{ const r=M.run(Object.assign(M.clone(M.BASE),{condensePR:true,Tsw:t,ng:Object.assign({},M.NOMINAL.ng,{T:t}),pr:Object.assign({},M.NOMINAL.pr,{Pm:pm})})); const e=M.econ(r);
      v=[+(e.costFuel+e.costCO2).toFixed(3), +(r.Wcomp/1e6).toFixed(5), ...r.hx.map(h=>+h.dTmin.toFixed(3)), +(r.F.pr1/r.F.pr).toFixed(5), +(r.comp.pr1.W/(r.comp.pr1.W+r.comp.pr2.W)).toFixed(5), +(r.comp.pr1.T2-273.15).toFixed(3), +(r.comp.pr2.T1-273.15).toFixed(3), +r.PhPR.toFixed(3), r.warn.length?0:1];
    }catch(err){ v=null; }
    row.push(v);}
  out.rows.push(row);}
fs.writeFileSync('soc_grid.json',JSON.stringify(out)); console.log('done');
