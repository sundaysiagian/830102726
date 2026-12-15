"""Step 12, regulatory layer: steady-state gains from the five compressor pressures (the degrees of freedom
left once every bundle outlet temperature is held by its refrigerant flow valve) to the five controlled
variables of the chosen structure, relative gain array, and SIMC against Ziegler-Nichols tuning.
Gains: central differences at fixed areas, all six bundle outlet temperatures at their targets (the six
area equations solved for the six flows), constraints not imposed. Dynamics: first order plus dead time
with assumed time constants (v0.8 values for thermal loops)."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from core9 import *
from tuning import tune, simulate

MV = ['pA', 'pB', 'pL', 'pS', 'Pm']                     # u[6..10], bar a
CV = ['SH ANG', 'SH BNG', 'SH BMR', 'dT S', 'Pm']         # K, K, K, K, bar
DYN = {'SH ANG': (120., 15.), 'SH BNG': (120., 15.), 'SH BMR': (120., 15.), 'dT S': (120., 15.), 'Pm': (20., 2.)}


def outputs(m, r):
    u = np.array(r['u']); f = u[:6]; p = u[6:]
    left, B, hp = m.pars[:3]
    h = hp + (left + B @ f) / f
    sh = {k: Th(fluids[levels[i]], p[levels[i]], h[i]) - sat(levels[i], p[levels[i]]) for i, k in enumerate(tags)}
    G = np.asarray(r['margins'])
    ap = {k: G[10 + i] + 2. for i, k in enumerate(tags)}
    y = {'SH ANG': sh['ANG'], 'SH BNG': sh['BNG'], 'SH BMR': sh['BMR'], 'dT S': ap['S'], 'Pm': u[10],
         'SH AMR': sh['AMR'], 'SH L': sh['L'], 'SH S': sh['S'], 'dT L': ap['L'], 'R1': f[4] / m.f2, 'R2': f[5] / m.f2,
         'net_MW': r['net_MW']}
    return y


def main():
    ua, init, _, _ = design9()
    st = json.loads((OUT / 'study9.json').read_text()); u0 = np.array(st['nominal']['u'])
    m = Fixed9('nominal', ua=ua, init=u0, sh=SH9, des=DES9)
    hold0 = {6 + j: u0[6 + j] for j in range(5)}
    r0 = m.solve_cv(u0.copy(), hold=hold0, ineq=False)
    assert r0['ok'], r0['msg']
    y0 = outputs(m, r0)
    d = {'pA': .01, 'pB': .005, 'pL': .005, 'pS': .005, 'Pm': .1}
    K = np.zeros((len(CV), len(MV))); extra = {}
    for jm, name in enumerate(MV):
        ys = []
        for sgn in (1, -1):
            hold = dict(hold0); hold[6 + jm] = u0[6 + jm] + sgn * d[name]
            r = m.solve_cv(np.array(r0['u']), hold=hold, ineq=False)
            assert r['ok'], (name, sgn, r['msg'])
            ys.append(outputs(m, r))
        g = {k: (ys[0][k] - ys[1][k]) / (2 * d[name]) for k in y0}
        K[:, jm] = [g[c] for c in CV]
        extra[name] = g
    rga = K * np.linalg.inv(K).T
    # pairing: largest positive RGA element per row, one MV per CV (exhaustive over permutations)
    import itertools
    best = max(itertools.permutations(range(5)), key=lambda pm: sum(rga[i, pm[i]] if rga[i, pm[i]] > 0 else -10 for i in range(5)))
    pairs = {CV[i]: MV[best[i]] for i in range(5)}
    tuning = {}
    for i, c in enumerate(CV):
        j = best[i]; g = K[i, j]; tau, theta = DYN[c]
        t = tune(abs(g), tau, theta)
        sim = {k: simulate(abs(g), tau, theta, 1., .01, k) for k in ('SIMC', 'ZN')}
        tuning[c] = dict(MV=MV[j], gain=g, gain_unit=('K/bar' if c != 'Pm' else 'bar/bar'), tau_s=tau, dead_time_s=theta,
                         SIMC=dict(Kc=float(np.sign(g) * t['SIMC'][0]), Ti_s=t['SIMC'][1], overshoot_pct=sim['SIMC']['overshoot_percent'],
                                   IAE_norm_s=sim['SIMC']['IAE_normalized_s']),
                         ZN=dict(Kc=float(np.sign(g) * t['ZN'][0]), Ti_s=t['ZN'][1], overshoot_pct=sim['ZN']['overshoot_percent'],
                                 IAE_norm_s=sim['ZN']['IAE_normalized_s']))
    out = dict(nominal_outputs=y0, MV=MV, CV=CV, gain_matrix=K, RGA=rga, pairing=pairs, tuning=tuning, all_gains=extra,
               steps=d, note='gains at fixed areas with every bundle outlet temperature held by its refrigerant flow; '
                             'time constants and dead times are assumptions (v0.8 thermal values; pressure loop 20 s / 2 s)')
    save('pairing9', out)
    np.set_printoptions(precision=3, suppress=True)
    print('K\n', K); print('RGA\n', rga); print(pairs)
    for c, t in tuning.items():
        print(c, t['MV'], '%.4g' % t['gain'], 'SIMC', t['SIMC'], 'ZN', t['ZN'])


if __name__ == '__main__':
    with threadpool_limits(limits=1):
        main()
