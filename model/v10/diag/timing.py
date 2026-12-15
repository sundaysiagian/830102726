import sys, time, os
sys.path.insert(0, '/home/claude/830102726/model/v10')
os.environ['SOC_LEVEL'] = 'benchmark'
from soc_robust import *
P = Program(resume())
d = [0, 0, 0, 0]
xref, ok, lam = solve_full(P, d)
t0 = time.perf_counter(); z, o = P.solve(d); t1 = time.perf_counter()
print('IPOPT solve from optimum s', round(t1 - t0, 3), 'vars', P.nn, 'rows', len(P.names))
L = LocalR(P, xref, d); H = design_h(L)
ts = []
for k in range(10):
    dd = [0.01 * FN * (k % 3 - 1), 0.3 * (k % 2), 0, 0]
    a = time.perf_counter(); z, rows = L.simulate_r(H, dd, noise=0 * L.noise_used); b = time.perf_counter()
    ts.append(b - a)
print('Newton closed-loop solves s', [round(t, 3) for t in ts], 'mean', round(sum(ts) / len(ts), 3), 'max', round(max(ts), 3))
FNOM = P.m.val(P.m.feed)
print('feed nominal mol/s', FNOM)
