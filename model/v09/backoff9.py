"""Step 12, back-off: the best constant-setpoint pairs of soc9.json lose feasibility in one disturbance case
when the measurement error pushes the warm-end approach upward. Here the approach setpoint is moved
towards its 2 K floor (back-off = measurement error) and the loss is recomputed for every case, with the
free optima of soc9.json as reference. Errors as in soc9: pressure +-0.02 bar, temperature +-0.5 K."""
import sys, pathlib, time, itertools, os
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from core9 import *
from soc9 import disturbances

PAIRS = [(a, b) for a, b in [("L approach K", "dT L"), ("S approach K", "dT S")] if b in (sys.argv[2:] or ["dT L", "dT S"])]
DTN = float(os.environ.get('DT_NOISE', '0.5'))
SETPOINTS = [None if v == "nominal" else float(v) for v in (sys.argv[1].split(",") if len(sys.argv) > 1 else ["nominal", "2.55", "2.5"])]


def main():
    t0 = time.time()
    ua, init, _, _ = design9()
    st = json.loads((OUT / 'study9.json').read_text()); u0 = np.array(st['nominal']['u'])
    soc = json.loads((OUT / 'soc9.json').read_text())
    m0 = Fixed9('nominal', ua=ua, init=u0, sh=SH9, des=DES9); lab = m0.labels
    G0 = m0.solve_cv(u0.copy())['margins']
    out = {}
    models = {d: Fixed9(d, kw=kw, ua=ua, init=u0, sh=SH9, des=DES9) for d, kw in disturbances().items()}
    for gname, short in PAIRS:
        k = lab.index(gname)
        for sp in SETPOINTS:
            val = G0[k] if sp is None else sp - 2.
            key = f"Pm + {short} at {val + 2:.3f} K, error {DTN:.1f} K"
            rows = {}
            for d, m in models.items():
                c = soc['cases'][d]; Jd = c['free_MW']; ud = np.array(c['u'])
                r = m.robust(ud.copy(), {10: u0[10]}, {k: val})
                ok = accept(r)
                if ok:
                    try:
                        ok = replay9(m, r)['accepted']
                    except Exception:
                        ok = False
                worst, fails = (r['net_MW'] - Jd) if ok else None, []
                if ok:
                    for sa, sb in itertools.product((-1, 1), repeat=2):
                        rn = m.robust(np.array(r['u']), {10: u0[10] + .02 * sa}, {k: val + DTN * sb})
                        if accept(rn) and min(rn['margins']) > -1e-6:
                            worst = max(worst, rn['net_MW'] - Jd)
                        else:
                            fails.append([sa, sb]); worst = np.inf
                rows[d] = dict(feasible=bool(ok), loss_kW=1000 * (r['net_MW'] - Jd) if ok else None,
                               loss_with_noise_kW=1000 * worst if (worst is not None and np.isfinite(worst)) else None, noise_infeasible=fails)
            n_ok = sum(v['loss_with_noise_kW'] is not None for v in rows.values())
            wl = max((v['loss_with_noise_kW'] for v in rows.values() if v['loss_with_noise_kW'] is not None), default=None)
            out[key] = dict(setpoint_K=val + 2., error_K=DTN, nominal_K=G0[k] + 2., cases=rows, n_feasible_noise=n_ok, n=len(rows), worst_loss_kW=wl)
            print(key, f'{n_ok}/{len(rows)}', None if wl is None else round(wl, 1), {d: (None if v['loss_with_noise_kW'] is None else round(v['loss_with_noise_kW'], 1)) for d, v in rows.items()},
                  '%.0fs' % (time.time() - t0), flush=True)
    old = json.loads((OUT / 'backoff9.json').read_text()) if (OUT / 'backoff9.json').exists() else {}
    old.update(out)
    save('backoff9', old)


if __name__ == '__main__':
    with threadpool_limits(limits=1):
        main()
