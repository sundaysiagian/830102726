#!/usr/bin/env python3
"""Plant-side runs of model v10 for the compressor casings (equipment 13-17): interface prices, disturbances,
efficiency sensitivity and the loss of each casing's candidate controlled variables.

    cd <repo> && OMP_NUM_THREADS=1 python3 -I equipment/tools/ws2b/v10runs.py <task> [...]
    tasks: base | prices | dist | eta | soc [units] | socfix [units] | all
    (as run for the results: base, prices, dist, eta; soc PR1 PR2 LR and soc SR1 SR2 in two processes; socfix)

Every run starts from the corrected mode I optimum (model/v10/results/mode_I_released.json, loops.start(),
Peng-Robinson via composition.choose('PR')). Each point is the plant NLP of that start point, warm-started and
checked with the site flash (valid = phases agree, PR liquid at the condenser outlet, model power = site power
within 1 kW); a point that is not valid on the fast path is rebuilt at its operating point (loops.solve_free).
Nothing is written to model/v10/results; outputs go to equipment/tools/ws2b/runs/<task>.json.

Prices (as optim/mfc/lossmap.py): one interface variable held at x* + k delta, every other operating variable of
the plant re-optimised, continuation outward from the optimum; J*(x) and every casing's state at each point.
Disturbances: seawater 3 / 9 C (v10 Tsw 9 / 15 C, PLAN.md section 0), feed flow -10 / -5 / +5 / +10 %.
SOC (steps 12): one candidate CV of one casing held at its nominal value (+- noise), every other plant variable
re-optimised, under each disturbance; loss = J - J*(d).
"""
import os, sys, json, time, pathlib
for _k in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS'):
    os.environ[_k] = '1'
ROOT = pathlib.Path(__file__).resolve().parents[3]
V10 = ROOT / 'model' / 'v10'
sys.path.insert(0, str(V10))
import numpy as np
import casadi as ca
import loops                                   # noqa: E402  (imports composition -> choose('PR'))
from loops import Fast, xval, reconstruction, solve_free, good, record, at_d, OPV, ACCEPT, col
import plant

OUT = pathlib.Path(__file__).resolve().parent / 'runs'
OUT.mkdir(exist_ok=True)
K0 = 273.15
DPSW = 0.5          # bar, seawater cooler pressure drop (v10 p['dPsw'])

# Casings: suction temperature variable, suction / discharge pressure, flow expression, discharge T variable.
UNITS = {
    'PR1': dict(T1='pr2.Tout', P1='pr.Pl', P2='pr.Pm', F=('F.pr2',), T2='PR1.T2', Tdew='pr2.Tdew', motor=0, cyc='pr'),
    'PR2': dict(T1='PR.Tmix', P1='pr.Pm', P2='pr.Ph', F=('F.pr1', 'F.pr2'), T2='PR2.T2', Tdew='pr1.Tdew', motor=0, cyc='pr'),
    'LR': dict(T1='lr.Tout', P1='lr.Pl', P2='lr.Ph', F=('F.lr',), T2='LR.T2', Tdew='lr.Tdew', motor=1, cyc='lr'),
    'SR1': dict(T1='sr.Tout', P1='sr.Pl', P2='sr.Pm', F=('F.sr',), T2='SR1.T2', Tdew='sr.Tdew', motor=2, cyc='sr'),
    'SR2': dict(T1='TswOut', P1='sr.Pm', P2='sr.Ph', F=('F.sr',), T2='SR2.T2', Tdew=None, motor=2, cyc='sr', dP1=-DPSW),
}
NAMES = sorted(set(OPV) | {'TswOut', 'pr1.Tout', 'pr2.Tout', 'lr.Tout', 'sr.Tout', 'pr1.Tdew', 'pr2.Tdew', 'lr.Tdew',
                           'sr.Tdew', 'PR.Tmix', 'PR1.T2', 'PR2.T2', 'LR.T2', 'SR1.T2', 'SR2.T2'})
FN = None


def snap(xname, z, W):
    """Named state of one solved plant point (K, bar, mol/s, MW shaft)."""
    v = {k: float(z[xname.index(k)]) for k in NAMES}
    u = {}
    for k, d in UNITS.items():
        u[k] = dict(T1=v[d['T1']], P1=v[d['P1']] + d.get('dP1', 0.0), P2=v[d['P2']], F=sum(v[f] for f in d['F']),
                    T2=v[d['T2']], W=W[k], superheat=(v[d['T1']] - v[d['Tdew']]) if d['Tdew'] else None)
    u['PR2']['MPv'] = dict(T=v['pr1.Tout'], F=v['F.pr1'], superheat=v['pr1.Tout'] - v['pr1.Tdew'])
    return dict(x=v, units=u, motors_MWe=[(W['PR1'] + W['PR2']) / plant.MOTOR, W['LR'] / plant.MOTOR, (W['SR1'] + W['SR2']) / plant.MOTOR])


class Ctx:
    """One plant NLP (loops.Fast program or a model rebuilt at a disturbed optimum) with its held-expression solvers."""

    def __init__(self, m, P=None):
        self.m = m
        self.P = P or loops.Program(m)
        self.xn = self.P.n.xname
        self.keys = list(m.W)
        self.Wf = ca.Function('W', [self.P.x], [ca.vertcat(*[m.W[k] for k in self.keys])])
        self.solvers = {}

    def expr(self, name):
        """Candidate CV expression: a variable, 'a/b' (ratio of variables), 'W:PR1' (shaft power MW), 'a+b' (sum)."""
        x = self.P.x
        if name.startswith('W:'): return sum(self.m.W[k] for k in name[2:].split('+')) / 1e6
        if name.startswith('R:'): return sum(x[self.xn.index(a)] for a in name[2:].split('+')) / x[self.xn.index('feed')]
        if '/' in name:
            a, b = name.split('/'); return x[self.xn.index(a)] / x[self.xn.index(b)]
        if '+' in name: return sum(x[self.xn.index(a)] for a in name.split('+'))
        return x[self.xn.index(name)]

    def value(self, name, z):
        return float(ca.Function('e', [self.P.x], [self.expr(name)])(z))

    def solver(self, held):
        key = tuple(held)
        if key not in self.solvers:
            g = ca.vertcat(self.P.g, *[self.expr(h) for h in held]) if held else self.P.g
            self.solvers[key] = ca.nlpsol('h%d' % len(self.solvers), 'ipopt', {'x': self.P.x, 'f': self.P.n.f, 'g': g},
                                          dict(loops.FAST_OPTS, **{'ipopt.max_iter': 250}))
        return self.solvers[key]

    def point(self, z, rec):
        Wv = col(self.Wf(z)) / 1e6
        W = dict(zip(self.keys, Wv.tolist()))
        rec.update(snap(self.xn, z, W), W=W, W_MW=float(Wv.sum()))
        return rec


class Plant:
    """loops.Fast with disturbances and held expressions; a disturbed optimum that needs a rebuilt model gets its
    own context (that model's NLP, its phase regime), so held points near it are solved on the fast path."""

    def __init__(self):
        global FN
        self.F = Fast('pr')
        self.P = self.F.P
        self.ctx0 = Ctx(self.F.m0, self.P)
        self.xn = self.P.n.xname
        FN = float(self.P.x0[self.P.ids[0]])
        self.FN = FN
        self.J0 = self.F.r0['J']
        self.base = self.ctx0.point(self.P.x0, dict(src='base', valid=True, J=self.J0))

    def value(self, name, z, ctx=None):
        return (ctx or self.ctx0).value(name, z)

    def solve(self, d=(0., 0., 0., 0.), hold=None, x0=None, rebuild=True, ctx=None, allow_beyond=False):
        """Plant optimum under disturbance d = (feed fraction, dTsw K, dTin K, N2 shift), with hold = {expr: value}.
        Fast path first; a variable-only hold that is not valid there is rebuilt at its operating point. With ctx
        (a model rebuilt at the disturbed point) the disturbance is already inside the model: d is used only for
        the rebuild path."""
        hold = dict(hold or {})
        C = ctx or self.ctx0
        P = C.P
        dd = (0., 0., 0., 0.) if ctx else (d[0] * self.FN, d[1], d[2], d[3])
        l, h = P.bounds(dd)
        a = P.nn
        for k_ in hold:                                   # plain variables: held through their bounds (no new solver)
            if k_ in C.xn and not (P.lo[C.xn.index(k_)] - 1e-9 <= hold[k_] <= P.hi[C.xn.index(k_)] + 1e-9) and not allow_beyond:
                return None, dict(src='skip', status='beyond the variable bound', ok=False, valid=False, d=list(d), hold=hold)
            if k_ in C.xn:
                i = C.xn.index(k_); l[i] = h[i] = hold[k_]
        names = [k_ for k_ in hold if k_ not in C.xn]     # expressions: extra equality rows
        S = C.solver(names)
        lg = np.r_[l[a:], [hold[k] for k in names]]; ug = np.r_[h[a:], [hold[k] for k in names]]
        sol = S(x0=P.x0 if x0 is None else x0, lbx=l[:a], ubx=h[:a], lbg=lg, ubg=ug)
        z = col(sol['x']); st = S.stats()['return_status']
        v = col(P.V(z)); vio = float(max(0., max(l - v), max(v - h)))
        hv = [C.value(k, z) for k in names]
        vio = max([vio] + [abs(x - hold[k]) for x, k in zip(hv, names)])
        names = list(hold)
        rec = dict(src='fast' if ctx is None else 'fast-case', status=st, ok=bool(st in ACCEPT and vio < 1e-6), violation=vio, d=list(d), hold=hold)
        if rec['ok']:
            au = P.audit(z)
            rec.update(J=float(P.J(z)), mismatch=[str(t) for t in au['mismatch']], dW_kW=float(au['dW']) * 1000, prLiq=au['pr_phase'])
            rec['valid'] = (not au['mismatch']) and abs(rec['dW_kW']) < 1 and au['pr_phase'] in ('L', '2P')
            rec['active'] = [P.names[i] + ('+' if h[i] - v[i] < v[i] - l[i] else '-')
                             for i in np.where((h > l) & (np.minimum(h - v, v - l) < 1e-5))[0]
                             if loops._KEEP.search(P.names[i]) and not loops._DROP.search(P.names[i])]
            C.point(z, rec)
            if rec['valid']: return z, rec
        if rebuild and all(k in self.xn for k in names):
            p = loops.with_fix(at_d(reconstruction(self.F.m0), d), hold)
            m, r = solve_free(p, extra=self.F.r0.get('extra', {}), fix=hold or None, log=lambda *s: None)
            if r.get('ok'):
                zz = np.asarray(m.nlp.sol); xn = m.nlp.xname
                W = {k: float(m.val(m.W[k])) / 1e6 for k in m.W}
                rr = dict(src='rebuild', status=r.get('status'), ok=True, valid=good(r), J=r['J'], d=list(d), hold=hold,
                          mismatch=r.get('mismatch'), dW_kW=r.get('dW_kW'), prLiq=r.get('prLiq'), active=loops.plant_active(m),
                          fast=dict(status=rec.get('status'), valid=rec.get('valid')), _m=m)
                rr.update(snap(xn, zz, W), W=W, W_MW=sum(W.values()))
                return None, rr
        return None, rec


def dump(name, obj):
    def scal(x):
        if isinstance(x, (np.ndarray, np.generic)): return x.tolist()
        raise TypeError(type(x))
    (OUT / f'{name}.json').write_text(json.dumps(obj, indent=1, default=scal) + '\n')


def clean(rec):
    return {k: v for k, v in rec.items() if k not in ('z', '_m')}


# ------------------------------------------------------------------------------------------------ tasks
def task_base(PL):
    b = PL.base
    dump('base', dict(method=__doc__, J=PL.J0, FN=PL.FN, point=b, shadow=PL.F.shadow(), costs_per_MW=plant.costs(1.0, 0, [0, 1, 0, 0])['I'],
                      motor=plant.MOTOR, rated_shaft=plant.RATED.tolist(), limit_MWe=plant.limit().tolist(), eta=PL.F.p0['eta']))
    print('base', PL.J0, b['W'])


# held variable, step, direction set (both sides unless one side crosses an active plant limit)
PRICE = [('pr.Pl', 0.1, (-3, -2, -1, 1, 2, 3)), ('pr.Pm', 0.25, (-3, -2, -1, 1, 2, 3)), ('pr.Ph', 0.25, (1, 2, 3, 4)),
         ('lr.Pl', 0.1, (-3, -2, -1, 1, 2, 3)), ('lr.Ph', 0.25, (-3, -2, -1, 1, 2, 3)),
         ('sr.Pl', 0.1, (-3, -2, -1, 1, 2, 3)), ('sr.Pm', 0.5, (-3, -2, -1, 1, 2, 3)), ('sr.Ph', 0.5, (-4, -3, -2, -1, 1, 2)),
         ('F.pr2', 0.005, (-3, -2, -1, 1, 2, 3)), ('F.pr1+F.pr2', 0.005, (-3, -2, -1, 1, 2, 3)),
         ('F.lr', 0.005, (-3, -2, -1, 1, 2, 3)), ('F.sr', 0.005, (-3, -2, -1, 1, 2, 3))]


def task_prices(PL, only=None):
    f = OUT / 'prices.json'
    res = json.loads(f.read_text()) if f.exists() else {}
    for var, step, ks in PRICE:
        if only and var not in only: continue
        x0 = PL.value(var, PL.P.x0)
        delta = step * x0 if var.startswith('F.') else step
        rows = [dict(k=0, v=x0, **clean(PL.base))]
        for sgn in (1, -1):
            zf = PL.P.x0
            for k in sorted([k for k in ks if k * sgn > 0], key=abs):
                z, rec = PL.solve(hold={var: x0 + k * delta}, x0=zf, allow_beyond=True)
                rec = clean(rec); rec.update(k=k, v=x0 + k * delta)
                rows.append(rec)
                print('price', var, k, rec.get('src'), rec.get('valid'), round(rec.get('J', float('nan')), 3), flush=True)
                if not rec.get('ok'): break
                if z is not None: zf = z
        rows.sort(key=lambda r: r['k'])
        res[var] = dict(var=var, x0=x0, delta=delta, points=rows)
        dump('prices', res)


DIST = [('Tsw9', (0., -3., 0., 0.)), ('Tsw15', (0., 3., 0., 0.)), ('feed-5', (-0.05, 0., 0., 0.)), ('feed+5', (0.05, 0., 0., 0.)),
        ('feed-10', (-0.10, 0., 0., 0.)), ('feed+10', (0.10, 0., 0., 0.))]


def task_dist(PL):
    res = {'nominal': clean(PL.base)}
    zs = {}
    for tag, d in DIST:
        x0 = zs.get('feed+5') if tag == 'feed+10' else zs.get('feed-5') if tag == 'feed-10' else None
        z, rec = PL.solve(d=d, x0=x0)
        res[tag] = clean(rec); zs[tag] = z
        print('dist', tag, rec.get('src'), rec.get('valid'), rec.get('J'), rec.get('active'), flush=True)
        dump('dist', res)


def task_eta(PL):
    """Plant optimum at ETA 0.75 and 0.90 by continuation from 0.82 (rebuild at every step)."""
    out = {}
    for target, steps in ((0.90, 2), (0.75, 4)):
        p, ex = reconstruction(PL.F.m0), dict(PL.F.r0.get('extra', {}))
        trail = []
        for k in range(1, steps + 1):
            q = dict(p); q['eta'] = 0.82 + (target - 0.82) * k / steps
            m, r = solve_free(q, extra=ex, log=lambda *s: None)
            st = dict(eta=q['eta'], ok=bool(r.get('ok')), valid=good(r) if r.get('ok') else False, J=r.get('J'), W_MW=r.get('W_MW'))
            if r.get('ok'):
                st.update(W={kk: float(m.val(m.W[kk])) / 1e6 for kk in m.W}, active=loops.plant_active(m), motors=r.get('motors'),
                          x={kk: xval(m, kk) for kk in OPV})
            trail.append(st)
            print('eta', st['eta'], st['ok'], st['valid'], st['J'], st.get('W_MW'), flush=True)
            if not r.get('ok'): break
            p, ex = reconstruction(m), r.get('extra', {})
        out[str(target)] = trail
        dump('eta', out)


# Candidate CVs per casing and their noise (benchmark level, CONTEXT section 5: flow 1 %, temperature 1 K,
# low-side pressure 0.2 bar, high-side pressure 1 bar). Pressure ratio: both pressure errors combined.
CVS = {
    'PR1': [('pr.Pl', 0.2), ('pr.Pm', 0.2), ('F.pr2', 'flow'), ('pr.Pm/pr.Pl', 'ratio:pr.Pm:0.2:pr.Pl:0.2'), ('PR1.T2', 1.0), ('R:F.pr2', 'fratio')],
    'PR2': [('pr.Pm', 0.2), ('pr.Ph', 1.0), ('F.pr1+F.pr2', 'flow'), ('pr.Ph/pr.Pm', 'ratio:pr.Ph:1.0:pr.Pm:0.2'), ('PR2.T2', 1.0), ('PR.Tmix', 1.0), ('W:PR1+PR2', 'flow'), ('R:F.pr1+F.pr2', 'fratio')],
    'LR': [('lr.Pl', 0.2), ('lr.Ph', 1.0), ('F.lr', 'flow'), ('lr.Ph/lr.Pl', 'ratio:lr.Ph:1.0:lr.Pl:0.2'), ('LR.T2', 1.0), ('W:LR', 'flow'), ('R:F.lr', 'fratio')],
    'SR1': [('sr.Pl', 0.2), ('sr.Pm', 1.0), ('F.sr', 'flow'), ('sr.Pm/sr.Pl', 'ratio:sr.Pm:1.0:sr.Pl:0.2'), ('SR1.T2', 1.0), ('R:F.sr', 'fratio')],
    'SR2': [('sr.Pm', 1.0), ('sr.Ph', 1.0), ('F.sr', 'flow'), ('sr.Ph/sr.Pm', 'ratio:sr.Ph:1.0:sr.Pm:1.0'), ('SR2.T2', 1.0), ('W:SR1+SR2', 'flow')],
}
SOCD = [('nominal', (0., 0., 0., 0.))] + [t for t in DIST if t[0] in ('Tsw9', 'Tsw15', 'feed-10', 'feed+10')]


def sigma(PL, cv, n):
    c0 = PL.value(cv, PL.P.x0)
    if n == 'flow': return 0.01 * abs(c0)
    if n == 'fratio': return 0.01 * np.sqrt(2) * abs(c0)      # both flows 1 %
    if isinstance(n, str) and n.startswith('ratio:'):
        _, a, sa, b, sb = n.split(':')
        va, vb = PL.value(a, PL.P.x0), PL.value(b, PL.P.x0)
        return c0 * float(np.hypot(float(sa) / va, float(sb) / vb))
    return float(n)


def task_soc(PL, only=None):
    flt = [a[3:] for a in (only or []) if a.startswith('cv=')]
    only = [a for a in (only or []) if not a.startswith('cv=')] or None
    name = 'soc' + ('_' + '_'.join(only) if only else '') + ('_cv' if flt else '')
    f = OUT / f'{name}.json'
    res = json.loads(f.read_text()) if f.exists() else {}
    opt, zopt, ctx = {}, {}, {}
    for tag, d in SOCD:
        if tag == 'nominal': z, rec = PL.P.x0, dict(PL.base)
        else:
            z, rec = PL.solve(d=d, x0=None)
            if (not rec.get('valid')) and tag.startswith('feed'):    # continuation through +-5 %
                z5, _ = PL.solve(d=(d[0] / 2, 0, 0, 0))
                z, rec = PL.solve(d=d, x0=z5)
        C = None
        if rec.get('valid') and rec.get('_m') is not None:      # rebuilt at the disturbed optimum: own NLP
            C = Ctx(rec['_m'])
            z = C.P.x0.copy()
        opt[tag] = dict(J=rec.get('J'), valid=rec.get('valid'), src=rec.get('src'), active=rec.get('active'))
        zopt[tag] = z; ctx[tag] = C
        print('soc-opt', tag, rec.get('valid'), rec.get('src'), rec.get('J'), flush=True)
    res['_optimum'] = opt
    dump(name, res)
    for unit, cands in CVS.items():
        if only and unit not in only: continue
        out = res.get(unit, {})
        for cv, nz in cands:
            if cv in out or (flt and not any(cv.startswith(q) for q in flt)): continue
            c0 = PL.value(cv, PL.P.x0); s = sigma(PL, cv, nz)
            rows = []
            for tag, d in SOCD:
                if not opt[tag].get('valid'): rows.append(dict(case=tag, note='no valid optimum')); continue
                # noise-free point from the case optimum, noisy points from it; the noise-free point is solved again from a
                # neighbour when that gives a lower cost (the lowest valid cost at the same hold is the optimum)
                got = {}
                for sgn in (0, 1, -1):
                    zs = got.get(0, (None, None))[0] if sgn else None
                    z, rec = PL.solve(d=d, hold={cv: c0 + sgn * s}, x0=zs if zs is not None else zopt[tag], rebuild=False, ctx=ctx[tag])
                    if not rec.get('valid') and zs is not None:
                        z, rec = PL.solve(d=d, hold={cv: c0 + sgn * s}, x0=zopt[tag], rebuild=False, ctx=ctx[tag])
                    got[sgn] = (z if rec.get('valid') else None, rec)
                for nb in (1, -1):
                    zn_ = got[nb][0]
                    if zn_ is None: continue
                    z, rec = PL.solve(d=d, hold={cv: c0}, x0=zn_, rebuild=False, ctx=ctx[tag])
                    if rec.get('valid') and (not got[0][1].get('valid') or rec['J'] < got[0][1]['J'] - 1e-3):
                        rec['restart'] = f'from noise {nb:+d}'; got[0] = (z, rec)
                for sgn in (0, 1, -1):
                    rec = got[sgn][1]
                    L = (rec['J'] - opt[tag]['J']) if rec.get('valid') else None
                    rows.append(dict(case=tag, noise=sgn * s, valid=rec.get('valid'), src=rec.get('src'), status=rec.get('status'), J=rec.get('J'), loss=L,
                                     restart=rec.get('restart'), active=rec.get('active'), units=rec.get('units'), motors_MWe=rec.get('motors_MWe')))
                    print('soc', unit, cv, tag, sgn, rec.get('valid'), rec.get('status'), None if L is None else round(L, 3), flush=True)
            out[cv] = dict(cv=cv, c0=c0, sigma=s, rows=rows)
            res[unit] = out
            dump(name, res)


def task_socfix(PL, only=None):
    """Second pass over the SOC points that are not valid on the fast path: a held plain variable is solved again by
    rebuilding v10 at the disturbed, held operating point (loops.solve_free with the hold as a fix). Results replace the
    row when valid; held expressions (ratios, sums, powers) stay as they are."""
    D = dict(SOCD)
    for fsoc in sorted(OUT.glob('soc_*.json')):
        if fsoc.name.startswith('socfix'): continue
        res = json.loads(fsoc.read_text())
        opt = res['_optimum']
        units = [u for u in res if u != '_optimum' and (not only or u in only)]
        fixed = {}
        for unit in units:
            for cv, dcv in res[unit].items():
                if cv not in PL.xn: continue
                for i, r in enumerate(dcv['rows']):
                    good_ = r.get('valid') and r.get('status') != 'Solved_To_Acceptable_Level' and 'Tng4+' in (r.get('active') or [])
                    if good_ or 'noise' not in r or not opt[r['case']].get('valid'):
                        continue
                    if r.get('status') == 'Infeasible_Problem_Detected': continue      # the hold itself is infeasible
                    z, rec = PL.solve(d=D[r['case']], hold={cv: dcv['c0'] + r['noise']}, rebuild=True)
                    if rec.get('valid') and rec.get('status') != 'Solved_To_Acceptable_Level':
                        L = rec['J'] - opt[r['case']]['J']
                        dcv['rows'][i] = dict(case=r['case'], noise=r['noise'], valid=True, src=rec.get('src'), status=rec.get('status'),
                                              J=rec['J'], loss=L, restart='rebuild', active=rec.get('active'), units=rec.get('units'),
                                              motors_MWe=rec.get('motors_MWe'))
                    print('socfix', unit, cv, r['case'], r['noise'], rec.get('valid'), rec.get('J'), flush=True)
                    fixed[(unit, cv, i)] = rec.get('valid')
                    dump('socfix_' + fsoc.stem[4:] + ('_' + '_'.join(only) if only else ''), {u: res[u] for u in units})


def task_recheck(PL, only=None):
    """Third pass: a valid held point whose loss is far above its mirror point (same case, opposite noise), or a noise-free
    point that costs more than both noisy points, may be a poor
    local solution. Each such plain-variable hold is solved again by rebuilding v10; the lower objective is kept."""
    D = dict(SOCD)
    out = {}
    for fsoc in sorted(OUT.glob('soc_*.json')) + sorted(OUT.glob('socfix_*.json')):
        if 'recheck' in fsoc.name: continue
        res = json.loads(fsoc.read_text())
        for unit in res:
            if unit == '_optimum' or (only and unit not in only): continue
            for cv, dcv in res[unit].items():
                out.setdefault(unit, {}).setdefault(cv, dcv)
                out[unit][cv] = dcv          # socfix files come later and carry the rebuilt rows
    opt = json.loads(sorted(OUT.glob('soc_*.json'))[0].read_text())['_optimum']
    done = {}
    for unit in out:
        for cv, dcv in out[unit].items():
            if cv not in PL.xn: continue
            rows = dcv['rows']
            for i, r in enumerate(rows):
                if not r.get('valid') or r.get('loss') is None or r.get('noise') is None: continue
                if r['noise']:
                    mir = [q for q in rows if q['case'] == r['case'] and q.get('noise') == -r['noise'] and q.get('valid') and q.get('loss') is not None]
                    if not mir or r['loss'] <= 3.0 * abs(mir[0]['loss']) + 5.0: continue
                else:            # the nominal hold should not cost more than both noisy holds
                    nb = [q['loss'] for q in rows if q['case'] == r['case'] and q.get('noise') and q.get('valid') and q.get('loss') is not None]
                    if len(nb) < 2 or r['loss'] <= min(nb) + 5.0: continue
                key = (cv, r['case'], round(dcv['c0'] + r['noise'], 9))
                if key not in done:
                    done[key] = PL.solve(d=D[r['case']], hold={cv: dcv['c0'] + r['noise']}, rebuild=True)[1]
                rec = done[key]
                print('recheck', unit, cv, r['case'], r['noise'], r['loss'], rec.get('valid'), rec.get('J'), flush=True)
                if rec.get('valid') and rec.get('status') != 'Solved_To_Acceptable_Level' and rec['J'] < r['J'] - 1e-6:
                    rows[i] = dict(case=r['case'], noise=r['noise'], valid=True, src=rec.get('src'), status=rec.get('status'),
                                   J=rec['J'], loss=rec['J'] - opt[r['case']]['J'], restart='recheck', active=rec.get('active'),
                                   units=rec.get('units'), motors_MWe=rec.get('motors_MWe'), first_pass_loss=r['loss'])
                dump('socfix_zz_recheck' + ('_' + '_'.join(only) if only else ''), out)


if __name__ == '__main__':
    t0 = time.perf_counter()
    task = sys.argv[1]
    only = sys.argv[2:] or None
    PL = Plant()
    print('plant ready', round(time.perf_counter() - t0, 1), 's', PL.J0, flush=True)
    if task == 'all' and not only: only = list(CVS)
    for t in (['base', 'prices', 'dist', 'eta', 'soc', 'socfix', 'recheck'] if task == 'all' else [task]):
        dict(base=task_base, prices=lambda P: task_prices(P, only), dist=task_dist, eta=task_eta, soc=lambda P: task_soc(P, only),
             socfix=lambda P: task_socfix(P, only), recheck=lambda P: task_recheck(P, only))[t](PL)
        print('done', t, round(time.perf_counter() - t0, 1), 's', flush=True)
