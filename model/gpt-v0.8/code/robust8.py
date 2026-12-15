"""Unclipped frozen-branch stability tests, time-step checks, and feed-ramp sensitivity."""
from dynamic8 import *
from itertools import product
def branches():
    I=np.eye(11)
    for i,j,l in product([6,7],[8,10,7],[2,3]):
        T=np.array([I[i]-I[[6,7]].mean(0),I[j]-I[[8,10,7]].mean(0),I[l]-I[[2,3,3]].mean(0)])
        yield '-'.join(labels[k] for k in (i,j,l)),T
def state_matrix(m,method,Tp,Tc,dt=.05):
    # Forward-Euler transition in one unconstrained branch. States in order
    # are thermal, actuators, sensors, PI integrals and command delay queues.
    tau,dead,kp,ti=gains(method)
    lag=np.rint(dead/dt).astype(int)
    start=54+np.r_[0,np.cumsum(lag[:-1])];end=start+lag-1
    N=54+sum(lag);P=np.eye(N)
    H=m['A'][:,:11]+m['A'][:,31:]@Tp
    P[:11,:11]+=dt*H/m['C'][:,None]
    P[:11,11:27]=dt*m['A'][:,11:27]/m['C'][:,None]
    P[11:27,11:27]-=np.diag(dt/tau)
    P[np.arange(11,27),end]=dt/tau
    L=np.diag(dt/np.r_[np.full(6,15.),np.full(5,5.)])
    P[27:38,:11]=L;P[27:38,27:38]-=L
    E=-.1*(m['G'][:,:11]+m['G'][:,31:]@Tc)
    P[38:54,27:38]=dt/ti[:,None]*E
    P[38:54,11:27]=-np.diag(dt/ti)
    P[54:,54:]=np.diag(np.ones(N-55),-1)
    P[start,:]=0.
    P[start,11:27]=-np.diag(kp)
    P[start,27:38]=kp[:,None]*E
    P[start,38:54]=np.diag(kp)
    return P
def main():
 with threadpool_limits(limits=1):
    m=network(); eigen=[];sweep=[];step=[];test=value('dynamic8')['tests']
    for method in ['SIMC','slow','ZN']:
        for b1,Tp in branches():
            for b2,Tc in branches():
                P=state_matrix(m,method,Tp,Tc)
                e=np.linalg.eigvals(P)
                val=e[np.argmax(abs(e))]
                eigen.append(dict(method=method,plant=b1,control=b2,dimension=len(P),rho=abs(val),dominant_real=val.real,dominant_imag=val.imag))
        print(method,'worst spectral radius',max(i['rho'] for i in eigen if i['method']==method),flush=True)
        for name,d in cases():
            if name.startswith('feed1'):
                for seconds in [0.,2.,5.,10.,15.,20.,30.,45.,60.,90.,120.,180.]:
                    v,_=trial(m,d,seconds,method,seconds=600.)
                    sweep.append(dict(case=name,method=method,ramp_s=seconds,min_K=v['minimum_K'],limit=v['where'],below_s=v['time_below_2_s'],TV=v['command_TV_span'],peak_abs_K=v['peak_abs_product_K']))
    for label,v in test.items():
        if v['ramp_s']!=0 or v['method']=='fixed':continue
        d=dict(cases())[v['name']]
        small,_=trial(m,d,method=v['method'],dt=.025,seconds=200.)
        fine,_=trial(m,d,method=v['method'],dt=.0125,seconds=200.)
        coarse,_=trial(m,d,method=v['method'],seconds=200.)
        step.append(dict(label=label,coarse_K=coarse['minimum_K'],half_K=small['minimum_K'],quarter_K=fine['minimum_K'],
                drift_K=abs(coarse['minimum_K']-fine['minimum_K']),final_drift_K=abs(small['minimum_K']-fine['minimum_K']),
                switch=bool((coarse['minimum_K']>=2)!=(fine['minimum_K']>=2))))
    for k,data in [('poles8',eigen),('ramp8',sweep),('time8',step)]:
        save_csv(k,' '.join(data[0]),[v.values() for v in data])
    dump('robust8',dict(poles=eigen,sweep=sweep,step=step))
    print('Time step changes',max(v['drift_K'] for v in step),[v for v in step if v['switch']])
if __name__=='__main__':main()
