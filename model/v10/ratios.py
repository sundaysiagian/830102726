"""Composition feasibility, capacity screens and independent GERG checks.
Use normalized molar replacement fractions, never wt % as mole %.
"""
from plant import *
def pressure_screen(z,T,P):
    # First two-phase boundary descending from liquid. A supercritical
    # single phase need not have a bubble point at this temperature.
    last=P
    for pp in np.linspace(P,.1,110):
        r=site.flash([(z,T,pp*1e5)])[0]
        if r['phase']=='2P':
            if r['beta']>.5:return None
            a,b=pp,last
            for _ in range(25):
                mid=(a+b)/2
                if site.flash([(z,T,mid*1.e5)])[0]['phase']=='2P':a=mid
                else:b=mid
            return b
        last=pp
    return None
def sizing(z,T,P,p2,mol_s):
    H=site.flash([(z,T,P*1e5)])[0]
    v=site.call('volume',pts=[[z,T,P*1e5,H['phase']]])[0]
    rho=MW@z/1000/v
    out=site.ph([(z,p2*1e5,H['H'])])[0]
    a=dict(phase=H['phase'],P1=P,P2=p2,T1_K=T,rho=rho,Q_m3_h=v*mol_s*3600,
           mol_s=mol_s,kg_s=mol_s*MW@z/1000,outlet_PH=out)
    if H['phase']=='L':
        pv=pressure_screen(z,T,P)
        if pv is not None:
            pc=np.dot(z,srk.Pc)*1e-5
            ff=.96-.28*np.sqrt(pv/pc)
            dch=.9**2*(P-ff*pv)
            if dch>0:
                a.update(pv=pv,pc_proxy=pc,FF=ff,FL=.9,dch=dch,choked=P-p2>=dch,
                         flashing_criterion=p2<pv,Kv=a['Q_m3_h']*np.sqrt(rho/1000/min(P-p2,dch)))
    elif H['phase']=='V':
        # IEC turbulent compressible sizing in Kv units, xT and k are test inputs.
        xt=.7
        gamma=1.3
        x=(P-p2)/P
        xc=xt*gamma/1.4
        Y=1-min(x,xc)/(3*xc)
        a.update(xt=xt,gamma=gamma,x=x,xc=xc,choked=x>=xc,Y=Y,
                 Kv=a['Q_m3_h']/Y*np.sqrt(rho/1000/(P*min(x,xc))))
    return a
def ratios(r):
    choose('PR')
    p=r['point']
    flows=r['F']
    out={}
    for tag,c,src,ft,valve in [('FF-1','lr','ng2','lrRet','rv-1'),('FF-2','sr','ng3','srRet','rv-2'),('FF-3','pr','System 27','prDis','rv-27')]:
        z0=np.array(p[c]['z'])
        z=np.array(p['ng']['z'] if c!='pr' else S27)
        F=flows[c] if c!='pr' else flows['pr1']+flows['pr2']
        wild=r['streams'][ft]
        assert wild['phase']=='V'
        # Reference inventory = 600 s of circulating flow, used only for time scaling.
        M=600*F
        sp=.001
        L=F*sp
        compgap=L*(z-z0)
        # Largest fraction of the replacement that may use this source with
        # the remainder independently made up from pure components.
        cap=min(z0[i]/z[i] for i in range(4) if z[i]>0)
        drift=[]
        for rate in [0.,.0001,.001,.01,1.]:
            a=-np.expm1(-rate*F*3600/M)
            zz=z0+a*(z-z0)
            q=deepcopy(p)
            q[c]['z']=zz.tolist()
            item=dict(r=rate,after_1h=zz,after_long_time=z if rate else z0,
                      t63_h=M/(rate*F)/3600 if rate else None,flow=rate*F)
            try:
                b=site.run(q)
                w=trains(b)
                cond=b['pts']['prLiq']['phase']
                pinch=min(gaps(b,True).values())
                if not np.all(np.isfinite(w)) or min(w)<0 or min(b['F'].values())<0:raise ArithmeticError()
                item.update(shaft_MW=w.sum(),delta_MW=w.sum()-r['Wsite'],prLiq=cond,minDT=pinch,
                            motorMargin=limit()-w/MOTOR,capacity_and_pinch_screen=cond=='L' and pinch>=FLOOR and min(limit()-w/MOTOR)>-1e-4)
            except (RuntimeError,ValueError,ArithmeticError,KeyError,TypeError):
                item.update(shaft_MW=None,reason='invalid or unavailable phase/energy solution')
            drift.append(item)
        if c=='pr':
            # Hypothetical source ONLY. No source P/T or verified route on the diagram.
            T,P=118.15,10.
        else:
            s=r['streams'][src]
            T,P=s['T'],s['P']/1e5
        P2=p[c]['Pl']+(.2 if c!='pr' else 0)
        out[tag]=dict(source=src,target=c,wild=ft,valve=valve,F=F,wet_source_assumed=c=='pr',
                      initial=z0,makeup=z,M_mol=M,diagnostic_mol_s=L,net_mol_s=compgap,
                      maximum_share_in_nonselective_loss_replacement=cap,
                      mismatch_L1_mol_s=sum(abs(compgap)),half_split_demand_fraction_of_feed=F/FN,
                      sizing=sizing(z.tolist(),T,P,P2,L),drift=drift)
        checks={}
        for ft_in in {'lr':['lrJT'],'sr':['srJT'],'pr':['prJT1','prJT2']}[c]:
            s=r['streams'][ft_in]
            flash=site.flash([(z0.tolist(),s['T'],s['P'])])[0]
            for key in ('x','y'):
                bath=np.asarray(flash[key])
                checks[ft_in+'.'+key]=dict(composition=bath,net_mol_s=L*(z-bath),
                     mismatch_L1_mol_s=L*sum(abs(z-bath)))
        out[tag]['internal_phase_withdrawal_test']=checks
        assert np.isclose(sum(compgap),0) and cap==0
    # Keep the P&ID bypass as the integrated basis. Expansion is a separate check.
    s=r['streams']['sr4']
    out['sr_expander_screen']=site.call('expand',pts=[[JZ['sr'],s['T'],s['P'],1e6,.76]])[0]
    out['sr_expander_screen']['MW']=out['sr_expander_screen']['w']*flows['sr']/1e6
    save('ratios',out)
    return out
def gerg(r):
    import CoolProp.CoolProp as cp
    names=['Nitrogen','Methane','Ethane','Propane']
    a={}
    for key,v in r['streams'].items():
        if key=='lng':continue
        k=key[:2] if key[:2] in JZ else 'ng'
        z=JZ[k]
        ids=[i for i,x in enumerate(z) if x>0]
        mix=cp.AbstractState('GERG2008','&'.join(names[i] for i in ids))
        mix.set_mole_fractions([z[i] for i in ids])
        T,P=v['T'],v['P']
        try:
            mix.update(cp.PT_INPUTS,P,T)
            rho=mix.rhomass()
            q=mix.Q()
            if not np.isfinite(rho) or rho<=0:raise ArithmeticError('density')
            row=dict(rho_gerg=rho,Q_gerg=q,H_gerg=mix.hmolar(),phase_PR=v['phase'],H_PR=site.flash([(z,T,P)])[0]['H'])
            if v['phase']!='2P':
                row['rho_PR']=MW@z/1000/site.call('volume',pts=[[z,T,P,v['phase']]])[0]
                row['density_pct']=100*(row['rho_PR']/rho-1)
            a[key]=row
        except Exception as e:a[key]=dict(error=str(e)[:180])
    dif={}
    for x,y in [('feed','ng4'),('lr2','lr3'),('sr2','sr3'),('sr3','sr4'),('prLiq','prSub1')]:
        if 'error' not in a[x] and 'error' not in a[y]:
            dif[x+'-'+y]={k:a[x]['H_'+k]-a[y]['H_'+k] for k in ['PR','gerg']}
    save('gerg',dict(states=a,dH_J_mol=dif,failures=[k for k in a if 'error' in a[k]]))
if __name__=='__main__':
    r=json.loads((ROOT/'results/mode_I.json').read_text())
    ratios(r)
    gerg(r)
