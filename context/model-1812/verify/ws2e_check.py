#!/usr/bin/env python3
"""WS2e drums: closure (mass, component, energy residuals of every case incl. the separator reading), feasibility
flags, phase at entry, suction superheat, head subcooling, J of the re-solved cases against the stored case results,
steady-state DOF, closing-table rows and statuses of each README.
    python3 -I context/model-1812/verify/ws2e_check.py      (< 1 s, writes out/WS2e/ws2e_check.json)"""
import json, pathlib, re, collections
R = pathlib.Path(__file__).resolve().parents[3] / 'equipment'
F = sorted([p for p in R.glob('4[0-9]-*')] + [p for p in R.glob('5[0-2]-*')])
rows = []
def mx(x, key, acc):
    if isinstance(x, dict):
        for k, v in x.items():
            if k == key and isinstance(v, (int, float)): acc.append(abs(v))
            else: mx(v, key, acc)
    elif isinstance(x, list):
        for v in x: mx(v, key, acc)
    return acc
for f in F:
    d = json.loads((f / 'results/steps.json').read_text())
    cs = d['cases']
    r = dict(unit=f.name, n_cases=len(cs))
    for key in ('res_mass_kg_s', 'res_comp_mol_s', 'res_energy_MW'):
        r[key] = max(mx(cs, key, []) or [0])
    feas = d.get('feasibility', [])
    r['feas_ok'] = f"{sum(1 for x in feas if x.get('ok'))}/{len(feas)}" if isinstance(feas, list) else str(feas)[:40]
    r['phase'] = sorted(set(mx(cs, 'phase', []) and [c.get('phase') for c in cs.values() if 'phase' in c]))
    sh = [x['superheat_K'] for x in feas if isinstance(x, dict) and 'superheat_K' in x] if isinstance(feas, list) else []
    r['min_superheat_K'] = min(sh) if sh else None
    hs = [c['head_subcooling_K'] for c in cs.values() if 'head_subcooling_K' in c]
    r['min_head_subcooling_K'] = min(hs) if hs else None
    J, S = d.get('J_cases', {}), d.get('stored_J', {})
    r['max_dJ_vs_stored'] = max((abs(J[k] - S[k]) for k in J if k in S), default=None)
    r['dJ_by_case'] = {k: round(J[k] - S[k], 6) for k in J if k in S and abs(J[k] - S[k]) > 1e-6}
    r['ss_dof'] = d.get('dof', {}).get('ss_dof')
    md = (f / 'README.md').read_text()
    tab = md[md.find('| No | Quantity | Value | Status | Source |'):]
    st = collections.Counter(re.findall(r'^\| *\d+ *\|[^|]*\|[^|]*\| *\**([A-Za-z ]+?)\**[ ]*\|', tab, re.M))
    r['closing_rows'] = sum(st.values()); r['status'] = dict(st)
    r['asumsi_in_readme'] = md.count('ASUMSI')
    rows.append(r)
out = pathlib.Path(__file__).parent / 'out/WS2e'; out.mkdir(parents=True, exist_ok=True)
(out / 'ws2e_check.json').write_text(json.dumps(rows, indent=1, default=float))
for r in rows: print({k: (f'{v:.1e}' if isinstance(v, float) and k.startswith('res') else v) for k, v in r.items()})
