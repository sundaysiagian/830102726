"""Thermal train water budget and alternate property replay at fixed process duties."""
from utilities3 import *
import gsw,csv
SP=34.26
VMAX=51000.
YEAR=365*24
def profiles(n,r):
    sea=r['ledger']['water']['C1']['inlet_C']
    ls={}
    for k,a in r['ledger']['water'].items():
        if k=='C1':
            st=r['ledger']['streams']['NG.in']
            t=np.linspace(12.,st['T_C'],385)
            h=np.array([H(np.array(st['x']),st['p_bar'],v+C) for v in t])
            q=(h-h[0])*st['kg_s']/1000.
            u,w=.88,1200.
        else:
            t=np.array(a['hot_C']);q=np.array(a['q_MW'])
            u,w=r['c6'][k]['max_UA'],r['c6'][k]['max_water']
        assert abs(q[-1]-a['duty_MW'])<1.e-6 and abs(a['inlet_C']-sea)<1e-9
        ls[k]=(t,q,u,w)
    return sea,ls
def header(sea,ls,sp=SP,p=0.,quick=False):
    sa=float(gsw.SR_from_SP(sp));qsum=sum(q[-1] for t,q,u,w in ls.values())
    h0=gsw.enthalpy_t_exact(sa,sea,p)
    def en(t):return gsw.enthalpy_t_exact(sa,t,p)-h0
    def temp(h):
        t=sea+h/4000.
        for j in range(3):t=t+(h-en(t))/gsw.cp_t_exact(sa,t,p)
        assert np.max(np.abs(h-en(t)))<2e-6
        return t
    def inspect(k,w,exact):
        t,q,u,cap=ls[k]
        tw=temp(q*1e6/w) if exact else sea+250*q/w
        gap=t-tw
        assert min(gap)>0
        uf=np.diff(q)@gapmean(gap)[0]/u
        return dict(w=w,UA_fraction=uf,gap_K=min(gap),rise_K=tw[-1]-sea,
          valid=bool(uf<=1+1e-7 and uf>=(.5 if k=='C1' else 0.)-1e-7 and min(gap)>=2-1e-7 and (100. if k=='C1' else 1.)<=w+1e-6<=cap+2e-6))
    def lower(k,delta,exact):
        t,q,u,cap=ls[k]
        if exact:
            # Do not evaluate a water curve over a nonpositive driving force.
            upper=np.minimum(t-2.,sea+delta)
            # At the minimum flow, some services could otherwise be outside the GSW seawater range.
            if max(upper)>40.:raise ValueError('GSW temperature extrapolation')
            low=max(100. if k=='C1' else 1.,max(1e6*q/en(upper)))
            if low>cap+1e-6:return None
            def res(w):return inspect(k,w,True)['UA_fraction']-1.
            if res(cap)>1e-8:return None
            if res(low)>0:low=brentq(res,low,cap,xtol=1e-8)
        else:
            a=wservice(t,q,sea,sea+delta,u,cap)
            if not a['ok']:return None
            low=a['water_kg_s']
        return low if inspect(k,low,exact)['valid'] else None
    def evaluate(flows,exact):
        total=sum(flows.values())
        services={k:inspect(k,v,exact) for k,v in flows.items()}
        out=temp(1.e6*qsum/total) if exact else sea+250*qsum/total
        rho=gsw.rho_t_exact(sa,out,p);vol=3600*total/rho
        rise=out-sea
        # Residual is heat gain of the mixed return minus the sum of the hot service duties.
        delta=total*(en(out)/1.e6 if exact else .004*rise)-qsum
        assert abs(delta)<1.e-7
        return dict(kg_s=total,m3_h=vol,rise_K=rise,out_C=out,rho_kg_m3=rho,MW_residual=delta,
            unassigned_m3_h=VMAX-vol,external_flow_break_even_m3_h=[VMAX*f-vol for f in (.9,1.,1.1)],
            all_hardware=all(v['valid'] for v in services.values()),max_rise_K=max(v['rise_K'] for v in services.values()),
            header_within_limits=bool(rise<=10.0000001 and vol<=VMAX+1.e-6),services=services)
    def policy(delta,exact=False,mix=False):
        flows={k:lower(k,delta,exact) for k in ls}
        if any(w is None for w in flows.values()):return dict(available=False,missing=[k for k,w in flows.items() if w is None])
        if mix:
            # Constant cp. Extra cooling water may be routed to any non-saturated service.
            goal=max(sum(flows.values()),25.*qsum)
            missing=goal-sum(flows.values())
            for k in sorted(ls,key=lambda k:k=='C1'):
                add=min(missing,ls[k][-1]-flows[k]);flows[k]+=add;missing-=add
            assert missing<1.e-7
        return dict(available=True,**evaluate(flows,exact))
    a=policy(10.);b=policy(10.,True)
    base=dict(inlet_C=sea,Q_MW=qsum,SP=sp,SA_proxy_g_kg=sa,p_dbar=p,mean_cp_J_kgK=en(sea+10.)/10.,
              local=a,teos=b)
    if quick or p!=0 or sp!=SP:return base
    historical=policy(16.-sea)
    combined=policy(max(max(v[0]) for v in ls.values())+30.,mix=True)
    assert a['available'] and a['all_hardware'] and a['header_within_limits']
    assert combined['available'] and combined['all_hardware'] and combined['header_within_limits']
    assert combined['kg_s']<=a['kg_s']+1.e-5
    if b['available']:assert b['all_hardware'] and b['header_within_limits']
    base.update(previous=historical,mixed=combined,unchanged_TEOS=evaluate({k:v['w'] for k,v in a['services'].items()},True),
        rise_tests={str(d):policy(d) for d in (9.,11.)})
    return base
def main():
    # Independent check of units against the first value from each GSW example.
    sa,t,p=34.7118,28.7856,10.
    tests={k:dict(computed=a,reference=b,abs_error=abs(a-b)) for k,a,b in [
        ('rho',gsw.rho_t_exact(sa,t,p),1021.840173185531),('h',gsw.enthalpy_t_exact(sa,t,p),115103.2604783763),
        ('cp',gsw.cp_t_exact(sa,t,p),4002.888003958537),('SR',gsw.SR_from_SP(34.5487),34.711611927085727)]}
    assert max(r['abs_error'] for r in tests.values())<1.e-6,tests
    cases=value('economic')
    cases['Water4']=dict(opt=value('water4'))
    check=value('utility_tests')
    out={};rows=[]
    for n,obj in cases.items():
        r=obj['opt']['replay'];st=r['ledger']['streams']
        sea,ls=profiles(n,r);h=header(sea,ls);out[n]=h
        a=h['local'];b=h['teos']
        assert abs(a['kg_s']-check[n]['water_min_kg_s']['10.0'])<1.e-4
        for k,d in h['rise_tests'].items():
            expected=check[n]['water_min_kg_s'][k]
            assert (not d['available'] and expected is None) or abs(d['kg_s']-expected)<1.e-4
        flows={k:v['water_kg_s'] for k,v in r['ledger']['water'].items()}
        sw=sum(flows.values());ts=sea+250*h['Q_MW']/sw
        assert abs(sw-r['ledger']['total_seawater_kg_s'])<1.e-6
        swvol=sw*3600/gsw.rho_t_exact(h['SA_proxy_g_kg'],ts,0.)
        h.update(scheduled=dict(kg_s=sw,m3_h=swvol,rise_K=ts-sea,unassigned_m3_h=VMAX-swvol))
        stream=st['NG.S'];mt=stream['kg_s']*3600*YEAR/1.e9
        h['annual']=dict(hp_kg_s=stream['kg_s'],hp_Mt_at_8760h=mt,availability_times_mass_yield={str(i):i/mt for i in (4.3,4.6,4.9)},
            equivalent_hours={str(i):YEAR*i/mt for i in (4.3,4.6,4.9)})
        h['design_comparison']={k:dict(m3_s=st[k]['V_m3_s'],reference_m3_s=v,ratio=st[k]['V_m3_s']/v) for k,v in [('B.dry',36.),('L.dry',42.),('S.dry',42.)]}
        if n=='nominal':
            h['sensitivity']={key:header(sea,ls,x,p) for key,x,p in [('SP-10%',SP*.9,0.),('SP+10%',SP*1.1,0.),('p30',SP,30.),('p35',SP,35.)]}
        rows.append([n,sea,h['Q_MW'],swvol,a['m3_h'],h['mixed']['m3_h'],a['unassigned_m3_h'],a['rise_K'],h['previous'].get('rise_K'),h['unchanged_TEOS']['max_rise_K'],b.get('m3_h'),mt,*[v['m3_s'] for v in h['design_comparison'].values()]])
        print(n,'flow',round(swvol,1),round(a['m3_h'],1),round(h['mixed']['m3_h'],1),b.get('m3_h'),b.get('missing'),flush=True)
    dump('site_water',dict(gsw=gsw.__version__,examples=tests,max_m3_h=VMAX,ST19_mean_m3_h=373833261/YEAR,cases=out))
    with (ROOT/'results/water_budget.csv').open('w',encoding='utf8',newline='') as fp:
        w=csv.writer(fp);w.writerow('case sea_C heat_MW scheduled_m3_h conservative_m3_h pooled_m3_h balance_m3_h conservative_rise_K old16_rise_K TEOS_fixed_max_rise_K TEOS_rescheduled_m3_h HP_Mt_8760h PR_low_m3_s LR_m3_s SR_m3_s'.split());w.writerows(rows)
if __name__=='__main__':main()
