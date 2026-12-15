"""Cascaded local L/S control from fixed-UA response coefficients."""
from utilities3 import *
from tuning import tune
from ratiofig import sketch
def response():
    nom=value('economic')['nominal']['opt']
    r=nom['replay'];u=nom['sol']['u']
    b=blocks(calc(r['P'],returns=r['returns_C'],swout=12.,N=0))
    mt=u[4:6]
    def test(k,df=0.,dl=0.,ds=0.,dt=0.):
        block=b[k];m=mt[0]*(1+dl) if k=='L' else mt[1]*(1+ds)
        ext=[(q,x,p,th+dt,tc,f*(1+df if q=='NG' else 1+ds)) for q,x,p,th,tc,f in block[0]]
        br=(ext,*block[1:4],block[4]+dt,*block[5:])
        def g(off):
            if k=='S':
                # A changed common subcooler outlet changes expander work.
                Ti=br[5]+off
                Ts=TS(sr,10.,flash(Ti,br[2],sr)[1])
                rec=.76*(H(sr,br[2],Ti)-H(sr,10.,Ts))
                bb=(*br[:-1],rec)
            else:bb=br
            row=segment(bb,96,m=m,offset=off)
            return (row['UA_MW_K'] or 1.e4)-design()[k]
        return brentq(g,-.38,.38,xtol=1e-8)
    gain={}
    for k,keys in [('L',['df','dl','ds']),('S',['df','ds','dt'])]:
        gain[k]={}
        for j in keys:
            h=.001 if j=='dt' else .0004
            gain[k][j]=(test(k,**{j:h})-test(k,**{j:-h}))/(2*h)
    print('Local gain',gain,flush=True)
    return gain
def coupled(g,kind,ff,tau=120.,theta=15.,flow_step=.01):
    h=.20
    n=int(1250/h);t=np.arange(n)*h
    F=np.where(t>=60.,flow_step,0.)
    T=np.zeros((n,2));U=T.copy();V=T.copy()
    stock=T.copy()
    K=np.array([g['L']['dl'],g['S']['ds']])
    ctl=np.array([tune(k,tau,theta)[kind] for k in K])
    inner=tune(1.,5.,1.)[kind]
    I=np.zeros(2);IF=np.zeros(2)
    for i in range(1,n):
        e=-T[i-1]
        desired=(F[i] if ff else 0.)+ctl[:,0]*(e+I)
        demand=np.clip(desired,-.1,.1)
        I+=h*e/ctl[:,1]*(np.abs(desired)<.1)
        err=demand-V[i-1]
        raw=inner[0]*(err+IF)
        U[i]=np.clip(raw,-.25,.25)
        IF+=h*err/inner[1]*(np.abs(raw)<.25)
        # Fractional holdup I_m obeys dI_m/dt=valve - delivered flow.
        stock[i]=stock[i-1]+h*((U[i-5] if i>=5 else 0)-V[i-1])
        V[i]=stock[i]/5.
        j=max(0,i-int(theta/h))
        target=np.array([g['L']['df']*F[j]+K[0]*V[j,0]+g['L']['ds']*V[j,1],g['S']['df']*F[j]+K[1]*V[j,1]+g['S']['dt']*T[j,0]])
        T[i]=T[i-1]+h*(target-T[i-1])/tau
    return dict(IAE_Ks=np.sum(abs(T),axis=0)*h,max_abs_K=np.max(abs(T),axis=0),max_abs_valve=np.max(abs(U),axis=0),final_K=T[-1],seconds=t[::5],outlet_K=T[::5],valve_fraction=U[::5])
def main():
    nom=value('economic')['nominal']['opt']['sol']
    sketch(*value('fixed_cores')['ratios'],variant='Reference pressures',filename='ratios_reference.png')
    sketch(*nom['ratios'],variant='Fixed-area optimisation')
    g=response()
    tests={}
    fig,axs=plt.subplots(1,2,figsize=(11,4.3),layout='constrained')
    for kind in ['SIMC','ZN']:
        for ff in [False,True]:
            key=kind+(' with ratio' if ff else ' feedback only')
            r=coupled(g,kind,ff);tests[key]=r
            for j,a in enumerate(axs):
                a.plot(r['seconds'],r['outlet_K'][:,j],color='#1a6470' if kind=='SIMC' else '#ac521c',ls='-' if ff else '--',label=key)
                a.set(xlim=(0,800),xlabel='Time (s)',ylabel='Outlet deviation (K)',title=['Liquefier L','Subcooler S'][j]);a.axhline(0,c='grey',lw=.5)
            print(key,r['IAE_Ks'],r['max_abs_K'],flush=True)
    axs[1].legend(fontsize=8)
    fig.suptitle('Coupled L and S response to +1% feed at 60 s   /   Assumed lags')
    fig.savefig(ROOT/'figures/coupled_PI.png',dpi=165);plt.close(fig)
    dump('coupled_PI',dict(gains=g,tests=tests))
if __name__=='__main__':main()
