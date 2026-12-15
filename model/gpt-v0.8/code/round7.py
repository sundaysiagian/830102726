"""Sensitivity to pressure command granularity. No hardware resolution assumed known."""
from routing7 import *
def main():
 with threadpool_limits(limits=1):
    q=value('control_laws');env=value('envelope');opt=value('trim7')
    table=[];results={}
    for n,tests in opt.items():
        r,m=setup(n,env,q);results[n]={}
        t=tests['scaled'];ps=np.array([t['grade_A']['p'],t['grade_B']['p']])
        for k,fun in [('nearest',np.rint),('below',np.floor)]:
            for step in ([.001,.01,.0009,.0011] if n=='nominal' else [.001,.01]):
                trial=fun(ps/step)*step
                try:
                    a=dynamics(r,m,override_pressures=trial)
                    a['solved']=True
                except (ValueError,AssertionError,ArithmeticError) as exc:a=dict(solved=False,reason=type(exc).__name__+' '+str(exc)[:120])
                results[n][k+'_'+str(step)]=a
                table.append([n,k,step,*trial,a['solved'],a.get('passed',False),a.get('passes_extra_0p2',False),a.get('min_sh'),a.get('min_gap'),a.get('change_kW'),a.get('V_fraction'),a.get('reason')])
        print('Rounding',n,[(k,v.get('min_sh')) for k,v in results[n].items()],flush=True)
        dump('round7',results)
    save_csv('round7','case mode grid_bar pA pB root pass_base pass_extra sh_K gap_K delta_kW loss_vapour_share reason',table)
if __name__=='__main__':main()
