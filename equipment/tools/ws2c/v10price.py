#!/usr/bin/env python3
"""Plant price of each seawater cooler's refrigerant outlet temperature, on model v10 (equipment 20-24).

    cd <repo> && OMP_NUM_THREADS=1 python3 -I equipment/tools/ws2c/v10price.py [nominal|cases|all]

v10 sends every refrigerant out of every seawater cooler at one temperature Tsw (variable TswOut). Here each
cooler position gets its own outlet offset dT_i (an NLP variable held by its bounds), added to Tsw at the one
place where that cooler's outlet enters v10:
    pr-c2 (PR condenser outlet)     state block 'pr.b0' (PR liquid at Ph - 0.5 bar entering the precooler) and
                                    the condensing limit pr.cond, Ph >= pr_limit(Tsw) + s_cond dT  (s_cond from
                                    plant.pr_limit at Tsw +- 0.5 K: the PR must stay fully liquid at its outlet)
    lr-c  (LR cooler outlet)        state block 'lr.b0'
    sr-ac (SR aftercooler outlet)   state block 'sr.b0'
    sr-ic (SR intercooler outlet)   state block 'SR.ic' (SR2 suction) and SR.ic.cool, SR1.T2 >= Tsw + dT
pr-c1 has no v10 interface of its own: its outlet is pr-c2's inlet.
The extra (or missing) enthalpy F (h(Tsw + dT) - h(Tsw)) of the PR, LR and SR enters the warm-end interval of the
precooler section RPC-MP; that section's UA and dT limits are not active at mode I, so dJ*/dT_i is exact to first
order. The price is read two ways: the IPOPT bound multiplier of dT_i at the optimum (envelope theorem) and
finite differences (dT_i = -2, -1, +1, +2 K, every other plant variable re-optimised, warm start).
Builds start from the corrected mode I optimum (loops.start(), results/mode_I_released.json), Peng-Robinson.
Disturbance cases (seawater 3 / 9 C = Tsw 9 / 15 C, feed -10 / +10 %): v10 rebuilt at the case (loops.solve_free)
with the warm-case start rule (PR discharge raised to plant.pr_limit + 0.02 bar when it lies below, WS6).
Output: equipment/tools/ws2c/runs/price_<task>.json. Nothing is written to model/v10/results.
"""
import os, sys, json, time, pathlib
for _k in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS'):
    os.environ[_k] = '1'
ROOT = pathlib.Path(__file__).resolve().parents[3]
V10 = ROOT / 'model' / 'v10'
sys.path.insert(0, str(V10))
import numpy as np
import casadi as ca
import composition                      # choose('PR') happens on import (composition -> control -> basis)
from composition import choose, site, deepcopy
import plant, loops
from optim.mfc import mfc

choose('PR')
OUT = pathlib.Path(__file__).resolve().parent / 'runs'
OUT.mkdir(exist_ok=True)
K0 = 273.15
HOOK = {'pr.b0': 'pr-c2', 'lr.b0': 'lr-c', 'sr.b0': 'sr-ac', 'SR.ic': 'sr-ic'}
UNITS = ['pr-c2', 'lr-c', 'sr-ac', 'sr-ic']
FAST = dict(loops.FAST_OPTS)

# ---------------------------------------------------------------- hooks
_blk = mfc.MFC.blk


def blk(self, name, z, T, P, Tn, Pn, zn, kind=None):
    if name in HOOK:
        if not hasattr(self, 'dT'): self.dT = {}
        u = HOOK[name]
        self.dT[u] = self.nlp.var('dT.' + u, 0.0, 0.0, 0.0)
        T = T + self.dT[u]
    return _blk(self, name, z, T, P, Tn, Pn, zn, kind)


mfc.MFC.blk = blk
_system = plant.system


def s_cond(p):
    """dPh_min/dTsw of the PR condensing limit (bar per K)."""
    a, b = deepcopy(p), deepcopy(p)
    a['Tsw'] -= 0.5; b['Tsw'] += 0.5
    return plant.pr_limit(b) - plant.pr_limit(a)


def system(p, *a, **k):
    m = _system(p, *a, **k)
    n = m.nlp
    if k.get('limits', True):
        s = s_cond(m.base['p'])
        m.s_cond = s
        i = n.gname.index('pr.cond'); n.g[i] = m.P['pr']['Ph'] - s * m.dT['pr-c2']
        i = n.gname.index('SR.ic.cool'); n.g[i] = n.g[i] - m.dT['sr-ic']
    return m


plant.system = system
composition.system = system


# ---------------------------------------------------------------- solve with offsets
class Priced:
    """One v10 build (at its optimum) with the four outlet offsets; warm-started solves with multipliers."""
    def __init__(self, m, r):
        self.m, self.r = m, r
        n = m.nlp
        self.x = ca.vertcat(*n.x); self.g = ca.vertcat(*n.g)
        self.S = ca.nlpsol('S', 'ipopt', {'x': self.x, 'f': n.f, 'g': self.g}, FAST)
        self.idx = {u: n.xname.index('dT.' + u) for u in UNITS}
        self.icond = n.gname.index('pr.cond')
        self.x0 = np.array(n.sol, float)
        self.lam0 = None

    def solve(self, dT=None, x0=None):
        n = self.m.nlp
        lbx, ubx = np.array(n.lbx, float), np.array(n.ubx, float)
        lbg = np.array(n.lbg, float)
        for u, v in (dT or {}).items():
            lbx[self.idx[u]] = ubx[self.idx[u]] = v
            if u == 'pr-c2' and v:     # exact condensing limit at Tsw + dT (the linear term is in g)
                q = deepcopy(self.m.base['p']); q['Tsw'] += v
                lbg[self.icond] = plant.pr_limit(q) - self.m.s_cond * v
        sol = self.S(x0=self.x0 if x0 is None else x0, lbx=lbx, ubx=ubx, lbg=lbg, ubg=n.ubg)
        st = self.S.stats()['return_status']
        z = np.array(sol['x']).ravel()
        gv = np.array(sol['g']).ravel()
        vio = float(max(0, np.max(np.r_[lbx - z, z - ubx, lbg - gv, gv - np.array(n.ubg)])))
        J = float(sol['f']) * 1000
        lam = np.array(sol['lam_x']).ravel()
        keep = n.sol
        n.sol = z
        mm = self.m.phase_check()
        rep = dict(status=st, ok=bool(st in loops.ACCEPT and vio < 1e-6), J=J, violation=vio,
                   mismatch=[str(b[0]) for b in mm],
                   price={u: float(-lam[i] * 1000) for u, i in self.idx.items()},   # dJ*/d(dT) USD/h per K
                   W_MW=float(self.m.val(self.m.Wtot)),
                   x={k: float(z[n.xname.index(k)]) for k in loops.OPV + ['TswOut', 'PR2.T2', 'LR.T2', 'SR1.T2', 'SR2.T2']},
                   active=[a for a in loops.plant_active(self.m)])
        # PR at the condenser outlet: liquid (or at its bubble point) at Tsw + dT, Ph - 0.5 bar
        Tc = rep['x']['TswOut'] + float(z[self.idx['pr-c2']])
        ph = site.flash([(self.m.base['p']['pr']['z'], Tc, (rep['x']['pr.Ph'] - 0.5) * 1e5)])[0]
        rep['prLiq'] = ph['phase']
        rep['prBeta'] = float(ph['beta'])
        # pr.b0 may read 2P on the site flash when the PR sits exactly at its bubble point (pr.cond active, WS6)
        atbub = ph['phase'] == 'L' or (ph['phase'] == '2P' and ph['beta'] < 1e-3)
        rep['valid'] = rep['ok'] and set(rep['mismatch']) <= {'pr.b0'} and atbub
        n.sol = keep
        return z, rep


def duties(m, z):
    """Refrigerant-side state at each cooler interface of a solved build (for the unit inlets)."""
    n = m.nlp
    v = lambda k: float(z[n.xname.index(k)])
    return dict(Tsw=v('TswOut'), PR2T2=v('PR2.T2'), LRT2=v('LR.T2'), SR1T2=v('SR1.T2'), SR2T2=v('SR2.T2'),
                Fpr=v('F.pr1') + v('F.pr2'), Flr=v('F.lr'), Fsr=v('F.sr'), prPh=v('pr.Ph'), lrPh=v('lr.Ph'),
                srPm=v('sr.Pm'), srPh=v('sr.Ph'), s_cond=float(m.s_cond))


def nominal():
    p0, m0, r0 = loops.start()
    P = Priced(m0, r0)
    z, base = P.solve()
    out = dict(J0=r0['J'], base=base, state=duties(m0, z), fd={})
    print('base', base['J'], base['valid'], base['price'], flush=True)
    for u in UNITS:
        out['fd'][u] = {}
        x0 = z
        for d in (1.0, 2.0, -1.0, -2.0):
            if d == -1.0: x0 = z
            zz, rep = P.solve({u: d}, x0=x0)
            if rep['ok']: x0 = zz
            out['fd'][u][str(d)] = rep
            print(u, d, rep['status'], round(rep['J'], 3), rep['valid'], rep['mismatch'][:3], rep['prLiq'], flush=True)
        (OUT / 'price_nominal.json').write_text(json.dumps(out, indent=1, default=lambda o: o.item() if hasattr(o, 'item') else str(o)))
    return out


CASES = {'sw3': (0.0, -3.0, 0.0, 0.0), 'sw9': (0.0, 3.0, 0.0, 0.0), 'feed-10': (-0.10, 0.0, 0.0, 0.0),
         'feed+10': (0.10, 0.0, 0.0, 0.0)}


def cases():
    B = composition.load('mode_I_released')
    out = {}
    for name, d in CASES.items():
        t = time.time()
        p = composition.at_d(B['p'], d)
        lim = plant.pr_limit(p)
        if p['pr']['Ph'] < lim - 1e-3: p['pr'] = dict(p['pr'], Ph=lim + 0.02)    # warm-case start rule (WS6)
        m, r = loops.solve_free(p, extra=B['extra'], log=lambda *a: None)
        if not r.get('ok'):
            out[name] = dict(ok=False); print(name, 'failed', flush=True); continue
        P = Priced(m, r)
        z, rep = P.solve()
        rep['site_valid'] = r.get('valid'); rep['J_build'] = r.get('J')
        rep['state'] = duties(m, z)
        out[name] = rep
        print(name, round(rep['J'], 2), rep['valid'], r.get('valid'), {k: round(v, 2) for k, v in rep['price'].items()},
              f'{time.time() - t:.0f}s', flush=True)
        (OUT / 'price_cases.json').write_text(json.dumps(out, indent=1, default=lambda o: o.item() if hasattr(o, 'item') else str(o)))
    return out


if __name__ == '__main__':
    task = sys.argv[1] if len(sys.argv) > 1 else 'all'
    if task in ('nominal', 'all'): nominal()
    if task in ('cases', 'all'): cases()
