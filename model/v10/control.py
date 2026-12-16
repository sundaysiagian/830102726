"""Local active-set reduction, nonlinear closed-loop tests, multistart and border tracing."""
from study import *
import itertools
from scipy.linalg import qr
from scipy.sparse import csc_matrix, vstack as stack
from scipy.sparse.linalg import splu
def col(v):return np.asarray(v).ravel()
def load(k):return json.loads((ROOT/'results'/f'{k}.json').read_text())
def resume():
    choose('PR')
    a=load('area')
    # Start from the regime's optimum (results/regime.json). The phase kinds fix the branches; since the release of
    # binding guards (regime.derive rule 3, 16 Dec 2026) the design seed no longer converges.
    f=ROOT/'results'/'regime.json'
    p=json.loads(f.read_text()).get('point') if f.exists() else None
    m=system(p or design(),N=N,ua=a['limits'])
    assert solve(m) in ACCEPT
    return m
class Program:
    def __init__(self,m):
        self.m=m
        n=self.n=m.nlp
        self.x=x=ca.vertcat(*n.x)
        self.g=g=ca.vertcat(*n.g)
        self.v=v=ca.vertcat(x,g)
        self.names=n.xname+n.gname
        self.lo=np.r_[n.lbx,n.lbg]
        self.hi=np.r_[n.ubx,n.ubg]
        self.V=ca.Function('v',[x],[v])
        self.J=ca.Function('j',[x],[n.f*1000])
        self.x0=n.sol.copy()
        self.ids=[n.xname.index(key) for key in DVS]
        self.ic=self.names.index('pr.cond')
        self.pr0=self.lo[self.ic]
        self.dr={0.:self.pr0}
        self.solver=ca.nlpsol('s','ipopt',{'x':x,'f':n.f,'g':g},
             {'ipopt.print_level':0,'print_time':False,'ipopt.max_iter':100,'ipopt.tol':1e-8,'ipopt.sb':'yes',
              'ipopt.bound_relax_factor':1.e-10,'ipopt.mu_strategy':'adaptive','ipopt.bound_push':1e-8,'ipopt.bound_frac':1e-8})
        self.nn=len(n.x)
    def bounds(self,d):
        l,h=self.lo.copy(),self.hi.copy()
        l[self.ids]=h[self.ids]=self.lo[self.ids]+np.array(d)
        if d[1] not in self.dr:
            self.dr[d[1]]=pr_limit(dict(self.m.base['p'],Tsw=self.m.base['p']['Tsw']+d[1]))
        l[self.ic]=self.dr[d[1]]
        return l,h
    def solve(self,d=(0,0,0,0),x=None):
        l,h=self.bounds(d)
        a=self.nn
        sol=self.solver(x0=self.x0 if x is None else x,lbx=l[:a],ubx=h[:a],lbg=l[a:],ubg=h[a:])
        z=col(sol['x'])
        s=self.solver.stats()['return_status']
        vio=self.violation(z,d)
        return z,dict(status=s,J=float(self.J(z)),residual=vio,ok=s in ACCEPT and vio<1e-6,active=self.activity(z,d))
    def violation(self,x,d):
        l,h=self.bounds(d)
        v=col(self.V(x))
        return float(max(0.,max(l-v),max(v-h)))
    def activity(self,x,d):
        l,h=self.bounds(d)
        v=col(self.V(x))
        return [self.names[i] for i in np.where((h>l)&(np.minimum(h-v,v-l)<1.e-5))[0]]
    def audit(self,x):
        old=self.n.sol
        try:
            self.n.sol=x
            p=reconstruction(self.m)
            p['Tsw']=self.m.val(self.m.cool)-273.15
            p['ng']['T']=self.m.val(self.m.feed_temp)-273.15
            p['ng']['z']=list(map(self.m.val,self.m.z['ng']))
            b=site.run(p)
            bad=self.m.phase_check()
            return dict(mismatch=[t[0] for t in bad],minDT=min(gaps(b,True).values()),
                        dW=trains(b).sum()-self.m.val(self.m.Wtot),pr_phase=b['pts']['prLiq']['phase'])
        finally:self.n.sol=old
    def multistart(self):
        idx=[self.names.index(k) for k in self.m.V]
        rng=np.random.default_rng(2627)
        runs=[]
        for i in range(30):
            x=self.x0.copy()
            fac=(i//10+1)
            x[idx]+=rng.uniform(-1.,1.,len(idx))*fac*np.array([.8,.8,.8,.3,.6,.25,.12,.6,.10,1.,.8,.12])
            x=np.clip(x,self.lo[:self.nn],self.hi[:self.nn])
            z,u=self.solve(x=x)
            u.update(start=x[idx],end=z[idx],n=i+1)
            if u['ok'] and abs(u['J']-float(self.J(self.x0)))>1.e-3:u['audit']=self.audit(z)
            runs.append(u)
        save('starts',dict(labels=[self.names[i] for i in idx],runs=runs))
        print('30',sum(u['ok'] for u in runs),min(u['J'] for u in runs if u['ok']),flush=True)
    def borders(self):
        out=[]
        for sw in [3.,4.5,6.,7.5,9.]:
            cache={}
            def probe(q):
                if q not in cache:
                    x,t=self.solve(d=((q-1)*FN,sw-6,0.,0.))
                    cache[q]=dict(feed=q,active=t['active'] if t['ok'] else ['no solution'],status=t['status'])
                return cache[q]['active']
            def bisect(a,b):
                if probe(a)==probe(b):return
                if b-a<.0005:return
                mid=(a+b)/2
                bisect(a,mid)
                bisect(mid,b)
            bisect(.94,1.)
            bisect(1.,1.08)
            path=[cache[k] for k in sorted(cache)]
            br=[[i,j] for i,j in zip(path,path[1:]) if i['active']!=j['active']]
            out.append(dict(sw=sw,borders=br,path=path))
            print('border',sw,len(path),len(br),flush=True)
        save('borders',out)
class Local:
    def __init__(self,P):
        self.p=P
        x,x0,v=P.x,P.x0,P.v
        val=col(P.V(x0))
        self.idx=idx=np.where(np.minimum(P.hi-val,val-P.lo)<1e-5)[0]
        self.e=v[idx.tolist()]
        self.t0=val[idx]
        self.a=ca.Function('der',[x],[ca.jacobian(self.e,x)])
        self.E=ca.Function('e',[x],[self.e])
        self.free=k=P.nn-len(idx)
        names=['Tng1','Tng2','Tng3','pr.Pm','pr.Pl','lr.Ph','lr.Pl','sr.Ph','sr.Pm','sr.Pl','F.pr1','F.pr2','F.lr','F.sr','PR.Tmix','LR.T2','SR1.T2']
        self.names=names
        self.sel=sel=[P.names.index(i) for i in names]
        self.y0=y0=x0[sel]
        self.sigma=sig=np.array([1. if 'T' in i else .01*abs(y) if 'F.' in i else .2 if '.Pl' in i else 1. for i,y in zip(names,y0)])
        self.S=np.eye(P.nn)[sel]
        A=self.a(x0).sparse()
        print('DOF',k,'rows',A.shape,flush=True)
        # Find a nonsingular local coordinate system using an equilibrated QR.
        sc=np.maximum(abs(x0),1.)
        C=A.toarray()*sc
        C/=np.linalg.norm(C,axis=1)[:,None]
        Z=qr(C.T,mode='full')[0][:,-k:]*sc[:,None]
        pos=qr((Z[sel]/sig[:,None]).T,pivoting=True)[2][:k]
        self.pos=pos
        B=stack([A,csc_matrix(self.S[pos])],format='csc')
        solver=splu(B)
        self.dscale=ds=np.array([.03*FN,3.,2.,.002])
        b=np.zeros((P.nn,k+4))
        b[-k:,:k]=np.eye(k)
        for j,h in enumerate(P.ids):b[list(idx).index(h),k+j]=ds[j]
        plus=P.bounds([0,.001,0,0])[0][P.ic]
        minus=P.bounds([0,-.001,0,0])[0][P.ic]
        b[list(idx).index(P.ic),k+1]=(plus-minus)/.002*ds[1]
        X=solver.solve(b)
        self.X=X
        grad=col(ca.Function('grad',[x],[ca.gradient(P.n.f*1000,x)])(x0))
        lam=solver.solve(-grad,trans='T')
        Hxx=ca.hessian(P.n.f*1000+ca.dot(lam[:-k],self.e),x)[0]
        R=X.T@(csc_matrix(ca.Function('h',[x],[Hxx])(x0))@X)
        Juu=R[:k,:k]
        Juu=(Juu+Juu.T)/2
        Gy=X[sel,:k]
        F=X[sel,k:]-Gy@np.linalg.solve(Juu,R[:k,k:])
        self.Gy=Gy
        self.F=F
        self.Juu=Juu
        print('basis',np.array(names)[pos],np.linalg.eigvalsh(Juu),lam[-k:],flush=True)
        self.data=dict(y=names,y0=y0,independent=np.array(names)[pos].tolist(),D=DVS,scale=ds,
                       Gy=Gy,F=F,Juu=Juu,Jud=R[:k,k:],eig=np.linalg.eigvalsh(Juu),stationarity=lam[-k:],
                       active=P.activity(x0,[0]*4))
    def designH(self,noise):
        k=self.free
        A=self.F@self.F.T+np.diag(noise**2)
        H=np.linalg.solve(A,self.Gy).T
        H=np.linalg.solve(H@self.Gy,H)
        def metrics(h):
            v=h@A@h.T
            R=np.linalg.cholesky(self.Juu)
            return [float(np.trace(v@self.Juu)/2),float(np.linalg.eigvalsh(R.T@v@R)[-1]/2)]
        cand=[]
        for s in itertools.combinations(range(len(noise)),k):
            G=self.Gy[list(s)]
            if np.linalg.cond(G)>1e7:continue
            h=np.linalg.solve(G,np.eye(len(noise))[list(s)])
            cand.append((metrics(h)[0],s,h))
        cand.sort(key=lambda t:t[0])
        best=cand[0][2]
        return dict(H=H,individual=best,metrics=metrics(H),individual_metrics=metrics(best),noise=noise,
                    shortlist=[dict(CVs=[self.names[j] for j in s],loss=val) for val,s,_ in cand[:10]])
    def simulate(self,H,d,noise=None,du=None,back=None):
        """Close fixed setpoints with Newton. No economic solver is invoked."""
        P=self.p
        l,h=P.bounds(d)
        z=P.x0.copy()
        t=self.t0.copy()
        for i in P.ids+[P.ic]:t[list(self.idx).index(i)]=l[i]
        if back:
            for name,b in back.items():t[list(self.idx).index(P.names.index(name))]+=b
        target=H@self.y0
        if noise is not None:target-=H@noise
        if du is not None:target+=du
        J=csc_matrix(H@self.S)
        for i in range(14):
            err=np.r_[col(self.E(z))-t,H@z[self.sel]-target]
            if max(abs(err))<1e-8:break
            if not np.isfinite(err).all():return None
            try:z-=splu(stack([self.a(z).sparse(),J],format='csc')).solve(err)
            except RuntimeError:return None
        else:return None
        return z
if __name__=='__main__':
    p=Program(resume())
    l=Local(p)
    print(l.designH(l.sigma)['metrics'],flush=True)
    p.multistart()
    p.borders()
