"""Independent replay checks on generated artefacts. Run after the numerical work."""
from cores import *
def read(name):return json.loads((ROOT/'results'/f'{name}.json').read_text())
def main():
    reports={}
    for name in ['balances','optimum_balances']:
        b=read(name)
        c=max(abs(a) for v in b['units'].values() for a in v['components_mol_s'])
        l=max(abs(v['residual_MW']) for v in b['cycles'].values())
        assert c<1e-7 and l<1e-7 and b['max_unit_residual_MW']<1e-7 and abs(b['global_residual_MW'])<1e-7
        assert abs(b['global_mass_kg_s'])<1e-8
        assert all(q['min_gap_K']>0 for q in b['water'].values())
        reports[name]=dict(max_abs_component_mol_s=c,max_abs_cycle_MW=l,streams=len(b['streams']),units=len(b['units']))
    a=read('optimum')
    assert min(a['replay']['driver_margin_MW'])>=0
    assert abs(a['delta_MW'])<1e-5
    assert max(abs(v['fixed_UA_shift_K']) for n in range(2,6) for v in read('C'+str(n)).values())<1e-6
    assert all(r['vs_NLP_MW']>=-1e-5 for r in read('grid_checks').values())
    for name,d in [('nominal',a['solution']),('high_SR_suction',read('sensitivity')['P_SR_L']['+10'])]:
        p=DES.copy()
        if name!='nominal':p[6]*=1.1
        p[7]=d['u'][4]
        r=calc(p,returns=np.array(d['u'][:4]),N=0)
        bl=blocks(r)
        rows={}
        for k in K:
            for part in (['NG','MR'] if k in 'AB' else [None]):
                rows[k+(part or '')]=segment(bl[k],384,part=part)
        mg=min(b['min_K'] for b in rows.values())
        reports[name]=dict(net_MW=r['net_MW'],bundles_384=rows,passes_2K=bool(mg>=2.-1e-6))
        print(name,mg,flush=True)
    assert reports['nominal']['passes_2K']
    reports['validation_cases']=len(read('validation')['cases'])
    reports['case_count']=len(read('soc')['scenarios'])
    dump('audit',reports)
if __name__=='__main__':main()
