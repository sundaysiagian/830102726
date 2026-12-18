#!/usr/bin/env python3
"""Pak Risvan's 12 steps for one compressor casing with its motor (equipment 13-17).

    cd <repo> && python3 -I equipment/tools/ws2b/steps.py <PR1|PR2|LR|SR1|SR2>

Reads the plant runs of v10runs.py (equipment/tools/ws2b/runs/*.json) and the stream map
(equipment/00-plant-map/stream_map.json); writes equipment/<folder>/results/steps.json and fig_step9.png.
Methods are in comp.py (casing model, map, unit NLP) and v10runs.py (plant runs).
"""
import sys, json, pathlib, math
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE)); sys.path.insert(0, str(HERE.parents[0]))
import numpy as np
import comp
from comp import evaluate, Map, unit_nlp, fit, CE, K0
import plant
import tuning

ROOT = HERE.parents[2]
RUNS = HERE / 'runs'
SM = json.loads((ROOT / 'equipment' / '00-plant-map' / 'stream_map.json').read_text())
STREAM = {s['id']: s for s in SM['streams']}

UNIT = {
    'PR1': dict(folder='13-pr-k1', tag='pr-k1', ins=['S35'], outs=['S37'], P1='pr.Pl', P2='pr.Pm', F='F.pr2', Qd=36.0, first=None,
                motor='pr-m', mi=0, other='PR2', V_s=150., side='low', name='PR compressor, LP casing (section)'),
    'PR2': dict(folder='14-pr-k2', tag='pr-k2', ins=['S37', 'S36'], mix='S38', outs=['S11'], P1='pr.Pm', P2='pr.Ph', F='F.pr1+F.pr2',
                Qd=36.0, first='PR1', motor='pr-m', mi=0, other='PR1', V_s=150., side='high', name='PR compressor, MP/HP casing (section) with the side-stream mixing point'),
    'LR': dict(folder='15-lr-k', tag='lr-k', ins=['S48'], outs=['S39'], P1='lr.Pl', P2='lr.Ph', F='F.lr', Qd=42.0, first=None,
               motor='lr-m', mi=1, other=None, V_s=300., side='high', name='LR compressor'),
    'SR1': dict(folder='16-sr-k1', tag='sr-k1', ins=['S63'], outs=['S49'], P1='sr.Pl', P2='sr.Pm', F='F.sr', Qd=42.0, first=None,
                motor='sr-m', mi=2, other='SR2', V_s=300., side='high', name='SR compressor, casing 1'),
    'SR2': dict(folder='17-sr-k2', tag='sr-k2', ins=['S50'], outs=['S51'], P1='sr.Pm', P2='sr.Ph', F='F.sr', Qd=42.0, first='SR1',
                motor='sr-m', mi=2, other='SR1', V_s=50., side='high', name='SR compressor, casing 2'),
}
RATED = plant.RATED


def load(n):
    f = RUNS / f'{n}.json'
    return json.loads(f.read_text()) if f.exists() else None


def stream(sid):
    s = STREAM[sid]
    e = dict(id=sid, name=s['name'], from_=s['from_'], to=s['to'], F_mol_s=s['F'], m_kg_s=s['m'], T_C=s['T'], P_bar=s['P'],
             phase=s['phase'], vapour_fraction=s['vf'], H_kJ_mol=s['H'], MW=s['MW'], z=s['z'])
    if s['phase'] == 'V':
        Z = comp.Zv(s['z'], s['T'] + K0, s['P'])
        e['Z'] = Z; e['Q_m3_s'] = s['F'] * Z * comp.R * (s['T'] + K0) / (s['P'] * 1e5)
        e['rho_kg_m3'] = s['m'] / e['Q_m3_s']
    return e


def maps(B):
    """Map of every casing (first casing of a train at the SATE flow, second scaled by the v10 suction ratio)."""
    out = {}
    for k, U in UNIT.items():
        u = B['units'][k]
        e = evaluate(zof(k), u['T1'], u['P1'], u['F'], u['P2'])
        Qd = U['Qd']
        if U['first']:
            f = B['units'][U['first']]
            e1 = evaluate(zof(U['first']), f['T1'], f['P1'], f['F'], f['P2'])
            Qd = U['Qd'] * e['Q1_m3_s'] / e1['Q1_m3_s']
        out[k] = Map(Qd, e['Q1_m3_s'], e['Hp_kJ_kg'])
    return out


def zof(k):
    return STREAM[UNIT[k]['outs'][0]]['z']


def casing(k, u, mp):
    """Casing state + map position for one plant point's unit record u."""
    e = evaluate(zof(k), u['T1'], u['P1'], u['F'], u['P2'])
    m = mp.point(e['Q1_m3_s'], e['Hp_kJ_kg'])
    e.update(m)
    e['superheat'] = u.get('superheat')
    return e


def price_of(var, Pr, unit_key):
    """J*(x) and J_rest(x) = J* - CE W_unit along the held-variable runs; quadratic fits (>= 3 points)."""
    D = Pr.get(var)
    if not D: return None
    pts = [p for p in D['points'] if p.get('valid')]
    x = [p['v'] for p in pts]; J = [p['J'] for p in pts]
    Wu = [p['W'][unit_key] if unit_key in p['W'] else sum(p['W'][q] for q in unit_key.split('+')) for p in pts]
    Jr = [j - CE * w for j, w in zip(J, Wu)]
    near = [i for i, p in enumerate(pts) if abs(p['k']) <= 2]
    sel = near if len(near) >= 3 else list(range(len(pts)))
    out = dict(var=var, x0=D['x0'], delta=D['delta'], n_valid=len(pts), n_total=len(D['points']),
               points=[dict(k=p['k'], x=p['v'], J=p['J'], W_unit=w, J_rest=jr, src=p['src'], active=p.get('active'),
                            units=p.get('units')) for p, w, jr in zip(pts, Wu, Jr)])
    if len(sel) >= 3:
        out['J_fit'] = fit([x[i] for i in sel], [J[i] for i in sel], D['x0'])
        out['rest_fit'] = fit([x[i] for i in sel], [Jr[i] for i in sel], D['x0'])
        out['W_fit'] = fit([x[i] for i in sel], [Wu[i] for i in sel], D['x0'])
        out['one_sided'] = len({np.sign(pts[i]['k']) for i in sel if pts[i]['k'] != 0}) == 1
    return out


def inlet_response(var, Pr, k):
    """dF/dP2, dP1/dP2, dT1/dP2 of the casing inlet along the held-P2 runs (rest of the plant re-optimised)."""
    D = Pr.get(var)
    pts = [p for p in D['points'] if p.get('valid') and abs(p['k']) <= 2]
    x = np.array([p['v'] for p in pts]) - D['x0']
    r = {}
    for q in ('F', 'P1', 'T1'):
        y = np.array([p['units'][k][q] for p in pts])
        r[q] = float(np.polyfit(x, y, 1)[0])
    return r


def run(k):
    U = UNIT[k]
    out_dir = ROOT / 'equipment' / U['folder'] / 'results'
    out_dir.mkdir(parents=True, exist_ok=True)
    Bj = load('base'); B = Bj['point']
    Pr = load('prices') or {}
    Dj = load('dist') or {}
    So = {}
    for fsoc in sorted(RUNS.glob('soc_*.json')) + sorted(RUNS.glob('socfix_*.json')):   # first pass, then the rebuilt points
        for kk, vv in json.loads(fsoc.read_text()).items():
            if kk == '_optimum': So.setdefault('_optimum', vv)
            else: So.setdefault(kk, {}).update(vv)
    Et = load('eta') or {}
    MP = maps(B)
    mp = MP[k]
    u0 = B['units'][k]
    z = zof(k)
    R = dict(unit=k, tag=U['tag'], name=U['name'], method=__doc__, cost_USD_h_per_MW_shaft=CE, motor_eff=plant.MOTOR)

    # ---- steps 1-2: inputs and outputs from the stream map (v10 mode I, corrected base)
    R['step1_inputs'] = [stream(s) for s in U['ins']]
    if U.get('mix'): R['step1_mix'] = stream(U['mix'])
    R['step2_outputs'] = [stream(s) for s in U['outs']]
    e0 = casing(k, u0, mp)
    R['base'] = dict(model=e0, v10=u0, dew_point_C=(u0['T1'] - u0['superheat'] - K0) if u0.get('superheat') is not None else None,
                     closure=dict(mass_kg_s=sum(s['m_kg_s'] for s in R['step1_inputs']) - R['step2_outputs'][0]['m_kg_s'],
                                  energy_MW=(R['step2_outputs'][0]['F_mol_s'] * R['step2_outputs'][0]['H_kJ_mol']
                                             - sum(s['F_mol_s'] * s['H_kJ_mol'] for s in R['step1_inputs'])) / 1000 - u0['W']))

    # ---- step 3: model checks, efficiency sensitivity, map
    sens = {}
    for eta in (0.75, 0.82, 0.90):
        e = evaluate(z, u0['T1'], u0['P1'], u0['F'], u0['P2'], eta)
        sens[f'{eta:.2f}'] = dict(W_MW=e['W_MW'], Pe_MWe=e['Pe_MWe'], T2_C=e['T2'] - K0, cost_USD_h=e['cost_USD_h'])
    plant_eta = {}
    for tgt, tr in (Et or {}).items():
        last = [s for s in tr if s.get('ok')]
        if last: plant_eta[tgt] = dict(eta=last[-1]['eta'], reached=abs(last[-1]['eta'] - float(tgt)) < 1e-9, valid=last[-1]['valid'],
                                       W_MW=last[-1].get('W_MW'), W_unit=(last[-1].get('W') or {}).get(k), J=last[-1].get('J'),
                                       active=last[-1].get('active'), motors_MWe=last[-1].get('motors'))
    R['step3'] = dict(W_model_minus_v10_kW=(e0['W_MW'] - u0['W']) * 1000, T2_model_minus_v10_K=e0['T2'] - u0['T2'],
                      eta_unit=sens, eta_plant=plant_eta, map=mp.to_json(), map_lines=mp.lines(),
                      Pe_MWe=u0['W'] / plant.MOTOR)

    # ---- step 4: disturbances (plant re-optimised) and suction-condition disturbances (casing alone)
    dist = {}
    for tag, rec in Dj.items():
        if not (rec.get('ok') or rec.get('valid')) or 'units' not in rec: dist[tag] = dict(valid=False, src=rec.get('src')); continue
        c = casing(k, rec['units'][k], mp)
        act = rec.get('active') if rec.get('active') is not None else (list(Bj['shadow']) if tag == 'nominal' else None)
        dist[tag] = dict(valid=rec.get('valid'), src=rec.get('src'), J=rec.get('J'), active=act, motors_MWe=rec.get('motors_MWe'),
                         T1_C=c['T1'] - K0, P1=c['P1'], P2=c['P2'], F=c['F'], W_MW=c['W_MW'], T2_C=c['T2'] - K0, Q1=c['Q1_m3_s'],
                         Hp=c['Hp_kJ_kg'], N_rpm=c['N_rpm'], surge_margin=c['surge_margin'], superheat=c['superheat'],
                         motor_load=rec['motors_MWe'][U['mi']] / plant.limit()[U['mi']])
    suc = {}
    for lab, dT, dP in (('T1+5K', 5, 0), ('T1-5K', -5, 0), ('P1+0.2bar', 0, 0.2), ('P1-0.2bar', 0, -0.2)):
        e = evaluate(z, u0['T1'] + dT, u0['P1'] + dP, u0['F'], u0['P2'])
        m = mp.point(e['Q1_m3_s'], e['Hp_kJ_kg'])
        suc[lab] = dict(W_MW=e['W_MW'], dW_kW=(e['W_MW'] - u0['W']) * 1000, T2_C=e['T2'] - K0, Q1=e['Q1_m3_s'], N_rpm=m['N_rpm'],
                        surge_margin=m['surge_margin'])
    R['step4'] = dict(plant=dist, suction=suc)
    # train-level checks: total head of the train (SATE 2007 Table 1) and the speed each casing needs on one shaft
    ev = {q: casing(q, B['units'][q], MP[q]) for q in UNIT}
    R['_pr_head_sum'] = ev['PR1']['Hp_kJ_kg'] + ev['PR2']['Hp_kJ_kg']
    R['_sr_head_sum'] = ev['SR1']['Hp_kJ_kg'] + ev['SR2']['Hp_kJ_kg']
    if U['other']:
        sh = {}
        for tag, rec in Dj.items():
            if rec.get('valid') and 'units' in rec and 'N_rpm' in dist.get(tag, {}):
                sh[tag] = dist[tag]['N_rpm'] - casing(U['other'], rec['units'][U['other']], MP[U['other']])['N_rpm']
        R['_shaft'] = sh

    # ---- step 5: MV = speed (through the map) <-> shaft power; local gains at fixed flow and suction state
    def at(nrel, P2=None, F=None):
        P2 = u0['P2'] if P2 is None else P2
        return comp.flow_at_speed(mp, z, u0['T1'], u0['P1'], P2, nrel)
    n0 = e0['n']
    dn = 0.01
    Fp, Fm = at(n0 + dn), at(n0 - dn)
    w = e0['w_J_mol']
    R['step5'] = dict(MV='speed setpoint of the variable-speed drive (motor ' + U['motor'] + ')', N_rpm=e0['N_rpm'],
                      dF_dn_mol_s_per_pct=(Fp - Fm) / (2 * dn) / 100, dW_dn_MW_per_pct=w * (Fp - Fm) / (2 * dn) / 100 / 1e6,
                      shared=U['other'])
    # ---- step 6: CVs at the base
    R['step6'] = dict(suction_pressure_bar=u0['P1'], discharge_pressure_bar=u0['P2'], flow_mol_s=u0['F'], Q1_m3_s=e0['Q1_m3_s'],
                      surge_margin=e0['surge_margin'], speed_rpm=e0['N_rpm'], shaft_power_MW=u0['W'], discharge_T_C=e0['T2'] - K0)

    # ---- step 7: objective = electricity + interface prices
    unit_w = k
    pr = {}
    for role, var in (('outlet', U['P2']), ('inlet', U['P1']), ('flow', U['F'])):
        pq = price_of(var, Pr, unit_w)
        if pq: pr[role] = pq
    R['step7'] = dict(objective='J_unit = CE * W(P2; inlet) + price(P2); CE = %.2f USD/h per MW shaft' % CE, prices=pr)

    # ---- step 8: constraints at the base
    Wother = B['W'][U['other']] if U['other'] else 0.0
    cons = dict(motor=dict(value_MW=u0['W'] + Wother, limit_MW=float(RATED[U['mi']]), margin_MW=float(RATED[U['mi']]) - u0['W'] - Wother,
                           shared_with=U['other'], electric_MWe=B['motors_MWe'][U['mi']], limit_MWe=float(plant.limit()[U['mi']])),
                surge=dict(value=e0['surge_margin'], limit=comp.SM_MIN), choke=dict(q=e0['q'], limit=comp.QC),
                speed=dict(value=e0['N_rpm'], range=[comp.N_MIN, comp.N_MAX]),
                discharge_T=dict(value_C=e0['T2'] - K0, limit_C=comp.T2_MAX - K0),
                superheat=dict(value_K=u0.get('superheat'), limit_K=10.0))
    if k == 'SR2': cons['SR_discharge'] = dict(value_bar=u0['P2'], limit_bar=60.0)
    shadow = Bj['shadow']
    cons['plant_shadow_prices'] = {a: v for a, v in shadow.items()}
    R['step8'] = cons

    # ---- steps 9-11: unit problem on P2
    po = pr.get('outlet')
    x0 = u0['P2']
    if po and 'rest_fit' in po:
        price = dict(x0=x0, c=po['rest_fit']['c'])
        xs = [p['x'] for p in po['points']]
        lb, ub = min(xs), max(xs)
        Pmax = 60.0 if k == 'SR2' else None
        if k == 'SR2': ub = max(ub, 60.0)
        inl = inlet_response(U['P2'], Pr, k)
        Wmax = float(RATED[U['mi']])
        res = {}
        for var_name, inlet in (('fixed_inlet', None), ('inlet_response', inl)):
            starts = [x0, lb + 0.1 * (ub - lb), lb + 0.5 * (ub - lb), lb + 0.9 * (ub - lb)]
            runs = []
            for s0 in starts:
                try:
                    r = unit_nlp(z, u0['T1'], u0['P1'], u0['F'], s0, lb, ub, price, mp, Wmax=Wmax, W_other=Wother, P2_fix_max=Pmax, inlet=inlet)
                except Exception as ex:
                    r = dict(status='error', error=str(ex))
                r['start'] = s0; runs.append(r)
            okr = [r for r in runs if r.get('status') in ('Solve_Succeeded', 'Solved_To_Acceptable_Level')]
            best = min(okr, key=lambda r: r['J']) if okr else None
            # grid check: same objective, numeric casing model
            G = np.linspace(lb, ub, 61)
            grid = []
            for P2 in G:
                dd = P2 - x0
                F_ = u0['F'] + (inl['F'] * dd if inlet else 0); P1_ = u0['P1'] + (inl['P1'] * dd if inlet else 0)
                T1_ = u0['T1'] + (inl['T1'] * dd if inlet else 0)
                e = evaluate(z, T1_, P1_, F_, P2)
                m = mp.point(e['Q1_m3_s'], e['Hp_kJ_kg'])
                prc = sum(c * dd ** (i + 1) for i, c in enumerate(price['c']))
                feas = (e['W_MW'] + Wother <= Wmax + 1e-9 and m['surge_margin'] >= comp.SM_MIN - 1e-9 and m['q'] <= comp.QC
                        and comp.N_MIN <= m['N_rpm'] <= comp.N_MAX and e['T2'] <= comp.T2_MAX and (Pmax is None or P2 <= Pmax + 1e-9))
                grid.append(dict(P2=float(P2), J=e['W_MW'] * CE + prc, W=e['W_MW'], price=prc, N_rpm=m['N_rpm'], surge_margin=m['surge_margin'],
                                 T2_C=e['T2'] - K0, feasible=bool(feas), W_train=e['W_MW'] + Wother))
            gf = [g for g in grid if g['feasible']]
            gb = min(gf, key=lambda g: g['J']) if gf else None
            res[var_name] = dict(inlet=inlet, starts=runs, best=best, grid_best=gb, grid=grid,
                                 agree_bar=(abs(best['P2'] - gb['P2']) if best and gb else None), grid_step=float(G[1] - G[0]))
        # plant curve J*(P2) along the held runs and the cost of the unit optimum to the plant
        jf = po['J_fit']
        for v in res.values():
            if v['best']:
                d_ = v['best']['P2'] - x0
                v['plant_cost_of_unit_optimum_USD_h'] = sum(c * d_ ** (i + 1) for i, c in enumerate(jf['c']))
        R['step9_11'] = dict(range=[lb, ub], price=price, results=res, plant_curve=jf)
        # 2D contour: P2 x flow (fixed inlet T1, P1), constraint lines from the same model
        Fs = np.linspace(0.70, 1.35, 27) * u0['F']; P2s = np.linspace(lb, ub, 25)
        Jg, Wg, SMg, Ng, T2g, Qg = (np.zeros((len(Fs), len(P2s))) for _ in range(6))
        for i, F_ in enumerate(Fs):
            for j, P2 in enumerate(P2s):
                dd = P2 - x0
                e = evaluate(z, u0['T1'] + inl['T1'] * dd, u0['P1'] + inl['P1'] * dd, F_ + inl['F'] * dd, P2)
                m = mp.point(e['Q1_m3_s'], e['Hp_kJ_kg'])
                Jg[i, j] = e['W_MW'] * CE + sum(c * dd ** (q + 1) for q, c in enumerate(price['c']))
                Wg[i, j] = e['W_MW'] + Wother; SMg[i, j] = m['surge_margin']; Ng[i, j] = m['N_rpm']; T2g[i, j] = e['T2'] - K0; Qg[i, j] = m['q']
        R['contour'] = dict(note='inlet-response unit cost; F = loop flow at the base P2 (disturbance axis)',
                            P2_opt_per_F=[opt_row(Jg[i], Wg[i], SMg[i], Ng[i], T2g[i], Qg[i], P2s, Wmax, Pmax) for i in range(len(Fs))], F=Fs.tolist(), P2=P2s.tolist(), J=Jg.tolist(), W_train=Wg.tolist(), surge_margin=SMg.tolist(), N_rpm=Ng.tolist(),
                            T2_C=T2g.tolist(), q=Qg.tolist(), Wmax=Wmax, Pmax=Pmax)
        figure(k, R, out_dir / 'fig_step9.png')

    # ---- step 12: SOC of the casing's candidate CVs (plant re-optimised) and the control loops
    S = So.get(k, {})
    opt = So.get('_optimum', {})
    soc = []
    for cv, d in S.items():
        rows = [dict(r) for r in d['rows']]
        for r in rows:
            # a held pressure outside the v10 bounds 2-60 bar (SR discharge <= 60 bar) violates a plant limit: not a feasible point
            if not any(ch in cv for ch in '/:+') and cv.split('.')[-1] in ('Ph', 'Pm', 'Pl') and r.get('noise') is not None and not (2.0 - 1e-6 <= d["c0"] + r["noise"] <= 60.0 + 1e-6):
                r['loss'] = None; r['valid'] = False; r['status'] = 'beyond the 60 bar limit'
        for r in rows:          # IPOPT stopped at its acceptable tolerance: not counted as an optimum
            if r.get('status') == 'Solved_To_Acceptable_Level': r['loss'] = None; r['valid'] = False
            # LNG colder than -155 C is never optimal: a point without Tng4 at its bound is a poor local solution
            if r.get('loss') is not None and 'Tng4+' not in (r.get('active') or []): r['loss'] = None; r['valid'] = False
        L = [r['loss'] for r in rows if r.get('loss') is not None]
        inval = [r['case'] + ('' if r.get('noise') is None else f" {r['noise']:+.3g}") for r in rows if r.get('loss') is None]
        neg = [r['loss'] for r in rows if r.get('loss') is not None and r['loss'] < -1e-3]
        per = {}
        for r in rows:
            if r.get('loss') is None: continue
            per.setdefault(r['case'], []).append(r['loss'])
        # a CV whose one noise side is infeasible in every case sits at a plant limit: it needs a back-off of one sigma
        side = {}
        for sg in (1, -1):
            rr = [r for r in rows if r.get('noise') is not None and np.sign(r['noise']) == sg]
            side[sg] = (sum(1 for r in rr if r.get('loss') is None), len(rr))
        bo = None
        LIMIT = {'W:LR': 1, 'sr.Ph': 1, 'pr.Ph': -1}      # CVs that sit on an active plant limit at the base (motor, 60 bar, pr.cond)
        for sg in (1, -1):
            if LIMIT.get(cv) == sg:
                cases = {}
                for r in rows:
                    if r.get('loss') is None: continue
                    cases.setdefault(r['case'], {})[0 if r['noise'] == 0 else int(np.sign(r['noise']))] = r['loss']
                pcs = {c: dict(at_backoff=v[-sg], extrapolated_2sigma=2 * v[-sg] - v[0]) for c, v in cases.items() if -sg in v and 0 in v}
                if pcs:
                    bo = dict(limit_side='upper' if sg > 0 else 'lower', per_case=pcs, worst_at_backoff=max(x['at_backoff'] for x in pcs.values()),
                              worst_with_noise_extrapolated=max(x['extrapolated_2sigma'] for x in pcs.values()))
        soc.append(dict(cv=cv, c0=d['c0'], sigma=d['sigma'], worst=max(L) if L else None, mean=float(np.mean(L)) if L else None, backoff=bo,
                        n_valid=len(L), n_total=len(rows), invalid=inval, negative=neg,
                        worst_noise_free=max([r['loss'] for r in rows if r.get('loss') is not None and r.get('noise') == 0] or [None]) if L else None,
                        per_case_worst={c: max(v) for c, v in per.items()},
                        worst_case=max(per, key=lambda c: max(per[c])) if per else None))
    full = [s for s in soc if s['n_valid'] == s['n_total'] and s['n_total'] > 0]
    best = min(full, key=lambda s: s['worst']) if full else None
    R['step12'] = dict(optimum=opt, candidates=sorted(soc, key=lambda s: (s['n_valid'] < s['n_total'], s['worst'] if s['worst'] is not None else 1e9)),
                       best=best['cv'] if best else None)
    R['step12']['loops'] = loops_tuning(k, U, u0, e0, mp, z)
    (out_dir / 'steps.json').write_text(json.dumps(R, indent=1, default=float) + '\n')
    print('wrote', out_dir / 'steps.json')
    return R


def opt_row(J, W, SMr, Nr, T2r, Qr, P2s, Wmax, Pmax):
    ok = [(J[j], P2s[j]) for j in range(len(P2s)) if W[j] <= Wmax + 1e-9 and SMr[j] >= comp.SM_MIN and Qr[j] <= comp.QC
          and comp.N_MIN <= Nr[j] <= comp.N_MAX and T2r[j] <= comp.T2_MAX - K0 and (Pmax is None or P2s[j] <= Pmax + 1e-9)]
    return float(min(ok)[1]) if ok else None


def loops_tuning(k, U, u0, e0, mp, z):
    """FOPTD models of the casing loops and SIMC vs ZN PI settings (equipment/tools/tuning.py).
    Speed -> suction pressure: C dP1/dt = F_in - F_c(n, P1, P2), C = V_s / (Z R T1); F_in held (no evaporator
    self-regulation, conservative); self-regulation from dF_c/dP1 at fixed speed. Delay = drive speed loop 1.0 s +
    transmitter 0.5 s [ASUMSI]. Anti-surge: recycle valve -> suction flow, gain 1 (fraction of design flow per
    fraction of valve), tau 1.0 s, delay 0.3 s [ASUMSI]. Power limiter: speed setpoint -> shaft power through the drive,
    tau 2.0 s, delay 0.5 s [ASUMSI], gain dW/dn from the map."""
    n0 = e0['n']
    dP = 0.01 * u0['P1']
    Fc = lambda n, P1: comp.flow_at_speed(mp, z, u0['T1'], P1, u0['P2'], n)
    dFdn = (Fc(n0 + 0.005, u0['P1']) - Fc(n0 - 0.005, u0['P1'])) / 0.01           # mol/s per unit n
    dFdP = (Fc(n0, u0['P1'] + dP) - Fc(n0, u0['P1'] - dP)) / (2 * dP)              # mol/s per bar
    C = U['V_s'] / (e0['Z1'] * comp.R * u0['T1']) * 1e5                           # mol per bar
    tau = C / dFdP
    kp = -dFdn / dFdP / 100                                                        # bar per % speed
    out = {}
    out['speed_suction_pressure'] = dict(V_s_m3=U['V_s'], C_mol_per_bar=C, dFc_dn=dFdn, dFc_dP1=dFdP, k_bar_per_pct=kp, tau_s=tau, theta_s=1.5)
    for name, (kk, tt, th) in (('speed_suction_pressure', (kp, tau, 1.5)), ('anti_surge', (1.0, 1.0, 0.3)),
                               ('power_limiter', (dFdn * e0['w_J_mol'] / 1e6 / 100, 2.0, 0.5))):
        c = tuning.compare(kk, tt, th)
        out.setdefault(name, {}).update(k=kk, tau_s=tt, theta_s=th,
                                        SIMC={q: c['SIMC'][q] for q in ('Kc', 'tauI', 'Ms', 'GM', 'PM', 'IAE_sp', 'IAE_d', 'overshoot_pct')},
                                        ZN={q: c['ZN'][q] for q in ('Kc', 'tauI', 'Ms', 'GM', 'PM', 'IAE_sp', 'IAE_d', 'overshoot_pct')})
    out['power_limiter']['unit'] = 'MW shaft per % speed'
    return out


def figure(k, R, path):
    import matplotlib; matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    C = R['contour']; res = R['step9_11']['results']
    fig, ax = plt.subplots(1, 2, figsize=(11, 4.2))
    a = ax[0]
    x0 = R['base']['v10']['P2']
    for nm, v in res.items():
        g = v['grid']
        ref = min(g, key=lambda q: abs(q['P2'] - x0))['J']          # every curve relative to its value at the v10 point
        a.plot([q['P2'] for q in g], [q['J'] - ref for q in g], label=nm.replace('_', ' '))
        if v['best']: a.plot(v['best']['P2'], v['best']['J'] - ref, 'k*', ms=10)
    pc = R['step7']['prices']['outlet']
    a.plot([p['x'] for p in pc['points']], [p['J'] - R['step7']['prices']['outlet']['points'][[q['k'] for q in pc['points']].index(0)]['J'] for p in pc['points']],
           'o', mfc='none', label='plant J*(P2), v10')
    g = res['fixed_inlet']['grid']
    for key, lab, lim, sgn in (('W_train', 'motor', C['Wmax'], 1), ('surge_margin', 'surge 10 %', 0.10, -1)):
        vals = np.array([q[key] for q in g]); P2 = np.array([q['P2'] for q in g])
        cross = np.where(np.diff(np.sign(vals - lim)) != 0)[0]
        for i in cross: a.axvline(P2[i], ls='--', c='r' if key == 'W_train' else 'm', lw=0.8, label=lab)
    if C['Pmax']: a.axvline(C['Pmax'], ls='--', c='k', lw=0.8)
    a.axvline(R['base']['v10']['P2'], c='0.6', lw=0.6)
    a.set_xlabel('discharge pressure P2 (bar a)'); a.set_ylabel('J - J(v10 point) (USD/h)'); a.legend(fontsize=7); a.set_title(f'{k}: unit cost on its DOF')
    a = ax[1]
    P2, F = np.array(C['P2']), np.array(C['F'])
    J = np.array(C['J'])
    cs = a.contour(P2, F, J - J.min(), 14, cmap='viridis', linewidths=0.8); a.clabel(cs, fontsize=6, fmt='%.0f')
    for key, lim, col, lab in (('W_train', C['Wmax'], 'r', 'motor limit'), ('surge_margin', 0.10, 'm', 'surge control line'),
                               ('N_rpm', comp.N_MAX, 'b', '3800 rpm'), ('N_rpm', comp.N_MIN, 'c', '3300 rpm'), ('q', comp.QC, 'orange', 'stonewall'),
                               ('T2_C', comp.T2_MAX - K0, 'brown', 'T2 150 C')):
        V = np.array(C[key])
        if V.min() < lim < V.max():
            c2 = a.contour(P2, F, V, [lim], colors=col, linewidths=1.2, linestyles='--'); a.clabel(c2, fmt=lab, fontsize=6)
    if C['Pmax']: a.axvline(C['Pmax'], c='k', ls='--', lw=1)
    po = [(x, y) for x, y in zip(C['P2_opt_per_F'], F) if x is not None]
    if po: a.plot([x for x, _ in po], [y for _, y in po], 'k:', lw=1, label='unit optimum per flow (feasible)')
    a.plot(R['base']['v10']['P2'], R['base']['v10']['F'], 'k*', ms=9)
    a.set_xlabel('discharge pressure P2 (bar a)'); a.set_ylabel('flow F (mol/s)'); a.set_title('unit cost (USD/h above min) over P2 and loop flow')
    fig.tight_layout(); fig.savefig(path, dpi=110); plt.close(fig)


if __name__ == '__main__':
    for k in sys.argv[1:]:
        run(k)
