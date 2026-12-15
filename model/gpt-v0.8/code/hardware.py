"""Fixed conductances. Independent branch flows, manifold pressures and SR split.
Derivatives of each UA use an inverse PH map, followed by EOS correction and direct replay."""
from operation import *
from scipy.interpolate import RectBivariateSpline,CubicSpline,PchipInterpolator
from scipy.optimize import minimize
from threadpoolctl import threadpool_limits
import time
tags=['ANG','AMR','BNG','BMR','L','S']
bounds=[(7.,9.1),(2.7,3.41),(2.1,2.7),(2.,3.)]
fluids=[pr,pr,lr,sr]
levels=[0,0,1,1,2,3]
scales=np.array([6.,30.,5.,12.,8.,7.,.4,.16,.15,.2,3.])
def proj(kw):return {k:kw.get(k,v) for k,v in dict(water=6.,feedT=30.,F=feed,X=z).items()}

@njit(cache=True)
def vap(t,p,x,kij):
    f,Z,h,s=phase(t,p,x,1,kij)
    s-=R*log(p)
    for i in range(4):
        if x[i]>0:
            hi,si=ideal(t,i)
            h+=x[i]*(hi-refs[i,0])
            s+=x[i]*(si-refs[i,1]-R*log(x[i]))
    return h/(1000*(x@M)),s
@njit(cache=True)
def invert(target,p,x,kij,t,kind):
    for j in range(20):
        r=vap(t,p,x,kij)[kind]-target
        if abs(r)<2e-10:return t
        slope=(vap(t+.005,p,x,kij)[kind]-target-r)/.005
        t=max(112.,min(600.,t-r/slope))
    return t

@njit(cache=True)
def train(h,p,ph,x,kij,t,eta):
    tin=invert(h,p,x,kij,t,0)
    s=vap(tin,p,x,kij)[1]
    ti=invert(s,ph,x,kij,tin*(ph/p)**.19,1)
    w=(vap(ti,ph,x,kij)[0]-h)/eta
    return w,invert(h+w,ph,x,kij,ti,0)

@njit(cache=True)
def economics(u,left,coeff,hp,tc,wx,eta,motor,kij,xpr,xlr,xsr):
    m=u[:6]
    # hreturn = hHP,in - wx + net external duty / flow
    hs=hp+(left+coeff@m)/m
    pa,pb,pl,ps,pm=u[6:]
    ma,mb=m[0]+m[1],m[2]+m[3]
    ha=(m[0]*hs[0]+m[1]*hs[1])/ma
    hb=(m[2]*hs[2]+m[3]*hs[3])/mb
    w1,t1=train(hb,pb,pa,xpr,kij,242.,eta)
    hm=(ma*ha+mb*(hb+w1))/(ma+mb)
    w2,t2=train(hm,pa,26.,xpr,kij,278.,eta)
    wl,tl=train(hs[4],pl,20.,xlr,kij,215.,eta)
    w3,t3=train(hs[5],ps,pm,xsr,kij,190.,eta)
    w4,t4=train(vap(tc,pm,xsr,kij)[0],pm,44.01325,xsr,kij,tc,eta)
    A=(mb*w1+(ma+mb)*w2)/1000
    L=m[4]*wl/1000
    S=m[5]*(w3+w4)/1000
    return np.array([A+L+S-m[5]*wx/1000,65-A/motor,32-L/motor,65-S/motor,t3-tc-2.])

@njit(cache=True)
def correct(t,p,h,x,kij):
    # Newton correction starting at the spline estimate.
    den=1000.*(M@x)
    for i in range(len(t)):
        u=t[i]
        for j in range(9):
            v=flash_k(u,p,x,kij)[0]/den
            if abs(v-h[i])<2e-9:break
            grad=(flash_k(u+.0001,p,x,kij)[0]/den-v)/.0001
            u+=max(-1.,min(1.,(h[i]-v)/grad))
        t[i]=u
    return t

class Map:
    def __init__(self,i,fluid=None):
        self.x=x=fluids[i] if fluid is None else fluid
        ps=np.linspace(*bounds[i],31)
        t0,te=[(235,301),(201,280),(165,232),(100,203)][i]
        T=np.linspace(t0,te,660)
        h=np.array([[H(x,p,t) for t in T] for p in ps])
        assert np.min(np.diff(h,axis=1))>0
        grid=np.linspace(max(h[:,0]),min(h[:,-1]),1451)
        temp=np.vstack([PchipInterpolator(a,T)(grid) for a in h])
        self.fun=RectBivariateSpline(ps,grid,temp)
        self.sat=CubicSpline(ps,[sat(i,p) if fluid is None else dew(p,x) for p in ps])
        self.minh=CubicSpline(ps,[H(x,p,self.sat(p)+2.) for p in ps])
        self.lim=grid[0],grid[-1]
    def evaluate(self,p,h,exact):
        a=self.fun.ev(p,h)
        dh=self.fun.ev(p,h,dy=1); dp=self.fun.ev(p,h,dx=1)
        if exact:a=correct(a,p,h,self.x,fitted())
        return a,dh,dp
@lru_cache(None)
def tables():return [Map(i) for i in range(4)]
def start_vector(r):
    return np.array([r['bundles'][k]['m_kg_s'] for k in tags]+[r['pressures'][j] for j in [1,2,4,6,7]])
def getfrac(name):
    if name=='Sea+ limited':return dict(water=9.,F=value('fixed_holds')['summer_trial_fraction']*feed)
    return cases()[name]
def seed(name):
    return value('fixed_holds')['summer_trial'] if name=='Sea+ limited' else value('restoration')[name]
def gapmean(dt):
    # Exact log-mean resistance and its two endpoint derivatives, continuous at equality.
    # Use positive continuation for rejected infeasible trial steps only.
    d=np.maximum(dt,.15); a,b=d[:-1],d[1:]
    dif=b-a;small=abs(dif)<1.e-6
    den=np.where(small,1.,dif)
    mean=np.where(small,2/(a+b),np.log(b/a)/den)
    da=np.where(small,-.5*mean**2,(mean-1/a)/den)
    db=np.where(small,-.5*mean**2,(1/b-mean)/den)
    return mean,da,db
class Fixed:
    def __init__(self,name,kw=None,init=None,eta=.82,motor=.97,ua=None,N=96,alter=None):
        self.name=name
        self.kw=kw=proj(getfrac(name) if kw is None else kw)
        self.f2=scrub(kw['F'],kw['X'])[0]
        base=seed(name) if init is None else init
        self.ref=start_vector(base) if isinstance(base,dict) else init.copy()
        self.areas=design() if ua is None else ua
        self.tables=tables()
        self.sub=[]
        self.N=N
        self.exact=False
        self.eta=eta;self.motor=motor
        self.tc=kw['water']+6+C
        r=calc(DES,swout=12.,N=0,**kw)
        bl=blocks(r)
        if alter is not None:bl=alter(self,bl)
        mref=self.ref[:6]
        for i,tag in enumerate(tags):
            hot,x,ph,p,ti,to,tr,wx=bl[tag[0]]
            if tag.endswith('NG'):hot=hot[:1]
            elif tag.endswith('MR'):hot=hot[1:]
            grid=np.linspace(0,1,N+1)
            hmin=to+(ti-to)*grid
            def diff(xx,pp,tt):
                a=np.array([H(xx,pp,t) for t in tt]);return a-a[0]
            dh=diff(x,ph,hmin)
            offset=H(x,ph,to)-wx
            left=np.zeros(N+1)
            q=np.zeros((N+1,6))
            for nm,y,pressure,high,low,mh in hot:
                t=low+(high-low)*grid
                hmin=np.minimum(hmin,t);v=diff(y,pressure,t)
                if nm=='NG':left+=mh*v
                else:
                    for j in {'PR to B':[2,3],'LR':[4],'SR':[5]}[nm]:q[:,j]+=v
            self.sub.append((hmin,left,q,dh,offset))
        self.wx=wx
        self.pars=(np.array([v[1][-1] for v in self.sub]),np.array([v[2][-1] for v in self.sub]),np.array([v[3][-1]+v[4] for v in self.sub]),self.tc,wx,eta,motor,fitted(),self.tables[0].x,self.tables[2].x,self.tables[3].x)
        self.min=np.r_[mref[:4]*.6,100.,85.,[v[0] for v in bounds],12.]
        self.max=np.r_[mref[:4]*1.55,200.,175.,[v[1] for v in bounds],26.]
        self.labels=['motor PR MW','motor LR MW','motor SR MW','intercooler K']+[k+' dry kJ/kg' for k in tags]+[k+' approach K' for k in tags]
        self.last=None
    def evaluate(self,y):
        u=self.ref+y*scales
        if self.last is not None and np.array_equal(self.last,y) and self.exact==self.way:return self.data
        F=economics(u,*self.pars);jf=np.empty((5,11))
        for j in range(11):
            h=1e-5*scales[j]
            up=u.copy();up[j]+=h;um=u.copy();um[j]-=h
            jf[:,j]=(economics(up,*self.pars)-economics(um,*self.pars))/(2*h)
        G=np.empty(16);G[:4]=F[1:]; J=np.zeros((16,11));J[:4]=jf[1:]
        eq=np.zeros(6);jac=np.empty((6,11));m=u[:6]
        for i,(t,left,q,dh,off) in enumerate(self.sub):
            j=levels[i]+6;p=u[j];tab=self.tables[j-6]
            ext=left+q@m
            h=off+dh+ext/m[i]
            hj=np.zeros((len(t),11));hj[:,:6]=q/m[i];hj[:,i]-=ext/(m[i]**2)
            cold,dhh,dpp=tab.evaluate(p,h,self.exact)
            dt=t-cold
            dtj=-dhh[:,None]*hj;dtj[:,j]-=dpp
            g,ga,gb=gapmean(dt)
            dq=np.diff(m[i]*dh+ext)/1000
            qj=q.copy();qj[:,i]+=dh
            U=self.areas[tags[i]]
            eq[i]=10*(dq@g/U-1)
            jac[i,:]=10*((dq*ga)@dtj[:-1]+(dq*gb)@dtj[1:])/U
            jac[i,:6]+=10*(g@np.diff(qj,axis=0))/(1000*U)
            G[4+i]=h[-1]-tab.minh(p)
            J[4+i]=hj[-1];J[4+i,j]-=tab.minh(p,1)
            ii=dt.argmin();G[10+i]=dt[ii]-2
            J[10+i,:]=dtj[ii]
        self.last=y.copy();self.way=self.exact
        self.data=F[0],jf[0]*scales,eq,jac*scales,G,J*scales
        return self.data
    def solve(self,start=None,hold=None,exact=False,ftol=1e-8):
        self.exact=exact
        if hold is None:hold={}
        lo=(self.min-self.ref)/scales;hi=(self.max-self.ref)/scales
        for i,v in hold.items():lo[i]=hi[i]=(v-self.ref[i])/scales[i]
        x0=np.clip(((self.ref if start is None else np.array(start))-self.ref)/scales,lo,hi)
        def fun(i):return lambda y:self.evaluate(y)[i]
        o=minimize(fun(0),x0,method='SLSQP',jac=fun(1),bounds=list(zip(lo,hi)),constraints=[dict(type='eq',fun=fun(2),jac=fun(3)),dict(type='ineq',fun=fun(4),jac=fun(5))],options=dict(maxiter=55 if exact else 120,ftol=ftol,disp=False))
        cost,grad,eq,jac,G,J=self.evaluate(o.x)
        x=self.ref+o.x*scales
        active={k:dict(slack=v,multiplier=float(o.multipliers[6+j])) for j,(k,v) in enumerate(zip(self.labels,G)) if v<1.e-4}
        return dict(ok=bool(o.success and min(G)>-1e-6 and max(abs(eq))<2e-6),msg=o.message,nit=o.nit,u=x,net_MW=cost,ratios=x[4:6]/self.f2,active=active,eq=eq,margins=G,eq_multipliers=o.multipliers[:6],bound_indices=np.where((abs(x-self.min)<1e-5)|(abs(x-self.max)<1e-5))[0])
if __name__=='__main__':
    with threadpool_limits(limits=1):
        t=time.time()
        f=Fixed('nominal');print('ready',time.time()-t,flush=True)
        print('base',f.evaluate(np.zeros(11))[::2],flush=True)
        for ex in [False,True]:
            r=f.solve(start=r['u'] if ex else None,exact=ex)
            print('solution',time.time()-t,r,flush=True)
