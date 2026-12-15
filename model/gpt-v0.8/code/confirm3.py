"""Treat a redundant held-cold-end pinch. Check other dual holds directly."""
from reconcile import *
def main():
 with threadpool_limits(limits=1):
    d=value('economic')
    base=np.array(d['nominal']['opt']['sol']['u'])
    d['Water4']=dict(opt=value('water4'))
    for label in ['Sea-','Water4']:
        m=Fixed('Sea-') if label=='Sea-' else Fixed('nominal',kw=dict(water=4.))
        ids=np.array([0,1,2,3,6,7,10])
        y=(np.array(d[label]['opt']['sol']['u'])-m.ref)/scales
        frozen=[4,5,8,9]
        y[frozen]=((base-m.ref)/scales)[frozen]
        def ev(x):
            a=y.copy();a[ids]=x
            return m.evaluate(a)
        free=np.r_[0:8,10:14]
        cons=[dict(type='eq',fun=lambda x:ev(x)[2][:4],jac=lambda x:ev(x)[3][:4,ids]),
              dict(type='ineq',fun=lambda x:ev(x)[4][free],jac=lambda x:ev(x)[5][free][:,ids])]
        x=y[ids]
        attempts=[]
        for exact in [False,True]:
            m.exact=exact
            sol=minimize(lambda x:ev(x)[0],x,method='SLSQP',jac=lambda x:ev(x)[1][ids],bounds=list(zip(((m.min-m.ref)/scales)[ids],((m.max-m.ref)/scales)[ids])),constraints=cons,options=dict(ftol=2e-8,maxiter=60))
            x=sol.x
            attempts.append(dict(status=sol.message,u=x,net_MW=sol.fun,exact=exact,success=sol.success))
        y[ids]=x
        u=m.ref+y*scales
        r=replay(m,dict(u=u,net_MW=sol.fun))
        print(label,'rank reduction',sol.success,r['accepted'],(r['net_MW']-d[label]['opt']['replay']['net_MW'])*1e3,flush=True)
        assert sol.success and r['accepted']
        d[label]['both']=dict(success=True,method='eliminate fixed S and L, drop their redundant rows',attempts=attempts,replay=r,u=u,loss_kW=1000*(r['net_MW']-d[label]['opt']['replay']['net_MW']))
        if label=='Water4':
            ip=Ip(m)
            for k,j in [('R1',4),('R2',5)]:
                result=solve_fixed(m,ip,d[label]['opt']['sol']['u'],{j:base[j]})
                if result['success']:
                    result['loss_kW']=1000*(result['replay']['net_MW']-d[label]['opt']['replay']['net_MW'])
                print(k,result.get('loss_kW'),flush=True)
                d[label][k]=result
    # For a fixed pair the S and L cold pressure equations no longer depend on A/B.
    out={}
    for n,block in d.items():
        kw=proj(dict(water=4.) if n=='Water4' else getfrac(n))
        ms=np.array(d['nominal']['opt']['sol']['ratios'])*scrub(kw['F'],kw['X'])[0]
        p=DES.copy();p[7]=24.
        bl=blocks(calc(p,swout=12.,N=0,**kw))
        rows={}
        for k,i in [('S',1),('L',0)]:
            b=bl[k];hot=[(nm,xx,pp,t1,t2,ms[1] if nm=='SR' else mf) for nm,xx,pp,t1,t2,mf in b[0]]
            def node(prs,N=96):
                return segment((hot,b[1],b[2],prs,*b[4:]),N,m=ms[i])
            def fun(prs):
                v=node(prs)
                return (v['UA_MW_K'] or 1.e5)-design()[k]
            lo,hi=bounds[i+2]
            if fun(lo)*fun(hi)>0:rows[k]=dict(reason='unbracketed pressure');continue
            rootp=brentq(fun,lo,hi,xtol=1e-10)
            v=node(rootp,384)
            rows[k]=dict(p=rootp,approach=v['min_K'],superheat=v['ret_C']+C-sat(i+2,rootp),UA_residual=fun(rootp))
        out[n]=rows
        print(n,[v.get('approach') for v in rows.values()],block['both']['success'],flush=True)
    dump('ratio_recheck',out)
    dump('reviewed',d)
if __name__=='__main__':main()
