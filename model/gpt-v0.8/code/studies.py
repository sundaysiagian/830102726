"""Reduced plant design NLP. Only smooth single-phase return properties and compressor work are interpolated."""
from plant import *
import casadi as ca
from feedcool import operating,opts
from numpy.polynomial.chebyshev import chebfit,chebval
from numpy.polynomial import Chebyshev

def interp(arg,lo,hi,fn,n=9):
    u=np.cos(np.pi*(np.arange(n)+.5)/n)
    values=[fn(float((hi+lo+(hi-lo)*w)/2)) for w in u]
    # fn may itself be a polynomial in a second symbolic variable
    basis=np.polynomial.chebyshev.chebvander(u,n-1)
    coef=ca.DM(np.linalg.inv(basis))@ca.vertcat(*values)
    d=(2*arg-hi-lo)/(hi-lo);v=1;w=d
    result=coef[0]+coef[1]*w
    for i in range(2,n):
        v,w=w,2*d*w-v
        result+=coef[i]*w
    return result

class Model:
    def __init__(self,F=feed,water=6.,X=z,feedT=30.,N=36,design=None,rec=.76,gap=2.,sh=2.):
        self.kw=dict(F=F,water=water,X=X,feedT=feedT)
        if rec!=.76:self.kw['rec']=rec
        cap=operating(1200.,1.,F,feedT,water,X)[0]
        self.kw['swout']=max(cap,12.)
        self.cool_ok=cap<=12.
        self.x=x=ca.MX.sym('u',5)
        self.design=(DES if design is None else design).copy()
        pressure=self.design.copy()
        initial=[max(t,sat(i,pressure[j])-C+sh+.1) for i,(j,t) in enumerate(zip((1,2,4,6),(-7.,-32.,-56.,-83.)))]
        r=calc(pressure,N=0,returns=initial,**self.kw)
        if r['PR_aftercooler_indicator']>1.e-8:raise ValueError('PR high-pressure supply not fully condensed')
        spec=blocks(r)
        self.f2=scrub(F,X)[0]
        self.lb=np.array([sat(i,spec[k][3])+sh-C for i,k in enumerate(K)]+[12.])
        self.ub=np.array([min(spec[k][4],*(t[3] for t in spec[k][0]))-C-gap for k in K]+[26.])
        if any(r[k]['cold_end_K']<gap for k in K):raise ValueError('cold end below required approach')
        if np.any(self.lb>=self.ub):raise ValueError('incompatible approach and superheat')
        self.names=[];g=[];flows={};retH={}
        def add(label,expr):
            self.names.append(label)
            g.append(expr)
        for k in 'SLBA':
            i=K.index(k)
            hot,zz,ph,p,ti,to,ret,rec=spec[k]
            # Replace all downstream MR loads by current solution flows.
            retH[k]=interp(x[i],self.lb[i],self.ub[i],lambda a:H(zz,p,a+C))
            net=retH[k]-H(zz,ph,ti)+rec
            m=0
            for part in (['NG','MR'] if k in 'AB' else ['']):
                ext=hot[:1] if part=='NG' else hot[1:] if part=='MR' else hot
                ext=[(name,y,h,t,u,flows[{'LR':'L','SR':'S','PR to B':'B'}[name]] if name!='NG' else f) for name,y,h,t,u,f in ext]
                rates=[f*(H(y,h,t)-H(y,h,u)) for _,y,h,t,u,f in ext]
                mm=sum(rates)/net
                m+=mm
                # h_cold(node) <= h(P,T_hot,min - 2K) avoids temperature inversion inside IPOPT.
                for j in range(1,N):
                    frac=j/N
                    a=to+(ti-to)*frac
                    tmin=min([a]+[u+(t-u)*frac for _,y,h,t,u,f in ext])
                    cold=H(zz,ph,a)-rec+sum(f*(H(y,h,u+(t-u)*frac)-H(y,h,u)) for _,y,h,t,u,f in ext)/mm
                    add(k+part+str(j),H(zz,p,tmin-gap)-cold)
            flows[k]=m
        ma,mb,ml,ms=[flows[k] for k in K]
        self.flow=ca.vertcat(ma,mb,ml,ms)
        self.ratios=ca.vertcat(ml/self.f2,ms/self.f2)
        pa,am,al,pl,ll,ps,sl,_=pressure
        lo,hi=self.lb,self.ub
        w1=interp(x[1],lo[1],hi[1],lambda t:compressor(pr,al,t+C,am)[0])
        mix=(mb*(retH['B']+w1)+ma*retH['A'])/(ma+mb)
        w2=interp(mix,H(pr,am,max(C-9,sat(0,am)+.2)),H(pr,am,C+28),lambda h:compressor(pr,am,Th(pr,am,h),pa)[0],11)
        wl=interp(x[2],lo[2],hi[2],lambda t:compressor(lr,ll,t+C,pl)[0])
        @lru_cache(None)
        def st(t,p):return compressor(sr,sl,t+C,p)
        def tensor(j):
            return interp(x[4],12,26,lambda p:interp(x[3],lo[3],hi[3],lambda v:st(v,p)[j],7),11)
        wm=tensor(0)
        td=tensor(1)
        wh=interp(x[4],12,26,lambda p:compressor(sr,p,water+6+C,ps)[0],11)
        self.shaft=ca.vertcat((w1*mb+w2*(ma+mb))/1000,ml*wl/1000,ms*(wm+wh)/1000)
        self.obj=ca.sum1(self.shaft)-ms*spec['S'][-1]/1000
        for i,pmax in enumerate([65,32,65]):add(['PR driver','LR driver','SR driver'][i],pmax-self.shaft[i]/.97)
        add('intercooler duty',td-water-6-C-2)
        for k,val,Fmin,Fmax in [('R1',ml,100,200),('R2',ms,85,175)]:
            add(k+' low',val-Fmin);add(k+' high',Fmax-val)
        self.g=ca.vertcat(*g)
        self.fun=ca.Function('plantfn',[x],[self.obj,self.flow,self.g,self.shaft])
        self.starts=[np.array([-7.,-32.,-56.,-83.,15.]),lo*.45+hi*.55,lo*.8+hi*.2,
                     np.array([hi[0]-.02,lo[1]+.02,hi[2]-.02,hi[3]-.02,25.])]
    def solve(self,eq=None,multi=True,price=None):
        g=self.g
        obj=self.obj if price is None else price
        if eq is not None:g=ca.vertcat(g,eq)
        limit=len(self.names)
        ub=np.r_[np.full(limit,np.inf),np.zeros(int(g.numel())-limit)]
        op={**opts,'ipopt.tol':1e-8,'ipopt.bound_relax_factor':0.,'ipopt.max_iter':140,'ipopt.acceptable_tol':1e-7,'ipopt.print_level':0}
        solver=ca.nlpsol('solver','ipopt',dict(x=self.x,f=obj,g=g),op)
        runs=[]
        for x0 in self.starts if multi else [self.starts[0],self.starts[-1]]:
            out=solver(x0=x0,lbx=self.lb,ubx=self.ub,lbg=0.,ubg=ub)
            u=out['x'].full().ravel()
            cost,flow,slack,shaft=self.fun(u)
            error=max(0.,-np.min(out['g'].full()),np.max(out['g'].full().ravel()-ub))
            ok=bool(solver.stats()['success'] and error<2e-6)
            lamps=out['lam_x'].full().ravel()
            active={('T_A','T_B','T_L','T_S','P_mid')[j]:dict(side='lower' if abs(v-self.lb[j])<abs(v-self.ub[j]) else 'upper',lambda_signed=lamps[j]) for j,v in enumerate(u) if min(abs(v-self.lb[j]),abs(v-self.ub[j]))<2e-5}
            for j,a in enumerate(slack.full().ravel()):
                if a<2e-5:active[self.names[j]]=dict(slack=a,lambda_signed=float(out['lam_g'][j]))
            runs.append(dict(ok=ok,message=solver.stats()['return_status'],u=u,MW=float(cost),objective=float(out['f']),flows=flow.full().ravel(),ratios=flow.full().ravel()[2:]/self.f2,active=active,violation=error))
        good=[v for v in runs if v['ok']]
        if not good:return dict(ok=False,attempts=runs)
        return {**min(good,key=lambda r:r['objective']),"attempts":runs}
    def replay(self,u,n=96):
        p=self.design.copy();p[7]=float(u[4])
        r=calc(p,returns=u[:4],N=0,**self.kw)
        bl=blocks(r);parts={}
        for k in K:
            for j in (['NG','MR'] if k in 'AB' else [None]):
                parts[k+(j or '')]=segment(bl[k],n,part=j)
        return r,parts
def main():
    model=Model()
    result=model.solve()
    print('E',result,flush=True)
    if not result['ok']: dump('NLP_failure',result);return
    r,parts=model.replay(result['u'],192)
    b=ledger(r)
    dump('optimum',dict(solution=result,replay=r,bundles=parts,delta_MW=r['net_MW']-result['MW'],bounds=[model.lb,model.ub]))
    dump('optimum_balances',b)
    print(r['net_MW'],b['global_residual_MW'],[(k,v['min_K'],v['UA_MW_K']) for k,v in parts.items()])
    from ratiofig import sketch
    sketch(*result['ratios'],variant='Thermal redesign',filename='ratio_control_redesign.png')
if __name__=='__main__':main()
