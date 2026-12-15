"""Perturb previously zero interactions and line losses without changing the nominal case."""
from reconcile import *
from utilities3 import wservice
from copy import deepcopy
from scipy.optimize import minimize_scalar
def line_trial(case,f):
    r=case['replay'];L=r['ledger'];s=L['streams']
    sections={};coolers={};resid=[];alt={}
    def comp(name,source,dest,h_in=None):
        inlet=s[source];outlet=s[dest];x=np.array(inlet['x']);m=inlet['kg_s']
        p=inlet['p_bar']*(1-f);pd=outlet['p_bar']/(1-f)
        if h_in is None:h_in=inlet['h_kJ_kg']
        ts=Th(x,p,h_in)
        work,td=compressor(x,p,ts,pd)
        dh=H(x,pd,td)-h_in
        t=Th(x,outlet['p_bar'],h_in+work)
        ent=H(x,outlet['p_bar'],t)
        residuals=m*np.array([H(x,p,ts)-h_in,dh-work,ent-h_in-work])/1000.
        resid.extend(residuals)
        sections[name]=dict(kg_s=m,pin_bar=p,pout_bar=pd,Tin_C=ts-C,Tout_C=td-C,after_line_C=t-C,shaft_MW=m*work/1000,
            inlet_indicator=flash(ts,p,x)[2],residuals_MW=residuals)
        return ent,t
    h,_=comp('PR1','B.dry','PR.side')
    mixed=(h*s['PR.side']['kg_s']+s['A.ret']['h_kJ_kg']*s['A.ret']['kg_s'])/s['PR.mix']['kg_s']
    for name,key,end,lo in [('PR2','PR.mix','PR.H','PR.0'),('LR','L.dry','LR.H','LR.0'),('SR1','S.dry','SR.M','SR.I'),('SR2','SR.I','SR.H','SR.0')]:
        hv,t=comp(name,key,end,mixed if name=='PR2' else None)
        a=s[lo];x=np.array(a['x']);T=np.linspace(a['T_C']+C,t,97)
        q=a['kg_s']*(np.array([H(x,a['p_bar'],v) for v in T])-a['h_kJ_kg'])/1000
        row=r['c6']['C6 '+end];w=L['water']['C6 '+end]
        mass_flow=q[-1]*250./6.
        assert q[-1]>0
        gap=T-C-w['inlet_C']-250*q/mass_flow
        assert min(gap)>0
        ua=np.diff(q)@gapmean(gap)[0]
        alt[end]=wservice(T-C,q,w['inlet_C'],w['inlet_C']+10.,row['max_UA'],row['max_water'])
        coolers[end]=dict(duty_MW=q[-1],added_MW=q[-1]-w['duty_MW'],flow_kg_s=mass_flow,water_margin=row['max_water']-mass_flow,UA=ua,UA_margin=row['max_UA']-ua,min_gap=min(gap))
    work=np.array([v['shaft_MW'] for v in sections.values()])
    spare=np.array([65,32,65])-np.array([work[0]+work[1],work[2],work[3]+work[4]])/.97
    net=sum(work)-r['recovered_MW'];increase=net-r['net_MW']
    balance=increase-sum(v['added_MW'] for v in coolers.values())
    assert abs(balance)<1e-5 and max(abs(np.array(resid)))<1.e-6
    valid=min(spare)>=0 and all(min(a['water_margin'],a['UA_margin'],a['min_gap']-2.)>=-1.e-6 for a in coolers.values())
    possible=min(spare)>=0 and all(t['ok'] for t in alt.values())
    return dict(accepted_variable_water=possible,alternate=alt,loss_fraction=f,net_MW=net,change_MW=increase,power_spare_MWe=spare,accepted=valid,energy_MW=balance,sections=sections,C6=coolers)
def kij_trial(i,k,x,nom):
    K=fitted();old=K.copy()
    assert K[i,2]==0
    try:
        K[i,2]=K[2,i]=k
        sat.cache_clear();tables.cache_clear()
        m=Fixed('nominal');ip=Ip(m)
        rows=[m.solve(x),ip.solve(x)]
        result=dict(starts=[compact(r) for r in rows],success=False)
        for trial in sorted([v for v in rows if v['ok']],key=lambda v:v['net_MW']):
            c=refine(m,trial['u'],{},True)
            if c['success']:
                r=c['replay']
                result.update(success=True,u=c['sol']['u'],net_MW=r['net_MW'],change_MW=r['net_MW']-nom,ratios=c['sol']['ratios'],audit=r['audit'],active=c['sol']['active'],driver_MWe=r['motor_MW'])
                break
            result['status']=c.get('failure',c['sol']['msg'])
        return result
    except (ArithmeticError,AssertionError,ValueError,RuntimeError) as err:return dict(success=False,status=type(err).__name__+' '+str(err)[:150])
    finally:
        K[:]=old;sat.cache_clear();tables.cache_clear()
def pressure_screen(ref,out):
    # For fixed SR inlet and a prescribed intercooler exit, only stage work changes with split.
    record={}
    for name,points in out.items():
        base=ref[name]['opt'];r=base['replay']
        z=r['ledger']['streams'];e=z['SR.I'];inlet=z['S.dry'];m=inlet['kg_s'];tc=e['T_C']+C
        nominal=e['p_bar'];record[name]=[]
        for initial in points:
            f=initial['loss_fraction']
            def stagecost(p):
                first=train(inlet['h_kJ_kg'],inlet['p_bar']*(1-f),p/(1-f),sr,fitted(),190.,.82)[0]
                h=vap(tc,p,sr,fitted())[0]
                last=train(h,p*(1-f),z['SR.H']['p_bar']/(1-f),sr,fitted(),tc,.82)[0]
                return m*(first+last)/1000
            def trial(p):
                c=deepcopy(base);st=c['replay']['ledger']['streams']
                st['SR.M']['p_bar']=st['SR.I']['p_bar']=float(p)
                st['SR.I']['h_kJ_kg']=H(sr,p,tc)
                q=line_trial(c,f)
                assert abs(stagecost(p)-q['sections']['SR1']['shaft_MW']-q['sections']['SR2']['shaft_MW'])<1e-5
                return q
            opt=minimize_scalar(stagecost,bounds=(12.,26.),method='bounded',options={'xatol':1e-7})
            assert opt.success
            press=min([float(opt.x),12.,26.,nominal],key=stagecost)
            result=trial(press)
            one=dict(loss_fraction=f,base_pressure=nominal,minimum_pressure=press,minimizer_iterations=opt.nfev,trial=result,
              saved_kW=1000*(initial['net_MW']-result['net_MW']))
            if not result['accepted_variable_water']:
                # Preserve the rejected unconstrained point and sample a separate feasibility grid.
                feasible=[]
                for pi in sorted(set(np.r_[np.linspace(12.,26.,15),nominal])):
                    try:v=trial(pi)
                    except (ValueError,AssertionError):continue
                    if v['accepted_variable_water']:feasible.append(dict(pressure=pi,MW=v['net_MW']))
                one['grid_feasible']=feasible
            record[name].append(one)
            print('Split',name,f,round(press,5),result['accepted'],result['accepted_variable_water'],flush=True)
    dump('pressure_split',record)
def main():
  with threadpool_limits(limits=1):
    ref=value('economic');nm=ref['nominal']['opt'];x=np.array(nm['sol']['u'])
    out={}
    for case in ('nominal','Flow-','Flow+','Sea+ limited'):
        trials=[line_trial(ref[case]['opt'],f) for f in [0.,.005,.01,.02]]
        assert abs(trials[0]['change_MW'])<1e-6 and trials[0]['accepted']
        out[case]=trials
        print(case,[(round(f['change_MW'],4),bool(f['accepted'])) for f in trials],flush=True)
    dump('line_losses',out)
    pressure_screen(ref,out)
    K0=fitted().copy();tests={}
    for i in [3,1,0]:
        for k in ([-.05,-.01,.01,.05] if i==1 else [-.05,.05]):
            label=species[i]+'-Propane '+str(k)
            r=kij_trial(i,k,x,nm['replay']['net_MW'])
            assert np.array_equal(K0,fitted())
            print(label,r['success'],r.get('change_MW'),r.get('status',''),flush=True)
            tests[label]=r
    # Rebuild after the last perturbed case. Verify that neither cached curves nor activities changed.
    a=Fixed('nominal');a.exact=True
    y=a.evaluate((x-a.ref)/scales)
    assert abs(y[0]-nm['replay']['net_MW'])<5e-6 and max(abs(y[2]))<2.e-6
    dump('propane_stress',tests)
if __name__=='__main__':main()
