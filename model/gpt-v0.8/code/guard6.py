"""Thermal-margin policy with flow and fixed-area checks. Disturbance data never set the input commands."""
from policy6 import *
from scipy.interpolate import CubicSpline
@lru_cache(None)
def extra(margin):
    ans=[]
    for j,t in enumerate(tables()[:2]):
        ps=np.linspace(*bounds[j],31)
        dd=np.array([H(t.x,p,t.sat(p)+2.+margin)-t.minh(p) for p in ps])
        ans.append(CubicSpline(ps,dd))
    return ans

def thermal_check(t,e):
    a=t.get('audit',{})
    short={}
    for tag,b in t.get('branches',{}).items():
        for key in ('fine_min_K','superheat'):
            gap=b[key]-(2.+e)
            if gap< -2.e-5:short[tag+' '+key]=gap
    t.update(shortfalls_K=short)
    passed=t['accepted'] and min(a['min_gap'],a['min_sh'])>=2.+e-2.e-5
    t.update(margin_pass=bool(passed))
    return passed
def main():
 with threadpool_limits(limits=1):
    records=value('control_laws');d={};rows=[]
    for n,q in records.items():
        kw=proj(q['inputs']);kw['X']=np.array(kw['X'])
        m=Fixed('nominal',kw=kw);a=q['modes']['selector'];x=np.array(a['u'])
        row={};d[n]=row
        for e in [.1,.2,.3]:
            m.dry_extra=extra(e);m.guard_precool=False
            init=measure(solve_policy(m,margin=e,warm=x),q['ref_MW'])
            ok=thermal_check(init,e)
            # Test additional A/B approach selectors whenever the original scheme misses the reserve.
            # The original calculation and failed margins are retained in every case.
            t=init
            if not ok:
                m.guard_precool=True
                trial=measure(solve_policy(m,margin=e,warm=np.array(init['u']) if init['accepted'] else x),q['ref_MW'])
                thermal_check(trial,e)
                t=trial
            v=t.get('audit',{})
            if t['margin_pass']:
                assert min(v['min_gap'],v['min_sh'])>=2.+e-2.e-5
                assert not t['shortfalls_K']
            if init['accepted']:x=np.array(init['u'])
            row[str(e)]=dict(initial=init,override=t if not ok else None,passed=t['margin_pass'])
            rows.append([n,e,round(.2-e,6),init['accepted'],ok,init.get('audit',{}).get('min_gap'),str(init.get('shortfalls_K')),not ok,
                t['margin_pass'],t.get('delta_kW') if t['margin_pass'] else None,v.get('min_gap'),v.get('min_sh'),t.get('reason'),t['residual'],str(t['selector'])])
        print('Thermal',n,[(k,r['initial']['margin_pass'],r['passed'],r['initial'].get('shortfalls_K')) for k,r in row.items()],flush=True)
    dump('temperature_guard',d)
    save_csv('temperature_guard','case true_extra_K common_reading_error_K original_base_pass original_margin_pass original_gap_K original_shortfalls_K override_tried final_margin_pass loss_kW final_gap_K final_dry_K reason residual active',rows)
if __name__=='__main__':main()
