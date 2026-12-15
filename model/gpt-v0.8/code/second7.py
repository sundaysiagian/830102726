"""Open-boundary exergy check. T0 = each seawater inlet in K. Scrub proxy excluded."""
from routing7 import *
from site5 import SP,gsw
def assess(r,sea,sw,variant=None):
    st=r['ledger']['streams'];units=r['ledger']['units'];net=r['net_MW']
    ins=['NG.in','NG.scrub'];outs=['NG.A','NG.S']
    if variant is not None:
        st={**st,**variant['stage_replacements']};units=variant['connections'];net=variant['net_MW'];sw=variant['water']
        ins.append('MU');outs.extend([k for k in st if '.loss_' in k])
    assert sw['available'] and sw['all_hardware'] and sw['header_within_limits']
    T0=sea+C;sa=float(gsw.SR_from_SP(SP))
    def water(w,out):
        dh=gsw.enthalpy_t_exact(sa,out,0)-gsw.enthalpy_t_exact(sa,sea,0)
        ds=gsw.entropy_from_t(sa,out,0)-gsw.entropy_from_t(sa,sea,0)
        return w*np.array([dh,ds])/1.e6
    a={}
    for k,v in st.items():
        molar=np.array(v['x'])
        hs=flash(v['T_C']+C,v['p_bar'],molar)[:2]
        a[k]=v['mol_s']*np.array(hs)/1.e6
        assert abs(a[k][0]-v['dotH_MW'])<1.e-7
    def total(inputs,outputs):return sum(a[i] for i in outputs)-sum(a[i] for i in inputs)
    local={};water_sum=np.zeros(2);maxheat=0.
    for k,u in units.items():
        if k=='external_scrub':continue
        v=total(u['inputs'],u['outputs'])
        if k in sw['services']:
            s=sw['services'][k];w=water(s['w'],sea+s['rise_K']);v+=w;water_sum+=w
            assert abs(w[0]-u['Q_out_MW'])<1e-7
        else:assert abs(u['Q_out_MW'])<1e-10
        maxheat=max(maxheat,abs(v[0]-u['W_in_MW']))
        local[k]=T0*v[1]
    service=water(sw['kg_s'],sw['out_C']);local['water mixing']=T0*(service[1]-water_sum[1])
    proc=total(ins,outs);allfluids=proc+service
    ex=lambda v:v[0]-T0*v[1]
    D=T0*allfluids[1]
    err=net-ex(proc)-ex(service)-sum(local.values())
    assert max(maxheat,abs(D-sum(local.values())),abs(err),abs(net-allfluids[0]))<1.e-6
    return dict(T0_K=T0,net_MW=net,process_exergy_gain_MW=ex(proc),seawater_exergy_gain_MW=ex(service),destroyed_MW=D,
        residual_MW=err,largest_unit_energy_MW=maxheat,minimum_unit_MW=min(local.values()),
        violates={k:v for k,v in local.items() if v< -1e-6},unit_destruction_MW=local)
def main():
    results={};rows=[];tab=[]
    q=value('control_laws');env=value('envelope');trim=value('trim7');d=value('reopt7')
    for n in value('reviewed'):
        r,m=setup(n,env,q);sea=m.kw['water']
        cases=[('guarded',r,env[n][-1]['tests']['0.2']['water'],None)]+[(k,r,t['water'],t) for k,t in trim[n].items()]
        for k,trial in d[n].items():
            b=trial['best']
            if b and b['passed']:cases.append((k,b['replay'],b['water'],None))
        result={};results[n]=result
        for label,z0,water,variant in cases:
            a=assess(z0,sea,water,variant);result[label]=a
            tab.append([n,label,*list(a.values())[:-2],str(a['violates'])])
            for k,v in a['unit_destruction_MW'].items():rows.append([n,label,k,v,100*v/a['destroyed_MW']])
            if a['violates']:print('Violation',n,label,a['violates'])
        print(n,result['guarded']['destroyed_MW'],flush=True)
    save_csv('second7','case study '+' '.join(list(a)[:-1]),tab)
    save_csv('second7_units','case study unit exergy_destroyed_MW pct_total',rows)
    dump('second7',results)
if __name__=='__main__':main()
