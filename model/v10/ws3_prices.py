"""WS3 step 4: interface prices and the separability test.

Price of interface y in subsystem k (USD/h per unit): dJ*/de where subsystem k sees y + e and the other users of
y see y, everything else re-optimised (the coupled problem with copies, ws3_core.Decomp.central, offset e on the
copy constraint y_k - ybar = e). Two values: the KKT multiplier of y_k - ybar = 0 and the central finite
difference (J(+e) - J(-e)) / 2e. The plant price of y (all users together) is the sum over its users; it equals
the multiplier of the bound on y (nonzero only where y is at a bound: sr.Ph <= 60 bar), checked by a finite
difference of the plant optimum with y held at y* +- e.

Separability test (4 Dec rule): for a pair of subsystems (A, B), the variables that B sets and that enter A's
problem (incidence of the v10 equations). Costs add without coordination only where B's variables do not enter
A; where they do, the pair is merged or coordinated through the interface prices.
Run: cd model/v10 && OMP_NUM_THREADS=1 python3 -I ws3_run.py prices [case ...]
"""
import sys, time, functools
import numpy as np
from ws3_core import Decomp, SUBS, Y, UNIT, save3, load3
from ws3_run import case_model, ybar_of, plant_held, CASES
print = functools.partial(print, flush=True)

STEP = {'Tng2': 0.01, 'Tng3': 0.01, 'F.lr': 0.5, 'F.sr': 0.5, 'lr.Ph': 0.005, 'sr.Ph': 0.005}
# which subsystem sets each interface variable (its compressor, valve or exchanger outlet)
SETBY = {'Tng2': 'PR', 'Tng3': 'LR', 'F.lr': 'LR', 'F.sr': 'SR', 'lr.Ph': 'LR', 'sr.Ph': 'SR'}
MEANING = {'Tng2': 'NG temperature leaving the PR exchangers (LR and SR refrigerants leave at the same T)',
           'Tng3': 'NG temperature leaving the LR exchanger (SR refrigerant leaves at the same T)',
           'F.lr': 'LR refrigerant flow (precooled in the PR exchangers; ratio control FF-1)',
           'F.sr': 'SR refrigerant flow (precooled in the PR and LR exchangers; ratio control FF-2)',
           'lr.Ph': 'LR discharge pressure (LR high-pressure stream through the PR exchangers)',
           'sr.Ph': 'SR discharge pressure (SR high-pressure stream through the PR and LR exchangers)'}


def separability(D):
    pairs = {}
    for a in SUBS:
        for b in SUBS:
            if a == b: continue
            ent = [y for y in D.Yk[a] if SETBY[y] == b]
            pairs[f'{b} -> {a}'] = ent
    verdict = {}
    for a, b in (('PR', 'LR'), ('LR', 'SR'), ('PR', 'SR')):
        ab, ba = pairs[f'{a} -> {b}'], pairs[f'{b} -> {a}']
        verdict[f'{a}-{b}'] = dict(a_vars_in_b=ab, b_vars_in_a=ba,
                                   kind='two-way: not separable, merged or price-coordinated' if ab and ba else
                                   ('one-way: separable with a downstream price' if ab or ba else 'separable'))
    return pairs, verdict


def run_case(name):
    t0 = time.time()
    m, r, p = case_model(name)
    D = Decomp(m)
    z = D.P.n.sol.copy()
    ys = ybar_of(D, z)
    zc, oc = D.central(z)
    rows = []
    for s in SUBS:
        for y in D.Yk[s]:
            e = STEP[y]
            Jp = D.central(zc, offset={(s, y): e})[1]
            Jm = D.central(zc, offset={(s, y): -e})[1]
            fd = (Jp['J'] - Jm['J']) / (2 * e) if Jp['ok'] and Jm['ok'] else None
            rows.append(dict(interface=y, unit=UNIT[y], set_by=SETBY[y], used_in=s, price_multiplier=oc['prices'][f'{s}:{y}'],
                             price_fd=fd, fd_step=e, fd_status=[Jp['status'], Jm['status']]))
            print(f"  {name} {y:6s} in {s}: mult {oc['prices'][f'{s}:{y}']:10.4f}  fd {fd if fd is None else round(fd, 4)}")
    plant = {}
    for y in Y:
        e = STEP[y]
        Jp = plant_held(D, z, {y: ys[y] + e}, [y])[1]
        Jm = plant_held(D, z, {y: ys[y] - e}, [y])[1]
        tot = sum(rw['price_multiplier'] for rw in rows if rw['interface'] == y)
        fd = (Jp['J'] - Jm['J']) / (2 * e) if Jp['ok'] and Jm['ok'] else None
        one = (Jp['J'] - r['J']) / e if Jp['ok'] else None      # one-sided (+e) for an interface at a bound
        onem = (r['J'] - Jm['J']) / e if Jm['ok'] else None
        plant[y] = dict(value=ys[y], sum_of_copy_prices=tot, fd_central=fd, fd_plus=one, fd_minus=onem,
                        status=[Jp['status'], Jm['status']])
        print(f"  {name} plant {y:6s}: sum {tot:9.4f} fd {fd} (+ {one}, - {onem})")
    pairs, verdict = separability(D)
    return dict(J_star=r['J'], J_central_copies=oc['J'], ybar=ys, copies=rows, plant=plant, pairs=pairs,
                verdict=verdict, meaning=MEANING, seconds=round(time.time() - t0, 1))


def run(cases=None):
    res = load3('prices') or {}
    for name in cases or list(CASES):
        if name in res: continue
        res[name] = run_case(name)
        res['_method'] = __doc__
        res['_command'] = 'cd model/v10 && OMP_NUM_THREADS=1 python3 -I ws3_run.py prices ' + name
        save3('prices', res)
    return res
