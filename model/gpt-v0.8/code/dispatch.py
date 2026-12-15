"""Multistart constrained fixed-UA dispatch, exact property replay and held ratios."""
from hardware import *
from supply import cooler
import traceback

def replay(m,result,full=False):
    a=np.array(result['u']);f=a[:6];p=a[6:]
    pressure=[26.,p[0],p[1],20.,p[2],44.01325,p[3],p[4]]
    left,B,hp=m.pars[:3];h=hp+(left+B@f)/f
    t=[Th(fluids[j],p[j],h[i])-C for i,j in enumerate(levels)]
    mix=[]
    for i in [0,2]:mix.append(Th(pr,p[i//2],h[i:i+2]@f[i:i+2]/sum(f[i:i+2]))-C)
    r=calc(pressure,returns=mix+t[4:],swout=12.,N=0,eta=m.eta,drive=m.motor,**m.kw)
    assert abs(r['net_MW']-result['net_MW'])<5e-6,(r['net_MW'],result['net_MW'])
    br={};bl=blocks(r)
    for i,k in enumerate(tags):
        part=k[1:] or None
        block=bl[k[0]];b=(*block[:6],t[i]+C,block[7])
        row=segment(b,96,part=part)
        fine=segment(b,384 if full else 192,part=part)
        row.update(fine_min_K=fine['min_K'],fine_location=fine['pinch_fraction_from_cold'],fine_UA_delta=fine['UA_MW_K']-m.areas[k],
            superheat=t[i]+C-sat(levels[i],p[levels[i]]),area_error=row['UA_MW_K']-m.areas[k],flow_error=row['m_kg_s']-f[i])
        br[k]=row
    c1=cooler(**m.kw)
    if not c1['feasible']:raise ValueError('C1 target not feasible')
    bal=ledger(r,br,c1['out_C']-m.kw['water'])
    ref=value('restoration')['nominal']['water_checks']
    c6={}
    for k,v in bal['water'].items():
        if k=='C1':continue
        maxua=1.20*ref[k]['profile_UA_MW_K']
        cap=1.20*ref[k]['water_kg_s']
        c6[k]=dict(max_UA=maxua,max_water=cap,UA=v['profile_UA_MW_K'],water=v['water_kg_s'],fraction=v['profile_UA_MW_K']/maxua,gap=v['min_gap_K'],water_margin=cap-v['water_kg_s'])
    audit=dict(max_UA_error=max(abs(q['area_error']) for q in br.values()),min_gap=min(q['fine_min_K'] for q in br.values()),
        min_sh=min(q['superheat'] for q in br.values()),max_UA_refinement=max(abs(q['fine_UA_delta']) for q in br.values()),
        max_flow_error=max(abs(q['flow_error']) for q in br.values()),min_motor_margin=min(r['driver_margin_MW']),
        max_unit_mass=bal['max_unit_mass_kg_s'],max_unit_energy=bal['max_unit_residual_MW'],
        max_component=max(abs(x) for item in bal['units'].values() for x in item['components_mol_s']),
        max_loop=max(abs(q['residual_MW']) for q in bal['cycles'].values()),global_MW=bal['global_residual_MW'],global_mass=bal['global_mass_kg_s'])
    ok=(max(audit['max_UA_error'],audit['max_flow_error'])<1e-5 and min(audit['min_gap'],audit['min_sh'])>2-1e-5
        and audit['min_motor_margin']>=-1e-6 and max(abs(audit[k]) for k in ['max_unit_mass','max_unit_energy','max_component','max_loop','global_MW','global_mass'])<1e-6
        and all(q['fraction']<=1+1e-6 and q['water_margin']>=-1e-5 and q['gap']>=2-1e-6 for q in c6.values())
        and r['PR_aftercooler_indicator']<1e-7 and r['discharge_C'][3]>=m.kw['water']+8-1e-6)
    d=dict(accepted=bool(ok),net_MW=r['net_MW'],motor_MW=r['motor_MW'],shaft_MW=r['shaft_MW'],recovered_MW=r['recovery_MW'],specific_kWh_t=r['kWh_t'],audit=audit,branches=br,c1=c1,c6=c6,returns_C=mix+t[4:],P=pressure)
    if full:d['ledger']=bal
    return d
def compact(r):
    return {k:r[k] for k in ['ok','msg','nit','u','net_MW','ratios','active','bound_indices']}
def solve(m,hold=None,extra=None,full=False):
    starts=[m.ref.copy()]
    for delta in [[-.075,-.065,-.02,-.016,-.001,-.003], [.006,.008,.007,.012,.005,.003]]:
        x=m.ref.copy()
        x[:6]*=1+np.array(delta)
        x[10]=20. if delta[0]>0 else 25.
        starts.append(x)
    if extra is not None:starts.append(np.array(extra))
    attempts=[]
    for x0 in starts:
        try:attempts.append(m.solve(x0,hold))
        except Exception as ex:print('solver error',str(ex)[:160],flush=True)
    valid=sorted([q for q in attempts if q['ok']],key=lambda v:v['net_MW'])
    d=dict(success=False,starts=[compact(t) for t in attempts],hold=hold or {},checks=[])
    done=[]
    for row in valid:
        if any(np.max(abs(row['u']-u)/scales)<.005 for u in done):continue
        done.append(row['u'])
        result=m.solve(row['u'],hold,exact=True,ftol=2e-8)
        if not result['ok']:
            d['checks'].append(result);continue
        try:
            check=replay(m,result,full)
        except Exception as ex:
            d['checks'].append(dict(error=str(ex)));continue
        if not check['accepted']:
            d['checks'].append(dict(sol=result,check=check['audit'],C6=check['c6']));continue
        d.update(success=True,sol=result,replay=check)
        break
    return d

def main():
    records={}
    with threadpool_limits(limits=1):
        for n in ['nominal','Flow-','Flow+','C2-','C2+','Sea-','Sea+ limited','FeedT-','FeedT+']:
            model=Fixed(n)
            d=solve(model,full=True)
            records[n]=dict(opt=d)
            print(n,'unrestricted',d['success'],d.get('sol',{}).get('net_MW'),d.get('sol',{}).get('ratios'),len(d['checks']),flush=True)
            if not d['success']:
                dump('fixed_dispatch',records);continue
            if n=='nominal':ratio=d['sol']['ratios']
            for label,inds in [('R1',[4]),('R2',[5]),('both',[4,5])]:
                hold={j:ratio[j-4]*model.f2 for j in inds}
                if max(abs(d['sol']['u'][j]-v) for j,v in hold.items())<1e-6:
                    v=dict(success=True,loss_kW=0.,reason='optimum meets equality',hold=hold)
                else:
                    v=solve(model,hold,d['sol']['u'])
                    if v['success']:v['loss_kW']=1000*(v['replay']['net_MW']-d['replay']['net_MW'])
                records[n][label]=v
                print('  ',label,v['success'],v.get('loss_kW'),flush=True)
            dump('fixed_dispatch',records)
if __name__=='__main__':main()
