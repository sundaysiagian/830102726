"""Regression only on experimental binary bubble pressures. Independent numpy cubic root solver."""
from basis import *
import csv
from scipy.optimize import root,least_squares
from scipy.special import expit,logit
from functools import lru_cache

R=8.31446261815324
def phi(t,p,x,ids,k,gas):
    # Pressure in bar(a), temperature in K
    ids=np.array(ids)
    a=np.sqrt(.45724/Pc[ids])*R*Tc[ids]*(1+(.37464+1.54226*omega[ids]-.26992*omega[ids]**2)*(1-np.sqrt(t/Tc[ids])))
    b=.07780*R*Tc[ids]/Pc[ids]
    aa=np.outer(a,a)*(1-k)
    am=x@aa@x
    bm=b@x
    A=am*p*1e5/(R*t)**2; B=bm*p*1e5/(R*t)
    zz=np.roots([1.,B-1,A-2*B-3*B**2,B*(B+B**2-A)])
    rr=zz.real[(abs(zz.imag)<1e-8)&(zz.real>B)]
    Z=max(rr) if gas else min(rr)
    s=np.sqrt(2)
    ln=(b/bm)*(Z-1)-np.log(Z-B)-A/B/(2*s)*(2*(aa@x)/am-b/bm)*np.log((Z+(1+s)*B)/(Z+(1-s)*B))
    return ln,Z
def bubble(row,k):
    t=row['T_K'];xi=row['x'];ids=row['ids']
    x=np.array([xi,1-xi])
    bp=np.array([[0,k],[k,0]])
    def residual(v,detail=False):
        y=np.array([expit(v[1]),expit(-v[1])])
        p=np.exp(v[0])
        fl,zl=phi(t,p,x,ids,bp,False)
        fv,zv=phi(t,p,y,ids,bp,True)
        if detail:return p,y[0],zl,zv
        return np.log(x)-np.log(np.maximum(y,1e-300))+fl-fv
    # Independent of observed P and y.
    ii=np.array(ids)
    W=Pc[ii]*1e-5*np.exp(5.373*(1+omega[ii])*(1-Tc[ii]/t))
    P0=x@W
    for alpha in [.8,.5,.3,1.15]:
        sol=root(residual,[np.log(alpha*P0),np.log(x[0]*W[0]/(x[1]*W[1]))],tol=1e-10)
        p,y,zl,zv=residual(sol.x,True)
        if max(abs(sol.fun))<1e-8 and y>xi+1e-6 and zv>zl+1e-5:return p,y
    raise ValueError(f'Nontrivial bubble root failed at {row} k={k}')
def load():
    rows=[]
    with open(ROOT/'data/N74.csv') as f:
        for i,r in enumerate(csv.DictReader(f),1):
            t,x,p,y=map(float,r.values())
            rows.append(dict(source='N74',row=i,ids=[3,0],T_K=t,x=x,P_bar=p,y=y,fit=t<120))
    with open(ROOT/'data/V07.csv') as f:
        for r in csv.DictReader(f):
            t=float(r['T_K']);ind=int(r['set_P'])
            rows.append(dict(source='V07 sets '+r['set_P']+'/'+r['set_y'],row=int(r['row']),ids={2:[3,0],6:[3,1],10:[0,1]}[ind],T_K=t,x=float(r['x_i']),P_bar=float(r['P_kPa'])/100,y=float(r['y_i']),fit=(ind!=2 and t>160)))
    return rows
def regression(rows):
    def fn(kk):
        return np.array([np.log(bubble(r,float(kk[0]))[0]/r['P_bar']) for r in rows])
    sol=least_squares(fn,[.025],bounds=(-.1,.2),xtol=1e-11,gtol=1e-10,ftol=1e-11)
    assert sol.success
    return float(sol.x[0])
@lru_cache(None)
def fitted():
    rows=load(); kij=np.zeros((4,4))
    for pair in [[3,0],[3,1],[0,1]]:
        i,j=pair
        kij[i,j]=kij[j,i]=regression([r for r in rows if r['ids']==pair and r['fit']])
    return kij
def main():
    rows=load(); k=fitted();summary={}
    for pair in [[3,0],[3,1],[0,1]]:
        i,j=pair
        g=[r for r in rows if r['ids']==pair]
        train=[r for r in g if r['fit']]
        sub=dict(kij=k[i,j],leave_one_out=[regression(train[:q]+train[q+1:]) for q in range(len(train))])
        for tag,kk in [('zero',0.),('fitted',k[i,j])]:
            for r in g:
                p,y=bubble(r,kk)
                r[tag]=dict(P_bar=p,error_bar=p-r['P_bar'],error_pct=100*(p/r['P_bar']-1),y=y,dy=y-r['y'])
            for kind,b in [('train',True),('test',False)]:
                cases=[r[tag] for r in g if r['fit']==b]
                sub[tag+'_'+kind]=dict(N=len(cases),pressure_AARD_percent=np.mean([abs(v['error_pct']) for v in cases]),max_abs_error_bar=max(abs(v['error_bar']) for v in cases),vapour_MAE=np.mean([abs(v['dy']) for v in cases]))
        summary[species[i]+'-'+species[j]]=sub
        print(pair,sub,flush=True)
    dump('binary_regression',dict(kij=k,summary=summary,rows=rows))
if __name__=='__main__':main()
