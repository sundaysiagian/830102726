"""Soak test: 2 h simulated at dt 0.1 s, open loop, random commands and disturbances every 5 min inside their
ranges, a stuck SR valve and extra sensor noise in alternating 10 min blocks. Prints non-finite output count and
the robustness counters.    python3 -I model/emulator/soak.py"""
import sys, math, time, json; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parent))
import emu as E, numpy as np
rng=np.random.default_rng(7)
em=E.Emulator(dt=0.1); u0=dict(em.u); u=dict(u0); d=dict(em.d)
t0=time.time(); bad=0; ymin={}; ymax={}
for i in range(72000):
    t=i*0.1
    if i%3000==0:   # every 5 min new random commands and disturbances inside their ranges
        for k in ('v.pr1','v.pr2','v.lr','v.sr'): u[k]=float(rng.uniform(40,60))
        for k in ('W.PR1','W.PR2','W.LR','W.SR1','W.SR2'): u[k]=u0[k]*float(rng.uniform(0.9,1.1))
        for i2,k in enumerate(('sp.pc1','sp.pc2','sp.pc3')): u[k]=u0[k]*float(rng.uniform(0.95,1.05))
        u['ff.FF-1']=float(rng.uniform(0,100))
        d={'Tsea':float(rng.uniform(3,9)),'feed':float(rng.uniform(0.9,1.1)),'Tfeed':float(rng.uniform(7,17)),'N2shift':float(rng.uniform(-0.01,0.01))}
    f={'sh4':{'noise':0.3}} if (i//6000)%2 else {'stuck.v.sr':True}
    y=em.step(u,d,f)
    if not all(math.isfinite(v) for v in y.values()): bad+=1
    for k in ('T_LNG','sh1','sh4','pr.Ph','sr.Pl'):
        ymin[k]=min(ymin.get(k,1e9),em.y_true[k]); ymax[k]=max(ymax.get(k,-1e9),em.y_true[k])
print(json.dumps(dict(sim_h=2, wall_s=round(time.time()-t0,1), nonfinite_outputs=bad, flags=em.flags, fallback=em.use_fallback,
  ranges={k:[round(ymin[k],2),round(ymax[k],2)] for k in ymin})))
