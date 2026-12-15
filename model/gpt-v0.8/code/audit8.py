"""Check dynamic outputs and the study boundary without third-party packages."""
from pathlib import Path
import csv,json,math
base=Path(__file__).resolve().parents[1]
def read(name):
    return json.loads((base/'results'/(name+'.json')).read_text(encoding='utf8'))
def main():
    nums=dict(trials8=96,robust8=38,tuning8=64,gain8=16,poles8=432,time8=36,ramp8=72,replay8=81,endpoint8=12,
             march8=964,refine8=962,water8=6,jacobian8=56)
    for k,n in nums.items():
        with (base/'results'/(k+'.csv')).open(encoding='utf8') as fp:
            reader=csv.reader(fp);header=next(reader);i=0
            for row in reader:
                assert len(row)==len(header) and all(x.lower() not in ['nan','inf','-inf'] for x in row),(k,i)
                i+=1
            assert i==n,(k,i,n)
    b=read('kernel8');d=read('dynamic8');a=read('review8');e=read('endpoint8');r=read('robust8')
    assert len(b['linear']['Jr'])==11 and len(b['linear']['Jy'])==34
    assert max(abs(t) for t in b['linear']['storage0'])<1e-6
    assert len(d['tests'])==96 and a['max_mass_error_kg']<1e-6 and a['max_energy_error_MJ']<1.e-5
    assert max(b['derivative_change'].values())<1.e-4 and min(d['model']['C'])>0.
    for key,row in d['tests'].items():
        assert abs(row['minimum_K']-min(row['min_gap_K'],row['min_dry_K']))<1.e-8
        assert row['screen']==(row['minimum_K']>=2 and row['min_motor_spare_MWe']>=0 and row['max_water_m3h']<=51000 and row['max_header_rise_K']<=10 and row['min_liquid_K']>=0)
    for method in ['SIMC','fixed','ZN','slow']:
        for ramp in [0,180]:
            group=[v for v in d['tests'].values() if v['method']==method and v['ramp_s']==ramp]
            assert len(group)==12
            assert sum(q['screen'] for q in group)==a['stats'][str(ramp)+'_'+method]['passed']
    for k,v in e.items():
        assert max(abs(x/y-1) for x,y in zip(v['UA'],b['linear']['U']))<1e-8
        assert abs(v['signal'][30])<1e-6 and abs(v['signal'][32])<1e-7
        assert v['summary']['minimum_K']==min(v['signal'][:17])
    assert len(r['poles'])==432 and max(x['rho'] for x in r['poles'])<1
    assert not any(x['switch'] for x in r['step'])
    assert len(read('replay8')['items'])==81
    conflicts=set()
    for case,replay in zip(d['probes'],read('replay8')['items']):
        assert abs(sum(replay['store'])-replay['y'][30])<1e-6
        if not replay['summary']['verdict_agrees']:conflicts.add(tuple(case['v']))
    assert len(conflicts)==2
    assert a['step_K']<2<a['ramp_K']
    for trial in [*read('march8').values(),read('refine8')]:
        row=trial['nonlinear']
        assert row['max_UA_relative']<1e-8 and row['max_energy_MW']<1e-6 and row['max_component_mol_s']<1.e-7
    with (base/'results/trace8.csv').open(encoding='utf8') as f:
        for row in csv.DictReader(f):
            assert all(math.isfinite(float(v)) for k,v in row.items() if k!='label')
    print('Verified 96 dynamic cases, 432 frozen matrices, 12 endpoints, 81 replays and 3 short nonlinear runs.')
if __name__=='__main__':main()
