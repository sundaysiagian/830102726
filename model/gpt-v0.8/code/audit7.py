"""Offline delivery verification. Standard library only. Run after the numerical study."""
from pathlib import Path
import csv,json,math,hashlib,re,ast,base64
root=Path(__file__).resolve().parents[1]
def read(name):
    return json.loads((root/'results'/(name+'.json')).read_text(encoding='utf8'))
def main(check_archive=False):
    if check_archive:
        h=root/'SHA256SUMS.txt'
        for r in h.read_text(encoding='utf8').splitlines():
            val,name=r.split('  ',1)
            assert hashlib.sha256((root/name).read_bytes()).hexdigest()==val,name
    for p in (root/'code').glob('*.py'):ast.parse(p.read_text(encoding='utf8'))
    for p in (root/'results').glob('*.json'):read(p.stem)
    for f in (root/'results').glob('*.csv'):
        with f.open(encoding='utf-8-sig') as fp:
            a=list(csv.reader(fp))
        if '7' in f.name:
            assert all(len(r)==len(a[0]) for r in a),f
            assert len(a)==1+{'benchmark7':9,'reopt7':33,'capacity7':14,'head7':30,'sections7':50,'grade7':20,'grid7':3,'sourcephase7':30,'routing7':16,'trim7':20,'trim7_balances':720,'second7':55,'second7_units':1820,'round7':44}[f.stem]
    with (root/'assumptions.csv').open(encoding='utf-8-sig') as fp:
        reg=list(csv.reader(fp))[1:]
    s=read('review7')
    assert len(set(x[0] for x in reg))==len(reg)==150 and all(len(r)==6 for r in reg)
    assert {k:sum(v[3]==k for v in reg) for k in s['counts']}==read('review8')['counts']==read('review_audit')['counts']
    assert len(read('grade7')['cases'])==10 and len(read('sourcephase7'))==10
    old=read('review6')
    assert old['water_and_thermal_after']==34 and old['policy']['All']['fixed']['passed']==20
    assert s['trim_reserve']==20 and s['untrimmed_reserve']==0
    assert max(s['max_unit']+s['max_boundary'])<1.e-6
    assert len(read('reopt7'))==10
    for n,series in read('reopt7').items():
        for k,m in series.items():
            b=m['best']
            if b is not None:
                r=b['replay']
                assert max(abs(f*m['drive']-q) for f,q in zip(r['motor_MW'],r['shaft_MW']))<1e-6
                assert abs(sum(r['shaft_MW'])-r['net_MW']-r['recovered_MW'])<1.e-6
    for n,x in read('trim7').items():
        for scenario,v in x.items():
            st=v['stage_replacements'];mu=st['MU'];loss=[s for k,s in st.items() if '.loss_' in k]
            assert len(loss)==4 and abs(sum(s['kg_s'] for s in loss)-mu['kg_s'])<1.e-10
            for j in range(4):
                assert abs(sum(s['mol_s']*s['x'][j] for s in loss)-mu['mol_s']*mu['x'][j])<1.e-7
            assert abs(mu['kg_s']/st['PR.0']['kg_s']-v['ratio'])<1.e-12
            assert 0<=v['V_fraction']<=1 and 0<=mu['kg_s']<=.15
            assert max(abs(a) for a in v['outer'])<1.e-6
    for x in read('second7').values():
        for v in x.values():
            assert not v['violates']
            assert abs(v['net_MW']-v['process_exergy_gain_MW']-v['seawater_exergy_gain_MW']-sum(v['unit_destruction_MW'].values()))<1e-6
    html=(root/'RESULTS.html').read_text(encoding='utf8')
    assert 'MFC-25 v0.8' in html and '<script' not in html.lower()
    assert all('id="'+x+'"' in html for x in re.findall('href="#([^"]+)"',html))
    imgs=re.findall('src="data:image/png;base64,([^"]+)"',html)
    assert len(imgs)==26 and all(base64.b64decode(i,validate=True).startswith(b'\x89PNG') for i in imgs)
    sources=(root/'sources.md').read_text(encoding='utf8')
    assert 'je60044a020' not in sources and 'repository.mines.edu' not in sources
    for k in ('MODEL.md','BASE_v02.md'):
        for target in re.findall(r'\]\(([^)]+)\)',(root/k).read_text(encoding='utf8')):
            if not target.startswith(('http','#')):assert (root/target).exists(),target
    import audit8
    audit8.main()
    print('Verified 33 efficiency trials, 20 trimmed R3 balances, 55 exergy checks, register and report.')
if __name__=='__main__':
    import sys
    main('--archive' in sys.argv)
