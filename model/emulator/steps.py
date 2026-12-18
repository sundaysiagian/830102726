"""Steady gains and step responses of the emulator against v10 (acceptance 2).

1. Gain matrix G (12 outputs x 12 MVs, the v10 rga.json order) from emulator steady states with the valves as flow
   inputs (valve_mode 'flow', the v10 MV) and Ph held by the inventory loop (pc_cv 'Ph'), central differences.
2. Step responses of the paired loops (sh1-sh4 <- F, tc1 <- W_SR1, pc1-pc3: Pl <- Ph) from mode I, measured with
   the transport delays, fitted with a first-order-plus-delay model y = k (1 - exp(-(t - theta)/tau)) by least
   squares on t <= 6 tau (tau from the 63 % point as start).

    python3 -I model/emulator/steps.py          -> results/steps.json
"""
import json
import sys
import time
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import emu as E  # noqa: E402

V10 = HERE.parent / 'v10' / 'results'
UKEYS = ['W.PR1', 'W.PR2', 'W.LR', 'W.SR1', 'W.SR2', 'v.pr1', 'v.pr2', 'v.lr', 'v.sr', 'Ph.pr', 'Ph.lr', 'Ph.sr']
YKEYS = ['sh1', 'sh2', 'sh3', 'sh4', 'T_LNG', 'pr.Pl', 'lr.Pl', 'sr.Pl', 'Tng1', 'Tng2', 'Tng3', 'sr.Pm']
YV10 = ['sh1', 'sh2', 'sh3', 'sh4', 'tc1', 'pc1', 'pc2', 'pc3', 'so1', 'so2', 'so3', 'so4']


def scale_u(cal, k):
    """v10 MV units: W in W, F in mol/s, Ph in bar. Emulator: W in MW, valve in % (flow mode: 50 % = Fnom)."""
    if k.startswith('W.'):
        return 1e-6                                   # emulator MW per v10 W
    if k.startswith('v.'):
        return 50.0 / cal['Fnom'][k[2:]]              # % per mol/s
    return 1.0


def gains(cal):
    em = E.Emulator(dt=1.0, calib=cal, config={'valve_mode': 'flow', 'pc_cv': 'Ph', 'delays': False})
    x0, u0, d0 = em.x, dict(em.u), dict(em.d)
    steps = {'W': 0.2, 'v': 0.5, 'P': 0.2}               # MW, %, bar
    G = np.zeros((12, 12))
    for j, k in enumerate(UKEYS):
        du = steps[k[0]]
        ys = []
        for s in (+1, -1):
            u = dict(u0); u[k] += s * du
            x, info = E.steady_state(em, u, d0, x0=x0, tol=1e-8)
            em.reset(state=x, u=u, d=d0)
            ys.append(np.array([em.y_true[y] for y in YKEYS]))
        G[:, j] = (ys[0] - ys[1]) / (2 * du) * scale_u(cal, k)
    return G


def fopdt_fit(t, y, k0):
    """Least-squares FOPDT on a step response (y relative to the start, per unit step)."""
    yf = y[-1] if abs(y[-1]) > 1e-12 else k0
    i63 = np.argmax(np.abs(y) >= 0.632 * abs(yf)) if np.any(np.abs(y) >= 0.632 * abs(yf)) else len(y) - 1
    best = None
    for th in np.linspace(0, max(t[i63] * 0.5, 0.2), 26):
        for ta in np.geomspace(max(t[i63] - th, 0.05) * 0.4, max(t[i63] - th, 0.05) * 2.5, 41):
            m = np.where(t > th, 1 - np.exp(-(t - th) / ta), 0.0)
            k = float(m @ y / max(m @ m, 1e-12))
            e = float(np.sum((y - k * m) ** 2))
            if best is None or e < best[0]:
                best = (e, k, ta, th)
    e, k, ta, th = best
    tx = {}
    for q in (0.1, 0.5, 0.632, 0.9):
        hit = np.abs(y) >= q * abs(yf)
        tx['t%d' % round(q * 100)] = float(t[np.argmax(hit)]) if hit.any() else None
    return dict(k=k, tau=ta, theta=th, rms=float(np.sqrt(e / len(y))), rms_rel=float(np.sqrt(e / len(y)) / abs(yf)),
                y_end=float(y[-1]), **tx)


def step_tests(cal):
    dyn = json.loads((V10 / 'dynamics.json').read_text())['loops']
    tests = [('sh1', 'v.pr1', 1.0, 'sh1'), ('sh2', 'v.pr2', 1.0, 'sh2'), ('sh3', 'v.lr', 1.0, 'sh3'),
             ('sh4', 'v.sr', 1.0, 'sh4'), ('tc1', 'W.SR1', 0.5, 'T_LNG'), ('pc1', 'Ph.pr', 0.2, 'pr.Pl'),
             ('pc2', 'Ph.lr', 0.2, 'lr.Pl'), ('pc3', 'Ph.sr', 0.2, 'sr.Pl')]
    out = {}
    for loop, uk, du, yk in tests:
        tau_v = dyn[loop]['tau']
        T = max(8 * tau_v, 40.0)
        dt = 0.1 if tau_v < 30 else 0.5
        em = E.Emulator(dt=dt, calib=cal, config={'valve_mode': 'flow', 'pc_cv': 'Ph', 'delays': True})
        y0 = em.step()[yk]
        u = dict(em.u); u[uk] += du
        ts, ys = [], []
        for i in range(int(T / dt)):
            y = em.step(u)
            ts.append((i + 1) * dt); ys.append(y[yk] - y0)
        t = np.array(ts); y = np.array(ys) / (du / scale_u(cal, uk))
        f = fopdt_fit(t, y, dyn[loop]['k'])
        v = dyn[loop]
        k_v10 = v['k'] * (1e-6 if loop == 'tc1' else 1.0)        # dynamics.json tc1 gain is K/MW
        f.update(k_v10=k_v10, tau_v10=v['tau'], theta_v10=v['theta'], dt=dt, step=du, u=uk, y=yk,
                 tau_ratio=f['tau'] / v['tau'], k_ratio=f['k'] / k_v10 if k_v10 else None,
                 trace=dict(t=t[::max(1, len(t) // 200)].tolist(), y=y[::max(1, len(t) // 200)].tolist()))
        out[loop] = f
        print(loop, 'k %.4g (v10 %.4g)  tau %.2f (v10 %.2f)  theta %.2f (v10 %.2f)  rms %.2f  t10 %s t63 %s t90 %s' %
              (f['k'], k_v10, f['tau'], v['tau'], f['theta'], v['theta'], f['rms_rel'], f['t10'], f['t63'], f['t90']),
              flush=True)
    return out


def run():
    t0 = time.time()
    cal = json.loads((E.DATA / 'calibration.json').read_text())
    rga = json.loads((V10 / 'rga.json').read_text())
    Gv = np.array(rga['G'])
    G = gains(cal)
    diag = {YV10[i]: dict(emu=G[i, j], v10=Gv[i, j], ratio=G[i, j] / Gv[i, j])
            for i, j in zip(range(8), [5, 6, 7, 8, 3, 9, 10, 11])}
    for k, v in diag.items():
        print('gain', k, '%.4g %.4g ratio %.3f' % (v['emu'], v['v10'], v['ratio']), flush=True)
    R = G * np.linalg.inv(G).T
    st = step_tests(cal)
    res = dict(method=__doc__.strip().splitlines()[0], u=UKEYS, y=YKEYS, G_emu=G.tolist(), G_v10=Gv.tolist(),
               paired=diag, RGA_emu_diag=[float(R[i, j]) for i, j in zip(range(8), [5, 6, 7, 8, 3, 9, 10, 11])],
               RGA_v10_diag=[float(np.array(rga['RGA'])[i, j]) for i, j in zip(range(8), [5, 6, 7, 8, 3, 9, 10, 11])],
               steps=st, run_s=time.time() - t0)
    (HERE / 'results').mkdir(exist_ok=True)
    (HERE / 'results' / 'steps.json').write_text(json.dumps(res, indent=1))


if __name__ == '__main__':
    run()
