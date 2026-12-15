"""Additional checks on withheld combinations. Separate from the requested-rate study."""
from joint5 import *
from site5 import profiles,header
def check(m,seed):
    gap=best_gap(m,seed,{})[-1]
    if not gap['success'] or gap['min_gap_K']<1.99999:return dict(checked=False,gap=gap)
    v=refine(m,gap['u'],{},True)
    if not v['success'] and 'replay' not in v:
        r=Ip(m).solve(gap['u'])
        if r['ok']:v=refine(m,r['u'],{},True)
    row=dict(gap=gap,checked=v['success'],candidate=compact5(v))
    if 'replay' in v:
        r=v['replay']
        sea,ls=profiles('test',r)
        row['C6_PR_fraction']=r['c6']['C6 PR.H']['fraction']
        if not v['success']:
            # An independent single-service trial. All other duties retained.
            t,q,um,wm=ls['C6 PR.H']
            from utilities3 import wservice
            row['variable_PR_water']=wservice(t,q,sea,sea+10.,um,wm)
        else:
            a=header(sea,ls)
            row['local_water_m3_h']=a['local']['m3_h']
            row['product_kg_s']=r['ledger']['streams']['NG.S']['kg_s']
    return row
def main():
 with threadpool_limits(limits=1):
    targets=value('joint_cases')
    out={}
    nom=value('economic')['nominal']['opt']['sol'];x=np.array(nom['u'])
    for name,t in targets.items():
        if t['opt']['success']:continue
        kw=t['operated'].copy();kw['X']=np.array(kw['X'])
        initial=kw['F']/feed;tests=[];out[name]=tests
        for j in range(16):
            ratio=initial-j*.01
            kw['F']=ratio*feed
            c=cooler(**kw)
            assert c['feasible'] and .4999999<=c['fraction']<=1.0000001
            m=Fixed('nominal',kw=kw);u=x.copy();u[:6]*=ratio
            ctrl=value('soc_operating');d=np.array([(ratio-1.)/.1,(kw['feedT']-30.)/3.,(kw['water']-6.)/3.,(kw['X'][1]-.057)/.005])
            pred=np.array(ctrl['baseline'])-np.array(ctrl['H'])[:,2:]@d
            u[-1]=np.clip(pred[1],12.,26.)
            trial=check(m,u)
            trial.update(feed_fraction=ratio,C1=c);tests.append(trial)
            print(name,ratio,trial['checked'],trial.get('C6_PR_fraction'),trial['gap']['min_gap_K'],flush=True)
            if trial['checked']:
                v=trial['candidate'];ip=Ip(m)
                for k,h in [('fixed_R12',{4:m.f2*nom['ratios'][0],5:m.f2*nom['ratios'][1]}),('pressure_H',{10:float(u[-1])})]:
                    a=one(m,ip,np.array(v['u']),h)
                    if not a['success'] and k=='fixed_R12':
                        a['screen']=best_gap(m,v['u'],h)
                        b=a['screen'][-1]
                        if b['success'] and b['min_gap_K']>=1.99999:
                            vr=refine(m,b['u'],h,True)
                            if vr['success']:a.update(compact5(vr))
                    if a['success']:a['delta_kW']=1000*(a['net_MW']-v['net_MW'])
                    trial[k]=a
                break
    dump('recovery_cases',out)
if __name__=='__main__':main()
