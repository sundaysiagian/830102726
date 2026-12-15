"""Optimise attributed work plus linear external prices on the common feasible set."""
from dispatch import replay
from profile3 import shares,Fixed,scales,train,fitted,sr,threadpool_limits,np,minimize,dump,value,tags
def pieces(m,u):
    part=shares(m,u)
    ent=m.pars[2][5]+(m.pars[0][5]+m.pars[1][5]@u[:6])/u[5]
    low=u[5]*train(ent,u[9],u[10],sr,fitted(),190.,m.eta)[0]/1000.
    return np.r_[part,sum(part[:2]),sum(part[2:4]),part[4],part[5],low]
def marginal(m,u):
    # Numeric derivatives of each local allocation wrt the full interface vector.
    g=np.zeros((11,11))
    for j in range(11):
        step=1e-5*scales[j]
        a=u.copy();b=u.copy()
        a[j]+=step;b[j]-=step
        g[:,j]=(pieces(m,a)-pieces(m,b))/(2*step)
    return g
def run(m,base):
    x=base['u'];y0=(x-m.ref)/scales
    w=m.evaluate(y0)
    prices=w[1]/scales-marginal(m,x)
    costs=pieces(m,x)
    initial=set(base['active'])
    labels=tags+['pA','pB','pL','pS','pMid']
    result={}
    for i,label in enumerate(labels):
        row=[]
        for factor in [.7,1.,1.3]:
            slope=prices[i].copy();slope[i]*=factor
            def obj(y):
                u=m.ref+y*scales
                return pieces(m,u)[i]+slope@(u-x)
            def jac(y):
                return (marginal(m,m.ref+y*scales)[i]+slope)*scales
            def expr(j):return lambda y:m.evaluate(y)[j]
            a=minimize(obj,y0,method='SLSQP',jac=jac,bounds=list(zip((m.min-m.ref)/scales,(m.max-m.ref)/scales)),
               constraints=[dict(type='eq',fun=expr(2),jac=expr(3)),dict(type='ineq',fun=expr(4),jac=expr(5))],
               options=dict(ftol=1.e-8,maxiter=120))
            y=a.x;u=m.ref+y*scales
            v=m.evaluate(y)
            active=[k for k,s in zip(m.labels,v[4]) if s<1.e-4]+[labels[j]+' limit' for j in range(11) if min(abs(u[j]-m.min[j]),abs(u[j]-m.max[j]))<1e-5]
            ok=bool(a.success and max(abs(v[2]))<2.e-6 and min(v[4])>=-1e-6)
            row.append(dict(success=ok,message=a.message,nit=a.nit,factor=factor,u=u,MW=v[0],constraint_min=min(v[4]),max_eq=max(abs(v[2])),
                priced_cost=a.fun,allocated_MW=pieces(m,u)[i],active=active,switch=initial!=set(active),
                change_pct=100*(u[i]/x[i]-1),max_any_pct=100*max(abs(u/x-1)),power_pct=100*(v[0]/w[0]-1)))
        result[label]=dict(index=i,price=prices[i,i],full_external_price=prices[i],local_MW=costs[i],trials=row)
        print(label,[(r['success'],round(r['change_pct'],4),r['switch']) for r in row],flush=True)
    # Correct selected price points at EOS temperatures and recheck the complete plant.
    m.exact=True
    for i,label in enumerate(labels):
        for r in result[label]['trials']:
            if not r['success']:continue
            slope=prices[i].copy();slope[i]*=r['factor']
            # obj, jac and expr refer to the current i and slope.
            a=minimize(obj,(r['u']-m.ref)/scales,method='SLSQP',jac=jac,bounds=list(zip((m.min-m.ref)/scales,(m.max-m.ref)/scales)),
               constraints=[dict(type='eq',fun=expr(2),jac=expr(3)),dict(type='ineq',fun=expr(4),jac=expr(5))],
               options=dict(ftol=3.e-8,maxiter=55))
            v=m.evaluate(a.x)
            u=m.ref+scales*a.x
            rr=dict(ok=False,msg=a.message,u=u,MW=v[0],max_eq=max(abs(v[2])),min_slack=min(v[4]))
            if a.success and rr['max_eq']<2.e-6 and rr['min_slack']>=-1.e-6:
                try:
                    q=replay(m,dict(u=u,net_MW=v[0]),full=True)
                    rr.update(ok=q['accepted'],audit=q['audit'],c6=q['c6'])
                except (ValueError,AssertionError,RuntimeError) as e:rr['failed_replay']=str(e)
            r['direct']=rr
        print('Direct',label,[r.get('direct',{}).get('ok') for r in result[label]['trials']],flush=True)
    return dict(base_MW=w[0],base=x,base_active=list(base['active']),rows=result)
def main():
    with threadpool_limits(limits=1):
        m=Fixed('nominal')
        a=m.solve(np.array(value('economic')['nominal']['opt']['sol']['u']))
        assert a['ok']
        dump('interface_prices',run(m,a))
if __name__=='__main__':main()
