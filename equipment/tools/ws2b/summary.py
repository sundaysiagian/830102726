#!/usr/bin/env python3
"""Results table of the five casings for context/model-1812/WS2b.md (printed as Markdown)."""
import json, pathlib, sys
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from steps import UNIT, ROOT


def f(x, d=2):
    if x is None: return '—'
    s = f'{x:,.{d}f}'
    return s.lstrip('-') if not s.strip('-0.,') else s


rows = []
for k, U in UNIT.items():
    R = json.loads((ROOT / 'equipment' / U['folder'] / 'results' / 'steps.json').read_text())
    b = R['base']; m = b['model']; v = b['v10']
    T = R.get('step9_11', {}).get('results', {})
    a, ir = T.get('fixed_inlet', {}).get('best') or {}, T.get('inlet_response', {}).get('best') or {}
    po = R['step7']['prices'].get('outlet', {})
    c = [x for x in R['step12']['candidates'] if x['n_valid'] == x['n_total'] and x['n_total']]
    best = min(c, key=lambda x: x['worst']) if c else None
    bo = [x for x in R['step12']['candidates'] if x.get('backoff')]
    rows.append([f"{U['folder'][:2]} {U['tag']}", f(v['W'], 3), f(m['Hp_kJ_kg'], 1), f(m['Q1_m3_s'], 2), f(m['N_rpm'], 0) + ' / ' + f(100 * m['surge_margin'], 1),
                 f(po.get('J_fit', {}).get('slope'), 2) + ' / ' + f(po.get('J_fit', {}).get('curv'), 1),
                 f(a.get('P2'), 3) + ' (' + (', '.join(a.get('active', [])) or 'interior') + f", {f(T.get('fixed_inlet', {}).get('plant_cost_of_unit_optimum_USD_h'), 1)} USD/h)",
                 f(ir.get('P2'), 4) + ' vs ' + f(v['P2'], 4) + (' (' + ', '.join(ir.get('active', [])) + ')' if ir.get('active') else ''),
                 (f"{best['cv']}: {f(best['worst'], 2)}" if best else '—') +
                 ('; at a limit, backed off one noise step: ' + ', '.join(f"{x['cv']} {f(x['backoff']['worst_at_backoff'], 1)} (base {f(x['backoff']['per_case']['nominal']['at_backoff'], 1)})" for x in bo) if bo else '')])
head = ['Casing', 'W (MW)', 'H_p (kJ/kg)', 'Q₁ (m³/s)', 'N (rpm) / surge margin (%) [map ASUMSI]', 'Plant J*(P₂): slope / curvature',
        'Unit optimum, fixed inlet (active, plant cost)', 'Unit optimum with inlet response vs plant (bar a)', 'Best CV: worst loss over the cases (USD/h)']
print('| ' + ' | '.join(head) + ' |\n|' + '|'.join('---' for _ in head) + '|')
for r in rows: print('| ' + ' | '.join(r) + ' |')
