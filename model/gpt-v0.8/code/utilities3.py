"""Water allocation, heat-exchanger capacities and make-up inventory experiments."""
from dispatch import *
from scipy.optimize import brentq
def wservice(t,q,sea,cap,umax,wmax):
    lower=max(100. if t[0]==12. and len(t)>200 else 1.,q[-1]*250/(cap-sea),np.max(q*250/(t-sea-2.)))
    def req(w):
        dt=t-sea-250*q/w
        if min(dt)<=0:return np.inf
        return np.diff(q)@gapmean(dt)[0]
    if lower>wmax+1e-7 or req(wmax)>umax+1.e-9:
        return dict(ok=False,lower=lower,max_flow_UA=req(wmax),max_UA=umax)
    w=lower if req(lower)<=umax else brentq(lambda f:req(f)-umax,lower,wmax,xtol=1e-7)
    u=req(w)
    return dict(ok=True,water_kg_s=w,online=u/umax,out_C=sea+250*q[-1]/w,UA=u,min_gap=min(t-sea-250*q/w),Q_MW=q[-1])
def c1case(kw,cap,area=.88,wmax=1200.,cp=4.):
    d=proj(kw);t=np.linspace(12.,d['feedT'],385)
    h=np.array([H(d['X'],62.,T+C) for T in t])
    q=(h-h[0])*d['F']/1000.
    r=wservice(t,q,d['water'],cap,area,wmax*cp/4)
    if r['ok']:
        r['water_kg_s']*=4/cp
        r['ok']=bool(r['online']>=.5 and r['water_kg_s']>=100)
    return r
def r3(row):
    # Mass inventory, two hydrocarbon components, equal total withdrawal.
    m=sum(row['sol']['u'][:4]);base=pr*M/(pr@M)
    out=dict(reference_kg_s=m,base_w=base,zero_loss=dict(ratio=0.,makeup=0.,withdrawal=0.),trials={})
    for name,ratio,win,wo in [('matched',.0001,.90,.90),('mixed_bleed',.0001,.90,.65),('propane_richer',.0001,.40,.65),('tenfold',.001,.90,.65),('half_leak',.00005,.90,.90),('same_grade',.0001,.65,.65)]:
        f=m*ratio
        wi=np.array([0.,win,1.-win,0.]);wout=np.array([0.,wo,1.-wo,0.])
        drift=f*(wi-wout)
        out['trials'][name]=dict(kg_s=f,ratio=ratio,w_make=wi,w_out=wout,x_make=mol(wi),x_out=mol(wout),n_make_mol_s=f*np.sum(wi/M),n_out_mol_s=f*np.sum(wout/M),
            drift_kg_s=drift,drift_kg_h=drift*3600,balanced=bool(max(abs(drift))<1.e-12),within_trial_valve=bool(f<=.15),
            required_pure_C3_kg_s_per_kg_s_makeup=(win/.65-1.) if win>=.65 else None)
    out['trials']['no_loss_open']=dict(kg_s=m*.0001,ratio=.0001,withdrawal=0.,accumulation_kg_h=m*.0001*3600,balanced=False)
    return out
def main():
    eco=value('economic')
    nominal=eco['nominal']['opt']
    v={}
    for name,kw in list(cases().items())+[('Water4',dict(water=4.)),('Sea+ limited',getfrac('Sea+ limited'))]:
        values={str(cap):c1case(kw,proj(kw)['water']+cap) for cap in [9.,10.,11.]}
        if name=='Sea+':
            v[name]=dict(C1=values,status='no C1 at full feed');continue
        row=value('water4') if name=='Water4' else eco[name]['opt']
        heat={};ledger0=row['replay']['ledger']
        for label,c in row['replay']['c6'].items():
            a=ledger0['water'][label];t=np.array(a['hot_C']);q=np.array(a['q_MW'])
            service={str(cap):wservice(t,q,a['inlet_C'],a['inlet_C']+cap,c['max_UA'],c['max_water']) for cap in [9.,10.,11.]}
            # At the scheduled flow, invert UA for the process outlet, using exact stream enthalpy.
            unit=ledger0['units'][label]
            hi=ledger0['streams'][unit['inputs'][0]];lo=ledger0['streams'][unit['outputs'][0]]
            x=np.array(hi['x'])
            def err(T):
                ts=np.linspace(T,hi['T_C'],97)
                h=np.array([H(x,hi['p_bar'],u+C) for u in ts])
                qq=(h-h[0])*hi['kg_s']/1000
                d=ts-a['inlet_C']-250*qq/a['water_kg_s']
                if min(d)<=0:return 1e4
                return np.diff(qq)@gapmean(d)[0]-c['UA']
            shift=brentq(err,lo['T_C']-.05,lo['T_C']+.05,xtol=1.e-9)-lo['T_C']
            assert abs(shift)<1.e-6
            heat[label]=dict(trials=service,closure_K=shift)
        header={}
        for cap,one in values.items():
            trials=[one]+[q['trials'][cap] for q in heat.values()]
            header[cap]=sum(r['water_kg_s'] for r in trials) if all(r['ok'] for r in trials) else None
        mach=row['replay']['ledger']['streams']
        # Actual compressor-inlet superheat for B19 diagnostic (manifold, not branch).
        dry={}
        for k in ['B.dry','PR.mix','L.dry','S.dry','SR.I']:
            z0=mach[k]
            try:dry[k]=z0['T_C']+C-dew(z0['p_bar'],np.array(z0['x']))
            except ValueError:dry[k]=None
        v[name]=dict(C1=values,C6=heat,water_min_kg_s=header,scheduled_kg_s=ledger0['total_seawater_kg_s'],
             actual_suction_dew_margin=dry,minimum_gap=row['replay']['audit']['min_gap'],R3=r3(row))
        print(name,header,flush=True)
    dump('utility_tests',v)
    # Plot the temperature-rise sensitivity separately from the independent seawater disturbance.
    fig,(a,b)=plt.subplots(1,2,figsize=(11.1,4.55),layout='constrained')
    caps=np.linspace(9.,11.,45)
    for name,d,col in [('Nominal',{},'#116961'),('Feed +10%',dict(F=1.1*feed),'#b25617'),('Water 4°C',dict(water=4.),'#34688c')]:
        pts=[c1case(d,proj(d)['water']+cap) for cap in caps]
        a.plot(caps,[v.get('water_kg_s',np.nan) for v in pts],label=name,c=col,lw=2)
    a.axvline(10,color='#444',ls=':');a.set(xlabel='Maximum water rise (K)',ylabel='Minimum C1 water (kg/s)',title='Feed cooler at 12°C gas outlet')
    a.legend(fontsize=8)
    ns=['nominal','Flow-','Flow+','Water4','C2-','C2+','Sea+ limited']
    for j,cap in enumerate(['9.0','10.0','11.0']):
        b.barh(np.arange(len(ns))+(j-1)*.23,[v[k]['water_min_kg_s'][cap] or 0. for k in ns],.22,label=cap+' K',color=['#b25617','#116961','#629dbd'][j])
    b.set(yticks=range(len(ns)),yticklabels=ns,xlabel='Total water (kg/s)',title='C1 and four C6 services at fixed duties')
    b.invert_yaxis();b.legend(loc='lower right',fontsize=8)
    fig.supxlabel('Blank bars mean no allocation met the trial limits. 10 K is the permit rise. 11 K is a counterfactual only.',fontsize=9)
    fig.savefig(ROOT/'figures/water_limits.png',dpi=165);plt.close(fig)
if __name__=='__main__':main()
