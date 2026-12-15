"""Nonlinear stationary control law with full segmented heat balances and fixed conductance."""
from verify8 import *
def equilibrium(m,ref,d,only=False):
    target=np.zeros(11);target[7:]=d[2]
    def demand(T):
        w=np.r_[target+.1*(target-T),np.zeros(16),d,np.zeros(3)]
        w[-3:]=ties(w)
        u=m['G']@w
        if only:
            u[:]=0.;u[4:6]=m['x'][15:17]*d[0]/feed
        return np.clip(u,m['lo'],m['hi'])
    n=0
    def inspect(T):
        nonlocal n
        n+=1
        v=np.r_[T,demand(T),d,ties(T)]
        zv=ref.z+v[:31]
        q=ref.q+ref.Jq@v
        # Hot release follows the upstream cold return. First set the six core
        # duties, then recalculate the compressor-dependent cooler loads.
        q+=evaluate(zv,q)[1]
        q+=evaluate(zv,q)[1]
        U,r,y,loc=evaluate(zv,q)
        assert max(abs(r))<1e-6
        return v,q,U,r,y,loc
    def func(T):
        v,q,U,r,y,loc=inspect(T)
        return np.linalg.solve(ref.J,U-ref.U)
    A=m['A'];J0=A[:,:11].copy()
    if not only:J0-=.1*A[:,11:27]@m['G'][:,:11]
    x=solve_root(func,target,jac=lambda w:J0,method='hybr',options=dict(xtol=1e-9,maxfev=40))
    v,q,U,r,y,loc=inspect(x.x)
    err=max(abs(U/ref.U-1.))
    assert err<1.e-8,(x.message,x.fun,err)
    ref_kg=coldfeed*(1.+d[0]/feed);u=m['x'][11:27]+v[11:27]
    assert min(y[:17])>0 and abs(y[30])<1e-6
    summary=dict(minimum_K=min(y[:17]),where=signals[np.argmin(y[:17])],R1=u[4]/ref_kg,R2=u[5]/ref_kg,product_delta_K=v[5],
       max_target_error_K=max(abs(v[:11]-target)),net_MW=y[25],header_m3h=y[27],rise_K=y[28],max_abs_store_MW=max(abs(r)),
       net_error_MW=abs(y[30]),mass_kg_s=abs(y[31]),max_comp_mol_s=y[32],max_relative_UA=err,min_motor_spare_MWe=min([65.,32.,65.]-y[22:25]),
       calls=n,hybr_success=bool(x.success))
    return dict(summary=summary,signal=y,Q=q,z=ref.z+v[:31],UA=U,location=loc)
def main():
 with threadpool_limits(limits=1):
    m=network();ref=Replay();d=dict(cases());results={}
    for name,shock in d.items():
        a=equilibrium(m,ref,shock)
        results[name]=a
        print(name,*(round(a['summary'][k],7) for k in ['minimum_K','max_target_error_K','product_delta_K','max_relative_UA','calls']),flush=True)
    save_csv('endpoint8','label '+' '.join(a['summary']),[[k,*v['summary'].values()] for k,v in results.items()])
    dump('endpoint8',results)
if __name__=='__main__':main()
