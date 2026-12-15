"""Controller equilibria from fixed-UA equations. No power optimisation inside the policy."""
from dispatch import *
from scipy.optimize import least_squares
from validate5 import save_csv
from functools import lru_cache
@lru_cache(None)
def settings():
    a=value('economic')['nominal']['opt']['sol']
    c=value('soc_operating')
    return np.array(a['u']),np.array(a['ratios']),np.array(c['baseline']),-np.array(c['H'])[:,2:]
def command(m):
    x,rat,base,D=settings();k=m.kw
    d=np.array([(k['F']/feed-1)/.10,(k['feedT']-30)/3,(k['water']-6)/3,(k['X'][1]-.057)/.005])
    z=base+D@d
    return d,z
def residual(m,y,mode,margin,bias):
    # Rows are the six fixed areas, two PR limit controls, two flow controls and split pressure.
    # A common dT backoff is in K. For PR apply an enthalpy backoff in kJ/kg.
    x,rat,base,D=settings()
    d,sched=command(m)
    u=m.ref+y*scales
    _,_,E,A,G,J=m.evaluate(y)
    U=np.diag(scales);epsilon=margin
    def cv(i):
        # Alternate temperature-margin study uses h(p,Tdew+2+margin) rather than a constant enthalpy offset.
        if 4<=i<=7 and hasattr(m,'dry_extra'):
            j=levels[i-4]
            add=m.dry_extra[j]
            return ((G[i]-add(u[6+j]))/60.,(J[i]-add(u[6+j],1)*U[6+j])/60.,m.labels[i])
        return ((G[i]-epsilon)/(60. if i<10 else 1.),J[i]/(60. if i<10 else 1.),m.labels[i])
    def goal(i,target,factor=1.,name=None):return ((u[i]-target)*factor,U[i]*factor,name or str(i))
    def low(*seq):return min(seq,key=lambda row:row[0])
    # A and B independently track the minimum of their two dry residuals, with a pressure ceiling.
    Arow=low(cv(4),cv(5),goal(6,m.max[6],-5.,'pA ceiling'))
    Brow=low(cv(6),cv(7),goal(7,m.max[7],-10.,'pB ceiling'))
    if getattr(m,'guard_precool',False):
        Arow=low(Arow,cv(10),cv(11))
        Brow=low(Brow,cv(12),cv(13))
    p=goal(10,float(np.clip(sched[1],12.,26.)),1.,'split pressure')
    # A positive bias means the meter reads high. Biases are ordered NG.B, LR.B, NG.L, SR.L.
    def ratio(i,r):
        meter=i-4
        target=r*m.f2*(1+bias[2*meter])/(1+bias[2*meter+1])
        return goal(i,target,1.,['R1 hold','R2 demand'][meter])
    if mode=='fixed':
        L,S=ratio(4,rat[0]),ratio(5,rat[1])
    else:
        L=cv(14)
        S=ratio(5,sched[0] if mode!='constant' else rat[1])
        if mode in ['selector','constant']:
            S=low(S,cv(15))
    rows=[Arow,Brow,L,S,p]
    return np.r_[E,[t[0] for t in rows]],np.vstack([A]+[t[1] for t in rows]),[t[2] for t in rows]
def solve_policy(m,mode='selector',margin=.02,bias=(0.,0.,0.,0.),warm=None):
    x,rat,base,D=settings()
    d,sched=command(m)
    # Predictor from a single nominal design, scaled with feed. No disturbed optimum is an input.
    u=x.copy()
    u[:6]*=m.kw['F']/feed
    u[6:10]+=d[0]*np.array([-.3,-.09,-.07,-.17])
    u[6]+=.15*d[2]
    u[10]=np.clip(sched[1],12.,26.)
    if warm is not None:u=warm.copy()
    lo=(m.min-m.ref)/scales;hi=(m.max-m.ref)/scales
    y=np.clip((u-m.ref)/scales,lo,hi)
    def eq(y):return residual(m,y,mode,margin,bias)
    steps=[]
    for exact in [False,True]:
        m.exact=exact
        r=least_squares(lambda z:eq(z)[0],y,jac=lambda z:eq(z)[1],bounds=(lo,hi),method='trf',
             xtol=3e-11,gtol=3.e-11,ftol=3.e-11,max_nfev=95,x_scale='jac')
        y=r.x.copy()
        steps.append(dict(n=r.nfev,maxabs=max(abs(r.fun)),message=r.message))
        if not exact and steps[-1]['maxabs']>.05:break
    e,J,selected=eq(y)
    u=m.ref+y*scales
    cost,_,_,_,G,_=m.evaluate(y)
    violations={s:g for s,g in zip(m.labels,G) if g< -1.e-5}
    row=dict(mode=mode,u=u,steps=steps,e=e,selector=selected,raw_sched=sched,d=d,ratios=u[4:6]/m.f2,accepted=False,
        residual=max(abs(e)),violations=violations,margin=margin,rank=int(np.linalg.matrix_rank(J)),bias=bias)
    if max(abs(e))>1.e-6 or not m.exact:row.update(reason='equality');return row
    if violations:row.update(reason='constraint');return row
    if min(u-m.min)<-1.e-7 or min(m.max-u)<-1.e-7:row.update(reason='bounds');return row
    try:
        rep=replay(m,dict(u=u,net_MW=cost),True)
    except (ValueError,AssertionError,RuntimeError) as err:row['reason']='replay '+str(err)[:120];return row
    a=rep['audit']
    if hasattr(m,'dry_extra'):
        row['branches']={k:{key:q[key] for key in ['fine_min_K','fine_location','superheat','min_K']} for k,q in rep['branches'].items()}
    row.update(audit=a,c6=rep['c6'],c1=rep['c1'],motor_MW=rep['motor_MW'],recovery=rep['recovered_MW'])
    if not rep['accepted'] or not .4999999<=rep['c1']['fraction']<=1.0000001:
        row['reason']='replay';return row
    row.update(components_abs_mol_s=np.max([np.abs(v['components_mol_s']) for v in rep['ledger']['units'].values()],axis=0),unit_residuals={k:[v['mass_kg_s'],*v['components_mol_s'],v['residual_MW']] for k,v in rep['ledger']['units'].items()},cycles=rep['ledger']['cycles'])
    row.update(accepted=True,net_MW=rep['net_MW'],R1_cmd=u[4]*(1+bias[1])/(m.f2*(1+bias[0])),R2_cmd=u[5]*(1+bias[3])/(m.f2*(1+bias[2])))
    return row
def cases6():
    for n,v in value('economic').items():
        yield n,proj(getfrac(n)),v['opt']['replay']['net_MW']
    yield 'Water4',proj(dict(water=4.)),value('water4')['replay']['net_MW']
    more=value('recovery_cases')
    for n,v in value('joint_cases').items():
        kw=v['operated'].copy();kw['X']=np.array(kw['X'])
        c=v['opt']
        if not c['success']:
            t=more[n][-1]
            assert t['checked']
            kw['F']=feed*t['feed_fraction'];c=t['candidate']
        yield n,kw,c['net_MW']

def fresh():
    # Chosen interior perturbations. Entries are percent feed, sea, inlet gas, xC2.
    for i,(f,w,t,x) in enumerate([(93,5.,28.,.054),(93,7.,32.,.060),(97,4.5,31.,.059),(97,7.5,29.,.053),
                                  (103,5.,32.,.061),(103,7.,28.,.055),(107,4.5,29.,.056),(107,7.5,31.,.060)]):
        yield 'Test'+str(i+1),dict(F=feed*f/100.,water=w,feedT=t,X=z+(x-.057)*np.array([-1.,1.,0.,0.]))
def benchmark(m,v):
    # Called after the policy decisions to estimate the cost of the new cases only.
    from reconcile import Ip,refine
    ip=Ip(m);out=[]
    for seed in [m.ref,settings()[0],np.array(v['u'])]:
        try:
            s=ip.solve(seed)
            q=dict(ip_status=s['msg'],ip_ok=s['ok'])
            start=s['u'] if s['ok'] else seed
            a=refine(m,start,{},True)
            q.update(accepted=a['success'],message=a['sol']['msg'])
            if a['success']:
                q.update(net_MW=a['replay']['net_MW'],audit=a['replay']['audit'],u=a['sol']['u'])
            out.append(q)
        except (ValueError,RuntimeError,AssertionError) as err:out.append(dict(accepted=False,error=str(err)[:140]))
    return dict(attempts=out,best=min((a['net_MW'] for a in out if a['accepted']),default=None))
def measure(v,ref):
    if v['accepted'] and ref is not None:
        v['delta_kW']=1000*(v['net_MW']-ref)
        v['reference_consistent']=bool(v['delta_kW']>=-.005)
    return v
def run_case(n,kw,ref):
    c=cooler(**kw)
    row=dict(inputs=kw,c1=c)
    if not c['feasible'] or not .4999999<=c['fraction']<=1.0000001:
        row.update(reason='C1 capacity or bank');return row
    m=Fixed('nominal',kw=kw)
    v=solve_policy(m)
    candidates={'selector':v}
    for k in ['constant','fixed']:
        candidates[k]=solve_policy(m,k,warm=v['u'])
    if ref is None:
        a=benchmark(m,v);row['benchmark']=a;ref=a['best']
    row.update(ref_MW=ref,modes={k:measure(t,ref) for k,t in candidates.items()})
    return row
def main():
 with threadpool_limits(limits=1):
    data={};tab=[]
    for n,kw,ref in list(cases6())+[(n,kw,None) for n,kw in fresh()]:
        d=run_case(n,kw,ref)
        data[n]=d
        print('Control',n,[(k,q.get('delta_kW'),q.get('reason')) for k,q in d.get('modes',{}).items()],flush=True)
        for k,t in d.get('modes',{}).items():
            audit=t.get('audit',{})
            tab.append([n,k,kw['F']/feed,kw['water'],kw['feedT'],kw['X'][1],d['ref_MW'],t['accepted'],t.get('net_MW'),t.get('delta_kW'),
              *(t['ratios'] if t['accepted'] else [None]*2),t['u'][10] if t['accepted'] else None,
              *t['selector'][:4],audit.get('min_gap'),audit.get('min_sh'),audit.get('min_motor_margin'),t.get('reason'),t['residual'],str(t['violations'])])
    dump('control_laws',data)
    save_csv('control_trials','case policy feed_fraction sea_C inlet_C C2_mol_frac reference_MW passed shaft_MW delta_kW R1 R2 split_bara PR_A PR_B LR SR gap_K superheat_K spare_MWe reason residual violations',tab)
    # Simultaneous meter errors at the nominal, high-load and two disturbance cases.
    stress={};table=[]
    for n in ['nominal','Flow+','C2-','F90_W9_T33_C62']:
        q=data[n];m=Fixed('nominal',kw=q['inputs'])
        start=np.array(q['modes']['selector']['u'])
        s={};stress[n]=s
        tests=[('margin_'+str(e),e,[0.]*4) for e in [.018,.022,.10,.20]]
        for i,w in enumerate([[1,1,1,1],[1,-1,1,-1],[-1,1,-1,1],[1,-1,-1,1],[-1,1,1,-1],[0,0,0,1],[0,0,0,-1]]):
            tests.append(('bias_'+str(i),.02,[.005*k for k in w]))
        if n=='nominal':
            # Conditional liquid-only meter omits PR-predicted vapour at the S inlet.
            from thermo import flash
            a=value('economic')['nominal']['opt']['replay']['ledger']['streams']['SR.L'];mix=np.array(a['x'])
            f=flash(a['T_C']+C,a['p_bar'],mix);bias=-f[2]*(f[5]@M)/(mix@M)
            tests.append(('liquid_only',.02,[0.,0.,0.,bias]))
        for label,eps,bias in tests:
            v=measure(solve_policy(m,margin=eps,bias=bias,warm=start),q['ref_MW']);s[label]=v
            table.append([n,label,eps,*bias,v['accepted'],v.get('delta_kW'),v.get('R1_cmd'),v.get('R2_cmd'),
                *(v['ratios'] if v['accepted'] else [None,None]),v['selector'][3],v.get('reason'),str(v.get('violations'))])
        print('Stress',n,len(tests),sum(a['accepted'] for a in s.values()),flush=True)
    dump('control_stress',stress)
    save_csv('control_stress','case test extra_margin NG_B_bias LR_bias NG_L_bias SR_bias passed delta_kW R1_meter R2_meter R1_true R2_true SR_selector reason violations',table)
    import guard6
    guard6.main()
if __name__=='__main__':main()
