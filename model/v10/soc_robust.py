"""Region-based self-optimising control with robust setpoints (step 12, plantwide).

soc_region.py showed that, inside each active-constraint region, the exact-local combination H keeps
the loss below 1 USD/h under the benchmark noise when the active constraints are held exactly. Two
things fail once measurement error is admitted on the active constraints as well:
1. the back-off on measured active constraints (superheat, Tng4, motor power) has a cost;
2. constraints that are close to active but not controlled (LR suction pressure, refrigerant-precooler
   area, SR motor) are crossed by the combined error.
Robust setpoints in the sense of Govatsmark & Skogestad (2005) remove (2): every crossed constraint is
tightened by the largest crossing seen over the cases of its region (plus 20 %), the region optimum is
recomputed with the tightened limits, H is designed again at that optimum, and the test is repeated
until no case crosses a true limit. The loss is always measured against the re-optimised plant with
the true limits and no error, so it contains the cost of the back-off. The cost of each back-off is
also predicted from the Lagrange multipliers of the region optimum (shadow prices).
Error levels: SOC_LEVEL=benchmark (Verheyleweghen & Jaeschke 2019) or instrument (vendor accuracies
listed in REPORT.md WP0d).
"""
import copy, os, sys, pathlib
for _k in ['MKL_NUM_THREADS', 'OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS']:
    os.environ[_k] = '1'
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from soc_region import *

ROWS_TIGHTEN_MAX = int(os.environ.get('SOC_TIGHTEN', '1'))   # 1: evaluate only, report the margins needed


def design_h(L):
    sig = L.sigma if LEVEL == 'benchmark' else np.array([v if v is not None else .008 * abs(y) for v, y in zip(VENDOR, L.y0)], float)
    L.noise_used = sig
    A = L.F @ L.F.T + np.diag(sig ** 2)
    Hn = np.linalg.solve(A, L.Gy).T
    return np.linalg.solve(Hn @ L.Gy, Hn)


def solve_full(P, d):
    l, h = P.bounds(d)
    a = P.nn
    sol = P.solver(x0=P.x0, lbx=l[:a], ubx=h[:a], lbg=l[a:], ubg=h[a:])
    z = col(sol['x'])
    ok = P.solver.stats()['return_status'] in ACCEPT and P.violation(z, d) < 1e-6
    lam = np.r_[col(sol['lam_x']), col(sol['lam_g'])] * 1000.   # objective units (USD/h) per unit of the row
    return z, ok, lam


def regime_row(name):
    """Validity rows of the fixed phase regime (guards and vapour fractions): crossing one means the
    phase boundary moved to another exchanger node, not that the plant crosses a limit. Such points are
    judged by the independent site replay (power within 1 kW, every exchanger approach >= 2 K)."""
    return name.endswith('.valid') or name.endswith('.vV')


def physical(name):
    """Rows that are operating limits of the plant and may carry a robust back-off."""
    return (name.endswith(('.Pl', '.Ph', '.Pm', '.motor', '.UA', '.dTN', '.superheat')) or name in ('Tng4', 'pr.cond')
            or '.dT' in name)


def check(P0, z, d):
    """Rows of the true problem that z crosses, with the amount, and the replay audit."""
    lo, hi = P0.bounds(d)
    v = col(P0.V(z))
    over = np.maximum(lo - v, v - hi)
    rows = {int(i): float(over[i]) for i in np.where(over > 1e-6)[0] if not regime_row(P0.names[i])}
    flags = {P0.names[i]: float(over[i]) for i in np.where(over > 1e-6)[0] if regime_row(P0.names[i])}
    a = P0.audit(z)
    old = P0.m.nlp.sol
    try:
        P0.m.nlp.sol = z
        det = [dict(block=b[0], model=b[1], site=b[2], beta=float(b[3]), T=float(b[4]), P=float(b[5])) for b in P0.m.phase_check()]
    finally:
        P0.m.nlp.sol = old
    det = det + [dict(block=k, crossed=v) for k, v in flags.items()]
    return rows, a, det


def main():
    P0 = Program(resume())
    soc = load('soc')
    cases = soc['cases']
    regions, members = {}, {}
    for n, c in enumerate(cases):
        o = c['optimum']
        key = tuple(sorted(o['active']))
        c['_key'] = key
        if o['ok']:
            regions.setdefault(key, n)
            members.setdefault(key, []).append(n)
    rng = np.random.default_rng(SIGNS_SEED)
    cn_all = {n: None for n in range(len(cases))}
    out_regions, out_cases = [], {}
    for key, rep in regions.items():
        d = cases[rep]['d']
        Pr = copy.copy(P0)
        Pr.lo, Pr.hi = P0.lo.copy(), P0.hi.copy()
        tight = {}
        hist = []
        for it in range(ROWS_TIGHTEN_MAX):
            xref_new, ok, lam_new = solve_full(Pr, d)
            if not ok:
                # the tightened region has no feasible optimum: keep the previous design and say so
                hist.append(dict(iteration=it, tightened={P0.names[i]: v for i, v in tight.items()}, infeasible=True))
                print('region', rep, 'it', it, 'tightened problem infeasible', flush=True)
                break
            xref, lam = xref_new, lam_new
            L = LocalR(Pr, xref, d)
            H = design_h(L)
            worst, res = {}, {}
            for n in members[key]:
                c = cases[n]
                if cn_all[n] is None or len(cn_all[n]) != len(L.idx):
                    cn_all[n] = np.random.default_rng(SIGNS_SEED + n).choice([-1., 1.], len(L.idx))
                noise = np.asarray(c['noise_sign']) * L.noise_used
                r = {}
                for tag, kw in [('noise', dict(noise=noise)),
                                ('back-off', dict(noise=0. * noise, backoff=True)),
                                ('both', dict(noise=noise, cnoise=cn_all[n], backoff=True))]:
                    z, ctrl = L.simulate_r(H, c['d'], **kw)
                    if z is None:
                        r[tag] = dict(status='Newton failed')
                        continue
                    rows, a, det = check(P0, z, c['d'])
                    loss = float(P0.J(z)) - c['optimum']['J']
                    bad = bool(rows) or a['minDT'] < FLOOR - .001 or abs(a['dW']) > .001
                    r[tag] = dict(status='rejected' if bad else 'compared', loss=loss, crossed={P0.names[i]: v for i, v in rows.items()},
                                  minDT=a['minDT'], dW=a['dW'], regime=det, controlled=ctrl)
                    if tag == 'both':
                        for i, v in rows.items():
                            worst[i] = max(worst.get(i, 0.), v)
                res[n] = r
            nfail = sum(res[n]['both']['status'] != 'compared' for n in res)
            hist.append(dict(iteration=it, tightened={P0.names[i]: v for i, v in tight.items()}, failed=nfail,
                             crossed={P0.names[i]: v for i, v in worst.items()}))
            print('region', rep, 'it', it, 'failed', nfail, {P0.names[i]: round(v, 4) for i, v in worst.items()}, flush=True)
            for n in res:
                print('   case', n, {t: (res[n][t]['status'], round(res[n][t].get('loss', float('nan')), 2), list(res[n][t].get('crossed', {})), len(res[n][t].get('regime', []))) for t in res[n]}, flush=True)
            L_last, H_last, res_last = L, H, res
            if not worst:
                break
            val = col(P0.V(xref))
            grew = False
            for i, v in worst.items():
                nm = P0.names[i]
                if not physical(nm):
                    continue
                l0, h0 = P0.lo[i], P0.hi[i]
                low = abs(val[i] - l0) < abs(h0 - val[i])
                # deviation seen = crossing + margin of the reference; keep 20 % more than that from the true limit
                dev = v + (val[i] - l0 if low else h0 - val[i])
                amt = max(tight.get(i, 0.), 1.2 * dev + 1e-4)
                if amt > tight.get(i, 0.) + 1e-9:
                    grew = True
                tight[i] = amt
                if low:
                    Pr.lo[i] = l0 + amt
                else:
                    Pr.hi[i] = h0 - amt
            if not grew:
                break
        L, H, res = L_last, H_last, res_last
        # shadow prices of the controlled constraints at the final region optimum
        prices = []
        for j, i in enumerate(L.idx):
            nm = P0.names[i]
            if Pr.lo[i] == Pr.hi[i]:
                continue
            e = measured(nm)
            err = None if e is None else (CERR['motor'] * abs(L.t0[j]) if e == 'motor' else e)
            prices.append(dict(name=nm, price=float(abs(lam[i])), error=err, predicted=None if err is None else float(abs(lam[i]) * err)))
        val = col(P0.V(xref))
        lo0, hi0 = P0.bounds(d)
        need = {}
        for n in res:
            r = res[n].get('both', {})
            for nm, v in r.get('crossed', {}).items():
                i = P0.names.index(nm)
                margin = float(min(val[i] - lo0[i], hi0[i] - val[i]))
                need[nm] = max(need.get(nm, dict(margin=margin, crossing=0.))['crossing'], v), margin
                need[nm] = dict(margin=margin, crossing=need[nm][0], required_margin=margin + need[nm][0])
        out_regions.append(dict(representative=rep, margins_needed=need, cases=members[key], active=L.active, free=L.free, independent=L.data['independent'],
                                eig=L.data['eig'].tolist(), H=H.tolist(), measurements=L.names, iterations=hist,
                                tightened={P0.names[i]: v for i, v in tight.items()}, shadow_prices=prices,
                                J_reference=float(P0.J(xref)), J_true_optimum=cases[rep]['optimum']['J']))
        for n, r in res.items():
            out_cases[n] = dict(case=n, d=cases[n]['d'], region=rep, policies=r)
        print('region', rep, 'prices', [(p['name'], round(p['price'], 1), p['predicted'] and round(p['predicted'], 1)) for p in prices], flush=True)
    rows = []
    for n, c in enumerate(cases):
        rows.append(out_cases.get(n, dict(case=n, d=c['d'], region=None,
                                          note='no valid reference optimum' if not c['optimum']['ok'] else 'no representative')))
    summ = {}
    for tag in ['noise', 'back-off', 'both']:
        u = [r['policies'][tag] for r in rows if 'policies' in r]
        vals = [p['loss'] for p in u if p.get('status') == 'compared']
        summ[tag] = dict(tested=len(u), compared=len(vals), failed=len(u) - len(vals),
                         mean=float(np.mean(vals)) if vals else None, maximum=float(max(vals)) if vals else None,
                         regime_flags=sum(bool(p.get('regime')) for p in u))
    save('soc_robust_' + LEVEL, dict(method=__doc__, level=LEVEL, constraint_errors=CERR, regions=out_regions, summary=summ, cases=rows))
    print(summ, flush=True)


if __name__ == '__main__':
    main()
