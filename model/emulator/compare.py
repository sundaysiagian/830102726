"""Steady-state check of the emulator against the v10 case set (acceptance 1, specs S37/S38, register R2).

For every v10 steady state in data/v10_cases.json (base = mode I, fixed-MV 'simulator' cases) and data/v10_opt.json
(re-optimised cases) the emulator gets the same inputs: shaft powers W, valve flows F (valve_mode 'flow', so the
valve opening is the v10 flow), discharge pressures Ph (set points of the field loops pc1-pc3) and the disturbances
(Tsea = Tsw - 6 K, feed, Tin, N2 shift). The emulator steady state is found by a pseudo-transient run followed by
Newton (emu.steady_state). Reported: output errors, and for the re-optimised cases the J error when the emulator
meets the same T_LNG with W_SR1 (the T_LNG loop handle), which is the cost error the bench would see (S37).

    python3 -I model/emulator/compare.py            -> results/compare.json
"""
import json
import sys
import time
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import emu as E  # noqa: E402

KEYS = ['T_LNG', 'Tng1', 'Tng2', 'Tng3', 'sh1', 'sh2', 'sh3', 'sh4', 'pr.Pm', 'pr.Pl', 'lr.Pl', 'sr.Pm', 'sr.Pl',
        'PR.Tmix', 'LR.T2', 'SR1.T2', 'PR1.T2', 'PR2.T2', 'SR2.T2', 'motor.pr', 'motor.lr', 'motor.sr']


def v10_outputs(c):
    T = c['Tng_K']; P = c['P']; sh = c['superheat']; T2 = c['T2']
    y = {'T_LNG': T[4] - 273.15, 'Tng1': T[1] - 273.15, 'Tng2': T[2] - 273.15, 'Tng3': T[3] - 273.15,
         'sh1': sh['pr1'], 'sh2': sh['pr2'], 'sh3': sh['lr'], 'sh4': sh['sr'],
         'pr.Pm': P['pr']['Pm'], 'pr.Pl': P['pr']['Pl'], 'lr.Pl': P['lr']['Pl'], 'sr.Pm': P['sr']['Pm'],
         'sr.Pl': P['sr']['Pl'], 'PR.Tmix': c['Tmix'], 'LR.T2': T2['LR'], 'SR1.T2': T2['SR1'], 'PR1.T2': T2['PR1'],
         'PR2.T2': T2['PR2'], 'SR2.T2': T2['SR2']}
    W = c['W']
    y['motor.pr'] = (W['PR1'] + W['PR2']) / E.MOTOR; y['motor.lr'] = W['LR'] / E.MOTOR
    y['motor.sr'] = (W['SR1'] + W['SR2']) / E.MOTOR
    return y


def inputs(c, cal, zbase):
    W, F, P, d = c['W'], c['F'], c['P'], c['d']
    u = {'W.' + k: W[k] for k in E.COMPS}
    u.update({'v.' + k: 50.0 * F[k] / cal['Fnom'][k] for k in E.VALVES})
    u.update({'Ph.pr': P['pr']['Ph'], 'Ph.lr': P['lr']['Ph'], 'Ph.sr': P['sr']['Ph']})
    u.update({'ff.' + k: 0.0 for k in E.FF})
    dd = {'Tsea': d['Tsw'] - 6.0, 'feed': d['feed'] / cal['Fng0'], 'Tfeed': d['Tin'],
          'N2shift': c['z_ng'][0] - zbase[0]}
    return u, dd


def settle(em, u, d, x0, t_ramp=300.0, t_hold=900.0):
    """Pseudo-transient: ramp from the state x0 (inputs u0, d0) to (u, d), hold, then Newton."""
    em.reset(state=x0)
    u0, d0 = dict(em.u), dict(em.d)
    nr = int(t_ramp / em.dt); nh = int(t_hold / em.dt)
    for i in range(nr + nh):
        a = min(1.0, (i + 1) / nr)
        em.step({k: u0[k] + a * (u[k] - u0[k]) for k in u}, {k: d0[k] + a * (d[k] - d0[k]) for k in d})
    x, info = E.steady_state(em, u, d, x0=em.x, tol=1e-6, maxit=25)
    em.reset(state=x, u=u, d=d)
    return x, info


def match_tlng(em, u, d, x, target, gain=-0.370):
    """Move W_SR1 until the emulator T_LNG equals the target (secant, start slope = tc1 gain, K/MW)."""
    u = dict(u); w0 = u['W.SR1']; t0 = em.y_true['T_LNG']; g = gain
    hist = [(w0, t0)]
    for _ in range(6):
        if abs(t0 - target) < 2e-3:
            break
        w1 = w0 + (target - t0) / g
        u['W.SR1'] = w1
        x, info = E.steady_state(em, u, d, x0=x, tol=1e-6, maxit=25)
        em.reset(state=x, u=u, d=d)
        t1 = em.y_true['T_LNG']
        hist.append((w1, t1))
        if abs(w1 - w0) > 1e-9:
            g = (t1 - t0) / (w1 - w0)
        w0, t0 = w1, t1
    return u, x, hist


def run():
    t_start = time.time()
    cal = json.loads((E.DATA / 'calibration.json').read_text())
    sim = json.loads((E.DATA / 'v10_cases.json').read_text())
    opt = json.loads((E.DATA / 'v10_opt.json').read_text())
    zb = sim['base']['z_ng']
    em = E.Emulator(dt=1.0, h=0.05, calib=cal, config={'valve_mode': 'flow', 'pc_cv': 'Ph', 'delays': False})
    x0 = cal['x0']
    cases = [('base', 'mode I', sim['base'])]
    cases += [(c['tag'], 'fixed MV', c) for c in sim['cases'] if c['ok']]
    cases += [(c['tag'], 'optimum', c) for c in opt['cases'] if c['ok']]
    geo = json.loads((E.DATA / 'v10_geo.json').read_text())
    cases += [(c['tag'], 'optimum, fixed geometry', c) for c in geo['cases'] if c['ok'] and c['kind'] == 'optimum']
    out = []
    for tag, kind, c in cases:
        t0 = time.time()
        u, d = inputs(c, cal, zb)
        x, info = settle(em, u, d, x0)
        y = em.y_true; yv = v10_outputs(c)
        err = {k: y[k] - yv[k] for k in KEYS}
        rec = dict(tag=tag, kind=kind, v10_valid=c.get('valid', True), d=d, residual=info['residual'],
                   err=err, y=dict((k, y[k]) for k in KEYS), v10=yv, J_v10=c['J'])
        if kind != 'fixed MV':
            uu, xx, hist = match_tlng(em, u, d, x, yv['T_LNG'])
            J = E.costs(sum(uu['W.' + k] for k in E.COMPS))
            rec.update(J_emu_matched=J, dJ=J - c['J'], dJ_rel=(J - c['J']) / c['J'], dW_SR1=uu['W.SR1'] - u['W.SR1'],
                       match_hist=hist, err_matched={k: em.y_true[k] - yv[k] for k in KEYS})
        rec['s'] = time.time() - t0
        out.append(rec)
        print(tag, kind, 'res %.1e' % info['residual'], ' '.join('%s %+.3f' % (k, err[k]) for k in KEYS[:13]),
              ('dJ %+.2f' % rec['dJ']) if 'dJ' in rec else '', '%.0fs' % rec['s'], flush=True)
    # summary: max abs error per signal over the case set
    summ = {}
    for kind in ('mode I', 'fixed MV', 'optimum', 'optimum, fixed geometry'):
        rs = [r for r in out if r['kind'] == kind]
        if not rs:
            continue
        s = dict(n=len(rs), max_abs_err={k: max(abs(r['err'][k]) for r in rs) for k in KEYS})
        if 'dJ' in rs[0]:
            s.update(max_abs_dJ=max(abs(r['dJ']) for r in rs), max_rel_dJ=max(abs(r['dJ_rel']) for r in rs),
                     rms_dJ=float(np.sqrt(np.mean([r['dJ'] ** 2 for r in rs]))))
        summ[kind] = s
    res = dict(method=__doc__.strip().splitlines()[0], cases=out, summary=summ, run_s=time.time() - t_start, ncell=em.n)
    (HERE / 'results').mkdir(exist_ok=True)
    (HERE / 'results' / 'compare.json').write_text(json.dumps(res, indent=1))
    for kind, s in summ.items():
        print(kind, s['n'], {k: round(v, 3) for k, v in s['max_abs_err'].items()}, s.get('max_abs_dJ'), s.get('max_rel_dJ'))


if __name__ == '__main__':
    run()
