"""Local dynamic reduction of the guarded PR76 network. No new optimisation is used to form a controller move."""
from hardware import *
from cascade import compressor, TS
from dispatch import replay
from validate5 import save_csv
from site5 import SP,gsw
from scipy.optimize import brentq
from functools import lru_cache
from time import perf_counter
import json
waterkeys=['C1','C6 PR.H','C6 LR.H','C6 SR.M','C6 SR.H']
labels=tags+['C1','PRcool','LRcool','SRinter','SRcool']
actions=['m'+k for k in tags]+['pA','pB','pL','pS','pI']+['water_'+k for k in labels[6:]]
external=['feed_kg_s','gas_K','sea_K','xC2']
signals=['dry_'+k for k in tags]+['gap_'+k for k in tags]+['gap_'+k for k in labels[6:]]+['rise_'+k for k in labels[6:]]+['PR_MWe','LR_MWe','SR_MWe','net_MW','recovery_MW','header_m3_h','header_K','export_MW','available_MW','mass_kg_s','max_component_mol_s','PR_liquid_margin_K']
SA=gsw.SR_from_SP(SP)
@njit(cache=True)
def hotpath(x,p,t0,t1,k,n):
    y=np.empty(n+1)
    for i in range(n+1):
        t=t0+(t1-t0)*i/n
        y[i]=flash_k(t,p,x,k)[0]/(1000*(x@M))
    return y
def cp_al(T):
    assert 4<=T<=300
    return 10**np.polynomial.polynomial.polyval(np.log10(T),[46.6467,-314.292,866.662,-1298.3,1162.27,-637.795,210.351,-38.3094,2.96344])
def sw_h(K):return gsw.enthalpy_t_exact(SA,K-C,0.)
def sw_t(T,dh):
    t=T+dh/4000.
    for _ in range(3):t=t+(dh-(sw_h(t)-sw_h(T)))/gsw.cp_t_exact(SA,t-C,0.)
    return t
@lru_cache(None)
def bubble():
    return brentq(lambda T:flash(T,26.,pr)[2]-1e-6,245.,330.)
def initialize():
    t=value('envelope')['nominal'][-1]['tests']['0.2']
    m=Fixed('nominal');sol=t['candidate']
    r=replay(m,dict(u=sol['u'],net_MW=sol['net_MW']),True)
    assert r['accepted']
    sw=r['ledger']['water']
    q=np.array([r['branches'][k]['Q_MW'] for k in tags]+[sw[k]['duty_MW'] for k in waterkeys])
    t0=C+6.
    water=q[6:]*1.e6/(sw_h(t0+np.array([8.,6.,6.,6.,6.]))-sw_h(t0))
    cap=np.array([1200.]+[r['c6'][k]['max_water'] for k in waterkeys[1:]])
    ucap=np.array([.88]+[r['c6'][k]['max_UA'] for k in waterkeys[1:]])
    z0=np.r_[np.array([-21.,-21.,-53.,-53.,-80.,-155.,12.,12.,12.,12.,12.])+C,sol['u'],water,feed,303.15,279.15,.057]
    ref=dict(z=z0,q=q,areas=np.array([m.areas[k] for k in tags]),cap=ucap,lo=np.r_[m.min,100.,np.ones(4)],hi=np.r_[m.max,cap],prior=r['net_MW'])
    return ref
def evaluate(zv,Q,n=96,shift=None):
    """At specified hot outlet states and transferred duties return hot release, required conductances and margins."""
    a,am,b,bm,l,s,tin,r0,l0,si,s0=zv[:11]
    ma,mar,mb,mbr,ml,ms,pa,pb,pl,ps,pi=zv[11:22];Msw=zv[22:27]
    F,TF,TW,c2=zv[27:31];X=z+(c2-z[1])*np.array([-1.,1.,0.,0.])
    f,x=scrub(F,X)
    mw=np.array([ma,mar,mb,mbr,ml,ms])
    k=fitted()
    rec=.76*(H(sr,44.01325,s)-H(sr,10.,TS(sr,10.,flash(s,44.01325,sr)[1])))
    assert rec>0
    # Paths are specified from cold end to warm end. Include self-cooling at HP in each core.
    pA=ma+mar;pB=mb+mbr
    hot=[[(X,62.,a,tin,F),(pr,26.,a,r0,ma)],
         [(lr,20.,am,l0,ml),(sr,44.01325,am,s0,ms),(pr,26.,am,r0,pB+mar)],
         [(x,62.,b,a-6.,f),(pr,26.,b,am,mb)],
         [(lr,20.,bm,am,ml),(sr,44.01325,bm,am,ms),(pr,26.,bm,am,mbr)],
         [(x,62.,l,b,f),(sr,44.01325,l,bm,ms),(lr,20.,l,bm,ml)],
         [(x,62.,s,l,f),(sr,44.01325,s,l,ms)]]
    u=[];hotQ=[];gap=[];dry=[];hr=[];rise=[];loc=[]
    for j,streams in enumerate(hot):
        co=[pr,pr,pr,pr,lr,sr][j]
        pp=[pa,pa,pb,pb,pl,ps][j]
        hp=[26.,26.,26.,26.,20.,44.01325][j]
        N=n
        ht=np.zeros(N+1);T=np.full(N+1,1.e4)
        for gas,ph,ti,th,flow in streams:
            dh=hotpath(gas,ph,ti,th,k,N)
            ht+=flow*(dh-dh[0])*.001
            T=np.minimum(T,np.linspace(ti,th,N+1))
        # Split nonsmooth ties into a smooth endpoint mean and an auxiliary
        # correction (minimum minus mean). Physical replays use the true minimum.
        if shift is not None and j in (0,1,4):
            tbar=np.mean([stream[3] for stream in streams])+shift[{0:0,1:1,4:2}[j]]
            T=np.linspace(zv[j],tbar,N+1)
        assert np.min(np.diff(ht))>0
        cold_h=H(co,hp,zv[j])-(rec if j==5 else 0.)+1.e3*Q[j]/mw[j]*ht/ht[-1]
        tab=tables()[levels[j]];temp=tab.evaluate(pp,cold_h,True)[0]
        dt=T-temp
        if min(dt)<.16:raise ValueError('near temperature crossing in '+tags[j])
        hr.append(cold_h[-1]);dry.append(temp[-1]-tab.sat(pp))
        gap.append(min(dt));loc.append(int(np.argmin(dt)));hotQ.append(ht[-1])
        u.append(np.diff(ht)@gapmean(dt)[0]*Q[j]/ht[-1])
    hb=(hr[2]*mb+hr[3]*mbr)/pB
    w1,td=compressor(pr,pb,Th(pr,pb,hb),pa)
    mh=(hr[0]*ma+hr[1]*mar+(hb+w1)*pB)/(pA+pB)
    w2,tp=compressor(pr,pa,Th(pr,pa,mh),26.)
    w3,tl=compressor(lr,pl,Th(lr,pl,hr[4]),20.)
    w4,tm=compressor(sr,ps,Th(sr,ps,hr[5]),pi)
    w5,ts=compressor(sr,pi,si,44.01325)
    shaft=np.array([w1*pB+w2*(pA+pB),w3*ml,(w4+w5)*ms])*.001
    turbine=rec*ms*.001;net=sum(shaft)-turbine
    coolers=[(X,62.,tin,TF,F),(pr,26.,r0,tp,pA+pB),(lr,20.,l0,tl,ml),(sr,pi,si,tm,ms),(sr,44.01325,s0,ts,ms)]
    for j,(gas,ph,ti,th,flow) in enumerate(coolers):
        N=max(n,384 if not j else 96)
        dh=hotpath(gas,ph,ti,th,k,N)
        path=(dh-dh[0])*flow*.001
        assert path[-1]>0 and np.min(np.diff(path))>0
        heat=path*(Q[j+6]/path[-1])
        cold=sw_t(TW,1e6*heat/Msw[j])
        dt=np.linspace(ti,th,N+1)-cold
        if min(dt)<.16:raise ValueError('water temperature crossing')
        hotQ.append(path[-1]);gap.append(min(dt));rise.append(cold[-1]-TW)
        u.append(np.diff(heat)@gapmean(dt)[0])
    mix=sw_t(TW,1.e6*sum(Q[6:])/sum(Msw))
    vol=3600.*sum(Msw)/gsw.rho_t_exact(SA,mix-C,0.)
    # The external scrub is cut out of the transient boundary.
    export=(F*(H(X,62.,TF)-H(X,62.,a))+f*(H(x,62.,a-6.)-H(x,62.,s)))*.001
    supply=net+export-sum(Q[6:])
    imbalance=np.array(hotQ)-Q
    assert abs(sum(imbalance)-supply)<1.e-6
    cut=F-f;mass=F-f-cut
    comp=F*X/(M@X)-f*x/(M@x)-np.array([0.,0.,cut/M[2],0.])
    y=np.r_[dry,gap,rise,shaft/.97,net,turbine,vol,mix-TW,export,supply,mass,max(abs(comp)),bubble()-r0]
    assert len(y)==len(signals) and max(abs(comp))<1.e-7
    return np.array(u),imbalance,y,loc
def tangent(ref,scale=1.):
    x=ref['z'];q=ref['q']
    U,r,y,loc=evaluate(x,q)
    assert np.max(abs(r))<1.e-6 and np.max(abs(U[:6]-ref['areas']))<1.e-6
    assert min(ref['cap']-U[6:])>=0 and min(x[11:27]-ref['lo'])>=0 and min(ref['hi']-x[11:27])>=0
    assert abs(y[25]-ref['prior'])<1.e-6
    xq=np.r_[x,np.zeros(3),q];dx=np.r_[np.full(11,.0003),x[11:17]*.00002,np.full(5,.00002),x[22:27]*.00002,.002,.0005,.0003,.000001,np.full(3,.0003),q*.000015]*scale
    def f(v):
        area,store,outs,_=evaluate(v[:31],v[34:],shift=v[31:34])
        return np.r_[area,store,outs]
    grad=np.empty((22+len(y),len(xq)))
    for j,h in enumerate(dx):
        xp=xq.copy();xm=xq.copy();xp[j]+=h;xm[j]-=h
        grad[:,j]=(f(xp)-f(xm))/(2*h)
    # Implicitly eliminate the eleven algebraic transfer duties at constant installed conductance.
    Gq=-np.linalg.solve(grad[:11,34:],grad[:11,:34])
    reduced=grad[:,:34]+grad[:,34:]@Gq
    assert np.max(abs(reduced[:11]))<1.e-7
    heat=reduced[11:22];outputs=reduced[22:]
    assert max(abs(heat.sum(axis=0)-outputs[signals.index('available_MW')]))<2.e-4
    return dict(U=U,storage0=r,signals=y,location=loc,Jq=Gq,Jr=heat,Jy=outputs,
               Uq=grad[:11,34:],implicit_cond=np.linalg.cond(grad[:11,34:]),steps=dx)
def main():
 with threadpool_limits(limits=1):
    r=initialize()
    a=tangent(r)
    b=tangent(r,.5)
    print('Guarded',a['signals'],'Diagonal MW/K',np.diag(a['Jr']),'UA',a['U'],'index',a['location'],flush=True)
    diff={k:np.linalg.norm(a[k]-b[k])/np.linalg.norm(b[k]) for k in ['Jq','Jr','Jy']}
    print('Step check',diff,flush=True)
    dump('kernel8',dict(ref=r,linear=b,derivative_change=diff,states=labels,mv=actions,disturbances=external,outputs=signals))
    hdr='row '+' '.join(['T_'+k for k in labels]+actions+external+['tieANG','tieAMR','tieL'])
    save_csv('jacobian8',hdr,[[k,*v] for k,v in zip(['transfer_'+k for k in labels]+['storage_'+k for k in labels]+signals,np.vstack([b['Jq'],b['Jr'],b['Jy']]))])
if __name__=='__main__':main()
