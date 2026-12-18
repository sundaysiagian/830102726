"""Item 7 of VERIFY.md: is model/v10/STATUS.md consistent with the result JSONs it says it is read from?

    cd /home/user/830102726 && python3 -I context/model-1812/verify/status_md.py

(a) regenerates the page with model/v10/status.py main(), its write redirected to out/STATUS.regenerated.md, and
    diffs it against the committed STATUS.md (any difference = STATUS.md no longer matches the JSONs);
(b) checks the §3-§5 numbers independently against the JSONs, including mode_I_released.json (the base every
    later build starts from), which status.py itself does not read;
(c) checks the hand-written sentences of §3 against the data they describe.
Writes out/status_md.json. No model build.
"""
import sys, pathlib, difflib, re, json
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from common import *   # noqa: F401,F403
v10_path()
import importlib.util
spec = importlib.util.spec_from_file_location('v10_status_page', V10 / 'status.py')
st = importlib.util.module_from_spec(spec); spec.loader.exec_module(st)
regen_dir = OUT / 'status_regen'; regen_dir.mkdir(exist_ok=True)
st.ROOT = regen_dir                     # status.main() writes ROOT / 'STATUS.md'; it reads from st.R (results/)
st.main()
new = (regen_dir / 'STATUS.md').read_text()
old = (V10 / 'STATUS.md').read_text()
diff = list(difflib.unified_diff(old.splitlines(), new.splitlines(), 'committed', 'regenerated', lineterm='', n=0))
out = dict(regenerated_equal=not diff, diff=diff[:80])

R = lambda k: load(V10 / 'results' / f'{k}.json')
a, rel, soc = R('mode_I'), R('mode_I_released'), R('soc')
sb, si = R('soc_robust_benchmark'), R('soc_robust_instrument')
txt = old
sec = lambda n: txt.split(f'## {n}.')[1].split('\n## ')[0]
s3, s4, s5 = sec(3), sec(4), sec(5)
chk = []


def num_in(section, value, fmt, label, source):
    s = fmt.format(value)
    chk.append(dict(label=label, value=value, text=s, source=source, ok=s in section))


# §3 against mode_I.json (what status.py reads) and mode_I_released.json (the corrected base)
num_in(s3, a['W_MW'], '{:,.3f} MW', 'W mode_I', 'mode_I.W_MW')
num_in(s3, rel['r']['W_MW'], '{:,.3f} MW', 'W released', 'mode_I_released.r.W_MW')
num_in(s3, a['cost']['I'], '{:,.2f} USD/h', 'J mode_I', 'mode_I.cost.I')
num_in(s3, rel['r']['J'], '{:,.2f} USD/h', 'J released', 'mode_I_released.r.J')
num_in(s3, a['Wsite'], 'replay {:,.3f} MW', 'W replay', 'mode_I.Wsite')
num_in(s3, a['cost']['fuel_USD_h'], 'fuel {:,.2f}', 'fuel', 'mode_I.cost')
num_in(s3, a['cost']['carbon_USD_h'], 'carbon {:,.2f}', 'carbon', 'mode_I.cost')
for c in ('pr', 'lr', 'sr'):
    for k, v in rel['r']['P'][c].items():
        num_in(s3, v, f'{k} {{:.2f}}', f'{c}.{k} released', 'mode_I_released.r.P')
m_act = re.search(r'Active constraints \((\d+)\): (.+?)\. (?:Two|Free)', s3)
listed = [x.strip() for x in m_act.group(2).split(',')]
chk.append(dict(label='active set = mode_I.active', ok=listed == a['active'], text=listed))
chk.append(dict(label='active set = mode_I_released.active', ok=sorted(listed) == sorted(rel['active'])))
chk.append(dict(label='active count', ok=int(m_act.group(1)) == len(rel['active']) == 12))
fd = re.search(r'Free directions left: (\d+) \(([^)]+)\)', s3)
chk.append(dict(label='free directions = soc.independent', ok=fd.group(2).split(', ') == soc['independent'] and int(fd.group(1)) == 4))
valid_listed = [x for x in listed if 'valid' in x]
claims_two_valid = 'Two of them (`*.valid`) are node guards' in s3
chk.append(dict(label='sentence "Two of them (*.valid) are node guards" matches the listed set',
                ok=(not claims_two_valid) or len(valid_listed) == 2,
                text=f'listed *.valid constraints: {valid_listed}; sentence present: {claims_two_valid}'))
mot = a['motors']
chk.append(dict(label='motor loads §2 = mode_I.motors', ok=' / '.join(f'{m:.2f}' for m in mot) in txt))
# §4
ok = [r for r in R('starts')['runs'] if r['ok']]
num_in(s4, len(ok), '{}/30 converged', 'multistart', 'starts.json')
ver = R('verification')
num_in(s4, ver['references_passed'], 'references passed: {}', 'references passed', 'verification.json')
# §5
sm = soc['summary']['benchmark']
num_in(s5, sm['compared'], '{} of 33 cases feasible', 'fixed-structure feasible', 'soc.summary')
num_in(s5, sm['mean'], 'mean loss {:.2f}', 'mean loss', 'soc.summary')
num_in(s5, sm['maximum'], 'maximum {:.2f} USD/h', 'max loss', 'soc.summary')
for lab, S in (('benchmark', sb), ('instrument', si)):
    s = S['summary']
    num_in(s5, s['noise']['compared'], f'| {lab} | {{}}/{s["noise"]["tested"]}', f'{lab} noise feasible', 'soc_robust')
    num_in(s5, s['both']['compared'], f'| {{}}/{s["both"]["tested"]} |', f'{lab} both feasible', 'soc_robust')
for p in sb['regions'][0]['shadow_prices']:
    num_in(s5, p['price'], f"| {p['name']} | {{:.1f}} |", f"shadow {p['name']}", 'soc_robust_benchmark')
# negative losses anywhere in the SOC ledgers that §5 summarises
neg = []
for k in ('soc', 'soc_robust_benchmark', 'soc_robust_instrument', 'soc_region_benchmark'):
    def walk(x, path):
        if isinstance(x, dict):
            for kk, v in x.items():
                if kk == 'loss' and isinstance(v, (int, float)) and v < 0: neg.append([k, path + '/' + kk, v])
                walk(v, path + '/' + str(kk))
        elif isinstance(x, list):
            for i, v in enumerate(x): walk(v, f'{path}[{i}]')
    walk(R(k), '')
NEG_TOL = 1e-3   # USD/h (5e-8 of J*): below this a negative loss is solver noise at the nominal case
chk.append(dict(label=f'no negative loss < -{NEG_TOL} USD/h in soc*.json', ok=not [x for x in neg if x[2] < -NEG_TOL],
                text=neg[:20], count=len(neg)))
# mode_I.json and mode_I_released.json describe the same point
chk.append(dict(label='mode_I.json point = mode_I_released.json point (J within 0.01 USD/h)',
                ok=abs(a['cost']['I'] - rel['r']['J']) < 0.01 and abs(a['W_MW'] - rel['r']['W_MW']) < 1e-6,
                text=[a['cost']['I'], rel['r']['J']]))
out['checks'] = chk
out['failing'] = [c for c in chk if not c['ok']]
out['pass'] = out['regenerated_equal'] and not out['failing']
dump('status_md.json', out)
print('regenerated == committed:', out['regenerated_equal'])
for line in diff[:40]: print('   ', line[:200])
for c in chk: print(('ok  ' if c['ok'] else 'FAIL'), c['label'], c.get('text', '') if not c['ok'] or 'valid' in c['label'] else '')
print('PASS' if out['pass'] else 'FAIL')
