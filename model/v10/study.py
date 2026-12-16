"""Fixed-UA operation, strict benchmarks and controlled continuation."""
from plant import *
from optim.vh2015 import run as vh
from time import perf_counter
N=8
DVS=['feed','TswOut','Tin','N2shift']
ACCEPT=('Solve_Succeeded','Solved_To_Acceptable_Level')
def benchmark():
    x0=vh.U0+list(vh.steady(vh.U0,vh.X0))
    a={}
    for k,target in zip(['economic','cop'],[[1044.2,74.5,288.5,545.2,1.342],[524.8,89.8,134,243.3,1.629]]):
        y,j,s,act=vh.optimise(x0,k)
        v=dict(zip(vh.NAMES,y))
        v['COP']=(v['Q1']+v['Q2'])/(v['PTH1']+v['PTH2'])
        a[k]=dict(status=s,active=act,solution=v,difference={i:[v[i],t,v[i]-t] for i,t in zip(['Q1','Q2','PTH1','PTH2','COP'],target)})
        assert s in ACCEPT and abs(v['COP']-target[-1])<.001
    save('vh2015',a)
def replay(p,eos,label):
    choose(eos)
    m=system(p,N=4,free=set(),limits=False,floor=None,design_run=True)
    s=solve(m)
    r=evaluate(m)
    assert s in ACCEPT and r['violation']<1e-6 and not r['mismatch'], (label,s,r['violation'],r['mismatch'])
    print(label,round(r['W_MW'],5),round(min(r['site_dT'].values()),3),flush=True)
    r['label']=label
    r['eos']=eos
    r['dof_free']=0
    r['binding_imposed']=['SH.'+i for i in r['superheat']]+['Tng4','sw1','sw2','sw3','sw4']+[i+'.Pl' for i in mfc.CYC if abs(p.get(i,r['point'][i])['Pl']-2)<1.e-5]
    return r
def continuation():
    benchmark()
    h=[replay(JS,'SRK','J&S'),replay(JS,'PR','PR')]
    p=deepcopy(JS)
    p['ng']['F']=FN
    for c,z in JZ.items():p[c]['z']=z[:]
    b=site.run(p)
    assert b['F']['pr1']<0
    h.append(dict(label='J03 z + F',point=p,flow=b['F'],prLiq=b['pts']['prLiq'],W_MW=None,status='Rejected: negative PR flow',dof_free=0))
    p['pr']['Ph']=26.
    h.append(replay(p,'PR','restore PR pressure'))
    p['split']=True
    h.append(replay(p,'PR','NGPC/RPC'))
    p=j03()
    h.append(replay(p,'PR','J03 P/T'))
    p['eta']=ETA
    h.append(replay(p,'PR','eta'))
    h.append(replay(design(),'PR','restoration'))
    save('continuation',h)
    save('site_base',replay({},'SRK','site BASE'))
    # Test constrained restoration on the paper charge, with the site's BASE
    # conductance as a stated surrogate for the unpublished gPROMS geometry.
    ms=system({},N=6,free=set(),limits=False,floor=None,design_run=True)
    assert solve(ms) in ACCEPT
    ua=ms.report()['UA']
    pp=deepcopy(JS)
    pp['pr']['Ph']=max(15.03,pr_limit(pp)+.02)
    mt=system(pp,N=6,ua=ua,floor=.2,limits=False)
    mt.nlp.ineq(mt.P['pr']['Ph'],pr_limit(pp),60,'pr.cond')
    stat=solve(mt)
    re=dict(status=stat,UA_limit=ua,violation=mt.max_violation())
    if stat in ACCEPT: re.update(evaluate(mt),active=active(mt))
    re['accepted']=bool(stat in ACCEPT and not re['mismatch'] and min(re['site_dT'].values())>0)
    save('js_restore',re)
    # Impose the paper active set explicitly and test feasibility independently.
    # Do not relabel a restoration with the published power.
    ph=deepcopy(JS)
    ph['pr']['Ph']=max(15.03,pr_limit(ph)+.02)
    trials=[]
    for attempt in range(3):
        mr=system(ph,N=6,ua=ua,floor=.2,limits=False,free=FREE,design_run=True,
                  hold={'Tng4':118.15,'pr.Pl':2.,'lr.Pl':2.,'sr.Pl':2.})
        mr.nlp.ineq(mr.P['pr']['Ph'],pr_limit(ph),60,'pr.cond')
        stat=solve(mr)
        t=dict(status=stat,violation=mr.max_violation())
        trials.append(t)
        if stat not in ACCEPT:break
        t.update(evaluate(mr))
        t['phase_pass']=not t['mismatch'] and min(t['site_dT'].values())>0
        t['accepted']=t['phase_pass'] and min(t['site_dT'].values())>=.2 and abs(t['W_MW']/10.896-1)<.01
        t['active']=active(mr)
        if t['phase_pass']:break
        ph=t['point']
    save('js_active_test',trials)
    choose('PR')
    return h
def values(m):
    n=m.nlp
    return ca.Function('allg',[ca.vertcat(*n.x)],[ca.vertcat(*n.g)])
def active(m,x=None,tol=1e-5):
    n=m.nlp
    if x is None:x=n.sol
    g=np.asarray(values(m)(x)).ravel()
    out=[]
    for names,arr,lo,hi in ((n.xname,x,n.lbx,n.ubx),(n.gname,g,n.lbg,n.ubg)):
        for i,v,l,h in zip(names,arr,lo,hi):
            if h>l and min(abs(v-l),abs(v-h))<tol:
                out.append(i+('+' if abs(v-h)<tol else '-'))
    return out
def nominal():
    choose('PR')
    p=design()
    m=system(p,N=N,free=set(),limits=False,design_run=True)
    assert solve(m) in ACCEPT
    ref=evaluate(m)
    ua={s:1.08*v for s,v in ref['UA'].items()}
    save('area',dict(seed=ref,limits=ua,N=N))
    from regime import derive
    derive(ua)
    import json
    rp=json.loads((ROOT/'results'/'regime.json').read_text()).get('point')
    if rp:p=rp   # start the operation solves from the regime's optimum (released guards may not converge from the design start)
    for i in range(2):
        m=system(p,N=N,ua=ua)
        s=solve(m)
        r=evaluate(m)
        r.update(active=active(m),ua_limits=ua)
        print('I',s,r['W_MW'],r['P'],r['Tng'],r['motors'],r['active'],r['mismatch'],r['violation'],flush=True)
        if s not in ACCEPT:raise ArithmeticError(s)
        p=r['point']
        if i==0:save('first',r)
    assert not r['mismatch'] and r['violation']<1.e-6
    r['sensitivity']={}
    for eta in [.75,.82,.90]:
        b=site.run(dict(p,eta=eta))
        w=trains(b)
        r['sensitivity'][str(eta)]={'shaft':w,'total':sum(w),'motors':w/MOTOR,'headroom':limit()-w/MOTOR}
    r['compare']={'OGJ_MW':127,'ST02_MWe':[57,32,55],'B07_MWe':RATED,
          'annual_Mt_8760h':627101*8760/1e9,'h_for_4.3Mt':4.3e9/627101,
          'kWh_t':r['W_MW']*1000/627.101,'OGJ_8760_kWh_t':127000*8760/4.3e6}
    save('mode_I',r)
    t=system(p,N=N,ua=ua,mode='II')
    s=solve(t)
    u=evaluate(t)
    u['active']=active(t)
    print('II',s,u['W_MW'],u['point']['ng']['F'],u['active'],u['mismatch'],flush=True)
    save('mode_II',u)
    return m
if __name__=='__main__':
    import sys
    if 'bench' in sys.argv:continuation()
    else:nominal()
