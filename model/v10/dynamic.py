"""Linearized material and thermal balances, using the team's PI rules."""
from control import load
from plant import *
from tuning import simc_pi,zn_pi
def trace(k,tau,theta,dist):
    # isolated loop with two load tests in parallel; exact ZOH plant propagation
    nd=30
    dt=theta/nd
    n=int(max(35*theta,8*tau)/dt)+1
    t=np.arange(n)*dt
    hist={}
    for method,rule in [('SIMC',simc_pi),('ZN',zn_pi)]:
        kc,ti=rule(k,tau,theta)
        y=np.zeros((n,2));u=y.copy();I=np.zeros(2)
        decay=np.exp(-dt/tau)
        for j in range(1,n):
            I-=dt*y[j-1]
            u[j-1]=kc*(-y[j-1]+I/ti)
            y[j]=decay*y[j-1]+(1-decay)*(dist+k*u[max(0,j-1-nd)])
        keep=np.unique(np.r_[np.arange(0,min(n,nd*20),3),np.linspace(0,n-1,300).astype(int)])
        hist[method]=dict(Kc=kc,Ti_s=ti,IAE=np.sum(abs(y),axis=0)*dt,
            peakMV=np.max(abs(u),axis=0),time_s=t[keep],out=y[keep])
    return dict(k=k,tau=tau,theta=theta,loads=dist,curves=hist)
def dynamics():
    choose('PR')
    r,g,ff=map(load,['mode_I','rga','ratios'])
    F=r['F'];p=r['point'];S=r['streams']
    A=np.array(g['G']);D=np.array(g['Dy'])
    q=r['Q']
    q=[q['NGPC-MP']+q['RPC-MP'],q['NGPC-LP']+q['RPC-LP'],q['LCHX'],q['SCHX']]
    C=np.array([90*.9,70*.9,180*.8,450*27/55*.65])
    W=np.array(q)/(-np.diff(r['Tng']))
    z={}
    # Pipe transport evaluated at the outlet, before the transmitter.
    def transit(name,c,f,diam,length):
        s=S[name]
        v=site.call('volume',pts=[[JZ[c],s['T'],s['P'],s['phase']]])[0]
        return np.pi*diam**2*length/(4*v*f)
    for i,(name,c,flow) in enumerate([('prMPv','pr',F['pr1']),('prLPv','pr',F['pr2']),
        ('lrRet','lr',F['lr']),('srRet','sr',F['sr']),('ng4','ng',FN)]):
        j=min(i,3)
        tau=C[j]/W[j]
        delay=transit(name,c,flow,.3 if c=='ng' else .9,20)
        k=A[i,5+i] if i<4 else A[i,3]*1e6
        z[g['y'][i]]=dict(stream=name,cap_MJ_K=C[j],W_MW_K=W[j],**trace(k,tau,delay,D[i,:2]*[.01*FN,1.]))
    for i,(name,c,flow) in enumerate([('prLPv','pr',F['pr2']),('lrRet','lr',F['lr']),('srRet','sr',F['sr'])]):
        # Isothermal vapour buffer, withdrawal proportional to pressure.
        tau=transit(name,c,flow,3.,6.)
        theta=transit(name,c,flow,.9,20)
        z[g['y'][5+i]]=dict(stream=name,**trace(A[5+i,9+i],tau,theta,D[5+i,:2]*[.01*FN,1.]))
    for i,k in enumerate(['FF-1','FF-2','FF-3']):
        u=ff[k]
        # Hypothetical well-mixed inventory with makeup equal to a loss.
        # CV is methane mole fraction. Input is methane content of the replacement,
        # NOT position of rv-*. Replacement rate alone has zero steady gain.
        tau=u['M_mol']/u['diagnostic_mol_s']
        z[k]=dict(tau=tau,theta=np.pi*.025**2*15/4/(u['sizing']['Q_m3_h']/3600),
             steady_gain_ratio=0.,M=u['M_mol'],m=u['diagnostic_mol_s'])
    # Downstream level linearization: A dh/dt=qin-q0 sqrt(h/h0)
    levels={}
    for name,c,f in [('prJT1','pr',F['pr1']),('prJT2','pr',F['pr2']),('lrJT','lr',F['lr']),('srJT','sr',F['sr'])]:
        s=S[name]
        b=site.flash([(JZ[c],s['T'],s['P'])])[0]
        vl=site.call('volume',pts=[[b['x'],s['T'],s['P'],'L']])[0]
        q0=f*(1-b['beta'])*vl
        levels[name]=dict(q_liq=q0,tau=2*10/q0,liquid_mol_s=f*(1-b['beta']),vapour_mol_s=f*b['beta'])
    save('dynamics',dict(loops=z,drums=levels))
if __name__=='__main__':dynamics()
