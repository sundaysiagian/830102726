"""Closed-loop nonlinear replay, local pairing and contour sections."""
from control import *
def pairing(l):
    P=l.p
    m=P.m
    n=m.nlp
    # At four limiting UA surfaces, leave only process equations and d fixed.
    ids=[i for i in l.idx if P.lo[i]==P.hi[i] or P.names[i].endswith('.UA')]
    u=list(m.W.values())+list(m.F.values())+[m.P[c]['Ph'] for c in mfc.CYC]
    y=[s['Tout']-s['Tdew'] for s in m.cold.values()]+[m.Tng[4]]+[m.P[c]['Pl'] for c in mfc.CYC]+m.Tng[1:4]+[m.P['sr']['Pm']]
    M=ca.vertcat(P.v[ids],ca.vertcat(*u))
    A=ca.Function('jd',[P.x],[ca.jacobian(M,P.x),ca.jacobian(ca.vertcat(*y),P.x)])(P.x0)
    # Feed and seawater sensitivity at fixed physical inputs (common SW approach).
    fixed=[i for i in ids if i not in P.ids]
    eq=ca.vertcat(P.v[fixed],ca.vertcat(*u),P.v[P.ids])
    AE=ca.Function('je',[P.x],[ca.jacobian(eq,P.x)])(P.x0)
    Dy=np.asarray(A[1])@splu(AE.sparse()).solve(np.eye(P.nn)[:,-4:])
    assert A[0].size1()==P.nn
    X=splu(csc_matrix(A[0])).solve(np.eye(P.nn)[:,-12:])
    G=np.asarray(A[1])@X
    R=G*np.linalg.inv(G).T
    save('rga',dict(u=list(m.W)+list(m.F)+['pr.Ph','lr.Ph','sr.Ph'],y=['sh1','sh2','sh3','sh4','tc1','pc1','pc2','pc3','so1','so2','so3','so4'],
        G=G,Dy=Dy,RGA=R,row_error=max(abs(R.sum(1)-1)),col_error=max(abs(R.sum(0)-1))))
def validate(l):
    P=l.p
    vendor=np.array([.25,.35,.35,.004,.004,.024,.004,.024,.024,.004]+[.008*abs(v) for v in l.y0[10:14]]+[.35,.35,.35])
    opt=l.designH(l.sigma)
    ins=l.designH(vendor)
    l.data.update(benchmark=opt,spec_screen=ins)
    rng=np.random.default_rng(3801)
    directions=np.vstack([np.zeros(4),np.eye(4),-np.eye(4),np.array(list(itertools.product([-1,1],repeat=4)))])
    cases=[]
    for mul,dirs in [(1.,directions),(.02,directions[1:9])]:
        for di in dirs:
            d=mul*l.dscale*di
            x,o=P.solve(d)
            if o['ok']:
                test=P.audit(x)
                o.update(audit=test)
                o['ok']=not test['mismatch'] and test['minDT']>=FLOOR-.001 and abs(test['dW'])<.001
            results={}
            noises=rng.choice([-1.,1.],len(l.sigma))
            for key,H,noise,back in [('H',opt['H'],0,None),('single',opt['individual'],0,None),
                  ('benchmark',opt['H'],noises*l.sigma,None),('instrument',ins['H'],noises*vendor,None),
                  ('reserve',opt['H'],noises*l.sigma,{k:-.1 for k in ['pr.motor','lr.motor','sr.motor','Tng4'] if P.names.index(k) in list(l.idx)})]:
                noise=noise+np.zeros(len(l.sigma))
                z=l.simulate(H,d,noise,back=back)
                if z is None:
                    results[key]=dict(status='Newton failed')
                    continue
                J=float(P.J(z))
                lo,hi=P.bounds(d)
                val=col(P.V(z))
                v=np.maximum(lo-val,val-hi)
                violations=[P.names[i] for i in np.where(v>1e-6)[0]]
                audit=None
                if not violations:
                    audit=P.audit(z)
                    if audit['mismatch'] or audit['minDT']<FLOOR-.001 or abs(audit['dW'])>.001:violations.append('phase/replay')
                ok=not violations and o['ok']
                results[key]=dict(status='compared' if ok else 'rejected' if violations else 'no reference',
                    J=J,loss=J-o['J'] if ok else None,violations=violations,audit=audit,
                    local=.5*(H@(l.F@(di*mul)+noise))@l.Juu@(H@(l.F@(di*mul)+noise)))
            cases.append(dict(d=d,noise_sign=noises,optimum=o,policies=results))
    summary={}
    for k in cases[0]['policies']:
        u=[i['policies'][k] for i in cases]
        vals=[i['loss'] for i in u if i.get('loss') is not None]
        summary[k]=dict(compared=len(vals),failed=sum(i['status'] in ('Newton failed','rejected') for i in u),
                 mean=np.mean(vals) if vals else None,maximum=max(vals) if vals else None)
    l.data.update(summary=summary,cases=cases)
    print(summary,flush=True)
    save('soc',l.data)
def grid(l):
    P=l.p
    tags=[l.names[j] for j in l.pos]
    H=np.eye(len(l.names))[l.pos]
    # Group inequalities by physical role and evaluate their worst margin.
    def group(s):
        if s.endswith('.motor'):return 0
        if s.endswith('.UA'):return 1
        if s.endswith('.superheat') or s=='Tng4':return 2
        if '.dT' in s:return 3
        if s.endswith(('.Pl','.Pm','.Ph')) or s=='pr.cond':return 4
        return 5
    groups=np.array([group(i) if a!=b else 6 for i,a,b in zip(P.names,P.lo,P.hi)])
    scale=np.maximum(abs(col(P.V(P.x0))),1.)
    rows=[]
    # Retain all scalar limits. A boundary is plottable only if it intersects
    # the section. Record coincident and slack limits as well.
    v0=col(P.V(P.x0))
    save('constraints',dict(variables=P.nn,equalities=int(sum(groups==6)),rows=[
        dict(index=i,name=name,group=int(g+1),value=v0[i],lower=P.lo[i] if np.isfinite(P.lo[i]) else None,upper=P.hi[i] if np.isfinite(P.hi[i]) else None,scale=scale[i])
        for i,(name,g) in enumerate(zip(P.names,groups)) if g!=6]))
    def limits(hist):
        t=np.array(hist)
        fields=[]
        for i in np.flatnonzero(groups!=6):
            a=t[:,i]
            lo,hi=float(min(a)),float(max(a))
            state='slack' if lo>1e-7 else 'coincident' if max(abs(lo),abs(hi))<1e-7 else 'edge'
            row=dict(index=int(i),name=P.names[i],group=int(groups[i]+1),minimum=lo,maximum=hi,state=state)
            if state=='edge':row['margin']=a
            fields.append(row)
        return fields
    # Two sections through the free coordinates (all of them when two remain).
    sections=[(0,2,5.,3.),(0,1,4.,300.)] if l.free>=3 else [(0,1,5.,300.),(0,1,10.,600.)]
    for a,b,da,db in sections:
        pts=[];hist=[]
        for i,j in itertools.product(range(-10,11),repeat=2):
            du=np.zeros(l.free)
            du[[a,b]]=[da*i/10,db*j/10]
            z=l.simulate(H,[0]*4,du=du)
            if z is None:continue
            v=col(P.V(z))
            slack=np.minimum(v-P.lo,P.hi-v)/scale
            margins=[min(slack[groups==g]) for g in range(6)]
            hist.append(slack)
            ok=P.violation(z,[0]*4)<1.e-6
            pts.append([i,j,float(P.J(z)),int(ok),*margins])
        best=min([v for v in pts if v[3]],key=lambda v:v[2])
        print('grid',a,b,best[:4],sum(v[3] for v in pts),flush=True)
        rows.append(dict(axes=[tags[a],tags[b]],centre=l.y0[l.pos][[a,b]],width=[da,db],points=pts,best=best,limits=limits(hist)))
    # Independent equipment projections. Relax two active RHS values and solve
    # all energy, flash and material equations at fixed three free coordinates.
    act=[P.names[i] for i in l.idx]
    pairs=[('pr.cond','pr.motor',.25,.22),('pr.motor','lr.motor',.3,.25)] if 'pr.motor' in act else [('pr.cond','pr1.superheat',.25,.25),('lr.motor','sr.Ph',.3,1.)]
    for xname,yname,dx,dy in pairs+[
           ('lr.superheat','sr.superheat',.25,.25),('Tng4','sr.superheat',.25,.25),('pr1.superheat','pr2.superheat',.25,.25)]:
        pts=[];hist=[]
        names=[xname,yname]
        centre=[col(P.V(P.x0))[P.names.index(i)] for i in names]
        for i,j in itertools.product(range(-10,11),repeat=2):
            z=l.simulate(H,[0]*4,back={xname:i*dx/10,yname:j*dy/10})
            if z is None:continue
            v=col(P.V(z))
            slack=np.minimum(v-P.lo,P.hi-v)/scale
            margins=[min(slack[groups==g]) for g in range(6)]
            hist.append(slack)
            pts.append([i,j,float(P.J(z)),int(P.violation(z,[0]*4)<1.e-6),*margins])
        best=min([v for v in pts if v[3]],key=lambda v:v[2])
        rows.append(dict(axes=names,centre=centre,width=[dx,dy],points=pts,best=best,limits=limits(hist)))
        print('slice',names,best[:4],sum(v[3] for v in pts),flush=True)
    save('slices',rows)
def run(m):
    p=Program(m)
    l=Local(p)
    pairing(l)
    grid(l)
    validate(l)
    p.multistart()
    p.borders()
if __name__=='__main__':
    p=Program(resume())
    l=Local(p)
    pairing(l)
    grid(l)
    validate(l)
