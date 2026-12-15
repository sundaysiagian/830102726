"""R3 inventory, C2/C3 balance and controller comparison. Scenarios only."""
from basis import *
from validate5 import save_csv,read
from scipy.optimize import brentq
from math import pi,atan,sqrt
MASS_RATIO=1.e-4
FMAX=.15
def tuning(lag=5.,delay=1.):
    # From valve demand to inventory: exp(-theta*s)/[s*(1+tau*s)].
    # Lumping the valve lag into the delay gives an integrating model for SIMC only.
    eff=lag+delay
    tc=eff
    wu=brentq(lambda w:atan(w*lag)+delay*w-pi/2,0.,pi/(2*delay),xtol=1.e-13)
    ku=wu*sqrt(1+(lag*wu)**2);pu=2*pi/wu
    return dict(effective_delay=eff,Ku=ku,Pu=pu,omega=wu,SIMC=[1/(tc+eff),4*(tc+eff)],ZN=[.45*ku,pu/1.2])
def trial(ref,case,method,h=.1,inventory_time=60.,lag=5.,delay=1.,cap=FMAX,base=MASS_RATIO,trace=False):
    t=np.arange(0.,1800.,h);n=len(t);j0=round(delay/h)
    assert abs(j0*h-delay)<1e-9 and j0>=1
    nominal=ref*base
    # Per-component stocks are advanced with the *actual* supply and homogeneous withdrawal.
    # Initial mass = reference circulation times assumed residence time. No vessel size inferred.
    stock0=ref*inventory_time;stock=stock0
    wc2=pr[1]*M[1]/(pr@M)
    c2=stock0*wc2
    c3=stock0-c2
    params=tuning(lag,delay)
    kp,ti=params.get(method,[0.,1.])
    q=np.empty(n);val=np.empty(n);inv=np.empty(n+1);inv[0]=0.
    grade=inv.copy();grade[0]=wc2
    L=np.empty(n);R=np.empty(n);refprofile=np.empty(n)
    I=0.;excess=0;clip=0;sum2=0.;sum3=0.
    initial=0. if case in ('sealed','loss_onset') or method=='closed' else nominal
    flow=initial
    for i,time in enumerate(t):
        scale=1. if time<300 else 1.1 if time<1000 else .90
        f=scale*ref;refprofile[i]=f
        loss=base*f
        wi=wc2
        if case=='sealed':loss=0.
        if case=='constant_loss':loss=nominal
        if case=='loss_onset':loss=0. if time<300 else nominal
        if case=='wrong_grade' and time>=300:wi=.90
        if case=='overload' and 300<=time<900:loss=4.*nominal
        if case=='loss_stops' and time>=300:loss=0.
        L[i]=loss
        # Single ratio station, with a bounded inventory correction in kg/s.
        ff=base*f if case!='sealed' and (case!='loss_onset' or time>=300) else 0.
        if method=='closed':ff=0.
        err=stock0-stock
        raw=ff+kp*err+I
        v=max(0.,min(cap,raw))
        q[i]=v;R[i]=v/f
        clip+=int(abs(raw-v)>1.e-10)
        excess+=int(loss>cap)
        if kp!=0. and ((0.<raw<cap) or (raw<=0. and err>0.) or (raw>=cap and err<0.)):
            I+=h*kp*err/ti
        val[i]=flow
        y=c2/stock
        inc2=h*(flow*wi-loss*y)
        inc3=h*(flow*(1.-wi)-loss*(1.-y))
        c2+=inc2;c3+=inc3;sum2+=inc2;sum3+=inc3
        stock+=h*(flow-loss)
        inv[i+1]=stock-stock0;grade[i+1]=c2/stock
        assert min(c2,c3)>=0.
        flow+=h*((q[i-j0] if i>=j0 else initial)-flow)/lag
    residual=inv[1:]-h*np.cumsum(val-L)
    diff=c2-stock0*wc2
    r=dict(peak_mass_kg=max(abs(inv)),end_mass_kg=inv[-1],IAE_kg_s=h*np.sum(abs(inv[:-1])),
           final_C2_mass_fraction=grade[-1],C2_drift_kg=diff,C3_drift_kg=c3-stock0*(1.-wc2),
           peak_flow_kg_s=max(val),max_ratio=max(R),clip_s=clip*h,loss_above_capacity_s=excess*h,
           worst_mass_residual=max(abs(residual)),final_component_residual=max(abs(diff-sum2),abs(c3-stock0*(1.-wc2)-sum3),abs(stock-c2-c3)),
           final_flow_kg_s=val[-1],withdrawal_kg_s=L[-1],initial_mass=stock0)
    assert r['worst_mass_residual']<2.e-6 and r['final_component_residual']<2.e-6 and max(val)<=cap+1.e-9
    if trace:
        every=round(1./h)
        r['trace']=dict(time=t[::every],mass_kg=inv[:-1:every],C2_w=grade[:-1:every],requested=q[::every],
            makeup=val[::every],loss=L[::every],PR_reference=refprofile[::every],ratio=R[::every])
    return r
def main():
    f=read('utility_tests')['nominal']['R3']['reference_kg_s']
    out={};rows=[];checks={}
    for c in ['sealed','proportional','constant_loss','loss_onset','loss_stops','wrong_grade','overload']:
        out[c]={}
        for k in ['closed','ratio','SIMC','ZN']:
            r=trial(f,c,k,trace=True);out[c][k]=r
            rows.append([c,k]+[r[a] for a in r if a!='trace'])
            if k in ['SIMC','ZN']:
                s=trial(f,c,k,h=.05)
                checks[c+'_'+k]=dict(peak_diff_kg=s['peak_mass_kg']-r['peak_mass_kg'],IAE_diff=s['IAE_kg_s']-r['IAE_kg_s'],end_diff_kg=s['end_mass_kg']-r['end_mass_kg'])
    save_csv('makeup_dynamics','case method '+' '.join(k for k in r if k!='trace'),rows)
    sens={}
    for variable,nom,case in [('inventory_time',60.,'wrong_grade'),('base',MASS_RATIO,'constant_loss'),('lag',5.,'constant_loss'),
                              ('delay',1.,'constant_loss'),('cap',FMAX,'overload')]:
        sens[variable]=[trial(f,case,'SIMC',**{variable:nom*s}) for s in [.9,1.1]]
    dump('makeup_dynamics',dict(ref=f,assumed_inventory_s=60.,tuning=tuning(),cases=out,dt_checks=checks,sensitivity=sens))
    print('R3',[(c,round(v['SIMC']['peak_mass_kg'],5),round(v['ZN']['peak_mass_kg'],5)) for c,v in out.items()],flush=True)
if __name__=='__main__':main()
