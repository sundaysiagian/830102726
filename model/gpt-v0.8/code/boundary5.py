"""Local phase-boundary check at FV-S. Compare PT changes with a GERG bubble calculation."""
from gerg5 import *
def main():
    d=read('gerg_compare')['loops']['SR']
    st=read('reviewed')['nominal']['opt']['replay']['ledger']['streams']
    x=np.array(st['SR.L']['x']);p=st['SR.L']['p_bar']
    def state():
        v=cp.AbstractState('GERG2008',d['components'])
        v.set_mole_fractions(d['x']);return v
    def prf(t):
        _,_,q,_,xl,y,_,_=flash(t+C,p,x)
        return q if 0.<q<1. else 0.
    def gerg(t):
        v=state();v.update(cp.PT_INPUTS,p*1e5,t+C)
        return max(0.,v.Q())
    def bisect(fn):
        l,u=-86.,-71.
        assert fn(l)==0. and fn(u)>0.
        for _ in range(23):
            mid=(l+u)/2
            if fn(mid)>0.:u=mid
            else:l=mid
        return [l,u]
    detail=dict(pressure_bar=p,pr_transition_C=bisect(prf),gerg_transition_C=bisect(gerg))
    try:
        g=state();g.update(cp.PQ_INPUTS,p*1e5,0.);detail['gerg_PQ_C']=g.T()-C
    except (ValueError,RuntimeError) as exc:detail['PQ_error']=str(exc)[:130]
    z=flash(st['SR.L']['T_C']+C,p,x);vapmass=z[2]*(z[5]@M)/(x@M)
    rate=st['SR.L']['kg_s'];flow=st['NG.L']['kg_s']
    detail.update(PR_vap_mass_fraction=vapmass,PR_vap_kg_s=rate*vapmass,liquid_only_signal_ratio=rate*(1-vapmass)/flow,
        required_physical_ratio=rate/flow,underreading_relative=vapmass)
    grid=np.arange(-85.,-71.9,.25)
    rec=[[t,prf(t),gerg(t)] for t in grid]
    detail['PT_grid']=rec
    dump('valve_phase',detail)
    print({k:v for k,v in detail.items() if k!='PT_grid'})
    from feedcool import plt
    a=np.array(rec)
    fig,ax=plt.subplots(figsize=(8.4,4),layout='constrained')
    for col,name,clr in [(1,'Plant PR76','#16766d'),(2,'GERG-2008','#254a78')]:
        ax.plot(a[:,0],a[:,col]*100,c=clr,lw=2,label=name)
    ax.axvline(-80,color='#be5b1f',ls='--',label='SR.L target')
    ax.set(title='Phase at the subcooler ratio valve',xlabel='SR inlet temperature (°C)',ylabel='Vapour fraction (mol %)')
    ax.legend();ax.grid(alpha=.14)
    fig.savefig(ROOT/'figures/valve_phase.png',dpi=170);plt.close(fig)
if __name__=='__main__':main()
