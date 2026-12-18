"""Calibrate the emulator to v10 mode I (offline).

    python3 -I model/emulator/calibrate.py          (about 1 min; writes data/calibration.json)

Inputs: data/v10_cases.json (base profile of mode I, written by v10_cases.py), model/v10/results/dynamics.json
(thermal masses, buffer volume, transport delays, loop inventories), data/tables_fit.json (composition line).
Knobs fitted: the six exchanger UA values (hot outlet of each exchanger = v10 Tng at that boundary; the RPC
exchangers to the common Tng, as v10 has them). Taken directly from v10: NGPC/RPC cold-flow splits, valve flows
(Cv at 50 % opening [ASUMSI]), pressures, casing powers, eta 0.82. Gas-buffer constants k = Z R T / V use the site
flash molar volume at the nominal state of each buffer.
"""
import sys, json, math, pathlib, copy, time
import numpy as np
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import emu as P   # noqa: E402

V10 = HERE.parent / 'v10'
VOL = math.pi * 1.5 ** 2 * 6.0        # m3, vapour buffer of dynamics.json (3 m diameter, 6 m long) [ASUMSI]


def zvol(z, T, Pbar):
    """Molar volume (m3/mol) from the site flash (vapour root); needs Node. Falls back to ideal gas."""
    try:
        sys.path.insert(0, str(V10))
        from basis import choose
        from optim.mfc import site
        choose('PR')
        return site.call('volume', pts=[[list(z), float(T), float(Pbar) * 1e5, 'V']])[0]
    except Exception:
        return P.R * T / (Pbar * 1e5)


def initial_state(base, cal):
    n = cal.get('ncell', P.NCELL)
    Tng = base['Tng_K']; cold = base['cold']
    Tsw = base['d']['Tsw'] + 273.15
    hot_io = [(Tng[0], Tng[1]), (Tsw, Tng[1]), (Tng[1], Tng[2]), (Tng[1], Tng[2]), (Tng[2], Tng[3]), (Tng[3], Tng[4])]
    cold_io = [(cold['pr1']['Tout'], cold['pr1']['Tv']), (cold['pr1']['Tout'], cold['pr1']['Tv']),
               (cold['pr2']['Tout'], cold['pr2']['Tv']), (cold['pr2']['Tout'], cold['pr2']['Tv']),
               (cold['lr']['Tout'], cold['lr']['Tv']), (cold['sr']['Tout'], cold['sr']['Tv'])]
    s = np.linspace(0, 1, n + 1)
    Th = np.array([a + (b - a) * s for a, b in hot_io])
    Tc = np.array([a + (b - a) * s for a, b in cold_io])
    Tw = 0.5 * (Th[:, :-1] + Th[:, 1:] + Tc[:, :-1] + Tc[:, 1:]) / 2
    Pb = base['P']
    Pv = [Pb['pr']['Pl'], Pb['pr']['Pm'], Pb['pr']['Ph'], Pb['lr']['Pl'], Pb['lr']['Ph'], Pb['sr']['Pl'], Pb['sr']['Pm'], Pb['sr']['Ph']]
    k = np.array([v['k'] for v in cal['volumes'].values()])
    nn = np.array(Pv) * 1e5 / k
    T2 = base['T2']
    comp = np.array([cold['pr2']['Tout'], cold['pr1']['Tout'], base['Tmix'], cold['lr']['Tout'], cold['sr']['Tout'],
                     T2['PR1'] - 5, T2['PR2'] - 5, T2['LR'] - 5, T2['SR1'] - 5, T2['SR2'] - 5,
                     T2['PR1'], T2['PR2'], T2['LR'], T2['SR1'], T2['SR2']])
    W = base['W']; F = base['F']
    dh = np.array([W['PR1'] * 1e6 / F['pr2'], W['PR2'] * 1e6 / (F['pr1'] + F['pr2']), W['LR'] * 1e6 / F['lr'],
                   W['SR1'] * 1e6 / F['sr'], W['SR2'] * 1e6 / F['sr']])
    act = {**{'W.' + c: W[c] for c in P.COMPS}, **{'v.' + v: 50.0 for v in P.VALVES}, **{'ff.' + f: 0.0 for f in P.FF}}
    pcO = np.array([Pb[c]['Ph'] for c in P.LOOPS])
    phi = np.array([cal['split']['MP'], cal['split']['LP']])
    return dict(Tw=Tw, Th=Th, Tc=Tc, n=nn, pcI=np.zeros(3), pcO=pcO, phi=phi, theta=np.zeros(3), Tcool=Tsw, comp=comp, dh=dh,
                act=act)


def build_cal(base, dyn, meta, UA):
    F = base['F']; Pb = base['P']; cold = base['cold']
    W = base['W']
    Fng0 = base['d']['feed']
    Pup = {'pr1': Pb['pr']['Ph'] - 1.0, 'pr2': Pb['pr']['Ph'] - 1.5, 'lr': Pb['lr']['Ph'] - 2.0, 'sr': Pb['sr']['Ph'] - 2.5}
    Pv = {k: cold[k]['Pv_bar'] for k in P.VALVES}
    Cv = {k: F[k] / (0.5 * math.sqrt(Pup[k] - Pv[k])) for k in P.VALVES}
    x0 = meta['x0']; src = meta['src']; dirn = meta['dir']
    th_src = {c: float(np.max(np.abs(np.array(src[c]) - np.array(x0[c])))) for c in P.LOOPS}
    T2 = base['T2']
    Tsw = base['d']['Tsw'] + 273.15
    bufs = {'pr.L': ('pr', cold['pr2']['Tout'], Pb['pr']['Pl']), 'pr.M': ('pr', base['Tmix'], Pb['pr']['Pm']),
            'pr.H': ('pr', T2['PR2'], Pb['pr']['Ph']), 'lr.L': ('lr', cold['lr']['Tout'], Pb['lr']['Pl']),
            'lr.H': ('lr', T2['LR'], Pb['lr']['Ph']), 'sr.L': ('sr', cold['sr']['Tout'], Pb['sr']['Pl']),
            'sr.M': ('sr', 0.5 * (T2['SR1'] + Tsw), Pb['sr']['Pm']), 'sr.H': ('sr', T2['SR2'], Pb['sr']['Ph'])}
    volumes = {}
    for k, (c, T, Pbar) in bufs.items():
        v = zvol(x0[c], T, Pbar)
        Z = Pbar * 1e5 * v / (P.R * T)
        volumes[k] = dict(V_m3=VOL, T_K=T, P_bar=Pbar, Z=Z, k=Z * P.R * T / VOL)
    lp = dyn['loops']
    delays = {'sh1': lp['sh1']['theta'], 'sh2': lp['sh2']['theta'], 'sh3': lp['sh3']['theta'], 'sh4': lp['sh4']['theta'],
              'T_LNG': lp['tc1']['theta'], 'pr.Pl': lp['pc1']['theta'], 'lr.Pl': lp['pc2']['theta'], 'sr.Pl': lp['pc3']['theta']}
    inv = {'lr': dyn['loops']['FF-1']['M'], 'sr': dyn['loops']['FF-2']['M'], 'pr': dyn['loops']['FF-3']['M']}
    split = dict(MP=base['split']['NGPC-MP'] / F['pr1'], LP=base['split']['NGPC-LP'] / F['pr2'])
    u0 = {**{'W.' + c: W[c] for c in P.COMPS}, **{'v.' + v: 50.0 for v in P.VALVES},
          **{'Ph.' + c: Pb[c]['Ph'] for c in P.LOOPS}, **{'ff.' + f: 0.0 for f in P.FF},
          **{'sp.pc%d' % (i + 1): Pb[c]['Pl'] for i, c in enumerate(P.LOOPS)}}
    d0 = dict(Tsea=base['d']['Tsw'] - 6.0, feed=1.0, Tfeed=base['d']['Tin'], N2shift=0.0)
    ranges = dict(
        u={**{'W.' + c: [0.0, 65.0] for c in P.COMPS}, 'W.LR': [0.0, 32.0], **{'v.' + v: [0.0, 100.0] for v in P.VALVES},
           'Ph.pr': [15.0, 30.0], 'Ph.lr': [12.0, 26.0], 'Ph.sr': [40.0, 62.0], **{'ff.' + f: [0.0, 100.0] for f in P.FF},
           'sp.pc1': [1.6, 4.9], 'sp.pc2': [1.3, 4.4], 'sp.pc3': [1.3, 4.4]},
        d=dict(Tsea=[0.0, 12.0], feed=[0.7, 1.2], Tfeed=[5.0, 20.0], N2shift=[-0.01, 0.01]),
        y={'T_LNG': [-165.0, -145.0], 'sh4': [0.0, 30.0], 'pr.Ph': [15.0, 30.0], 'motor.lr': [0.0, 40.0],
           'sh1': [0.0, 30.0], 'sh2': [0.0, 30.0], 'sh3': [0.0, 30.0]})
    cal = dict(source='model/v10 mode I (results/mode_I_released.json via data/v10_cases.json), dynamics.json',
               UA=UA, UA_v10=base['UA'], split=split, volumes=volumes, Cv=Cv, Fnom={k: F[k] for k in P.VALVES},
               u0=u0, d0=d0, Fng0=Fng0, inventory_mol=inv, theta_src=th_src, x0comp=x0, dir=dirn, delays_s=delays,
               ranges=ranges, pc_tuning={c: dict(Kc=0.0, Ti=1.0, max=0.0, Kco=0.0, Tio=1.0) for c in P.LOOPS})
    return cal


def pc_tuning(em, cal, tauc=2.0):
    """SIMC PI for the field pressure loops: process from inventory flow m to Ph is first order with
    tau_p = 1/g, g = -d(dn_H/dt)/dn_H (finite difference on the emulator at the steady state)."""
    x = em.x
    out = {}
    for c, i in (('pr', 2), ('lr', 4), ('sr', 7)):
        der0, _ = em.rates(x, em.u, em.d)
        z = copy.deepcopy(x); dn = 1e-3 * z['n'][i]; z['n'][i] += dn
        der1, _ = em.rates(z, em.u, em.d)
        g = -(der1['n'][i] - der0['n'][i]) / dn
        kH = em.kV[i] / 1e5                       # bar/mol
        taup = 1.0 / max(g, 1e-3)
        Fcirc = cal['Fnom']['pr1'] + cal['Fnom']['pr2'] if c == 'pr' else cal['Fnom'][c]
        out[c] = dict(Kc=1.0 / (kH * tauc), Ti=min(taup, 4 * tauc), max=0.03 * Fcirc, tau_p=taup, g=g, tauc=tauc,
                      Kco=0.0, Tio=1.0,
                      note='SIMC (Skogestad 2003), tau_c 2 s [ASUMSI], |m| <= 3 % of circulation [ASUMSI]')
    return out


def pc_outer(cal, x, dPh=0.2, tauco=4.0, t_gain=10.0):
    """Field loops pc1-pc3 in the v10 pairing Pl <- Ph (option pc_cv 'Pl'). The steady gain dPl/dPh of LR and SR is
    near zero and changes sign with the slow thermal response, so the loop is tuned on the fast response: gain k at
    t_gain = 10 s after a Ph set-point step (valve openings and W held), lag tau1 = inner tau_c + v10 pc tau,
    SIMC with tau_c 4 s [ASUMSI], integral time 4 tau_c (slow integral)."""
    dyn = json.loads((V10 / 'results' / 'dynamics.json').read_text())['loops']
    for i, c in enumerate(P.LOOPS):
        em = EM(dict(cal, x0=x))
        y0 = em.y_true[c + '.Pl']
        u = dict(cal['u0']); u['Ph.' + c] += dPh
        for _ in range(int(t_gain / em.dt)):
            em.step(u)
        k = (em.y_true[c + '.Pl'] - y0) / dPh
        t = cal['pc_tuning'][c]
        tau1 = t['tauc'] + dyn['pc%d' % (i + 1)]['tau']
        t.update(k_fast=k, t_gain=t_gain, k_Pl_Ph_v10=dyn['pc%d' % (i + 1)]['k'], tau1=tau1, tauco=tauco,
                 Kco=tau1 / (k * tauco), Tio=4 * tauco)


def EM(c):
    return P.Emulator(calib=c, config={'pc_cv': 'Ph', 'split_tic': False})


def targets(base):
    T = base['Tng_K']
    return np.array([T[1], T[1], T[2], T[2], T[3], T[4]])


def hot_out(em):
    return em.x['Th'][:, em.n].copy()


def calibrate(verbose=True, ncell=None):
    t0 = time.time()
    base = json.loads((HERE / 'data' / 'v10_cases.json').read_text())['base']
    dyn = json.loads((V10 / 'results' / 'dynamics.json').read_text())
    meta = json.loads((HERE / 'data' / 'tables_fit.json').read_text())
    UA = {e: float(base['UA'][e]) for e in P.EX}
    cal = build_cal(base, dyn, meta, UA)
    cal['ncell'] = int(ncell or P.NCELL)
    cal['x0'] = initial_state(base, cal)
    em = EM(cal)
    x, info = P.steady_state(em, cal['u0'], cal['d0'], x0=cal['x0'])
    # field pressure loops: tuning from the open-loop state, then every steady state with the loops closed
    em = EM(dict(cal, x0=x))
    cal['pc_tuning'] = pc_tuning(em, cal)
    em = EM(dict(cal, x0=x))
    x, info = P.steady_state(em, cal['u0'], cal['d0'], x0=x)
    if verbose: print('ss0', info['residual'], info['iterations'], hot_out_from(x) - targets(base), flush=True)
    tg = targets(base)
    ua = np.array([UA[e] for e in P.EX])
    for it in range(8):
        r = hot_out_from(x) - tg
        if verbose: print('cal it', it, np.round(r, 4), np.round(ua, 4), flush=True)
        if np.max(np.abs(r)) < 1e-3: break
        J = np.zeros((6, 6))
        for j in range(6):
            ua2 = ua.copy(); ua2[j] *= 1.01
            em2 = EM(dict(cal, UA=dict(zip(P.EX, ua2)), x0=x))
            x2, _ = P.steady_state(em2, cal['u0'], cal['d0'], x0=x)
            J[:, j] = (hot_out_from(x2) - tg - r) / (0.01 * ua[j])
        step = np.linalg.solve(J, -r)
        ua = ua + np.clip(step, -0.3 * ua, 0.3 * ua)
        em = EM(dict(cal, UA=dict(zip(P.EX, ua)), x0=x))
        x, info = P.steady_state(em, cal['u0'], cal['d0'], x0=x)
    cal['UA'] = dict(zip(P.EX, map(float, ua)))
    cal['x0'] = x
    pc_outer(cal, x)
    em = EM(cal)
    cal['x0'] = {k: (v.tolist() if isinstance(v, np.ndarray) else v) for k, v in em.x.items()}
    for i, c in enumerate(P.LOOPS):                 # Pl set points of the field loops: the calibrated state
        cal['u0']['sp.pc%d' % (i + 1)] = em.y_true[c + '.Pl']
    cal['calibration'] = dict(residual=info['residual'], hot_out_error_K=(hot_out_from(x) - tg).tolist(),
                              UA_ratio_to_v10={e: cal['UA'][e] / base['UA'][e] for e in P.EX}, run_s=time.time() - t0)
    (HERE / 'data' / 'calibration.json').write_text(json.dumps(cal, indent=1, default=float) + '\n')
    if verbose: print('done', time.time() - t0, cal['calibration'], flush=True)
    return cal


def hot_out_from(x):
    return np.array(x['Th'])[:, -1].copy()


if __name__ == '__main__':
    calibrate(ncell=int(sys.argv[1]) if len(sys.argv) > 1 else None)
