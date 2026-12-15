"""Four-component PR76. Temperatures K, pressures bar(a), h J/mol, s J/(mol K).
CoolProp is used for independent checks and property inputs only. Arrays are in basis.species order."""
from basis import *
from calibrate import fitted
from numba import njit
from math import log,exp,sqrt,cos,acos,pi,copysign
from scipy.optimize import brentq
R=8.31446261815324
T0=298.15
kap=.37464+1.54226*omega-.26992*omega**2
b=.07780*R*Tc/Pc
a0=np.sqrt(.45724/Pc)*R*Tc
r2=sqrt(2.)
# alpha0 Planck-Einstein amplitudes, characteristic temperatures, log tau
logtau=np.array([3.0016,3.003039265,3.,2.5])
amp=np.array([[.008449,4.6942,3.4865,1.6572,1.4115],
 [1.117433359,3.467773215,6.94194464,5.970850948,0],
 [3.043,5.874,9.337,7.922,0],[1.012941,0,0,0,0]])
theta=np.array([[648,1957,3895,5705,15080],
 [1.409105233,4.009917071,6.596709834,13.97981027,1],
 [1.062478,3.344237,5.363757,11.762957,1],[3364.011,1,1,1,1]],float)
theta[1:3]*=Tc[1:3,None]
n2poly=np.array([-.0001934819,-1.247742e-5,6.678326e-8])

@njit(cache=True)
def ideal(T,i):
    h=(1+logtau[i])*T
    s=(1+logtau[i])*log(T)
    for j in range(5):
        if amp[i,j]==0:break
        v=theta[i,j]/T
        e=exp(-v)
        h+=amp[i,j]*theta[i,j]*e/(1-e)
        s+=amp[i,j]*(v*e/(1-e)-log(1-e))
    if i==3:
        for j in range(3):
            u=n2poly[j]*(T/Tc[3])**(j+1)
            h-=(j+1)*u*T
            s-=(j+2)*u
    return R*h,R*s
refs=np.array([ideal(T0,i) for i in range(4)])

@njit(cache=True)
def roots(A,B):
    # Z^3 + c2 Z^2 + c1 Z + c0 = 0, reject volumes below covolume
    c2=B-1
    c1=A-2*B-3*B*B
    c0=B*(B+B*B-A)
    p=c1/3-c2*c2/9
    q=c2**3/27-c1*c2/6+c0/2
    d=q*q+p**3
    if d>=0:
        u=-q-copysign(sqrt(d),q)
        v=copysign(abs(u)**(1./3),u)
        g=v-(p/v if v!=0 else 0.)-c2/3
        return g,g
    arg=max(-1.,min(1.,-q/sqrt(-p**3)))
    phi=acos(arg)/3
    hi=2*sqrt(-p)*cos(phi)-c2/3
    lo=2*sqrt(-p)*cos(phi+2*pi/3)-c2/3
    return (lo if lo>B else hi),hi

@njit(cache=True)
def phase(T,P,x,mode,kij):
    # mode -1 liquid, 1 vapour, 0 lowest Gibbs. Symmetric constant k_ij.
    am=0.;bm=0.;dm=0.
    f=np.empty(4); df=np.empty(4); ax=np.empty(4)
    for i in range(4):
        u=sqrt(T/Tc[i])
        f[i]=a0[i]*(1+kap[i]*(1-u))
        df[i]=-a0[i]*kap[i]*u/(2*T)
        bm+=x[i]*b[i]
    for i in range(4):
        c=0.
        for j in range(4):c+=x[j]*(1.-kij[i,j])*f[j]
        ax[i]=f[i]*c
        am+=x[i]*ax[i]
        dm+=2*x[i]*df[i]*c
    rt=R*T
    A=am*P*1e5/rt**2
    B=bm*P*1e5/rt
    lo,hi=roots(A,B)
    Z=lo if mode<0 else hi
    if mode==0 and lo!=hi:
        if (lo-hi-log((lo-B)/(hi-B))-A/(2*r2*B)*log(((lo+(1+r2)*B)*(hi+(1-r2)*B))/((lo+(1-r2)*B)*(hi+(1+r2)*B))))<0:Z=lo
    if not Z>B: raise ValueError("nonphysical Z")
    L=log((Z+(1+r2)*B)/(Z+(1-r2)*B))/(2*r2)
    for i in range(4):
        f[i]=b[i]/bm*(Z-1)-log(Z-B)-A/B*L*(2*ax[i]/am-b[i]/bm)
    h=rt*(Z-1)+(T*dm-am)*L/bm
    s=R*log(Z-B)+dm*L/bm
    return f,Z,h,s

@njit(cache=True)
def stability(T,P,z,kij):
    # Two Michelsen stationary trials with Wilson seeds. Negative TPD indicates split.
    feed=phase(T,P,z,0,kij)[0]
    w=np.zeros(4)
    lk=np.zeros(4)
    best=0.
    for mode in (-1,1):
        last=1e6
        for i in range(4):
            w[i]=z[i]*exp(mode*(log(Pc[i]/(P*1e5))+5.373*(1+omega[i])*(1-Tc[i]/T)))
        for k in range(100):
            w/=w.sum()
            f=phase(T,P,w,mode,kij)[0]
            err=0.
            for i in range(4):
                v=z[i]*exp(feed[i]-f[i])
                err=max(err,abs(v-w[i]))
                w[i]=v
            val=-log(w.sum())
            if abs(val)<1e-11 and err<1e-7:break
            if k>=1 and abs(val-last)<1e-12:break
            last=val
        if val<best:
            best=val
            lk=mode*(feed-f)
    return best,lk

@njit(cache=True)
def rr(z,K):
    a=0.;c=1.;v=.5
    lo=0.;hi=0.
    for i in range(4):
        lo+=z[i]*(K[i]-1)
        hi+=z[i]*(1-1/K[i])
    if lo<=0:return 0.
    if hi>=0:return 1.
    for j in range(60):
        F=0.;d=0.
        for i in range(4):
            u=(K[i]-1)/(1+v*(K[i]-1))
            F+=z[i]*u
            d+=z[i]*u*u
        if abs(F)<1e-14:return v
        if F>0:a=v
        else:c=v
        test=v+F/d
        v=test if a<test<c else (a+c)/2
    return v

@njit(cache=True)
def flash_k(T,P,z,kij):
    if T<70 or T>1000 or P<=0 or abs(z.sum()-1)>1e-8 or z.min()<0:raise ValueError('flash input')
    h0=0.;s0=-R*log(P)
    for i in range(4):
        if z[i]>0:
            h,s=ideal(T,i)
            h0+=z[i]*(h-refs[i,0])
            s0+=z[i]*(s-refs[i,1]-R*log(z[i]))
    f,Z,h,s=phase(T,P,z,0,kij)
    tp,lk=stability(T,P,z,kij)
    if tp>=-1e-10 or z.max()>1-1e-14:
        # For a single root outside coexistence quality is undefined.
        # Report a density convention only. Use phase checks separately for compressor duty.
        beta=1. if Z>.45 else 0.
        return h+h0,s+s0,beta,Z,z.copy(),z.copy(),tp,0.
    for k in range(5000):
        K=np.exp(lk)
        v=rr(z,K)
        x=z/(1+v*(K-1.))
        y=x*K
        x/=x.sum()
        y/=y.sum()
        fl,zl,hl,sl=phase(T,P,x,-1,kij)
        fv,zv,hv,sv=phase(T,P,y,1,kij)
        diff=fl-fv-lk
        err=0.
        for i in range(4):
            if z[i]>0:err=max(err,abs(diff[i]))
        if err<2e-10 and 0<v<1 and np.max(np.abs(lk))>1e-6:
            ds=0.
            for i in range(4):
                if z[i]>0:ds-=R*((1-v)*x[i]*log(x[i]/z[i])+v*y[i]*log(y[i]/z[i]))
            return h0+(1-v)*hl+v*hv,s0+(1-v)*sl+v*sv+ds,v,(1-v)*zl+v*zv,x,y,tp,err
        lk+=diff
    raise ValueError("PT equilibrium did not converge")

def flash(T,P,z):
    # Pass k explicitly so Numba cannot cache stale input coefficients.
    return flash_k(float(T),float(P),z,fitted())

def inv(P,z,target,ix=0,bounds=(95.,550.)):
    return brentq(lambda t:flash(t,P,z)[ix]-target,*bounds,xtol=1e-8)

def dew(P,z):
    # Start from the warm vapour side, bracket first liquid appearance.
    def trial(t):return flash(t,P,z)[2]-.999999
    return brentq(trial,93,405,xtol=1e-7)
