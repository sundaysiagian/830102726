"""Independent combined disturbances. Never replace the requested feed silently."""
from soc3 import *
from itertools import product
from supply import cooler
def compact5(v):
    s=v.get('sol',{})
    r=v.get('replay',{})
    return dict(success=v['success'],msg=s.get('msg'),u=s.get('u'),net_MW=r.get('net_MW'),audit=r.get('audit'),ratios=s.get('ratios'),active=s.get('active'),c6=r.get('c6'),failure=v.get('failure'))
def one(m,ip,initial,hold,extra=False):
    # Screen the fixed targets with the same restrictions as for the reference.
    attempts=[]
    for tag,guess in [('IPOPT',initial),('SLSQP',m.ref),('IPOPT',m.ref)]:
        try:
            z1=ip.solve(guess,hold) if tag=='IPOPT' else m.solve(guess,hold)
            a=dict(method=tag,ok=z1['ok'],message=z1['msg'],guess=guess);attempts.append(a)
            if not z1['ok']:continue
            v=refine(m,z1['u'],hold,True)
            a['direct']=compact5(v)
            if v['success']:
                assert all(abs(v['sol']['u'][j]-x)<1e-5 for j,x in hold.items())
                if not extra or len(attempts)>=2:break
        except Exception as exc:
            attempts.append(dict(method=tag,error=str(exc)))
    passed=[i['direct'] for i in attempts if i.get('direct',{}).get('success',False)]
    if not passed:return dict(success=False,attempts=attempts)
    return dict(**min(passed,key=lambda i:i['net_MW']),attempts=attempts)
def best_gap(m,start,hold):
    # Maximise the smallest approach while preserving dry outlets and all six UA equalities.
    # A screen on the discretised equality system only. This does not accept an operating case.
    lo=(m.min-m.ref)/scales;hi=(m.max-m.ref)/scales
    for j,v in hold.items():lo[j]=hi[j]=(v-m.ref[j])/scales[j]
    a=np.clip((np.array(start)-m.ref)/scales,lo,hi)
    b=np.r_[np.zeros(10),np.ones(6)]
    results=[]
    for ex in [False,True]:
        m.exact=ex
        x=np.r_[a,max(-1.9,min(m.evaluate(a)[4][10:]))]
        sol=minimize(lambda u:-u[-1],x,method='SLSQP',jac=lambda u:-np.eye(12)[-1],
            bounds=list(zip(lo,hi))+[(-1.95,5.)],
            constraints=[dict(type='eq',fun=lambda u:m.evaluate(u[:-1])[2],jac=lambda u:np.c_[m.evaluate(u[:-1])[3],np.zeros(6)]),
                dict(type='ineq',fun=lambda u:m.evaluate(u[:-1])[4]-b*u[-1],jac=lambda u:np.c_[m.evaluate(u[:-1])[5],-b])],
            options=dict(maxiter=90,ftol=1.e-8))
        a=sol.x[:-1]
        _,_,eq,_,g,_=m.evaluate(a)
        results.append(dict(success=bool(sol.success and max(abs(eq))<2.e-6 and min(g[:10])>=-1.e-6 and min(g[10:])>=sol.x[-1]-1.e-6),
          msg=sol.message,eq=eq,exact=ex,margins=g,min_gap_K=2.+min(g[10:]),limiting=m.labels[10+int(np.argmin(g[10:]))],u=m.ref+a*scales))
    return results
def main():
 with threadpool_limits(limits=1):
    nom=value('economic')['nominal']['opt']['sol']
    x=np.array(nom['u']);ref=nom['ratios']
    ctrl=value('soc_operating');bias=np.array(ctrl['baseline']);law=-np.array(ctrl['H'])[:,2:]
    out={}
    for fact,tw,tin,sign in product([.9,1.1],[4.,9.],[27.,33.],[-1,1]):
        kw=dict(F=feed*fact,water=tw,feedT=tin,X=z+sign*np.array([-.005,.005,0.,0.]))
        name=f'F{100*fact:.0f}_W{tw:.0f}_T{tin:.0f}_C{1000*kw["X"][1]:.0f}'
        c=cooler(**kw)
        row=dict(request=kw.copy(),C1_requested=c)
        out[name]=row
        if not c['feasible']:
            j=kw.copy();j['F']=feed
            # At 1200 kg/s and positive gaps UA is strictly increasing with throughput.
            def excess(f):return cooler(**dict(j,F=f*feed))['at_max']-.88
            lim=brentq(excess,.1,fact,xtol=1.e-10)
            row['C1_fraction_limit']=lim
            kw['F']=feed*lim*.99999
        c=cooler(**kw);row.update(operated=kw,C1_used=c)
        if not c['feasible'] or not .4999999<=c['fraction']<=1.0000001:
            row['failed']='C1 bank';print(name,'C1 bank',c,flush=True);continue
        m=Fixed('nominal',kw=kw);ip=Ip(m)
        u=x.copy();u[:6]*=kw['F']/feed
        d=np.array([(kw['F']/feed-1.)/.1,(tin-30.)/3.,(tw-6.)/3.,sign])
        pred=bias+law@d
        u[-1]=np.clip(pred[1],12.,26.)
        v=one(m,ip,u,{},True);row.update(opt=v,d=d,prediction=pred)
        if not v['success']:
            row['screen']=best_gap(m,u,{})
            cand=row['screen'][-1]
            if cand['success'] and cand['min_gap_K']>=1.99999:
                recovered=refine(m,cand['u'],{},True)
                if recovered['success']:v.update(compact5(recovered))
            print(name,'gap',cand['success'],cand['min_gap_K'],cand['limiting'],flush=True)
        if not v['success']:
            row['failed']='no accepted dispatch';print(name,'dispatch rejected',flush=True);continue
        for mode,hold in [('fixed_R12',{4:ref[0]*m.f2,5:ref[1]*m.f2}),('joint_H',{5:pred[0]*m.f2,10:float(u[-1])}),('pressure_H',{10:float(u[-1])})]:
            a=one(m,ip,np.array(v['u']),hold);a['hold']=hold;row[mode]=a
            if not a['success'] and mode=='fixed_R12':
                a['screen']=best_gap(m,v['u'],hold)
                cand=a['screen'][-1]
                if cand['success'] and cand['min_gap_K']>=1.99999:
                    recovered=refine(m,cand['u'],hold,True)
                    if recovered['success']:a.update(compact5(recovered))
            if a['success']:
                a['delta_kW']=1000*(a['net_MW']-v['net_MW'])
                if a['delta_kW']<-.005:
                    # Retry the unrestricted problem from the lower feasible solution.
                    second=refine(m,a['u'],{},True)
                    if second['success'] and second['replay']['net_MW']<v['net_MW']:
                        v.update(compact5(second));row['restarted']=True
        for key in ['fixed_R12','joint_H','pressure_H']:
            a=row[key]
            if a['success']:
                a['delta_kW']=1000*(a['net_MW']-v['net_MW'])
                a['benchmark_consistent']=bool(a['delta_kW']>=-.005)
        print(name,kw['F']/feed,v['net_MW'],[row[t].get('delta_kW') for t in ['fixed_R12','joint_H','pressure_H']],flush=True)
    dump('joint_cases',out)
if __name__=='__main__':main()
