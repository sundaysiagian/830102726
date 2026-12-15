"""Short independent closed-loop nonlinear marches. Recompute every cold duty at every time step."""
from verify8 import *
def path(m,ref,name,nonlinear,dt=.05):
    shock=dict(cases())[name]
    n=round(12./dt)+1
    tau,delay,K,ti=gains('SIMC')
    lag=np.rint(delay/dt).astype(int);ix=np.arange(16)
    integral=np.zeros(16);cmd=np.zeros((n,16));v=np.zeros(34);sensor=np.zeros(11)
    target=np.zeros(11);target[7:]=shock[2]
    x0=m['x'];ng=coldfeed*(1.+shock[0]/feed)
    rows=[];energy=0.;maxerr=0.;raw=[]
    for i in range(n):
        v[27:31]=shock;v[31:]=ties(v)
        if nonlinear:
            q,store,y,loc,err,it=ref.point(v)
        else:
            store=m['A']@v;y=m['y']+m['Y']@v;err=0.
        maxerr=max(maxerr,abs(energy-v[:11]@m['C']))
        zreq=np.r_[target+.1*(target-sensor),np.zeros(16),shock,np.zeros(3)]
        zreq[-3:]=ties(zreq)
        sp=np.clip(m['G']@zreq,m['lo'],m['hi'])
        rr=(x0[15:17]+sp[4:6])/ng
        sp[4:6]=rr*ng-x0[15:17]
        e=sp-v[11:27]
        c=K*(e+integral)
        cmd[i]=np.clip(c,m['lo'],m['hi'])
        integral+=np.where((c-cmd[i])*e<=0.,dt*e/ti,0.)
        rows.append([name,int(nonlinear),dt,i*dt,min(y[:17]),signals[np.argmin(y[:17])],v[5],y[25],err,y[31],y[32],y[30]-sum(store),*rr])
        raw.append(v.copy())
        sensor+=dt*(v[:11]-sensor)/np.r_[np.full(6,15.),np.full(5,5.)]
        v[:11]+=dt*store/m['C'];energy+=dt*y[30]
        v[11:27]+=dt*(np.where(i>=lag,cmd[i-lag,ix],0.)-v[11:27])/tau
    if not nonlinear:
        a,b=trial(m,shock,dt=dt,seconds=12.)
        assert abs(np.array(raw)-b['v']).max()<1e-7
    w=min(rows,key=lambda a:a[4])
    return rows,dict(min_K=w[4],t_min_s=w[3],at=w[5],energy_error_MJ=maxerr,max_UA_relative=max(x[8] for x in rows),
       max_component_mol_s=max(abs(x[10]) for x in rows),max_energy_MW=max(abs(x[11]) for x in rows),max_mass_kg_s=max(abs(x[9]) for x in rows))
def main():
 with threadpool_limits(limits=1):
    m=network();ref=Replay();stat={};data=[]
    for name in ['feed-','feed1+']:
        stat[name]={}
        for nl in [False,True]:
            rows,b=path(m,ref,name,nl)
            stat[name]['nonlinear' if nl else 'local']=b;data+=rows
            print(name,nl,b,flush=True)
    dump('march8',stat)
    save_csv('march8','case nonlinear dt_s t_s min_K limiting delta_product_K net_MW relative_UA mass_kg_s max_component_mol_s energy_error_MW R1_SP R2_SP',data)
if __name__=='__main__':main()
