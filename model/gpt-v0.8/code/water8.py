"""Check alternate nominal utility dispatch without changing gas targets or the process optimum."""
from kernel8 import *
def main():
 with threadpool_limits(limits=1):
    b=value('kernel8');r=b['ref'];x=np.array(r['z']);q=np.array(r['q'])
    out={}
    for key in ['C1','C6']:
        for factor in [.9,1.,1.1]:
            rise=np.array([8.,6.,6.,6.,6.]);rise[slice(0,1) if key=='C1' else slice(1,5)]*=factor
            xv=x.copy();xv[22:27]=q[6:]*1.e6/(sw_h(xv[29]+rise)-sw_h(xv[29]))
            u,store,y,_=evaluate(xv,q)
            assert max(abs(store))<1e-6 and abs(y[25]-r['prior'])<1e-6
            spills=[waterkeys[i] for i in range(5) if u[i+6]>r['cap'][i] or xv[i+22]>r['hi'][11+i]]
            entry=dict(group=key,factor=factor,water_m3h=y[27],header_K=y[28],max_UA_fraction=max(u[6:]/r['cap']),
              max_flow_fraction=max(xv[22:27]/r['hi'][11:]),net_MW=y[25],excess=','.join(spills) if spills else 'none')
            out[key+str(factor)]=dict(summary=entry,w=xv[22:27],u=u[6:],target=rise)
    dump('water8',out)
    save_csv('water8',' '.join(entry),[x['summary'].values() for x in out.values()])
if __name__=='__main__':main()
