"""Illustrative normalized PI tests on isolated first-order plus dead-time models."""
from feedcool import *
from scipy.optimize import brentq
from math import atan,pi,sqrt
def tune(g,tau,theta):
    wc=brentq(lambda w:atan(tau*w)+theta*w-pi,0,pi/theta)
    Ku=sqrt(1+(wc*tau)**2)/g
    Pu=2*pi/wc
    return dict(SIMC=[tau/(2*theta*g),min(tau,8*theta)],ZN=[.45*Ku,Pu/1.2])
def simulate(g,tau,theta,m0,step,kind):
    kp,ti=tune(g,tau,theta)[kind]
    dt=theta/40
    n=int(14*tau/dt)
    u=np.zeros(n);y=u.copy();stock=u.copy()
    integ=0.
    ref=g*step
    for j in range(1,n):
        e=ref-y[j-1]
        raw=kp*(e+integ)
        u[j]=np.clip(raw,-.25,.25)
        if abs(raw)<.25 or raw*kp*e<0:integ+=dt*e/ti
        incoming=u[j-40] if j>=40 else 0
        stock[j]=stock[j-1]+dt*(incoming-stock[j-1]/tau)
        y[j]=g*stock[j]/tau
    norm=y/ref
    return dict(Kp_fraction_per_output=kp,Ti_s=ti,IAE_normalized_s=sum(abs(1-norm))*dt,overshoot_percent=100*max(max(norm)-1,0.),max_flow_command_fraction=max(abs(u)),max_abs_inventory_deviation_kg=max(abs(stock))*m0,end_fraction=norm[-1],seconds=np.arange(n)[::8]*dt,response_fraction=norm[::8],command_fraction=u[::8])
def main():
    def read(name):return json.loads((ROOT/'results'/f'{name}.json').read_text())
    tests=read('fixed_cores')['local_responses']
    c1=read('C1')['nominal']
    w=c1['water_kg_s'];f=c1['fraction']
    trials={'C1':((operating(w*1.002,f)[0]-operating(w*.998,f)[0])/.004,40.,5.,w,.0005)}
    for k,a in tests.items():
        g=(a['cold_flow1']['outlet_change_K']-a['cold_flow-1']['outlet_change_K'])/.004
        item={'NG':'C2','MR':'C3','L':'C4','S':'C5'}[k[-2:]]
        flow=read(item)[k[0]]['m_kg_s']
        trials[k]=(g,120.,15.,flow,.0005)
    for i,ref in enumerate(read('optimum')['replay']['flows'][2:]):
        trials['R'+str(i+1)]=(1.,5.,1.,ref,.1)
    allr={}
    fig,axs=plt.subplots(3,3,figsize=(10.5,7.2),layout='constrained')
    for ax,(k,(g,t,delay,m,step)) in zip(axs.flat,trials.items()):
        d=dict(gain=g,tau_s=t,dead_time_s=delay,m_kg_s=m,step=step)
        for kind,col in zip(['SIMC','ZN'],['#145c6e','#d68a33']):
            v=simulate(g,t,delay,m,step,kind)
            ax.plot(v['seconds'],v['response_fraction'],label=kind,color=col)
            d[kind]=v
        ax.axhline(1,ls=':',lw=.9,color='#333333')
        ax.set(xlim=(0,5*t),title=k,xlabel='Seconds')
        allr[k]=d
    axs[0,0].legend(fontsize=7)
    fig.suptitle('Normalized setpoint response  |  Assumed holdup and dead time')
    fig.savefig(ROOT/'figures/PI_comparison.png');plt.close(fig)
    dump('tuning',allr)
    print('PI',[(k,round(v['SIMC']['IAE_normalized_s'],3),round(v['ZN']['IAE_normalized_s'],3)) for k,v in allr.items()])
if __name__=='__main__':main()
