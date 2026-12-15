"""Local nullspace on the two free coordinates and nonlinear economic checks."""
from reconcile import *
def short(d):
    return {k:v for k,v in d.items() if k!='replay'}|({'audit':d['replay']['audit']} if 'replay' in d else {})
def predict(m,ip,x,hold,reference):
    mv=np.array(x)
    r=m.solve(mv,hold,exact=False)
    if r['ok']:
        v=refine(m,r['u'],hold,False)
    else:v=dict(success=False)
    if not v['success']:
        v=solve_fixed(m,ip,mv,hold)
    if v['success']:v['loss_kW']=1000*(v['replay']['net_MW']-reference)
    return short(v)
def act(m,u):
    m.exact=True;w=(u-m.ref)/scales
    f,g,e,a,b,j=m.evaluate(w)
    ids=np.where(b<1e-4)[0]
    mat=np.vstack((a,j[ids]))
    s=np.linalg.svd(mat,compute_uv=False)
    return dict(rank=int(np.linalg.matrix_rank(mat)),singular_values=s,active=[m.labels[i] for i in ids],free=11-int(np.linalg.matrix_rank(mat)))
def main():
 with threadpool_limits(limits=1):
    data=value('economic')
    opt=data['nominal']['opt']['sol'];x=np.array(opt['u'])
    c0=np.array([opt['ratios'][1],x[-1]])
    def coeff(kw):
        return np.array([(kw['F']/feed-1.)/.1,(kw['feedT']-30.)/3.,(kw['water']-6.)/3.,(kw['X'][1]-.057)/.005])
    slopes=[];probes={}
    for i,(name,sz) in enumerate([('flow',.10),('feedT',.33333333333333),('sea',.16666666666667),('ethane',.10)]):
        resp=[]
        for sign in [-1,1]:
            d=np.eye(4)[i]*sz*sign
            kw=dict(F=feed*(1+.1*d[0]),water=6+3*d[2],feedT=30+3*d[1],X=z+np.array([-.005,.005,0.,0.])*d[3])
            m=Fixed('nominal',kw);ip=Ip(m)
            s=ip.solve(x)
            if not s['ok']:s=m.solve(x)
            assert s['ok'],(name,sign,s['msg'])
            # Identify the linear law on the smooth interpolation only.
            # Full-size validation cases are independent nonlinear replays.
            sol=s
            resp.append(np.array([sol['ratios'][1],sol['u'][10]]))
            probes[name+str(sign)]=dict(kw=kw,response=resp[-1],active=list(sol['active']),net_MW=sol['net_MW'])
        slopes.append((resp[1]-resp[0])/(2*sz))
        print(name,slopes[-1],flush=True)
    slopes=np.array(slopes).T
    Hmat=np.c_[np.eye(2),-slopes];Fmat=np.vstack([slopes,np.eye(4)])
    answer=dict(baseline=c0,probes=probes,H=Hmat,F=Fmat,HF=Hmat@Fmat,nominal=act(Fixed('nominal'),x),cases={})
    dump('soc_operating',answer)
    for n in ['nominal','Flow-','Flow+','C2-','C2+','Sea-','Sea+ limited','FeedT-','FeedT+','Water4']:
        if n=='Water4':
            m=Fixed('nominal',kw=dict(water=4.))
            ip=Ip(m)
            r=ip.solve()
            if not r['ok']:r=m.solve()
            assert r['ok']
            best=refine(m,r['u'],{},True)
            assert best['success']
            dump('water4',best)
        else:
            m=Fixed(n);ip=Ip(m)
            best=data[n]['opt']
        nom=best['sol']
        u=np.array(nom['u']);dh=coeff(m.kw);reference=best['replay']['net_MW']
        pred=c0+slopes@dh
        record=dict(d=dh,target=pred,MW=reference,optimum=[nom['ratios'][1],u[10]],local=act(m,u))
        for name,pair in [('fixed_mid',[None,c0[1]]),('both_coordinates',c0),('Hy',pred),('pressure_Hy',[None,pred[1]])]:
            p=np.clip(pair[1],12.,26.)
            if pair[0] is None:
                uu=u.copy();uu[10]=p
                e=economics(uu,*m.pars)
                if min(e[1:])<0:
                    v=dict(success=False)
                else:
                    q=replay(m,dict(u=uu,net_MW=e[0]),False)
                    v=dict(success=q['accepted'],audit=q['audit'],loss_kW=1000*(e[0]-reference) if q['accepted'] else None)
            elif abs(m.f2*pair[0]-u[5])<1.e-6 and abs(p-u[10])<1e-5:
                v=dict(success=True,loss_kW=0.,reason='reoptimized point already on target')
            else:
                v=predict(m,ip,u,{5:m.f2*pair[0],10:p},reference)
            record[name]=v
        print(n,[(k,record[k].get('loss_kW')) for k in ['fixed_mid','both_coordinates','Hy','pressure_Hy']],flush=True)
        answer['cases'][n]=record
        dump('soc_operating',answer)
if __name__=='__main__':main()
