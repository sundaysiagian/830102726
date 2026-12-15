"""C1 independent water flow problem, fixed UA operation."""
from cascade import H
from basis import *
import casadi as ca
from scipy.optimize import brentq
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
plt.rcParams.update({'font.size':9,'axes.spines.top':False,'axes.spines.right':False,'figure.dpi':130})
opts={'ipopt.print_level':0,'ipopt.sb':'yes','ipopt.tol':1e-9,'ipopt.max_iter':300,'print_time':False}
U=.88
def duty(t,m=feed,ti=30.,x=z):
    return m*(H(x,62.,ti+C)-H(x,62.,t+C))/1000
def need(q,dt1,dt2):
    if min(dt1,dt2)<=1e-6:return np.inf
    return q*np.log(dt1/dt2)/(dt1-dt2) if abs(dt1-dt2)>1e-8 else q/dt1
def operating(w,f=1.,m=feed,ti=30.,sw=6.,x=z):
    def res(t):
        q=duty(t,m,ti,x)
        return need(q,ti-sw-250*q/w,t-sw)-U*f
    t=brentq(res,sw+.0001,ti,xtol=1e-10)
    return t,sw+250*duty(t,m,ti,x)/w
def opt(m=feed,ti=30.,sw=6.,x=z):
    # At the economic limit t=12, the monotonic heat duty is known exactly.
    q=duty(12.,m,ti,x)
    v=ca.MX.sym('v',2)
    w,f=v[0]*300,v[1]
    c=12-sw
    a=ti-sw-250*q/w
    # positive terminal gaps. Use log mean at the specified gas temperature.
    ua=q*ca.log(a/c)/(a-c)
    g=ca.vertcat(U*f-ua,10.-250*q/w,a-2.,c-2.)
    solver=ca.nlpsol('feed','ipopt',dict(x=v,f=w/300.,g=g),opts)
    lower=max(100.,250*q/(ti-12-.001))
    runs=[]
    for start in [[1.,.9],[1.95,.65],[3.4,.97]]:
        r=solver(x0=start,lbx=[lower/300,.5],ubx=[4,1],lbg=0,ubg=ca.inf)
        w0,f0=r['x'].full().ravel()
        feasible=solver.stats()['success'] and min(r['g'].full().ravel())>=-1e-6
        runs.append(dict(water_kg_s=300*w0,bank=f0,ok=bool(feasible),status=solver.stats()['return_status'],slacks=r['g'].full().ravel()))
    good=[d for d in runs if d['ok']]
    row=dict(Q_target_MW=q,starts=runs,inputs=[m,ti,sw],feasible=bool(good))
    if good:
        w=min(d['water_kg_s'] for d in good)
        f=need(q,ti-sw-250*q/w,c)/U
        row.update(water_kg_s=w,fraction=f,operation_C=operating(w,f,m,ti,sw,x))
    return row
def main():
    base=opt()
    w=base['water_kg_s'];f=base['fraction']
    cases={}
    for name,m,ti,sw in [('low_F',.9*feed,30.,6.),('high_F',1.1*feed,30.,6.),('low_T',feed,27.,6.),('high_T',feed,33.,6.),('winter',feed,30.,3.),('summer',feed,30.,9.)]:
        row=opt(m,ti,sw)
        t,u=operating(w,f,m,ti,sw)
        row.update(hold_C=[t,u],loss_kg_s=w-row['water_kg_s'] if row['feasible'] and t<=12+1e-6 and u<=sw+10+1e-6 else None)
        cases[name]=row
    ws=np.linspace(150,620,65)
    fs=np.linspace(.55,1.,32)
    T=np.array([[operating(wi,fi)[0] for wi in ws] for fi in fs])
    Wout=np.array([operating(wi)[1] for wi in ws])
    q=base['Q_target_MW']
    exact=max(25*q,brentq(lambda wi:need(q,24-250*q/wi,6)-U,250*q/17.999,1200))
    dump('C1',dict(nominal=base,disturbances=cases,scalar_water_kg_s=exact,verification_difference=w-exact,plus_minus_water_C=[operating(w*r) for r in [.9,1.1]]))
    fig,ax=plt.subplots(figsize=(7,4.3),layout='constrained')
    cs=ax.contourf(ws,fs,T,18,cmap='viridis')
    fig.colorbar(cs,ax=ax,label='Feed outlet (°C)')
    ax.contour(ws,fs,T,levels=[12],colors='white',linewidths=2)
    ax.axvline(q*25,color='orange',ls='--',label='Water cap at target')
    ax.scatter(w,f,color='red',edgecolor='white',s=55,label='Minimum water',zorder=5,clip_on=False)
    ax.set(xlabel='Seawater flow (kg/s)',ylabel='Online UA fraction',title='Feed cooler  |  White curve gives 12 °C gas')
    ax.legend()
    fig.savefig(ROOT/'figures/C1_contour.png');plt.close(fig)
    fig,ax=plt.subplots(figsize=(7,4),layout='constrained')
    ax.plot(T[-1],ws,color='#0b6773',lw=2,label='Water use')
    for x0,lab,col in [(12,'Gas limit','#c84830'),(8,'Cold gap limit','#605092')]:
        ax.axvline(x0,label=lab,color=col,ls='--')
    ax.axhline(100,label='Flow bounds',ls=':',color='k');ax.axhline(1200,ls=':',color='k')
    ax.plot(T[-1],[25*duty(t) for t in T[-1]],label='10 K water-rise limit',color='#dc882c')
    ax.plot(T[-1],[250*duty(t)/22 for t in T[-1]],label='2 K hot gap',color='#76776f')
    ax.scatter(12,w,color='red')
    ax.set(xlabel='Gas outlet (°C)',ylabel='Seawater flow (kg/s)',title='Feed cooler  |  All banks online')
    ax.legend(ncol=2);fig.savefig(ROOT/'figures/C1_cost.png');plt.close(fig)
    print('C1',base,exact,[(k,v['feasible']) for k,v in cases.items()])
if __name__=='__main__':main()
