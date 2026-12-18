#!/usr/bin/env python3
"""The twelve steps for the let-down devices 25-31, from the stored plant runs (equipment/tools/ws2d/runs/*.json)
and the unit models (valves.py). Writes equipment/<folder>/results/steps.json and fig_step9.png.

    cd <repo> && python3 -I equipment/tools/ws2d/steps.py [unit ...]      units: lv1 lv2 lv3 lv4 lr-jt sr-byp sr-exp
"""
import sys, json, math, pathlib
import numpy as np
HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(HERE)); sys.path.insert(0, str(ROOT / 'equipment' / 'tools'))
import valves as V
import tuning
import casadi as ca
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

RUNS = HERE / 'runs'
SM = json.loads((ROOT / 'equipment/00-plant-map/stream_map.json').read_text())
ST = {s['id']: s for s in SM['streams']}
K0 = 273.15
CASES = ['nominal', 'Tsw9', 'Tsw15', 'feed-5', 'feed+5', 'feed-10', 'feed+10']
CASE_TXT = {'nominal': 'nominal (sw 6 °C)', 'Tsw9': 'seawater 3 °C', 'Tsw15': 'seawater 9 °C', 'feed-5': 'feed −5 %',
            'feed+5': 'feed +5 %', 'feed-10': 'feed −10 %', 'feed+10': 'feed +10 %'}

# unit: folder, v10 valve (cold stream), flow expression, branch key, streams in/out, drum, superheat loop in dynamics.json
U = {
    'lv1': dict(folder='28-lv1', ck='pr1', cyc='pr', flow='F.NGPC-MP', br='lv1', sin='S16', sout='S22', drum='td1',
                title='lv1 · PR level valve, MP, NG precooler (drum td1)', sh='sh1', djt='prJT1'),
    'lv2': dict(folder='29-lv2', ck='pr2', cyc='pr', flow='F.NGPC-LP', br='lv2', sin='S20', sout='S23', drum='td2',
                title='lv2 · PR level valve, LP, NG precooler (drum td2)', sh='sh2', djt='prJT2'),
    'lv3': dict(folder='30-lv3', ck='pr1', cyc='pr', flow='D:F.pr1|F.NGPC-MP', br='lv3', sin='S17', sout='S24', drum='td3',
                title='lv3 · PR level valve, MP, refrigerant precooler (drum td3)', sh='sh1', djt='prJT1'),
    'lv4': dict(folder='31-lv4', ck='pr2', cyc='pr', flow='D:F.pr2|F.NGPC-LP', br='lv4', sin='S21', sout='S25', drum='td4',
                title='lv4 · PR level valve, LP, refrigerant precooler (drum td4)', sh='sh2', djt='prJT2'),
    'lr-jt': dict(folder='27-lr-jt', ck='lr', cyc='lr', flow='F.lr', br=None, sin='S43', sout='S44', drum='lr-drum',
                  title='lr-jt · LR JT valve', sh='sh3', djt='lrJT'),
    'sr-byp': dict(folder='26-sr-byp', ck='sr', cyc='sr', flow='F.sr', br=None, sin='S56', sout='S58', drum='sr-drum',
                   title='sr-byp · SR JT bypass valve (25-PV-1282B)', sh='sh4', djt='srJT'),
    'sr-exp': dict(folder='25-sr-exp', ck='sr', cyc='sr', flow='F.sr', br=None, sin='S57', sout='S59', drum='sr-drum',
                   title='sr-exp · SR liquid expander with generator (25-CT-101)', sh='sh4', djt='srJT'),
}


def load(n):
    f = RUNS / f'{n}.json'
    return json.loads(f.read_text()) if f.exists() else {}


BASE = load('base'); DIST = load('dist'); PRICES = load('prices'); EXP = load('expander'); WIDE = load('wide')
SOC = load('soc')
for _n in ('soc_a', 'soc_b'):                     # the SOC runs split over two processes (WS2D_SOC_UNITS)
    SOC.update({k: v for k, v in load(_n).items() if k != '_optimum'})
SOCX = load('socexp')
for _t, _r in load('expcont').items():           # feed cases of the expander by continuation: keep the better optimum
    _o = EXP.setdefault('dist', {}).get(_t, {})
    if _r.get('valid') and _r.get('reached') and (not _o.get('valid') or _r['J_net'] < _o['J_net'] - 1e-6):
        EXP['dist'][_t] = _r
DYN = json.loads((ROOT / 'model/v10/results/dynamics.json').read_text())
Z = {c: BASE['p'][c]['z'] for c in ('pr', 'lr', 'sr')}
J0 = BASE['J']


def flow_of(u, rec):
    """Flow through unit u at a plant point (mol/s)."""
    if U[u]['br']: return rec['branches'][U[u]['br']]
    return rec['valves'][U[u]['ck']]['F']


def stream_row(sid):
    s = ST[sid]
    return dict(id=sid, name=s['name'], frm=s['from_'], to=s['to'], T=s['T'], P=s['P'], F=s['F'], m=s['m'], phase=s['phase'],
                vf=s['vf'], H=s['H'], z=s['z'])


# ------------------------------------------------------------------ steps 1-3
def steps123(u):
    d = U[u]; z = Z[d['cyc']]
    vs = BASE['point']['valves'][d['ck']]
    F = flow_of(u, BASE['point'])
    sin, sout = stream_row(d['sin']), stream_row(d['sout'])
    T1, P1, P2 = vs['T1'], vs['P1'], vs['P2']
    L = V.liquid(z, T1, P1)
    o = V.outlet(z, L['H'], P2)
    out = dict(inlet=sin, outlet=sout, T1=T1, P1=P1, P2=P2, F=F, liquid=L, valve_out=o,
               closure=dict(dm=sout['m'] - sin['m'], dH_kW=(sout['H'] - sin['H']) * sin['F']),
               v10=dict(T2=vs['T2'], superheat=vs['superheat']))
    if u == 'sr-exp':
        F = BASE['point']['valves']['sr']['F']
        out['F_line'] = F
        out['exp'] = {f'{e:.2f}': V.expand(z, T1, P1, P2, e) for e in (0.75, 0.80, 0.85, 1.0)}
        e8 = out['exp']['0.80']
        out['W_exp_MW_full'] = F * e8['w'] / 1e6
        # anchor: LNG expander 25-CT-102 at the same site (NTNU TEP10 slide 25): 54.5 bara, -160.4 C, 531.2 t/h, 1.2 bara,
        # 1.43 MW shaft; LNG composition taken as the v10 feed [ASUMSI]
        zf = ST['S01']['z']
        e1 = V.expand(zf, K0 - 160.4, 54.5, 1.2, 1.0)
        Fl = 531.2e3 / 3600 / (V.mw(zf) / 1000)
        out['anchor_ct102'] = dict(F=Fl, w_s=e1['w'], W_s_MW=Fl * e1['w'] / 1e6, W_shaft_MW=1.43,
                                   eta_implied=1.43 / (Fl * e1['w'] / 1e6))
    else:
        out['sizing'] = V.kv_size(F, z, T1, P1, P2)
    return out


def valve_case(u, rec, Kv):
    d = U[u]; z = Z[d['cyc']]; vs = rec['valves'][d['ck']]
    F = flow_of(u, rec)
    op = V.opening(F, Kv, z, vs['T1'], vs['P1'], vs['P2'])
    o = V.outlet(z, op['H'], vs['P2'])
    return dict(F=F, T1=vs['T1'], P1=vs['P1'], P2=vs['P2'], x=op['x'], subcool=op['subcool'], choked=op['choked'],
                T2=o['T'], beta=o['beta'], superheat=vs['superheat'], J=rec.get('J'), valid=rec.get('valid'),
                active=rec.get('active'), dP_eff=op['dP_eff'], rho=op['rho'])


# ------------------------------------------------------------------ step 4-8
def steps48(u, s123):
    out = {}
    Kv = s123['sizing']['Kv'] if 'sizing' in s123 else None
    cases = {}
    for c in CASES:
        rec = BASE['point'] if c == 'nominal' else DIST.get(c)
        if not rec or not rec.get('valid'): cases[c] = dict(note='no valid optimum'); continue
        r = dict(rec); r.setdefault('J', J0)
        cases[c] = valve_case(u, r, Kv) if Kv else dict(F=flow_of(u, r), J=r['J'], superheat=r['valves']['sr']['superheat'])
    out['cases'] = cases
    if Kv:
        # local disturbances on the valve alone, opening fixed: upstream pressure +-1 bar, inlet temperature +-1 K
        d = U[u]; z = Z[d['cyc']]
        T1, P1, P2, F0 = s123['T1'], s123['P1'], s123['P2'], s123['F']
        loc = {}
        for tag, (dT, dP1, dP2) in {'P1+1bar': (0, 1, 0), 'P1-1bar': (0, -1, 0), 'T1+1K': (1, 0, 0), 'T1-1K': (-1, 0, 0),
                                     'P2+0.2bar': (0, 0, .2), 'P2-0.2bar': (0, 0, -.2)}.items():
            L = V.liquid(z, T1 + dT, P1 + dP1)
            de, ch, FF = V.dp_eff(P1 + dP1, P2 + dP2, L['Pv'], z)
            F = V.flow_at(V.X0, Kv, z, L['rho'], de)
            o = V.outlet(z, L['H'], P2 + dP2)
            loc[tag] = dict(F=F, dF_pct=(F / F0 - 1) * 100, beta=o['beta'], T2=o['T'], choked=bool(ch < P1 + dP1 - P2 - dP2))
        out['local'] = loc
        out['gain_pct_per_pct'] = math.log(V.R_EQ)            # d ln F / dx for equal percentage
        out['flow_limits'] = {'x10': s123['F'] * V.frac(0.10) / V.frac(V.X0), 'x90': s123['F'] * V.frac(0.90) / V.frac(V.X0)}
    return out


# ------------------------------------------------------------------ step 7, 9-11 (unit DOF = the flow)
def price_curve(u):
    var = U[u]['flow']
    P = PRICES.get(var)
    if not P: return None
    pts = [p for p in P['points'] if p.get('valid') or p.get('k') == 0]
    pts = sorted(pts, key=lambda p: p['k'])
    x = np.array([p['v'] for p in pts]); y = np.array([(p.get('J', J0) - J0) for p in pts])
    x0 = P['x0']
    bad = [p['k'] for p in P['points'] if not p.get('valid') and p.get('k') != 0]
    fit = {}
    for side, sel in (('left', x <= x0 + 1e-9), ('right', x >= x0 - 1e-9), ('both', np.ones_like(x, bool))):
        xs, ys = x[sel] - x0, y[sel]
        if len(xs) >= 3:
            A = np.c_[xs ** 2, xs]
            c, *_ = np.linalg.lstsq(A, ys, rcond=None)
            fit[side] = dict(a=float(c[0]), b=float(c[1]), rms=float(np.sqrt(np.mean((A @ c - ys) ** 2))))
        elif len(xs) == 2:
            b = float((ys[xs != 0][0]) / xs[xs != 0][0]); fit[side] = dict(a=0.0, b=b, rms=0.0)
    return dict(var=var, x0=x0, delta=P['delta'], x=x.tolist(), dJ=y.tolist(), invalid_k=bad, fit=fit,
                active=[p.get('active') for p in pts], points=[dict(k=p['k'], v=p['v'], J=p.get('J', J0), src=p.get('src'),
                                                                   valid=p.get('valid', True)) for p in pts])


def unit_opt(pc, lo, hi):
    """IPOPT on the unit's own DOF with the piecewise-quadratic interface price; grid and multistart check."""
    x0 = pc['x0']; fl = pc['fit'].get('left', pc['fit'].get('both')); fr = pc['fit'].get('right', pc['fit'].get('both'))

    def cost(F):
        e = F - x0
        f = fl if e < 0 else fr
        return f['a'] * e * e + f['b'] * e
    F = ca.MX.sym('F'); e = F - x0; t = ca.MX.sym('t')
    qL = fl['a'] * e ** 2 + fl['b'] * e; qR = fr['a'] * e ** 2 + fr['b'] * e
    # epigraph of the two branches (each branch extrapolated lies below the other on its own side; checked on the grid)
    S = ca.nlpsol('u', 'ipopt', {'x': ca.vertcat(F, t), 'f': t, 'g': ca.vertcat(t - qL, t - qR)},
                  {'ipopt.print_level': 0, 'print_time': 0, 'ipopt.tol': 1e-10})
    starts = [lo + (hi - lo) * f for f in (0.1, 0.35, 0.65, 0.9)]
    sols = []
    for s0 in starts:
        r = S(x0=[s0, cost(s0)], lbx=[lo, -ca.inf], ubx=[hi, ca.inf], lbg=[0, 0], ubg=[ca.inf, ca.inf])
        sols.append(dict(start=s0, F=float(r['x'][0]), J=float(cost(float(r['x'][0]))), status=S.stats()['return_status']))
    g = np.linspace(lo, hi, 2001); gc = np.array([cost(v) for v in g])
    ib = int(np.argmin(gc))
    best = min(sols, key=lambda s: s['J'])
    return dict(lo=lo, hi=hi, ipopt=best, starts=sols, grid=dict(F=float(g[ib]), J=float(gc[ib]), step=float(g[1] - g[0])),
                spread=float(max(s['F'] for s in sols) - min(s['F'] for s in sols)),
                converged=sum(s['status'] in ('Solve_Succeeded', 'Solved_To_Acceptable_Level') for s in sols))


def wide_rows(u, Kv):
    W = WIDE.get(U[u]['flow'])
    if not W: return None
    act0 = set(json.loads((ROOT / 'model/v10/results/mode_I_released.json').read_text())['active'])
    out = []
    for p in W['points']:
        r = dict(f=p['f'], v=p['v'], valid=bool(p.get('valid', True)), src=p.get('src'), status=p.get('status'))
        if r['valid'] and 'x' in p:
            r['dJ'] = p['J'] - J0
            if Kv:
                vs = p['valves'][U[u]['ck']]
                r['x_pct'] = 100 * V.opening(p['v'], Kv, Z[U[u]['cyc']], vs['T1'], vs['P1'], vs['P2'])['x']
            a = set(p.get('active') or [])
            ch = sorted(a - act0) + ['−' + c for c in sorted(act0 - a)]
            r['dact'] = ', '.join(ch) if ch else None
            r['superheat'] = p['valves'][U[u]['ck']]['superheat']
        out.append(r)
    return out


# ------------------------------------------------------------------ step 12
def soc_table(u):
    src = SOCX if u == 'sr-exp' else SOC
    key = 'sr-exp' if u == 'sr-exp' else u
    res = src.get(key, {})
    rows = []
    for cv, r in res.items():
        L = [x for x in r['rows'] if 'loss' in x]
        val = [x for x in L if x.get('valid')]
        nn = [x['loss'] for x in val if x['noise'] == 0]
        wn = [x['loss'] for x in val]
        per = {}
        for c in ('nominal', 'Tsw9', 'Tsw15', 'feed-10', 'feed+10'):
            lc = [x['loss'] for x in val if x['case'] == c]
            per[c] = max(lc) if lc else None
        rows.append(dict(cv=cv, setpoint=r['setpoint'], sigma=r['sigma'], nominal_value=r['nominal_value'],
                         n_valid=len(val), n=len(L) + sum(1 for x in r['rows'] if 'loss' not in x) * 3,
                         worst_nonoise=max(nn) if nn else None, worst=max(wn) if wn else None,
                         mean=float(np.mean(wn)) if wn else None, per_case=per,
                         min_loss=min(wn) if wn else None,
                         invalid=[f"{x['case']} {x['noise']:+.4g}" for x in L if not x.get('valid')] +
                                 [f"{x['case']} (no optimum)" for x in r['rows'] if 'loss' not in x]))
    full = [r for r in rows if r['worst'] is not None and r['n_valid'] == r['n']]
    best = min(full, key=lambda r: r['worst']) if full else None
    return dict(rows=rows, best=best['cv'] if best else None, not_run=[c for c in CANDS.get(key, []) if c not in res])


CANDS = {'lv1': ['F.NGPC-MP', 'R:F.NGPC-MP', 'SH:pr1'], 'lv3': ['D:F.pr1|F.NGPC-MP', 'F.pr1', 'R:F.pr1'],
         'lv2': ['F.NGPC-LP', 'R:F.NGPC-LP', 'SH:pr2'], 'lv4': ['D:F.pr2|F.NGPC-LP', 'F.pr2', 'R:F.pr2'],
         'lr-jt': ['F.lr', 'R:F.lr', 'SH:lr'], 'sr-byp': ['F.sr', 'R:F.sr', 'SH:sr', 'sr.Ph'],
         'sr-exp': ['F.sr', 'R:F.sr', 'SH:sr', 'sr.Ph']}      # = v10runs.CVS / CVS_EXP


def level_loop(u, F0, beta):
    """Drum level under the level valve: integrating, A dh/dt = q_in,liq - q_out,liq (boil-off / feed to the core)."""
    z = Z[U[u]['cyc']]
    d = DYN['drums'][U[u]['djt']]
    # liquid volumetric flow through this valve after the flash
    vl = d['q_liq'] / d['liquid_mol_s']                                # m3/mol of the saturated liquid
    qliq = F0 * (1 - beta) * vl                                          # m3/s
    A = AREA                                                             # [ASUMSI] free liquid surface of the drum
    kp = qliq * math.log(V.R_EQ) / 100 / A                               # m/s per % opening (equal-percentage gain)
    th = THETA_LEVEL
    res = {}
    for name, tc in (('SIMC tight', th), ('SIMC smooth', TAUC_SMOOTH)):
        Kc = 1 / (kp * (tc + th)); tI = 4 * (tc + th)
        res[name] = dict(tauc=tc, Kc=Kc, tauI=tI, **integ_sim(kp, th, Kc, tI))
    w180 = math.pi / (2 * th); Ku = w180 / kp; Pu = 2 * math.pi / w180
    Kc, tI = 0.45 * Ku, Pu / 1.2
    res['ZN'] = dict(Kc=Kc, tauI=tI, Ku=Ku, Pu=Pu, **integ_sim(kp, th, Kc, tI))
    return dict(q_liq=qliq, A=A, kprime=kp, theta=th, tunings=res)


AREA = 8.0             # [ASUMSI] m2, liquid surface of a horizontal thermosiphon drum ~ 2 m x 4 m (no public drum data)
THETA_LEVEL = 3.0      # [ASUMSI] s, valve actuator 2 s + level transmitter 1 s
TAUC_SMOOTH = 120.0    # [ASUMSI] s, averaging level control (surge use of the drum)


def integ_sim(kp, th, Kc, tI, t_end=None):
    """Level step response (setpoint 0.1 m at t=0) and inflow disturbance (−10 % of the valve flow, at mid-time)."""
    t_end = t_end or max(60 * th, 12 * tI)
    dt = th / 100; n = int(t_end / dt); nd = int(round(th / dt))
    y = 0.0; I = 0.0; buf = [0.0] * (nd + 1); ys = []; us = []
    sp = 0.1; d_at = t_end / 2; dist = -10.0               # % opening equivalent
    for i in range(n):
        tt = i * dt
        e = sp - y; I += e * dt
        uu = Kc * (e + I / tI)
        buf.append(uu); ua = buf.pop(0)
        y += dt * kp * (ua + (dist if tt >= d_at else 0.0))
        ys.append(y); us.append(uu)
    ys = np.array(ys); t = np.arange(n) * dt
    w = np.logspace(-5, 2, 40000) / th; s = 1j * w
    Lw = kp / s * np.exp(-th * s) * Kc * (1 + 1 / (tI * s))
    Ms = float(np.max(np.abs(1 / (1 + Lw))))
    a = t < d_at
    return dict(Ms=Ms, overshoot_pct=float(max(0, (ys[a].max() - sp) / sp * 100)),
                IAE_sp=float(np.sum(np.abs(sp - ys[a])) * dt), max_dev_d_m=float(np.max(np.abs(sp - ys[~a]))),
                peak_u_pct=float(np.max(np.abs(us))))


def sh_loop(u):
    dd = DYN['loops'][U[u]['sh']]
    r = tuning.compare(dd['k'], dd['tau'], dd['theta'])
    return dict(k=dd['k'], tau=dd['tau'], theta=dd['theta'], stream=dd['stream'],
                **{n: {k: v for k, v in r[n].items() if k not in ('t', 'y', 'u')} for n in r})


# ------------------------------------------------------------------ figure
def figure(u, s, path):
    pc = s.get('price'); fig, ax = plt.subplots(1, 2, figsize=(11, 4.2))
    if u == 'sr-exp':
        a = ax[0]; ds = s.get('expander', {}).get('dist', {}); DJ = s.get('_distJ', {})
        cs = [c for c in CASES if c in ds and ds[c].get('valid') and c in DJ]
        if 'phi' in s.get('expander', {}) and s['expander']['phi'].get('1.00', {}).get('valid'):
            cs = ['nominal'] + cs; ds = dict(ds, nominal=s['expander']['phi']['1.00']); DJ = dict(DJ, nominal=J0)
        a.bar(range(len(cs)), [DJ[c] - ds[c]['J_net'] for c in cs], color='C0', label='η 0.80')
        for k, mk in (('0.75', 'v'), ('0.85', '^')):
            r = s.get('expander', {}).get('eta', {}).get(k)
            if r and r.get('valid'): a.plot([0], [J0 - r['J_net']], mk, color='k', label=f'nominal, η {k}')
        a.set_xticks(range(len(cs))); a.set_xticklabels([CASE_TXT[c] for c in cs], rotation=30, fontsize=7)
        a.set_ylabel('benefit J*(bypass) − J_net (USD/h)'); a.legend(fontsize=7); a.grid(alpha=.3, axis='y')
        a.set_title('Steps 4/9: expander benefit per case (φ = 1)', fontsize=9)
    if pc:
        x = np.array(pc['x']); y = np.array(pc['dJ']); x0 = pc['x0']
        a = ax[0]
        a.plot(x, y, 'o', color='k', label='v10: flow held, rest re-optimised')
        g = np.linspace(min(x.min(), s['opt']['lo']), max(x.max(), s['opt']['hi']), 300)
        fl = pc['fit'].get('left', pc['fit']['both']); fr = pc['fit'].get('right', pc['fit']['both'])
        e = g - x0
        a.plot(g, np.where(e < 0, fl['a'] * e ** 2 + fl['b'] * e, fr['a'] * e ** 2 + fr['b'] * e), '-', color='C0', label='interface price fit')
        for xv, lab in ((s['opt']['lo'], 'lower end of the valid range'), (s['opt']['hi'], 'upper end of the valid range')):
            a.axvline(xv, color='C3', ls='--', lw=1)
        if 'flow_limits' in s.get('s48', {}):
            for k, lab in (('x10', 'opening 10 %'), ('x90', 'opening 90 %')):
                xv = s['s48']['flow_limits'][k]
                if g.min() <= xv <= g.max(): a.axvline(xv, color='C2', ls=':', label=lab)
        a.plot([s['opt']['ipopt']['F']], [s['opt']['ipopt']['J']], '*', ms=14, color='C1', label='IPOPT (unit)')
        a.set_xlabel(f"{pc['var']} (mol/s)"); a.set_ylabel('J − J* (USD/h)'); a.legend(fontsize=7); a.grid(alpha=.3)
        a.set_title('Steps 9–11: cost of the unit DOF (superheat ≥ 10 K held in every point)', fontsize=9)
    b = ax[1]
    if 'sizing' in s['s123']:
        xs = np.linspace(0.05, 1, 200)
        F0 = s['s123']['F']
        b.plot(xs * 100, F0 * V.frac(xs) / V.frac(V.X0), '-', color='C0', label='equal-percentage, R = 50, mode I at 60 %')
        for c, r in s['s48']['cases'].items():
            if 'x' in r: b.plot(r['x'] * 100, r['F'], 'o', ms=5, label=CASE_TXT[c])
        b.axvline(10, color='C3', ls='--'); b.axvline(90, color='C3', ls='--')
        b.set_xlabel('opening (%)'); b.set_ylabel('flow (mol/s)'); b.legend(fontsize=6); b.grid(alpha=.3)
        b.set_title('Valve characteristic; plant optima of the disturbance cases', fontsize=9)
    else:
        ex = s.get('expander', {})
        ph = sorted((float(k), v) for k, v in ex.get('phi', {}).items() if v.get('valid'))
        if ph:
            b.plot([0] + [p for p, _ in ph], [0] + [v['J_net'] - J0 for _, v in ph], 'o-', label='J_net − J* (incl. generator credit)')
            b.plot([0] + [p for p, _ in ph], [0] + [v['J'] - J0 for _, v in ph], 's--', label='J − J* (compressors only)')
        b.set_xlabel('share of the SR through the expander φ'); b.set_ylabel('USD/h'); b.legend(fontsize=7); b.grid(alpha=.3)
        b.set_title('Expander vs bypass (v10 re-optimised, η = 0.80)', fontsize=9)
    fig.tight_layout(); fig.savefig(path, dpi=130); plt.close(fig)


def run(u):
    d = U[u]
    folder = ROOT / 'equipment' / d['folder']; (folder / 'results').mkdir(parents=True, exist_ok=True)
    s = dict(unit=u, title=d['title'], J0=J0, CE=BASE['CE'], CE_e=BASE['CE_e'])
    s['s123'] = steps123(u)
    s['s48'] = steps48(u, s['s123'])
    pc = price_curve(u) if u != 'sr-exp' else None
    if u == 'sr-exp':
        s['_distJ'] = {c: DIST[c]['J'] for c in DIST if DIST[c].get('valid')}
        ph = sorted((float(k), v['J_net'] - J0) for k, v in EXP.get('phi', {}).items() if v.get('valid'))
        if len(ph) >= 2:
            xs = np.array([0.0] + [p for p, _ in ph]); ys = np.array([0.0] + [y for _, y in ph])
            c, *_ = np.linalg.lstsq(np.c_[xs ** 2, xs], ys, rcond=None)
            q = dict(a=float(c[0]), b=float(c[1]), rms=float(np.sqrt(np.mean((np.c_[xs ** 2, xs] @ c - ys) ** 2))))
            s['opt'] = unit_opt(dict(x0=0.0, fit=dict(left=q, right=q, both=q)), 0.0, 1.0)
            s['opt']['fit'] = q; s['opt']['phi'] = xs.tolist(); s['opt']['dJnet'] = ys.tolist()
    if pc:
        s['price'] = pc
        lo, hi = min(pc['x']), max(pc['x'])
        if 'flow_limits' in s['s48']:
            lo = max(lo, s['s48']['flow_limits']['x10']); hi = min(hi, s['s48']['flow_limits']['x90'])
        s['opt'] = unit_opt(pc, lo, hi)
        if 'sizing' in s['s123']:
            o = s['s123']
            s['opt']['x_opt'] = V.opening(s['opt']['ipopt']['F'], o['sizing']['Kv'], Z[d['cyc']], o['T1'], o['P1'], o['P2'])['x']
    s['wide'] = wide_rows(u, s['s123'].get('sizing', {}).get('Kv'))
    s['soc'] = soc_table(u)
    if u == 'sr-exp':
        s['expander'] = EXP
    beta = s['s123']['valve_out']['beta']
    if u.startswith('lv'):
        s['level'] = level_loop(u, s['s123']['F'], beta)
    s['superheat_loop'] = sh_loop(u)
    figure(u, s, folder / 'results' / 'fig_step9.png')
    (folder / 'results' / 'steps.json').write_text(json.dumps(s, indent=1, default=float) + '\n')
    print('steps', u, 'done')
    return s


if __name__ == '__main__':
    for u in (sys.argv[1:] or list(U)):
        run(u)
