require(require('path').join(__dirname,'../../../src/thermo.js')); const Th=globalThis.Thermo;
const Z={ng:[0.0275,0.888,0.057,0.0275], pr:[0,0,0.377,0.623], lr:[0,0.045,0.86,0.095], sr:[0.062,0.506,0.432,0]};
const pts=[]; 
for (const [k,z] of Object.entries(Z)) for (const T of [120,150,180,200,220,240,260,284,320,350]) for (const P of [2e5,6.45e5,15e5,20e5,55e5,60e5]) {
  const s=Th.stateTP(z,T,P); const f=Th.flashTP(z,T,P); pts.push({k,z,T,P,H:s.H,S:s.S,phase:s.phase,beta:s.beta,x:f.x,y:f.y,fphase:f.phase});
}
console.log(JSON.stringify(pts));
