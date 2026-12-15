"""Reverse duty recursion. Temperatures K, pressures bar absolute, kg/s, kJ/kg, MW."""
from thermo import *
from functools import lru_cache
from scipy.interpolate import PchipInterpolator
def H(x,p,t):
    return flash(float(t),float(p),x)[0]/(1000*(M@x))
def Th(x,p,h):
    return inv(float(p),x,h*(1000*(M@x)))
def TS(x,p,s):
    return inv(float(p),x,s,1)
def compressor(x,p,t,ph,eta=.82):
    hi,si,vi=flash(t,p,x)[:3]
    if vi<1-1e-7:raise ValueError('wet suction')
    ts=TS(x,ph,si)
    w=(H(x,ph,ts)-H(x,p,t))/eta
    return w,Th(x,ph,H(x,p,t)+w)
@lru_cache(None)
def sat(i,p):
    return dew(p,[pr,pr,lr,sr][i])
def profile(hot,x,p,h0,tret,m,N,full):
    # Nodes uniform in hot temperature. Independent hot flashes summed by heat coordinate.
    fv=np.linspace(0,1,N+1)
    ts=[];q=np.zeros(N+1)
    for name,y,ph,ti,to,mh in hot:
        T=to+(ti-to)*fv
        ts.append(T)
        hv=np.array([H(y,ph,a) for a in T])
        q+=mh*(hv-hv[0])/1000
    Q=q[-1]
    hc=h0+1000*q/m
    cold=np.array([Th(x,p,u) for u in hc])
    dt=np.min(np.array(ts),axis=0)-cold
    UA=None
    if min(dt)>1e-6:
        UA=0.
        for dq,a,b0 in zip(np.diff(q),dt[:-1],dt[1:]):
            UA+=dq*(log(b0/a)/(b0-a) if abs(b0-a)>1e-9 else 1/a)
    res=dict(UA_MW_K=UA,min_K=dt.min(),pinch_fraction_from_cold=q[dt.argmin()]/Q,Q_MW=Q,energy_MW=Q-m*(H(x,p,tret)-h0)/1000)
    if full:res.update(q_MW=q,cold_C=cold-C,hot_C={u[0]:T-C for u,T in zip(hot,ts)},gap_K=dt)
    return res
P0=[21.,8.7,3.3,20.,4.,44.01325,4.11325,15.]
P1=[26.,8.7,3.3,20.,3.,44.01325,2.5,15.]
def calc(P=P1,returns=(-7.,-32.,-56.,-83.),ends=(-21.,-53.,-80.,-155.),water=6.,feedT=30.,F=feed,X=z,N=12,full=False,swout=None,rec=.76,eta=.82,drive=.97):
    pa,am,al,pl,ll,ps,sl,sm=P
    a,b1,l,s=np.array(ends)+C
    ca,cb,cl,cs=np.array(returns)+C
    tw=water+C
    g0=tw+6. if swout==None else swout+C
    cooler=tw+6.
    scrubt=a-6.
    f2,z2=scrub(F,X)
    report={}
    def stage(k,hot,x,ph,p,ti,to,ret,recovered=0.):
        # own subcooling duty is proportional to cycle circulation.
        hin=H(x,ph,ti)
        h0=H(x,ph,to)-recovered
        hv=H(x,p,ret)
        ext=sum(m*(H(y,h,t)-H(y,h,u)) for label,y,h,t,u,m in hot)
        m=ext/(hv-hin+recovered)
        if m<=0:raise ValueError('nonpositive net refrigeration')
        lst=hot+[(k+' supply',x,ph,ti,to,m)]
        td=Th(x,p,h0)
        row=dict(kg_s=m,mol_s=m/(M@x),return_C=ret-C,letdown_C=td-C,letdown_beta=flash(td,p,x)[2],superheat_K=ret-sat('ABLS'.index(k),p),cold_end_K=to-td,hot_end_K=min(t[3] for t in lst)-ret,pressure_bar=p,supply_bar=ph)
        if N:row.update(profile(lst,x,p,h0,ret,m,N,full))
        report[k]=row
        return m
    # SR expander to 10 bar followed by final JT
    tex=TS(sr,10.,flash(s,ps,sr)[1])
    wx=rec*(H(sr,ps,s)-H(sr,10.,tex))
    ms=stage('S',[('NG',z2,62.,l,s,f2)],sr,ps,sl,l,s,cs,wx)
    ml=stage('L',[('NG',z2,62.,b1,l,f2),('SR',sr,ps,b1,l,ms)],lr,pl,ll,b1,l,cl)
    mb=stage('B',[('NG',z2,62.,scrubt,b1,f2),('SR',sr,ps,a,b1,ms),('LR',lr,pl,a,b1,ml)],pr,pa,al,a,b1,cb)
    ma=stage('A',[('NG',X,62.,g0,a,F),('SR',sr,ps,cooler,a,ms),('LR',lr,pl,cooler,a,ml),('PR to B',pr,pa,cooler,a,mb)],pr,pa,am,cooler,a,ca)
    ww,td=compressor(pr,al,cb,am,eta)
    mix=Th(pr,am,(mb*H(pr,am,td)+ma*H(pr,am,ca))/(ma+mb))
    wp,tp=compressor(pr,am,mix,pa,eta)
    wl,tl=compressor(lr,ll,cl,pl,eta)
    ws1,ts1=compressor(sr,sl,cs,sm,eta)
    if ts1<cooler:raise ValueError("intercooler would heat")
    ws2,ts2=compressor(sr,sm,cooler,ps,eta)
    shaft=np.array([ww*mb+wp*(ma+mb),wl*ml,ws1*ms+ws2*ms])/1000
    motor=shaft/drive
    work=shaft.sum()-ms*wx/1000
    report.update(shaft_MW=shaft,motor_MW=motor,driver_margin_MW=np.array([65,32,65])-motor,net_MW=work,recovery_MW=ms*wx/1000,kWh_t=work*1000/(3.6*f2),
       discharge_C=np.array([td,tp,tl,ts1,ts2])-C,interstage_mix_C=mix-C,PR_aftercooler_indicator=flash(cooler,pa,pr)[2],flows=np.array([ma,mb,ml,ms]),input=dict(P=P,returns_C=returns,ends_C=ends,water_C=water,feed_C=feedT,F=F,x=X,feedcooled_C=g0-C,rec=rec))
    if eta!=.82 or drive!=.97:report["input"].update(eta=eta,drive=drive)
    return report
