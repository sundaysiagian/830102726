"""Smaller guard bands and signal offsets around the nominal policy."""
from envelope6 import *
def main():
 with threadpool_limits(limits=1):
    n='nominal';d=value('control_laws')[n]
    kw=proj(d['inputs']);kw['X']=np.array(kw['X'])
    m=Fixed('nominal',kw=kw);results={};rows=[]
    for e in [.18,.2,.22]:
        m.dry_extra=extra(e)
        for b in ([0.,.0045,.005,.0055,-.0045,-.005,-.0055] if e==.2 else [0.]):
            t=measure(solve_policy(m,margin=e,bias=(0.,0.,0.,b)),d['ref_MW'])
            assert thermal_check(t,e)
            v=replay(m,dict(u=t['u'],net_MW=t['net_MW']),True)
            water=header(*profiles(n,v),quick=True)['teos']
            assert water['available'] and water['header_within_limits'] and water['all_hardware']
            results[str((e,b))]=dict(result=t,water=water)
            rows.append([e,b,t['net_MW'],t['delta_kW'],*t['ratios'],t['selector'][3],water['m3_h']])
    save_csv('reserve_check','extra_K SR_relative_bias net_MW delta_kW R1_true R2_true S_control TEOS_m3_h',rows)
    dump('reserve_check',results)
if __name__=='__main__':main()
