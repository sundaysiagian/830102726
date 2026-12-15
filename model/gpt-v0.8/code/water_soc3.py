"""Water scheduling after thermal dispatch, local H and one-at-a-time limit tests."""
from utilities3 import *
def main():
  with threadpool_limits(limits=1):
    d=value('economic');d['Water4']=dict(opt=value('water4'))
    utilities=value('utility_tests')
    b=d['nominal']['opt']['replay']
    results={}
    for label,ref in b['ledger']['water'].items():
        c1=label=='C1'
        def load(n):
            r=d[n]['opt']['replay'];a=r['ledger']['water'][label];sea=a['inlet_C']
            if c1:
                u=proj(dict(water=4.) if n=='Water4' else getfrac(n))
                t=np.linspace(12.,u['feedT'],385)
                h=np.array([H(u['X'],62.,T+C) for T in t]);q=(h-h[0])*u['F']/1000.
                return t,q,sea,.88,1200.,utilities[n]['C1']['10.0']
            z=r['c6'][label]
            return np.array(a['hot_C']),np.array(a['q_MW']),sea,z['max_UA'],z['max_water'],utilities[n]['C6'][label]['trials']['10.0']
        _,qq,sea0,_,_,one=load('nominal')
        w0=one['water_kg_s'];s0=10.
        assert abs(w0-250*qq[-1]/s0)<1.e-6
        D=np.array([250/s0,0.])
        Hrow=np.r_[1.,-D];Fmat=np.vstack([D,np.eye(2)])
        assert max(abs(Hrow@Fmat))<1.e-10
        trials={}
        for n in d:
            t,q,sea,um,wm,optimal=load(n)
            assert optimal['ok']
            def evaluate(w,limit=1.):
                diff=t-sea-250*q/w
                req=(np.diff(q)@gapmean(diff)[0])/(um*limit) if min(diff)>0 else None
                out=sea+250*q[-1]/w
                flags=[k for k,fail in [('gap',min(diff)<2-1e-7),('outlet',out>sea+10.0000001),('capacity',w>wm*limit+1.e-6 or w<(100 if c1 else 1)-1.e-6),
                     ('area',req is None or req>1.0000001 or (c1 and req<.4999999))] if fail]
                delta=w-optimal['water_kg_s']
                if not flags:assert delta>=-1.e-5
                return dict(ok=not flags,violations=flags,water_kg_s=w,fraction=req,water_out_C=out,minimum_gap=min(diff),loss_kg_s=max(0.,delta) if not flags else None)
            trials[n]=dict(best=optimal,fixed_flow=evaluate(w0),fixed_outlet=evaluate(250*q[-1]/(16.-sea)),
                local_H=evaluate(w0+D@np.array([q[-1]-qq[-1],sea-sea0])),
                selected=evaluate(optimal['water_kg_s']))
            assert trials[n]['selected']['ok']
            if n=='nominal' and not c1:
                trials[n]['reserve']=[evaluate(ref['water_kg_s'],f) for f in [.9,1.1]]
                trials[n]['rise']=[evaluate(250*q[-1]/(6.*f)) for f in [.9,1.1]]
        short={}
        for key in ['fixed_flow','fixed_outlet','local_H','selected']:
            v=[s[key]['loss_kg_s'] for s in trials.values() if s[key]['ok']]
            short[key]=dict(feasible=len(v),total=len(trials),worst=max(v),mean=np.mean(v))
        results[label]=dict(H=Hrow,F=Fmat,HF=Hrow@Fmat,summary=short,trials=trials)
        print(label,[(k,t['feasible'],round(t['worst'],5)) for k,t in short.items()],flush=True)
    dump('water_SOC',results)
    m=Fixed('nominal');u=np.array(d['nominal']['opt']['sol']['u'])
    tests={}
    for f in [.9,1.1]:
        # Vary the actual upper bound, leaving the lower pressure limit untouched on tightening.
        # The larger range still contains the nominal local solution.
        p=m.max[10];m.max[10]=p*f
        sol=m.solve(start=u,exact=True,ftol=2.e-8)
        r=replay(m,sol,full=True) if sol['ok'] else None
        m.max[10]=p
        tests[str(f)]=dict(upper=26*f,pressure_trial=sol,checked=r is not None and r['accepted'],delta_MW=r['net_MW']-b['net_MW'] if r and r['accepted'] else None,
            driver_slack=np.array([65,32,65])*f-b['motor_MW'],branch_lower_slack=u[:4]-m.min[:4]*f,branch_upper_slack=m.max[:4]*f-u[:4],
            R12_lower=u[4:6]-m.min[4:6]*f,R12_upper=m.max[4:6]*f-u[4:6],C1_window=[b['c1']['water_kg_s']-100*f,1200*f-b['c1']['water_kg_s']],
            C1_bank=c1case({},16.,area=.88*min(f,1.)),C1_alt_cp=c1case({},16.,cp=4*f),
            intercooler_K=b['ledger']['streams']['SR.M']['T_C']-12.-2.*f,
            R3_graded_loss_kg_h=utilities['nominal']['R3']['trials']['matched']['kg_s']*3600*(.90*f-.65))
        print(f,tests[str(f)]['delta_MW'],flush=True)
    dump('limit_tests',tests)
if __name__=='__main__':main()
