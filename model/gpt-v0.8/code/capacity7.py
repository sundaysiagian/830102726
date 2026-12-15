"""Diagnose replays that fail after or during process optimisation. Retain failures."""
from reopt7 import *
def diagnose(t):
    kw=t['kw'].copy();kw['X']=np.array(kw['X'])
    m=Fixed('nominal',kw=kw,eta=t['eta'],motor=t['drive'])
    opts=[a for a in t['runs'] if a.get('sol',{}).get('ok',False)]
    solution=bool(opts)
    if opts:s=min(opts,key=lambda a:a['sol']['net_MW'])['sol']
    else:
        u=np.array(t['runs'][0]['start']);m.exact=True
        s=dict(u=u,net_MW=m.evaluate((u-m.ref)/scales)[0])
    r=replay(m,s,True);a=r['audit']
    w=verify(r,m);b=w['water']
    errors={}
    for k,v in r['c6'].items():
        if v['fraction']>1.000001 or v['water_margin']< -1.e-5 or v['gap']<1.999999:errors[k]=v
    # Check every process criterion independently before replacing the fixed 6 K C6 water setting.
    st=r['ledger']['streams']
    process=(max(a['max_UA_error'],a['max_flow_error'])<1.e-5 and min(a['min_gap'],a['min_sh'])>2-1.e-5 and
       a['min_motor_margin']>=-1.e-6 and max(abs(a[k]) for k in ['max_unit_mass','max_unit_energy','max_component','max_loop','global_MW','global_mass'])<1.e-6 and
       st['PR.0']['indicator']<1.e-7 and st['SR.M']['T_C']>=kw['water']+8-1.e-6)
    assert r['accepted']==bool(process and not errors)
    passed=bool(solution and process and b['available'] and b['all_hardware'] and b['header_within_limits'])
    return dict(reopt_converged=solution,process_ok=process,old_schedule_errors=errors,TEOS=b,alternative_pass=passed,
        fraction=kw['F']/feed,power_MWe=sum(r['motor_MW']),net_MW=r['net_MW'],motor_MW=r['motor_MW'],audit=a,balances=w['independent'],u=s['u'])
def main():
 with threadpool_limits(limits=1):
    full={};rows=[];refs=value('reviewed')
    for n,d in value('reopt7').items():
        for key,t in d.items():
            if t['best'] and t['best']['passed']:continue
            base=t['kw'].copy();base['X']=np.array(base['X'])
            rr=np.array(refs[n]['opt']['sol']['u'])
            rec=[];full[n+'@'+key]=rec
            for j in range(12):
                if j:
                    step=.001 if j==1 and n=='Sea+ limited' else .01*j
                    kw=dict(base,F=base['F']-step*feed)
                    u=rr.copy();u[:6]*=kw['F']/base['F']
                    t=solve7(n,kw,u,t['eta'],t['drive'])
                a=diagnose(t);rec.append(a)
                if j:a['attempts']=t['runs']
                rows.append([n,key,j,a['fraction'],a['reopt_converged'],a['process_ok'],a['audit']['min_motor_margin'],
                   ', '.join(a['old_schedule_errors']),min([v['water_margin'] for v in a['old_schedule_errors'].values()],default=None),
                   ', '.join(a['TEOS'].get('missing',[])),a['TEOS'].get('m3_h'),a['alternative_pass'],a['power_MWe'],a['net_MW']])
                print(n,key,j,a['fraction'],list(a['old_schedule_errors']),a['TEOS'].get('missing'),a['alternative_pass'],flush=True)
                if a['alternative_pass']:break
    dump('capacity7',full)
    save_csv('capacity7','case efficiencies trial feed_fraction solver_ok process_ok spare_MWe fixed_C6_exceptions water_spare_kg_s TEOS_unavailable TEOS_m3_h passing_with_TEOS MWe net_MW',rows)
if __name__=='__main__':main()
