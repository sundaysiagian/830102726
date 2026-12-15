from feedcool import *
from math import log
def cooler(F=feed,feedT=30.,water=6.,X=z,N=384):
    t=np.linspace(12.,feedT,N+1)
    h=np.array([H(X,62.,a+C) for a in t])
    q=(h-h[0])*F/1000
    def UA(w):
        gap=t-water-250*q/w
        if min(gap)<=0.:return float('inf')
        return sum(dq*log(b/a)/(b-a) if abs(b-a)>1e-10 else dq/a for dq,a,b in zip(np.diff(q),gap,gap[1:]))
    wmin=max(100.,250*q[-1]/10.,250*q[-1]/(feedT-water-2.))
    ok=UA(1200.)<=U and wmin<=1200. and 12.-water>=2.
    if ok:
        w=wmin if UA(wmin)<=U else brentq(lambda w:UA(w)-U,wmin,1200.,xtol=1.e-8)
        return dict(feasible=True,water_kg_s=w,UA_MW_K=UA(w),fraction=UA(w)/U,at_max=UA(1200.),out_C=water+250*q[-1]/w)
    return dict(feasible=False,at_max=UA(1200.))

def supply(m,ti,sw,x):
    c=cooler(m,ti,sw,x)
    old=opt(m,ti,sw,x)
    c['end_LMTD_water_kg_s']=old.get('water_kg_s')
    if c['feasible']:
        c['operation_C']=[12.,c['out_C']]
    return c
