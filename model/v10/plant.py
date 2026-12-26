"""Equation-oriented extension of optim/mfc. All pressure units bar(a)."""
from basis import *
import casadi as ca
MOTOR=.97
RATED=np.array([65.,32.,65.])
# Motor ratings (Siemens 2020) read as rated output at the shaft: IEC 60034-1:2004, clause 5.5.3 (16 Dec 2026, Bennaya).
# The motor variable stays electrical power (shaft / MOTOR); its bound is the shaft rating / MOTOR.
RATING_AT_SHAFT=True
def limit():return RATED/MOTOR if RATING_AT_SHAFT else RATED
FLOOR=2.
ETA=.82
FREE={'Tng1','Tng2','Tng3','Tng4','P_pr','P_lr','P_sr'}
HHV=np.array([0,890.6,1560.7,2219.2]) # kJ/mol
CO2=86.69*1.10
FUEL=9.
GT=.42
PRICE=9.
# Phase regime of the operation model (state-block name -> kind). Derived by regime.py and stored in
# results/regime.json; applied to every operation build (limits=True). Empty before regime.py has run.
REGIME={}
def load_regime():
    f=ROOT/'results'/'regime.json'
    REGIME.clear()
    if f.exists():REGIME.update(json.loads(f.read_text())['kinds'])
load_regime()
def costs(w,f,z):
    q=w/MOTOR/GT*3.6/1.05505585262*1.109
    co2=q*.05306
    fuel=q*FUEL
    emissions=co2*CO2
    product=f*float(HHV@z)*.0036/1.05505585262
    return dict(MWh_e_per_h=w/MOTOR,fuel_MMBtu_h=q,tCO2_h=co2,fuel_USD_h=fuel,carbon_USD_h=emissions,
                LNG_MMBtu_h=product,I=fuel+emissions,II=fuel+emissions-product*PRICE)
def reconstruction(m):
    r=m.report()
    p=deepcopy(m.base['p'])
    p['Tng']=[v-273.15 for v in r['Tng'][1:]]
    p['ng']['F']=m.val(m.feed)
    for c in mfc.CYC:p[c].update(r['P'][c],z=r['z'][c])
    p['dTsup']=r['superheat']
    return p
def pr_limit(p):
    # Minimum pressure of fully condensed prLiq, found on the liquid branch.
    a,b=5.,60.
    for _ in range(32):
        mid=(a+b)/2
        if site.flash([(p['pr']['z'],p['Tsw']+273.15,(mid-.5)*1e5)])[0]['phase']=='L':b=mid
        else:a=mid
    return b
def system(p,N=6,ua=None,mode='I',floor=FLOOR,free=FREE,hold=None,limits=True,design_run=False,box=None,allcomp=False):
    pt,b=mfc.point_from_site(p)
    kinds=dict(REGIME) if limits and not design_run else None
    m=mfc.MFC(pt,b,N=N,dTmin=floor,free=free,ua=ua,hold=hold,sup_eq=design_run,box=box,kinds=kinds,allcomp=allcomp)
    n=m.nlp
    m.motor=ca.vertcat(m.W['PR1']+m.W['PR2'],m.W['LR'],m.W['SR1']+m.W['SR2'])/1e6/MOTOR
    if limits:
        for i,c in enumerate(mfc.CYC):
            n.ineq(m.motor[i],0,limit()[i],c+'.motor')
        n.ineq(m.P['pr']['Ph'],pr_limit(b['p']),60,'pr.cond')
        n.ineq(m.W['SR1']/1e6,0,1e4,'SR1.work')
        # A seawater intercooler cannot supply heat.
        n.ineq(n.x[n.xname.index('SR1.T2')]-m.sw,0,1e3,'SR.ic.cool')
    if mode=='II':
        i=n.xname.index('feed')
        n.lbx[i],n.ubx[i]=.5*FN,1.35*FN
    n.f=costs(m.Wtot,m.feed,b['p']['ng']['z'])[mode]/1000
    return m
def evaluate(m):
    r=m.report()
    p=reconstruction(m)
    b=site.run(p)
    r.update(point=p,streams=b['pts'],swDuty_W=b['swDuty'],Fsite=b['F'],Wsite=trains(b).sum(),
             cost=costs(r['W_MW'],p['ng']['F'],p['ng']['z']),motors=m.nlp.value(m.motor).tolist(),
             violation=m.max_violation(),mismatch=m.phase_check(),site_dT=gaps(b,m.split),
             flows_core={k:m.val(s['flow']) for k,s in m.sec.items()})
    return r
def solve(m):
    return m.solve({'ipopt.max_iter':180,'ipopt.tol':1e-8,'ipopt.bound_relax_factor':1e-10,'ipopt.sb':'yes'})
if __name__=='__main__':
    choose('PR')
    p=design()
    print('cond',pr_limit(p))
    for k in range(3):
        m=system(p,N=5,free=set(),design_run=True,limits=False) if k==0 else system(p,N=5,ua=ua)
        print(m.infeas_at_init(),solve(m),flush=True)
        r=evaluate(m)
        print({x:r[x] for x in ['W_MW','Wsite','motors','violation','mismatch','UA','Tng','P','dTmin','site_dT','superheat']},flush=True)
        if k==0:ua={a:v*1.08 for a,v in r['UA'].items()}
        p=r['point']
