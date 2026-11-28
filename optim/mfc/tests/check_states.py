"""Stage 1 check: the CasADi SRK state blocks reproduce thermo.js (the site model) at 240 points.
Run: node optim/mfc/tests/jsref.js > /tmp/jsref.json && python3 -m optim.mfc.tests.check_states"""
import json, sys, numpy as np
from optim.mfc.eo import solve_state, root_kind

pts = json.load(open(sys.argv[1] if len(sys.argv) > 1 else '/tmp/jsref.json'))
dH, dS, bad = [], [], []
for p in pts:
    k = p['phase']
    if k != '2P': k = root_kind(p['z'], p['T'], p['P'], k)
    init = {'vV': p['beta'], 'x': p['x'], 'y': p['y']} if k == '2P' else {}
    r = solve_state(p['z'], p['T'], p['P'], k, init)
    dH.append(abs(r['h'] - p['H'])); dS.append(abs(r['s'] - p['S']))
    if dH[-1] > 1e-2 or dS[-1] > 1e-3 or r['status'] != 'Solve_Succeeded': bad.append((p['k'], p['T'], p['P'], k, r['status']))
print(f"points {len(pts)}  max|dH| {max(dH):.2e} J/mol  max|dS| {max(dS):.2e} J/mol/K  failures {len(bad)}")
for b in bad: print(b)
sys.exit(1 if bad else 0)
