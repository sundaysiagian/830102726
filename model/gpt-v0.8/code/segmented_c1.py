"""Segmented C1 independent two-variable optimum and scalar check."""
from supply import *
from control import cases
def verify(kw):
    ref=cooler(**kw)
    F,ti,sw,x=[kw.get(k,v) for k,v in zip(['F','feedT','water','X'],[feed,30.,6.,z])]
    tv=np.linspace(12.,ti,385)
    enthalpy=np.array([H(x,62.,t+C) for t in tv])
    q=(enthalpy-enthalpy[0])*F/1000.
    u=ca.MX.sym('u',2)
    w=u[0]*300.
    gaps=ca.DM(tv-sw)-250*ca.DM(q)/w
    # Equal gaps use the continuous logarithmic mean limit by local series.
    a=gaps[:-1];h=(gaps[1:]-a)/a
    regular=ca.fabs(h)>1.e-6
    v=ca.if_else(regular,ca.log(1+h)/ca.if_else(regular,h,1.),1.-h/2.+h*h/3.)
    needed=ca.dot(ca.DM(np.diff(q)),v/a)
    g=ca.vertcat(U*u[1]-needed,10.-250*q[-1]/w,gaps-2)
    # Clip trial flow below the point at which any segment could cross.
    lo=max(100.,float(max(250*q/(tv-sw-.05))))
    opts1={**opts,'ipopt.bound_relax_factor':0.,'ipopt.tol':1.e-9}
    solver=ca.nlpsol('segmented','ipopt',dict(x=u,f=u[0],g=g),opts1)
    runs=[]
    for start in [[1.,.9],[1.95,.65],[3.4,.97]]:
        ans=solver(x0=start,lbx=[lo/300,.5],ubx=[4.,1.],lbg=0,ubg=ca.inf)
        us=ans['x'].full().ravel();slacks=ans['g'].full().ravel()
        ok=bool(solver.stats()['success'] and min(slacks)>-1.e-7)
        runs.append(dict(ok=ok,solver=solver.stats()['return_status'],w_kg_s=us[0]*300,capacity=us[1],area_slack_MW_K=slacks[0],water_limit_slack_K=slacks[1],minimum_gap_K=2+min(slacks[2:]),multipliers_g=ans['lam_g'].full().ravel()[:2],multipliers_x=ans['lam_x'].full().ravel()))
    good=[r for r in runs if r['ok']]
    assert bool(good)==ref['feasible']
    out=dict(scalar=ref,attempts=runs)
    if good:
        best=min(good,key=lambda r:r['w_kg_s'])
        err=best['w_kg_s']-ref['water_kg_s']
        assert abs(err)<2e-4 and best['minimum_gap_K']>=2-1.e-7
        def closure(temp):
            ts=np.linspace(temp,ti,385)
            h=np.array([H(x,62.,t+C) for t in ts])
            qx=(h-h[0])*F/1000.
            dx=ts-sw-250*qx/ref['water_kg_s']
            assert min(dx)>0.
            return sum(dq*log(b/a)/(b-a) if abs(b-a)>1e-10 else dq/a for dq,a,b in zip(np.diff(qx),dx,dx[1:]))-ref['UA_MW_K']
        t=brentq(closure,11.9,12.12,xtol=1.e-9)
        assert abs(t-12)<1.e-7
        out.update(error_kg_s=err,operating_C=t,active_water=abs(best['water_limit_slack_K'])<1.e-5,active_all_banks=abs(ref['fraction']-1)<1.e-6)
    return out
def main():
    rows={k:verify(kw) for k,kw in cases().items()}
    dump('segmented_C1',rows)
    print('C1 segmented',[(k,u.get('error_kg_s')) for k,u in rows.items()],flush=True)
    names=list(rows)
    wi=np.linspace(135,400,250)
    fi=np.linspace(.5,1.,140)
    t=np.linspace(12.,30.,385)
    h=np.array([H(z,62.,v+C) for v in t])
    q=(h-h[0])*feed/1000.
    dt=t[:,None]-6.-250*q[:,None]/wi
    assert dt.min()>0
    ratio=np.diff(dt,axis=0)/dt[:-1]
    req=np.sum(np.diff(q)[:,None]*(np.log1p(ratio)/ratio)/dt[:-1],axis=0)
    reserve=U*fi[:,None]-req
    fig,(ax,bx)=plt.subplots(1,2,figsize=(11,4.7),layout='constrained')
    cs=ax.contourf(wi,fi,reserve,15,cmap='BrBG')
    fig.colorbar(cs,ax=ax,label='UA reserve (MW/K)')
    ax.plot(wi,req/U,color='#152f41',lw=2,label='Conductance required')
    ax.axvline(q[-1]*25,color='#b34323',ls='--',label='10 K water rise')
    n=rows['nominal']['scalar']
    ax.scatter(n['water_kg_s'],n['fraction'],s=60,color='#c3462d',edgecolor='white',zorder=4,clip_on=False)
    ax.set(xlim=(135,400),ylim=(.5,1.),xlabel='Water (kg/s)',ylabel='Online fraction',title='Nominal gas outlet at 12°C')
    ax.legend(fontsize=8,loc='lower right')
    labels=['Base','Flow −10%','Flow +10%','Feed 27°C','Feed 33°C','Water 3°C','Water 9°C','Lean C₂','Rich C₂']
    for i,k in enumerate(names):
        d=rows[k]
        if not d['scalar']['feasible']:
            bx.text(8,i,'Infeasible at 1200 kg/s',va='center',color='#b34323')
        else:
            val=d['scalar']['water_kg_s']
            bx.barh(i,val,height=.59,color='#2a6279' if d['active_water'] else '#9a5118')
            bx.text(val+4,i,'%.1f'%val,size=8,va='center')
    bx.set(ylim=(8.6,-.6),xlim=(0,345),yticks=np.arange(9),yticklabels=labels,xlabel='Water (kg/s)',title='Minimum water at target')
    fig.supxlabel('Blue bars reach the water-rise limit. Brown bars use all available conductance.',fontsize=9)
    fig.savefig(ROOT/'figures/C1_segmented.png',dpi=150);plt.close(fig)
if __name__=='__main__':main()
