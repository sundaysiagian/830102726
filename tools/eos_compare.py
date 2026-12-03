"""SRK vs Peng-Robinson against reference equations of state (CoolProp: Setzmann-Wagner etc. for the pure
fluids, GERG-2008 mixing for the mixtures). Our cubic models: src/thermo.js. Writes data/eos_compare.json.
Usage: python3 tools/eos_compare.py   (needs node and `pip install CoolProp`)"""
import json, os, subprocess
import CoolProp.CoolProp as CP

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NAMES = ['Nitrogen', 'Methane', 'Ethane', 'Propane']
SYM = ['N₂', 'C₁', 'C₂', 'C₃']
run = json.loads(subprocess.run(['node', os.path.join(ROOT, 'tools/eos_points.js')], capture_output=True, text=True, check=True,
                                input=json.dumps({'pure': [], 'dh': [], 'dew': [], 'bub': [], 'rho': []})).stdout)
base = run['SRK']['plant']
# compositions of the base case (model.js BASE / NOMINAL)
z = {'ng': [0.0275, 0.888, 0.057, 0.0275], 'pr': [0, 0, 0.377, 0.623], 'lr': [0, 0.045, 0.860, 0.095], 'sr': [0.062, 0.506, 0.432, 0]}
def mix(zz):
    parts = [f'{NAMES[i]}[{v}]' for i, v in enumerate(zz) if v > 0]
    return 'HEOS::' + '&'.join(parts) if len(parts) > 1 else 'HEOS::' + NAMES[[i for i, v in enumerate(zz) if v > 0][0]]

# 1 pure fluids at Tr = 0.6, 0.7, 0.8, 0.9
pure = [(i, round(CP.PropsSI('Tcrit', NAMES[i]) * tr, 3)) for i in range(4) for tr in (0.6, 0.7, 0.8, 0.9)]
# 2 enthalpy changes that set the plant duties (J/mol)
dh = [(z['ng'], 284.15, 61.5e5, 118.15, 59.5e5, 'NG feed 11 °C → LNG −155 °C (total duty per mol)'),
      (z['ng'], 284.15, 61.5e5, 221.65, 60.5e5, 'NG 11 → −51.5 °C (precooling)'),
      (z['ng'], 221.65, 60.5e5, 198.25, 60.0e5, 'NG −51.5 → −74.9 °C (liquefaction)'),
      (z['ng'], 198.25, 60.0e5, 118.15, 59.5e5, 'NG −74.9 → −155 °C (subcooling)'),
      (z['pr'], 290.0, 6.45e5, 255.0, 6.45e5, 'PR vapour 17 → −18 °C at 6.45 bar (condenses part)'),
      (z['sr'], 280.0, 2.0e5, 120.0, 2.0e5, 'SR 7 → −153 °C at 2 bar (boiling range)')]
dew = [(z['pr'], 2e5, 'PR dew point, 2 bar'), (z['pr'], 6.45e5, 'PR dew point, 6.45 bar'), (z['lr'], 2e5, 'LR dew point, 2 bar'), (z['sr'], 2e5, 'SR dew point, 2 bar')]
bub = [(z['pr'], 14.53e5, 'PR bubble point, 14.53 bar (condenser outlet)'), (z['sr'], 2.2e5, 'SR bubble point, 2.2 bar')]
rho = [(z['ng'], 118.15, 59.5e5, 'LNG density at −155 °C, 59.5 bar'), (z['ng'], 198.25, 60.0e5, 'NG density at −74.9 °C, 60 bar')]
q = {'pure': [[i, T, CP.PropsSI('P', 'T', T, 'Q', 0, NAMES[i])] for i, T in pure], 'dh': [list(d[:5]) for d in dh], 'dew': [list(d[:2]) for d in dew], 'bub': [list(d[:2]) for d in bub], 'rho': [list(d[:3]) for d in rho]}
r = json.loads(subprocess.run(['node', os.path.join(ROOT, 'tools/eos_points.js')], capture_output=True, text=True, check=True, input=json.dumps(q)).stdout)

def pct(a, b): return 100 * (a - b) / b
out = {'pure': [], 'dh': [], 'sat': [], 'rho': [], 'plant': {e: r[e]['plant'] for e in ('SRK', 'PR')}}
for k, (i, T) in enumerate(pure):
    ref = {'Psat': CP.PropsSI('P', 'T', T, 'Q', 0, NAMES[i]), 'rhoL': CP.PropsSI('D', 'T', T, 'Q', 0, NAMES[i]),
           'dHvap': (CP.PropsSI('Hmolar', 'T', T, 'Q', 1, NAMES[i]) - CP.PropsSI('Hmolar', 'T', T, 'Q', 0, NAMES[i]))}
    row = {'comp': SYM[i], 'T': T, 'Tr': round(T / CP.PropsSI('Tcrit', NAMES[i]), 2), 'ref': ref}
    for e in ('SRK', 'PR'):
        p = r[e]['pure'][k]
        row[e] = {'Psat': pct(p['Psat'], ref['Psat']), 'rhoL': pct(p['rhoL'], ref['rhoL']), 'dHvap': pct(p['dHvap'], ref['dHvap'])}
    out['pure'].append(row)
for k, d in enumerate(dh):
    zz, T1, P1, T2, P2, lab = d
    try: ref = CP.PropsSI('Hmolar', 'T', T1, 'P', P1, mix(zz)) - CP.PropsSI('Hmolar', 'T', T2, 'P', P2, mix(zz))
    except Exception as e: ref = None
    out['dh'].append({'label': lab, 'ref': ref, 'SRK': r['SRK']['dh'][k], 'PR': r['PR']['dh'][k]})
for kind, lst in (('dew', dew), ('bub', bub)):
    for k, (zz, P, lab) in enumerate(lst):
        try: ref = CP.PropsSI('T', 'P', P, 'Q', 1 if kind == 'dew' else 0, mix(zz))
        except Exception as e: ref = None
        out['sat'].append({'label': lab, 'ref': ref, 'SRK': r['SRK'][kind][k], 'PR': r['PR'][kind][k]})
for k, (zz, T, P, lab) in enumerate(rho):
    out['rho'].append({'label': lab, 'ref': CP.PropsSI('D', 'T', T, 'P', P, mix(zz)), 'SRK': r['SRK']['rho'][k], 'PR': r['PR']['rho'][k]})
json.dump(out, open(os.path.join(ROOT, 'data', 'eos_compare.json'), 'w'), indent=1)

print('Pure fluids, error vs reference (%)   Psat SRK/PR | rhoL SRK/PR | dHvap SRK/PR')
for x in out['pure']:
    print(f"  {x['comp']} Tr {x['Tr']}: {x['SRK']['Psat']:6.2f} {x['PR']['Psat']:6.2f} | {x['SRK']['rhoL']:6.1f} {x['PR']['rhoL']:6.1f} | {x['SRK']['dHvap']:6.2f} {x['PR']['dHvap']:6.2f}")
print('Enthalpy changes (J/mol): ref, SRK (err %), PR (err %)')
for x in out['dh']:
    ref = x['ref']; f = lambda v: f"{v:9.1f} ({pct(v, ref):+.2f} %)" if ref else f"{v:9.1f}"
    print(f"  {x['label']}: {ref if ref is None else round(ref, 1)}, {f(x['SRK'])}, {f(x['PR'])}")
print('Saturation temperatures (K): ref, SRK (diff K), PR (diff K)')
for x in out['sat']:
    ref = x['ref']; f = lambda v: f"{v:7.2f} ({v - ref:+.2f} K)" if ref else f"{v:7.2f}"
    print(f"  {x['label']}: {ref if ref is None else round(ref, 2)}, {f(x['SRK'])}, {f(x['PR'])}")
print('Densities (kg/m3): ref, SRK (err %), PR (err %)')
for x in out['rho']:
    print(f"  {x['label']}: {x['ref']:.1f}, {x['SRK']:.1f} ({pct(x['SRK'], x['ref']):+.1f} %), {x['PR']:.1f} ({pct(x['PR'], x['ref']):+.1f} %)")
for e in ('SRK', 'PR'):
    p = out['plant'][e]
    print(f"Plant base case, {e}: W = {p['W']:.3f} MW, dTmin {[round(v, 2) for v in p['dTmin'].values()]}, flows {[round(v) for v in p['F'].values()]}, ok {p['ok']}")
