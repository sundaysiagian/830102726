"""Item 2 of VERIFY.md: mass, component and energy closure of the mode I point on the plant stream table
(equipment/00-plant-map/stream_map.json, S01-S63), per unit, per junction and plant-wide, plus the stream table
against the clean rerun (out/baseline_modeI.json, written by baseline.py) and against verification.json.

    cd /home/user/830102726 && python3 -I context/model-1812/verify/closure.py [stream_map.json]

No model build; < 1 s. Writes out/closure_modeI.json.
Sign convention: residual = in - out (+ work in) (- heat out). Tolerances are stated in TOL below.
"""
import sys, pathlib, json
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from common import *   # noqa: F401,F403

SM = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else REPO / 'equipment' / '00-plant-map' / 'stream_map.json'
d = load(SM)
S = {s['id']: s for s in d['streams']}
TOL = dict(mol_rel=1e-6,      # total and component moles, relative to the unit throughput
           energy_MW=1e-3,    # per unit and plant-wide, absolute
           state_T_K=1e-3, state_P_bar=1e-4, flow_rel=1e-5)
# thermosiphon drums: stream_map D3 merges drum and exchanger channel, so S22->S26 etc. carry the section duty
TD = {'td1': ('pc-ng', 'Q_MP'), 'td2': ('pc-ng', 'Q_LP'), 'td3': ('pc-ref', 'Q_MP'), 'td4': ('pc-ref', 'Q_LP')}
MAPW = {'pr-k1': ['PR1'], 'pr-k2': ['PR2'], 'lr-k': ['LR'], 'sr-k1': ['SR1'], 'sr-k2': ['SR2']}
# junctions that are not units in the table (split points and vapour headers, named in from_/to)
JUNCTIONS = {'split MP (titik bagi MP)': (['S15'], ['S16', 'S17', 'S18']),
             'split LP (titik bagi LP)': (['S19'], ['S20', 'S21']),
             'header uap MP': (['S26', 'S27'], ['S28']),
             'header uap LP': (['S29', 'S30', 'S34'], ['S31', 'S32']),
             'take-off FF-1 on S04': (['S04'], ['S05']),       # zero-flow branch: checks it is zero
             'take-off FF-2 on S07': (['S07'], ['S08'])}


def F(i): return S[i]['F'] or 0.0
def H(i): return S[i]['H'] if S[i]['H'] is not None else 0.0


def balance(name, ins, outs, work=0.0, heat_out=0.0, kind=''):
    # streams listed both in and out (internal sections of a multi-stream exchanger) cancel
    ins_, outs_ = list(ins), list(outs)
    if kind.startswith('take-off'):
        fin = F(outs_[0]); return dict(unit=name, kind=kind, branch_flow=fin, ok=abs(fin) < 1e-9)
    tot_in = sum(F(i) for i in ins_) or 1.0
    mol = sum(F(i) for i in ins_) - sum(F(o) for o in outs_)
    comp = [sum(F(i) * S[i]['z'][c] for i in ins_) - sum(F(o) * S[o]['z'][c] for o in outs_) for c in range(4)]
    mass = sum(S[i]['m'] for i in ins_) - sum(S[o]['m'] for o in outs_)
    en = (sum(F(i) * H(i) for i in ins_) - sum(F(o) * H(o) for o in outs_)) / 1e3 + work - heat_out
    missing_H = [x for x in ins_ + outs_ if S[x]['H'] is None and F(x) != 0]
    ok = (abs(mol) / tot_in <= TOL['mol_rel'] and max(abs(c) for c in comp) / tot_in <= TOL['mol_rel']
          and abs(en) <= TOL['energy_MW'] and not missing_H)
    return dict(unit=name, kind=kind, throughput_mol_s=tot_in, mol_res=mol, mol_res_rel=mol / tot_in,
                comp_res_rel=[c / tot_in for c in comp], mass_res_kg_s=mass, work_MW=work, heat_out_MW=heat_out,
                energy_res_MW=en, missing_H=missing_H, ok=ok)


rows = []
for u in d['units']:
    k = u['kind']
    if not u['ins'] and not u['outs']: continue                 # motors, gtg, pr-aux1/2 (not in v10)
    if k == 'boundary': continue
    work = sum(d['W'][w] for w in MAPW.get(u['id'], []))
    heat = u.get('Q_MW', 0.0) if k == 'swcooler' else 0.0
    if u['id'] in TD:   # D3: drum and exchanger channel are one cold side; the heat in is that section's duty
        ex, sec = TD[u['id']]; heat = -next(x[sec] for x in d['units'] if x['id'] == ex); k = 'drum+channel'
    rows.append(balance(u['id'], u['ins'], u['outs'], work, heat, k))
for nm, (i, o) in JUNCTIONS.items():
    rows.append(balance(nm, i, o, kind='take-off' if nm.startswith('take-off') else 'junction'))

# compressor work cross-check against the stored W (MW) and the motor cards
motors = {u['id']: u for u in d['units'] if u['kind'] == 'motor'}
shaft = {'pr-m': d['W']['PR1'] + d['W']['PR2'], 'lr-m': d['W']['LR'], 'sr-m': d['W']['SR1'] + d['W']['SR2']}
mot = {k: dict(card_shaft=motors[k]['shaft_MW'], sum_W=v, diff=motors[k]['shaft_MW'] - v,
               MWe=motors[k]['MWe'], MWe_check=motors[k]['MWe'] - motors[k]['shaft_MW'] / 0.97,
               # card MWe is the EO model's motor power, shaft_MW the site replay's: they may differ by the 1 kW validity limit
               ok=abs(motors[k]['shaft_MW'] - v) < 1e-6 and abs(motors[k]['MWe'] - motors[k]['shaft_MW'] / 0.97) < 1e-3)
       for k, v in shaft.items()}

# plant-wide (v10 boundary: S02 in, S10 out; heat to seawater in the five refrigerant coolers)
coolers = [u for u in d['units'] if u['kind'] == 'swcooler' and u['id'] != 'feed-sw']
Qsw = sum(u['Q_MW'] for u in coolers)
Wtot = sum(d['W'].values())
Qng = F('S02') * (H('S02') - H('S10')) / 1e3
plant = dict(W_MW=Wtot, Q_from_NG_MW=Qng, Q_sw_MW=Qsw, residual_MW=Qng + Wtot - Qsw,
             stored_balance=d['balance'], ng_mol_res=F('S02') - F('S10'),
             ng_comp_res=[F('S02') * S['S02']['z'][c] - F('S10') * S['S10']['z'][c] for c in range(4)],
             feed_sw_Q_MW=next(u['Q_MW'] for u in d['units'] if u['id'] == 'feed-sw'))
plant['ok'] = abs(plant['residual_MW']) <= TOL['energy_MW'] and abs(plant['ng_mol_res']) < 1e-6
plant['residual_rel_to_Qsw'] = plant['residual_MW'] / Qsw

# refrigerant inventories: each closed loop carries one flow everywhere in the steady state
cyc = {}
for c in ('pr', 'lr', 'sr'):
    fl = sorted({round(F(s), 6) for s in S if S[s]['cycle'] == c and F(s) > 0})
    cyc[c] = fl

# stream table against the clean rerun (states by v10 key) and against verification.json
cmp_rerun = None
B = OUT / 'baseline_modeI.json'
if B.exists():
    b = load(B)
    st = b['streams_rerun']; diffs = []
    for s in d['streams']:
        key = (s['key'] or '').split(':')[0]
        if key in st and s['T'] is not None:
            dT = s['T'] - (st[key]['T'] - 273.15); dP = s['P'] - st[key]['P'] / 1e5
            if abs(dT) > TOL['state_T_K'] or abs(dP) > TOL['state_P_bar']:
                diffs.append([s['id'], key, s['T'], st[key]['T'] - 273.15, s['P'], st[key]['P'] / 1e5])
    fl = d['flows']['F']; fr = b['closure_rerun']['site_flows']
    fdiff = {k: (fl[k] - fr[k]) / fr[k] for k in fl if k in fr}
    cmp_rerun = dict(states_compared=sum(1 for s in d['streams'] if (s['key'] or '').split(':')[0] in st),
                     state_diffs=diffs, flow_rel_diff=fdiff,
                     ok=not diffs and all(abs(v) <= TOL['flow_rel'] for v in fdiff.values()))
ver = load(V10 / 'results' / 'verification.json')['mode_I']
cmp_ver = dict(verification_thermal_residual_MW=ver['thermal_residual_MW'], verification_sw_MW=ver['sw_MW'],
               stream_map_Qsw_MW=Qsw, dQsw=Qsw - ver['sw_MW'],
               verification_W_diff_MW=ver['W_diff_MW'], phase_pass=ver['phase_pass'],
               ok=abs(Qsw - ver['sw_MW']) < 1e-6 and abs(ver['thermal_residual_MW']) <= TOL['energy_MW'] and ver['phase_pass'])

bad = [r for r in rows if not r['ok']]
out = dict(source=str(SM.relative_to(REPO)) if SM.is_relative_to(REPO) else str(SM), tol=TOL, units=rows,
           worst_mol_rel=max(abs(r.get('mol_res_rel', 0)) for r in rows),
           worst_comp_rel=max(max(abs(c) for c in r.get('comp_res_rel', [0])) for r in rows),
           worst_energy_MW=max(abs(r.get('energy_res_MW', 0)) for r in rows),
           failing=[(r['unit'], r.get('mol_res_rel'), r.get('energy_res_MW'), r.get('missing_H')) for r in bad],
           motors=mot, plant=plant, loop_flows=cyc, vs_rerun=cmp_rerun, vs_verification=cmp_ver)
out['pass'] = (not bad and plant['ok'] and all(v['ok'] for v in mot.values())
               and (cmp_rerun is None or cmp_rerun['ok']) and cmp_ver['ok'])
dump('closure_modeI.json', out)
for r in rows:
    print(f"{r['unit']:28s} {r['kind']:10s} mol {r.get('mol_res_rel', 0):+.2e}  comp {max(abs(c) for c in r.get('comp_res_rel', [0])):.2e}"
          f"  E {r.get('energy_res_MW', 0):+.2e} MW  {'ok' if r['ok'] else 'FAIL'} {r.get('missing_H') or ''}")
print('motors', json.dumps(mot))
print('plant', json.dumps({k: v for k, v in plant.items() if k != 'stored_balance'}))
print('loop flows', cyc)
print('vs rerun', json.dumps(cmp_rerun)[:800])
print('vs verification', json.dumps(cmp_ver))
print('PASS' if out['pass'] else 'FAIL')
