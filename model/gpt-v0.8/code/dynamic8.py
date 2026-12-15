"""Piecewise linear coupled thermal and actuator dynamics around the guarded operating point."""
from kernel8 import *
from tuning import tune

@njit(cache=True)
def ties(x):
    return np.array([min(x[6],x[7])-(x[6]+x[7])/2,
       min(x[8],x[10],x[7])-(x[8]+x[10]+x[7])/3,min(x[2],x[3])-(x[2]+2*x[3])/3])

def network():
    b=value('kernel8');r=b['ref'];a=b['linear']
    x=np.array(r['z']);Y=np.array(a['Jy']);A=np.array(a['Jr']);y=np.array(a['signals'])
    Ceff=-np.diag(A)*np.r_[np.full(6,120.),np.full(5,40.)]
    Ta=(x[6]+x[0])/2;Tb=(x[0]+x[2])/2
    for j,m,T in [(0,90000,Ta),(2,70000,Tb)]:
        area=np.asarray(a['U'][j:j+2])
        Ceff[j:j+2]=m*cp_al(T)*1e-6*area/sum(area)
    # Eleven zero-storage targets, 3 reserve targets, 2 SOC coordinates
    D=np.vstack((A,Y[[0,3,10]],np.eye(34)[[16,21]]))
    H=np.array(value('soc_operating')['H'])[:,2:]/[.1*feed,3.,3.,.005]
    D[14,27:31]=coldfeed*H[0]
    D[14,27]-=x[16]/feed
    D[15,27:31]=H[1]
    B=D[:,11:27];width=np.array(r['hi'])-r['lo']
    norm=np.linalg.norm(B*width,axis=1)
    Bn=B*width/norm[:,None]
    G=-np.linalg.solve(Bn,D/norm[:,None])*width[:,None]
    assert abs(B@G+D).max()<1e-7
    return dict(x=x,A=A,Y=Y,y=y,C=Ceff,lo=np.array(r['lo'])-x[11:27],hi=np.array(r['hi'])-x[11:27],
                G=G,B=B,cond=np.linalg.cond(Bn),meanK=[Ta,Tb],cp=[cp_al(Ta),cp_al(Tb)])
def gains(method):
    tau=np.full(16,5.);tau[6:11]=10.
    dead=tau/5
    pi=[]
    for t,h in zip(tau,dead):
        pi.append([t/(4*h),min(t,16*h)] if method=='slow' else tune(1.,t,h)[method if method!='fixed' else 'SIMC'])
    kp,ti=np.array(pi).T
    return tau,dead,kp.copy(),ti.copy()

@njit(cache=True)
def propagate(A,Y,G,lo,hi,Ceff,tau,lag,kp,Ti,base,F2,dt,n,shock,ramp,beta,only,delayT):
    # Empty initial deviations. With I=tau*u, dI/dt=delayed command - actual flow.
    # Pressure loops use an analogous scalar lag without interpreting I as mass.
    v=np.zeros((n,34));cmd=np.zeros((n,16));sp=np.zeros((n,16))
    intg=np.zeros(16);sat=0;zreq=np.zeros(34);rr=np.zeros((n,2));Tlag=np.zeros(11)
    for i in range(n):
        frac=1. if not ramp else min(1.,i*dt/ramp)
        v[i,27:31]=shock*frac
        v[i,31:]=ties(v[i])
        zreq[27:31]=v[i,27:31]
        target=np.zeros(11);target[7:]=v[i,29]
        zreq[:11]=target+beta*(target-Tlag)
        zreq[31:]=ties(zreq)
        u=G@zreq
        if only:
            u[:]=0.
            for j in (4,5):u[j]=base[11+j]*v[i,27]/base[27]
        # Each manipulated mass setpoint is implemented by its one ratio station.
        ng=F2*(1.+v[i,27]/base[27])
        for k in range(2):
            j=k+4
            rr[i,k]=min(hi[j]+base[11+j],max(lo[j]+base[11+j],base[11+j]+u[j]))/ng
            u[j]=rr[i,k]*ng-base[11+j]
        for j in range(16):
            sp[i,j]=min(hi[j],max(lo[j],u[j]))
            err=sp[i,j]-v[i,11+j]
            raw=kp[j]*(err+intg[j])
            cmd[i,j]=min(hi[j],max(lo[j],raw))
            if abs(raw-cmd[i,j])>1e-10:sat+=1
            if (raw-cmd[i,j])*err<=0.:
                intg[j]+=dt*err/Ti[j]
            if i+1<n:
                incoming=cmd[i-lag[j],j] if i>=lag[j] else 0.
                v[i+1,11+j]=v[i,11+j]+dt*(incoming-v[i,11+j])/tau[j]
        if i+1<n:
            v[i+1,:11]=v[i,:11]+dt*(A@v[i])/Ceff
            Tlag+=dt*(v[i,:11]-Tlag)/delayT
    return v,cmd,sp,rr,sat

def trial(m,shock,ramp=0.,method='SIMC',dt=.05,seconds=1200.,change='base',factor=1.):
    tau,dead,kp,ti=gains(method)
    beta=.1;sen=np.r_[np.full(6,15.),np.full(5,5.)]
    c=m['C'].copy()
    if change=='lag':tau*=factor
    if change=='delay':dead*=factor
    if change=='trim':beta*=factor
    if change=='sensor':sen*=factor
    if change=='all120':c[:6]=-120*np.diag(m['A'])[:6]
    if change=='A':c[:2]*=factor
    if change=='B':c[2:4]*=factor
    if change=='LS':c[4:6]*=factor
    if change=='water':c[6:]*=factor
    if change=='Al':c[:4]*=factor
    lag=np.rint(dead/dt).astype(np.int64);assert abs(lag*dt-dead).max()<1.e-10
    n=round(seconds/dt)+1
    x=m['x'];v,cmd,sp,rr,sat=propagate(m['A'],m['Y'],m['G'],m['lo'],m['hi'],c,tau,lag,kp,ti,x,coldfeed,dt,n,np.asarray(shock,dtype=float),float(ramp),beta,method=='fixed',sen)
    y=m['y']+v@m['Y'].T
    assert np.all(np.isfinite(y)) and (v[:,11:27]>=m['lo']-1.e-8).all() and (v[:,11:27]<=m['hi']+1.e-8).all()
    thermal=np.min(y[:,:17],axis=1);j=np.argmin(thermal)
    drive=np.min([65.,32.,65.]-y[:,22:25])
    act=(v[:,15:17]+x[15:17])/(coldfeed*(1+v[:,27:28]/feed))
    ue=np.abs(v[:,11:27]-sp)/(m['hi']-m['lo'])
    tt=np.arange(n)*dt
    norm=np.sum(abs(np.diff(cmd,axis=0))/(m['hi']-m['lo']))
    size=np.max(abs(v[:,5]));den=max(size*.02,.0001)
    def settle(sig,tol):
        ix=np.flatnonzero(abs(sig)>tol)
        return 0. if not len(ix) else (None if ix[-1]==n-1 else float(tt[ix[-1]+1]))
    # Inventory held in the feed manifold is accounted for by the opposite buffer change.
    ix=np.r_[0:6,11:16]
    mass=0.
    for k in ix:
        flows=np.r_[np.zeros(lag[k]),cmd[:-lag[k],k]]-v[:,11+k]
        mass=max(mass,abs(np.cumsum(flows[:-1])*dt-tau[k]*v[1:,11+k]).max())
    err=np.cumsum(y[:-1,30])*dt-v[1:,:11]@c
    s=dict(method=method,ramp_s=ramp,change=change,factor=factor,dt_s=dt,minimum_K=thermal[j],where=signals[np.argmin(y[j,:17])],
       first_min_s=tt[j],min_dry_K=y[:,:6].min(),min_gap_K=y[:,6:17].min(),time_below_2_s=dt*sum(thermal[:-1]<2.),
       peak_abs_product_K=size,product_IAE_Ks=dt*sum(abs(v[:-1,5])),product_settling_s=settle(v[:,5],den),
       product_end_K=v[-1,5],ratio_error_peak=abs(act-rr).max(),R1_end=act[-1,0],R2_end=act[-1,1],
       PI_IAE_span_s=dt*ue[:-1].sum(),command_TV_span=norm,sat_loop_s=sat*dt,min_motor_spare_MWe=drive,
       max_water_m3h=y[:,27].max(),max_header_rise_K=y[:,28].max(),max_rise_K=y[:,17:22].max(),min_liquid_K=y[:,33].min(),
       mass_error_kg=mass,energy_error_MJ=abs(err).max(),peak_net_MW=max(y[:,25]),end_net_MW=y[-1,25],max_T_departure_K=abs(v[:,:11]).max(),
       peak_loop_inventory_kg=abs(v[:,11:17]*tau[:6]).max(),max_SP_mismatch_span_end=ue[-1].max(),min_S_gap_K=y[:,11].min())
    s['screen']=bool(thermal[j]>=2 and drive>=0 and s['max_water_m3h']<=51000 and s['max_header_rise_K']<=10 and s['min_liquid_K']>=0)
    return s,dict(v=v,cmd=cmd,sp=sp,y=y,rr=rr,act=act,t=tt,thermal=thermal)
def cases():
    base=np.array([feed*.005,.25,.10,.0001])
    for j,name in enumerate(['feed','gas','sea','C2','joint','feed1']):
        v=base*np.eye(4)[j] if j<4 else (base if j==4 else np.array([feed*.01,0,0,0]))
        for sign in [-1,1]:
            yield name+('+' if sign>0 else '-'),v*sign
def main():
 with threadpool_limits(limits=1):
    m=network()
    print('Thermal weights',m['C'],'Scaled conditioning',m['cond'],flush=True)
    tests={};params=[];paths=[];extra=[];probes=[];timing={}
    methods=['fixed','SIMC','slow','ZN']
    for k in methods:
        tau,dead,K,T=gains(k)
        for i,tag in enumerate(actions):params.append([k,tag,tau[i],dead[i],K[i],T[i],m['lo'][i]+m['x'][11+i],m['hi'][i]+m['x'][11+i]])
    for name,d in cases():
        for ramp in [0.,180.]:
            for met in methods:
                label=name+'_'+str(int(ramp))+'_'+met
                a,b=trial(m,d,ramp,met)
                tests[label]=dict(name=name,**a)
                if name in ['joint+','joint-','feed1+','feed1-'] and met=='SIMC':
                    small,_=trial(m,d,ramp,met,.025)
                    timing[label]={k:abs(small[k]-a[k]) for k in ['minimum_K','peak_abs_product_K','product_IAE_Ks','PI_IAE_span_s']}
                if name in ['joint+','joint-','feed1+','feed1-']:
                    for i in np.unique(np.r_[0:len(b['t']):20,np.argmin(b['thermal']),np.argmax(abs(b['v'][:,5]))]):
                        paths.append([label,b['t'][i],b['thermal'][i],b['v'][i,5],*b['rr'][i],*b['act'][i],b['y'][i,25],b['y'][i,27],*b['v'][i,:11]])
                if met=='SIMC' or (name=='joint+' and ramp==0):
                    for event,i in [('limiting',np.argmin(b['thermal'])),('end',-1),('peak',np.argmax(abs(b['v'][:,5])))]:
                        probes.append(dict(label=label,event=event,s=b['t'][i],v=b['v'][i],signals=b['y'][i]))
        print(name, [round(tests[name+'_0_'+k]['minimum_K'],5) for k in methods],flush=True)
    for name,d in cases():
        if name not in ['joint+','joint-']:continue
        for ch in ['lag','delay','sensor','trim','A','B','LS','water','Al','all120']:
            for f in ([1.] if ch=='all120' else [.9,1.1]):
                a,_=trial(m,d,0,'SIMC',change=ch,factor=f)
                extra.append(dict(name=name,**a))
    hdr=' '.join(next(iter(tests.values())).keys())
    save_csv('trials8','label '+hdr,[[k,*v.values()] for k,v in tests.items()])
    save_csv('robust8',hdr,[v.values() for v in extra])
    save_csv('tuning8','method action tau_s delay_s Kp Ti_s low high',params)
    save_csv('trace8','label t_s minimum_K product_delta_K R1_SP R2_SP R1_PV R2_PV net_MW water_m3h '+' '.join('delta_K_'+k for k in labels),paths)
    save_csv('gain8','action '+' '.join(['T_'+k for k in labels]+external+['tieANG','tieAMR','tieL']),[[k,*row[:11],*row[27:]] for k,row in zip(actions,m['G'])])
    dump('dynamic8',dict(tests=tests,robust=extra,stepcheck=timing,probes=probes,model=m,disturbances=dict(cases()),tuning=params))
if __name__=='__main__':main()
