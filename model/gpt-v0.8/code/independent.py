"""Out-of-sample tests. No regression uses these rows."""
from calibrate import bubble,phi
from thermo import *
import csv
def main():
    tests={}
    for n,tag in [('T18','rho'),('B12','P'),('M15','P')]:
        rows=[]
        with (ROOT/'data'/f'{n}.csv').open() as f:
            for i,r in enumerate(csv.DictReader(f),1):
                d=dict(index=i,source=r)
                if n=='T18':
                    t,p,x,y,q=map(float,r.values())
                    liquid=np.array([x,1-x-y,0.,y])
                    # density measurements refer to the specified liquid composition, not the total two-phase fluid
                    _,Z,_,_=phase(t,p/100,liquid,-1,fitted())
                    pred=1000*p*(M@liquid)/(Z*R*t)
                    ids=[0,1,3]
                    Z2=phi(t,p/100,liquid[ids],ids,fitted()[np.ix_(ids,ids)],False)[1]
                    assert abs(Z-Z2)<1e-9
                    d.update(rho_kg_m3=pred,PT_indicator=flash(t,p/100,liquid)[2],x=liquid,root_error=Z-Z2)
                else:
                    x,t,q,y=map(float,r.values())
                    ids=[0,1] if n=='B12' else [0,2]
                    if n=='M15':y=1-y
                    try:
                        if x==1.:
                            pure=np.array([1.,0.,0.,0.])
                            def satres(p0):
                                l,lo,*_=phase(t,p0,pure,-1,fitted())
                                v,hi,*_=phase(t,p0,pure,1,fitted())
                                assert hi>lo+1.e-5
                                return l[0]-v[0]
                            pc=brentq(satres,.5,9.,xtol=1e-11)
                            yc=1.;d['endpoint']=True
                        else:
                            pc,yc=bubble(dict(T_K=t,x=x,ids=ids),fitted()[tuple(ids)])
                    except (ValueError,ArithmeticError,np.linalg.LinAlgError) as e:
                        rows.append(dict(**d,unresolved=str(e)));continue
                    pred=pc*100
                    d.update(calc_kPa=pred,yCH4=yc,dy=yc-y)
                d.update(error_pct=100*(pred/q-1))
                rows.append(d)
        err=[abs(v['error_pct']) for v in rows if 'error_pct' in v]
        mix=[abs(v['error_pct']) for v in rows if 'error_pct' in v and not v.get('endpoint')]
        tests[n]=dict(n=len(rows),solved=len(err),AARD_pct=np.mean(err),mixed_only_pct=np.mean(mix),maximum_pct=max(err),rows=rows)
        print(n,len(rows),len(err),np.mean(err),max(err),flush=True)
    dump('independent',tests)
if __name__=='__main__':main()
