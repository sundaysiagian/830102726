"""Point 12, fair comparison: every CV candidate gets its own back-off (setpoint chosen so that no run violates a
constraint), then mean and worst loss are compared. Also: IPOPT multistart and the multiplier of C1 at nominal."""
import numpy as np, casadi as ca
import steps9_12 as S
K = 273.15
n = S.NOM
D = [(t + K, ti + K, 1000 * f) for t in (4, 5, 6, 8) for ti in (35, 40, 45) for f in (0.9, 1.0, 1.1)]
Jopt = {d: S.ipopt(*d)['J'] for d in D}

# multistart at nominal (point 10/11): does IPOPT always reach the same optimum?
for m0 in (22, 30, 40, 55, 70):
    o = S.ipopt(n['Tsi'], n['Tin'], n['F'], m0=m0)
    print(f'multistart m0 = {m0:4.0f} kg/s -> m* = {o["m"]:.4f}, J* = {o["J"]:.4f} kW, ok = {o["ok"]}')

# multiplier of C1 by finite difference of the optimum w.r.t. the 15 C limit (shadow price, kW per K)
base = S.ipopt(n['Tsi'], n['Tin'], n['F'])['J']
S.TSO_MAX += 0.1; up = S.ipopt(n['Tsi'], n['Tin'], n['F'])['J']; S.TSO_MAX -= 0.1
print(f'shadow price of C1: dJ*/dTso_max = {(up-base)/0.1:.3f} kW/K')

CV = {'Tso': (lambda m, To, Ts, d: Ts, 0.5, -1),          # (measurement, noise, back-off direction)
      'dTsw': (lambda m, To, Ts, d: Ts - d[0], 0.7, -1),
      'Tout': (lambda m, To, Ts, d: To, 0.5, -1),
      'dThot': (lambda m, To, Ts, d: d[1] - Ts, 0.7, +1),
      'dTcold': (lambda m, To, Ts, d: To - d[0], 0.7, -1),
      'm': (lambda m, To, Ts, d: m, 0.02, +1),
      'm/F': (lambda m, To, Ts, d: m / d[2], 0.02, +1)}
REL = {'m', 'm/F'}
on = S.ipopt(n['Tsi'], n['Tin'], n['F'])

def evaluate(name, sp):
    f, nz, _ = CV[name]
    L, v = [], 0
    for d in D:
        for s in (+1, -1):
            tgt = sp * (1 + s * nz) if name in REL else sp + s * nz
            g = lambda mm: f(mm, *S.solve(mm, *d)[:2], d) - tgt
            lo, hi = 5.0, 300.0
            glo = g(lo)
            if glo * g(hi) > 0: v += 1; continue
            for _ in range(40):
                mid = 0.5 * (lo + hi); gm = g(mid)
                if gm * glo > 0: lo, glo = mid, gm
                else: hi = mid
            mm = 0.5 * (lo + hi); To, Ts, Q = S.solve(mm, *d)
            if not S.feasible(mm, To, Ts, 1e-3): v += 1; continue
            L.append(S.J(mm, To) - Jopt[d])
    return (np.mean(L), np.max(L), v) if L else (np.nan, np.nan, v)

print('\nCV        nominal-opt value  setpoint (with back-off)  mean loss  worst loss  violations')
for name, (f, nz, sign) in CV.items():
    c0 = f(on['m'], on['Tout'], on['Tso'], (n['Tsi'], n['Tin'], n['F']))
    step = (0.02 * c0) if name in REL else 0.25
    best = None
    for k in range(0, 41):
        sp = c0 + sign * k * step
        r = evaluate(name, sp)
        if r[2] == 0:
            best = (sp, r); break
    if best is None:
        print(f'{name:8s} {c0:10.3f}   no feasible setpoint found'); continue
    sp, r = best
    show = lambda x: f'{x-K:.2f} C' if name in ('Tso', 'Tout') else (f'{x:.3f}' if name in REL else f'{x:.2f} K')
    print(f'{name:8s} {show(c0):>14s}   {show(sp):>14s}          {r[0]:7.3f}   {r[1]:7.3f}     {r[2]}')
