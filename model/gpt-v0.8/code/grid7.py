"""Compare R3 perturbations to A/B area integration error on the same fixed equipment."""
from routing7 import *
def main():
 with threadpool_limits(limits=1):
    q=value('control_laws');env=value('envelope');n='nominal'
    r,m=setup(n,env,q)
    d={};rows=[]
    for N in [96,192,384]:
        a=dynamics(r,m,trim=True,ratio=0.,grid=N)
        b=dynamics(r,m,trim=True,grid=N)
        d[str(N)]=dict(sealed=a,with_loss=b)
        dp=[b['grade_'+k]['p']-a['grade_'+k]['p'] for k in 'AB']
        dw=b['change_kW']-a['change_kW']
        rows.append([N,a['grade_A']['p'],a['grade_B']['p'],b['grade_A']['p'],b['grade_B']['p'],*dp,a['net_MW'],b['net_MW'],dw,a['passes_extra_0p2'],b['passes_extra_0p2']])
        print('Mesh',N,rows[-1],flush=True)
    dump('grid7',d)
    save_csv('grid7','intervals sealed_A_bar sealed_B_bar with_loss_A_bar with_loss_B_bar delta_A_bar delta_B_bar sealed_MW with_loss_MW delta_kW sealed_ok with_loss_ok',rows)
if __name__=='__main__':main()
