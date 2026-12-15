"""Independent IPOPT runs on the 11-coordinate system, with explicit Jacobian."""
import casadi as ca
from dispatch import *
class Grad(ca.Callback):
    def __init__(self,m,name):
        ca.Callback.__init__(self)
        self.m=m;self.construct(name,{})
    def get_n_in(self):return 2
    def get_n_out(self):return 1
    def get_sparsity_in(self,i):return ca.Sparsity.dense([11,23][i],1)
    def get_sparsity_out(self,i):return ca.Sparsity.dense(23,11)
    def eval(self,arg):
        _,g,_,A,_,B=self.m.evaluate(arg[0].full().ravel())
        return [np.vstack((g,A,B))]
class Oracle(ca.Callback):
    def __init__(self,m):
        ca.Callback.__init__(self)
        self.m=m;self.cache=[];self.construct('fx',{})
    def get_n_in(self):return 1
    def get_n_out(self):return 1
    def get_sparsity_in(self,i):return ca.Sparsity.dense(11,1)
    def get_sparsity_out(self,i):return ca.Sparsity.dense(23,1)
    def eval(self,arg):
        f,_,a,_,b,_=self.m.evaluate(arg[0].full().ravel())
        return [np.r_[f,a,b]]
    def has_jacobian(self):return True
    def get_jacobian(self,name,ins,outs,opts):
        g=Grad(self.m,name);self.cache.append(g)
        return g
class Ip:
    def __init__(self,m):
        self.m=m;self.cb=Oracle(m)
        x=ca.MX.sym('x',11);y=self.cb(x)
        self.sol=ca.nlpsol('full','ipopt',dict(x=x,f=y[0],g=y[1:]),{'print_time':False,'ipopt.sb':'yes','ipopt.print_level':0,'ipopt.tol':2e-7,'ipopt.acceptable_tol':1e-6,'ipopt.max_iter':120,'ipopt.hessian_approximation':'limited-memory','ipopt.bound_relax_factor':0.,'ipopt.mu_strategy':'adaptive'})
    def solve(self,x=None,hold=None,exact=False):
        m=self.m;m.exact=exact
        lo=(m.min-m.ref)/scales;hi=(m.max-m.ref)/scales
        if hold:
            for j,v in hold.items():lo[j]=hi[j]=(v-m.ref[j])/scales[j]
        x0=np.zeros(11) if x is None else (np.array(x)-m.ref)/scales
        r=self.sol(x0=np.clip(x0,lo,hi),lbx=lo,ubx=hi,lbg=0,ubg=np.r_[np.zeros(6),np.full(16,np.inf)])
        status=self.sol.stats()
        u=m.ref+scales*r['x'].full().ravel()
        slack=r['g'].full().ravel();g=slack[6:];lam=r['lam_g'].full().ravel()
        ok=bool(status['success'] and min(g)>-1e-6 and max(abs(slack[:6]))<2.e-6)
        active={k:dict(slack=v,multiplier=-lam[i+6]) for i,(k,v) in enumerate(zip(m.labels,g)) if v<1.e-4}
        bi=np.where((abs(u-m.min)<1e-4)|(abs(u-m.max)<1e-4))[0]
        return dict(ok=ok,msg=status['return_status'],nit=status['iter_count'],u=u,net_MW=float(r['f']),ratios=u[4:6]/m.f2,active=active,eq=slack[:6],eq_multipliers=lam[:6],margins=g,bound_indices=bi,lambda_x_physical=r['lam_x'].full().ravel()/scales)
def check():
    with threadpool_limits(limits=1):
        out={}
        for name in ['Flow-','nominal','Flow+','C2-','C2+','Sea-','Sea+ limited']:
            m=Fixed(name)
            ip=Ip(m)
            out[name]=[]
            for a in [0,-.03,.008]:
                x=m.ref.copy();x[:4]*=1.+a
                r=ip.solve(x)
                out[name].append(r)
                print(name,a,r['msg'],r['net_MW'],r['ratios'],list(r['active']),r['bound_indices'],flush=True)
            dump('ipopt3',out)
if __name__=='__main__':check()
