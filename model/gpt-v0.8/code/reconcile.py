"""Reconcile fixed-core runs and retry failed cases with independent IPOPT initialization."""
from nlp3 import *
def refine(m,guess,hold,full):
    r=m.solve(guess,hold,exact=True,ftol=3e-8)
    d=dict(success=False,sol=r)
    if not r['ok']:return d
    try:
        replayed=replay(m,r,full)
        d.update(replay=replayed,success=replayed['accepted'])
    except Exception as ex:d['failure']=str(ex)
    return d
def solve_fixed(m,ip,guess,hold,full=False):
    runs=[]
    for init in [guess,m.ref]:
        r=ip.solve(init,hold)
        runs.append(r)
        if r['ok']:
            d=refine(m,r['u'],hold,full)
            if d['success']:
                d.update(ipopt=runs,hold=hold);return d
            runs.append(d['sol'])
    return dict(success=False,ipopt=runs,hold=hold)
def main():
    initial=value('fixed_dispatch');ipruns=value('ipopt3')
    ratios=initial['nominal']['opt']['sol']['ratios']
    with threadpool_limits(limits=1):
        out={}
        for n in ['nominal','Flow-','Sea-','Sea+ limited','C2-','Flow+','C2+','FeedT-','FeedT+']:
            m=Fixed(n);ip=Ip(m)
            pre=initial[n]
            opt=pre['opt']
            ipoints=ipruns.get(n,ipruns['nominal'])
            if not opt['success'] or min((r['net_MW'] for r in ipoints if r['ok']),default=1e6)<opt['sol']['net_MW']-.0005:
                guess=min((r for r in ipoints if r['ok']),key=lambda r:r['net_MW'])
                opt=refine(m,guess['u'],{},True)
            assert opt['success'],(n,opt.get('sol',{}).get('msg'))
            out[n]={'opt':opt}
            print('opt',n,opt['replay']['net_MW'],flush=True)
            for k,ii in [('R1',[4]),('R2',[5]),('both',[4,5])]:
                hold={j:ratios[j-4]*m.f2 for j in ii}
                if k in pre and pre[k]['success']:v=pre[k]
                else:v=solve_fixed(m,ip,opt['sol']['u'],hold)
                if v['success']:
                    if 'replay' in v:
                        loss=1000*(v['replay']['net_MW']-opt['replay']['net_MW'])
                        v['loss_kW']=loss
                        assert loss>=-.005,(n,k,loss)
                        assert max(abs(v['sol']['u'][j]-goal) for j,goal in hold.items())<1.e-5
                out[n][k]=v
                print(n,k,v['success'],v.get('loss_kW'),flush=True)
            dump('economic',out)
if __name__=='__main__':main()
