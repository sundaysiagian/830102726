"""Simultaneously test a common thermal reserve and the TEOS water budget at one feed per case."""
from guard6 import *
from site5 import profiles,header
def close(v):
    ledger=v['ledger'];st=ledger['streams']
    def terms(tags):
        r=np.zeros(6)
        for k in tags:
            s=st[k];x=np.array(s['x']);m=s['kg_s']
            assert abs(sum(x)-1.)<1.e-8 and abs(m/(x@M)-s['mol_s'])<1.e-6
            r+=np.r_[m,x*m/(x@M),s['h_kJ_kg']*m/1000.]
        return r
    total=np.zeros(6);w=q=0.;units={}
    for k,u in ledger['units'].items():
        a=terms(u['inputs'])-terms(u['outputs'])
        w+=u['W_in_MW'];q+=u['Q_out_MW']
        a[-1]+=u['W_in_MW']-u['Q_out_MW']
        total+=a; units[k]=a
        assert max(abs(a))<1.e-6
    outer=terms(['NG.in'])-terms(['NG.NGL','NG.S'])
    outer[-1]+=w-q
    assert max(abs(total-outer))<1.e-8 and max(abs(outer))<1.e-6 and abs(w-v['net_MW'])<1.e-6
    units['boundary including external scrub proxy']=outer
    return units
def evaluate(n,kw,old):
    m=Fixed('nominal',kw=kw);trials={}
    for e in [.2,.1,.3]:
        if old is not None:
            r=old[str(e)];t=r['override'] or r['initial'];extra_used=r['override'] is not None
        else:
            m.guard_precool=False;m.dry_extra=extra(e)
            t=solve_policy(m,margin=e)
            extra_used=not thermal_check(t,e)
            if extra_used:
                orig=t
                m.guard_precool=True
                t=solve_policy(m,margin=e,warm=np.array(orig['u']) if orig['accepted'] else None)
                thermal_check(t,e)
                t.update(original=orig)
        a=dict(pass_all=False,extra_selector=extra_used,thermal_pass=t['margin_pass'],candidate=t)
        trials[str(e)]=a
        if not t['margin_pass']:
            a.update(reason=t.get('reason','thermal reserve'))
            continue
        v=replay(m,dict(u=np.array(t['u']),net_MW=t['net_MW']),True)
        aa=v['audit']
        assert v['accepted'] and min(aa['min_gap'],aa['min_sh'])>=2.+e-2.e-5
        assert max(aa['max_unit_mass'],aa['max_unit_energy'],aa['max_component'],abs(aa['global_MW']),abs(aa['global_mass']))<1.e-6
        sea,ls=profiles(n,v)
        w=header(sea,ls,quick=True)['teos']
        st=v['ledger']['streams']
        a.update(water=w,net_MW=v['net_MW'],motor_MW=v['motor_MW'],audit=aa,independent=close(v),
                 inlet_m3_s=[st[k+'.dry']['V_m3_s'] for k in 'BLS'],product_kg_s=st['NG.S']['kg_s'],
                 feed_kg_s=st['NG.in']['kg_s'],feed_mol_s=st['NG.in']['mol_s'],product_mol_s=st['NG.S']['mol_s'],
                 ratios=[st[j]['kg_s']/st[i]['kg_s'] for i,j in [('NG.B','LR.B'),('NG.L','SR.L')]])
        if not w['available']:a.update(reason='TEOS '+' '.join(w['missing']))
        elif not w['all_hardware'] or not w['header_within_limits']:a.update(reason='water checks')
        else:a.update(pass_all=True)
    return dict(fraction=kw['F']/feed,passed=all(i['pass_all'] for i in trials.values()),tests=trials)
def main():
 with threadpool_limits(limits=1):
    q=value('control_laws');g=value('temperature_guard');data={};rows=[];units=[]
    for n,v in q.items():
        base=proj(v['inputs']);base['X']=np.array(base['X'])
        z=[];data[n]=z
        for j in range(15):
            if j==0:step=0.
            elif j>=12:
                if not all(i.get('reason','') in ('','TEOS C1') for i in z[0]['tests'].values()):break
                # A non-monotone operating window can be narrower than the first step.
                step=(.0005,.00025,.0001)[j-12]
            elif j==1 and all(i.get('reason','') in ('','TEOS C1') for i in z[0]['tests'].values()):step=.001
            else:step=(j-int(z[1]['fraction']>z[0]['fraction']-.005 if j>1 else False))*.01
            kw=dict(base,F=base['F']-step*feed)
            s=evaluate(n,kw,None if j else g[n]);z.append(s)
            print(n,j,s['fraction'],s['passed'],[t.get('reason') for t in s['tests'].values()],flush=True)
            for e,t in s['tests'].items():
                a=t.get('audit',{});w=t.get('water',{})
                rows.append([n,j,base['F']/feed,s['fraction'],kw['water'],kw['feedT'],kw['X'][1],e,t['extra_selector'],t['thermal_pass'],
                    w.get('m3_h'),w.get('rise_K'),t['pass_all'],s['passed'],t.get('reason'),t.get('feed_kg_s'),t.get('feed_mol_s'),t.get('product_kg_s'),t.get('product_mol_s'),
                    *t.get('ratios',[None]*2),t.get('net_MW'),*t.get('motor_MW',[None]*3),*t.get('inlet_m3_s',[None]*3),
                    a.get('min_gap'),a.get('min_sh'),a.get('max_unit_energy'),a.get('global_MW'),a.get('global_mass'),a.get('max_component')])
                if s['passed']:
                    for k,r in t['independent'].items():units.append([n,s['fraction'],e,k,*r])
            if s['passed']:break
    dump('envelope',data)
    save_csv('envelope','case attempt start_fraction tested_fraction sea_C inlet_C C2_mol_frac extra_K extra_selector thermal_pass TEOS_m3_h rise_K pass_point pass_triple reason feed_kg_s feed_mol_s product_kg_s product_mol_s R1 R2 net_MW PR_MWe LR_MWe SR_MWe PR_m3_s LR_m3_s SR_m3_s gap_K sh_K max_unit_MW plant_MW plant_kg_s max_component_mol_s',rows)
    save_csv('envelope_balances','case tested_fraction extra_K unit kg_s C1_mol_s C2_mol_s C3_mol_s N2_mol_s MW',units)
if __name__=='__main__':main()
