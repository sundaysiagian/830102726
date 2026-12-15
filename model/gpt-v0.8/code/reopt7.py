"""Counterfactuals. Each efficiency is an input, never inferred from the design total."""
from reconcile import Ip,refine
from envelope6 import Fixed,proj,value,dump,np,feed,scales,replay,close,profiles,header,save_csv,threadpool_limits
def verify(r,m):
    units=close(r)
    assert abs(sum(r['motor_MW'])*m.motor-r['net_MW']-r['recovered_MW'])<1.e-6
    sea,ls=profiles('case',r);w=header(sea,ls,quick=True)['teos']
    accepted=bool(r['accepted'] and w['available'] and w['all_hardware'] and w['header_within_limits'])
    return dict(water=w,passed=accepted,independent=units)
def same_rate(m,ref):
    y=(ref-m.ref)/scales;m.exact=True
    net=m.evaluate(y)[0]
    r=replay(m,dict(u=ref,net_MW=net),True)
    test=verify(r,m)
    return dict(net_MW=net,motor_MW=r['motor_MW'],thermal_and_driver=r['accepted'],audit=r['audit'],passed=test['passed'])
def solve7(n,kw,ref,eta,drive=.97,starts=1):
    m=Fixed('nominal',kw=kw,eta=eta,motor=drive)
    ip=Ip(m)
    tests=[];best=None
    fixed=same_rate(m,ref)
    for i,start in enumerate([ref,m.ref,ref+np.array([0.,0.,0.,0.,0.,0.,0.,0.,0.,0.,-4.])][:starts]):
        row={'start':start};tests.append(row)
        try:
            a=ip.solve(start)
            row['ipopt']=a
            d=refine(m,a['u'] if a['ok'] else start,{},True)
            row['sol']=d['sol'];row['base_pass']=d['success']
            if not d['success']:
                row['reason']=d.get('failure',d['sol']['msg'] if not d['sol']['ok'] else 'replay limits')
                if 'replay' in d:row['audit']=d['replay']['audit']
                continue
            r=d['replay'];other=verify(r,m)
            row.update(passed=other['passed'],water_miss=other['water'].get('missing',[]),net_MW=r['net_MW'])
            if best is None or r['net_MW']<best['replay']['net_MW']:
                best=dict(index=i,replay=r,sol=d['sol'],**other)
        except (ValueError,ArithmeticError,RuntimeError,AssertionError) as exc:
            row.update(reason=type(exc).__name__+' '+str(exc)[:160])
    return dict(case=n,kw=kw,eta=eta,drive=drive,fixed=fixed,runs=tests,best=best)
def main():
 with threadpool_limits(limits=1):
    q=value('control_laws');d=value('reviewed')
    results={};rows=[]
    for n,rec in d.items():
        kw=proj(q[n]['inputs']);kw['X']=np.array(kw['X'])
        ref=np.array(rec['opt']['sol']['u']);results[n]={}
        for eta,drive in ([(.82,.97),(.75,.97),(.85,.97),(.738,.97),(.902,.97),(.82,.873)] if n=='nominal' else [(.82,.97),(.75,.97),(.85,.97)]):
            name=f'{eta}_{drive}'
            t=solve7(n,kw,ref,eta,drive,3 if n=='nominal' else 1)
            results[n][name]=t;b=t['best'];fx=t['fixed']
            if eta==.82 and drive==.97:
                assert abs(fx['net_MW']-rec['opt']['replay']['net_MW'])<5.e-6
            r=b['replay'] if b else {}
            rows.append([n,eta,drive,kw['F']/feed,fx['net_MW'],sum(fx['motor_MW']),fx['passed'],len(t['runs']),
                sum(bool(y.get('base_pass')) for y in t['runs']),b is not None,b['passed'] if b else False,
                r.get('net_MW'),sum(r['motor_MW']) if b else None,*r.get('motor_MW',[None]*3)])
            rows[-1].extend([*(b['sol']['ratios'] if b else [None]*2),b['water'].get('m3_h') if b else None,fx['net_MW']-r['net_MW'] if b else None,
                            ', '.join(b['sol']['active']) if b else 'no accepted replay'])
            print(n,name,'fixed',round(fx['net_MW'],4),'opt',None if not b else (round(r['net_MW'],4),round(sum(r['motor_MW']),4),b['passed']),flush=True)
        dump('reopt7',results)
    save_csv('reopt7','case eta_is eta_drive feed_fraction fixed_net_MW fixed_MWe fixed_pass starts base_passes optimum_replayed passes_TEOS net_MW MWe PR_MWe LR_MWe SR_MWe R1 R2 water_m3_h saving_against_fixed_MW active',rows)
if __name__=='__main__':main()
