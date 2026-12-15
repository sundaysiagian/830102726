"""v0.9 fixed-area plant model on top of the v0.8 code.

Changes against v0.8 (model/gpt-v0.8/code/hardware.py, dispatch.py), all as explicit parameters:
  * superheat floor per bundle (v0.8: 2 K everywhere),
  * PR, LR and SR discharge pressures as parameters (v0.8: 26 / 20 / 44.01325 bar literals),
  * NG intermediate temperatures (hot-end targets) as parameters,
  * refrigerant cooler approach to seawater as a parameter (v0.8: 6 K literal).
With the v0.8 settings the class reproduces v0.8 to solver precision (see test9.py).
Units: K internally, bar absolute, kg/s, kJ/kg, MW.
"""
import sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
GPT = HERE.parent / 'gpt-v0.8' / 'code'
if str(GPT) not in sys.path:
    sys.path.insert(0, str(GPT))
from hardware import *            # noqa: F401,F403  (v0.8 thermo, cascade, cores, plant, Fixed)
from hardware import Fixed, economics, train, vap, tables, tags, levels, fluids, bounds, scales, gapmean
from supply import cooler
import json

OUT = HERE / 'results'
FIG = HERE / 'figures'
OUT.mkdir(exist_ok=True)
FIG.mkdir(exist_ok=True)


def save(name, obj):
    (OUT / f'{name}.json').write_text(json.dumps(obj, indent=1, allow_nan=False,
        default=lambda x: x.tolist() if hasattr(x, 'tolist') else (bool(x) if isinstance(x, np.bool_) else float(x))) + '\n')


def load8(name):
    return json.loads((GPT.parent / 'results' / f'{name}.json').read_text())


# Superheat floors per bundle, order ANG, AMR, BNG, BMR, L, S.
SH8 = (2., 2., 2., 2., 2., 2.)
# Sourced floors: A returns feed the PR second section after mixing with the first-section
# discharge; J03 Table E.5 gives about 2 K at MP (-24 -> -9 C at 8.7 bar). B (LP PR suction),
# LR and SR suctions: 10 K (Jensen & Skogestad 2006; Brodal et al. 2019), J03 LP about 11 K.
SH9 = (2., 2., 10., 10., 10., 10.)
DES8 = [26., 8.7, 3.3, 20., 2.6, 44.01325, 2.5, 15.]
ENDS8 = (-21., -53., -80., -155.)


@njit(cache=True)
def economics9(u, left, coeff, hp, tc, wx, eta, motor, kij, xpr, xlr, xsr, php, plh, psh, rating):
    m = u[:6]
    hs = hp + (left + coeff @ m) / m
    pa, pb, pl, ps, pm = u[6:]
    ma, mb = m[0] + m[1], m[2] + m[3]
    ha = (m[0] * hs[0] + m[1] * hs[1]) / ma
    hb = (m[2] * hs[2] + m[3] * hs[3]) / mb
    w1, t1 = train(hb, pb, pa, xpr, kij, 242., eta)
    hm = (ma * ha + mb * (hb + w1)) / (ma + mb)
    w2, t2 = train(hm, pa, php, xpr, kij, 278., eta)
    wl, tl = train(hs[4], pl, plh, xlr, kij, 215., eta)
    w3, t3 = train(hs[5], ps, pm, xsr, kij, 190., eta)
    w4, t4 = train(vap(tc, pm, xsr, kij)[0], pm, psh, xsr, kij, tc, eta)
    A = (mb * w1 + (ma + mb) * w2) / 1000
    L = m[4] * wl / 1000
    S = m[5] * (w3 + w4) / 1000
    return np.array([A + L + S - m[5] * wx / 1000, rating[0] - A / motor, rating[1] - L / motor,
                     rating[2] - S / motor, t3 - tc - 2.])


class Fixed9(Fixed):
    """Fixed-area operation. kw: water (seawater inlet C), feedT, F, X as in v0.8."""

    def __init__(self, name='nominal', kw=None, init=None, eta=.82, motor=.97, ua=None, N=96,
                 des=None, ends=ENDS8, approach=6., sh=SH8, rating=(65., 32., 65.), pmid=(12., 26.),
                 pbounds=None):
        self.name = name
        self.kw = kw = proj({} if kw is None else kw)
        self.des = list(DES8 if des is None else des)
        self.ends = tuple(ends)
        self.approach = approach
        self.sh = np.array(sh, float)
        self.rating = np.array(rating, float)
        self.f2 = scrub(kw['F'], kw['X'])[0]
        base = load8('restoration')['nominal'] if init is None else init
        self.ref = start_vector(base) if isinstance(base, dict) else np.array(init, float).copy()
        self.areas = design() if ua is None else ua
        self.tables = tables()
        self.sub = []
        self.N = N
        self.exact = False
        self.eta = eta
        self.motor = motor
        # Process side: calc() places refrigerant cooler outlets at water+6 C, so shift the
        # nominal water argument for a different approach; the true seawater stays in self.kw.
        self.kwp = dict(kw, water=kw['water'] + approach - 6.)
        self.tc = kw['water'] + approach + C
        r = calc(self.des, ends=self.ends, swout=12., N=0, **self.kwp)
        bl = blocks(r)
        mref = self.ref[:6]
        for i, tag in enumerate(tags):
            hot, x, ph, p, ti, to, tr, wx = bl[tag[0]]
            if tag.endswith('NG'):
                hot = hot[:1]
            elif tag.endswith('MR'):
                hot = hot[1:]
            grid = np.linspace(0, 1, N + 1)
            hmin = to + (ti - to) * grid

            def diff(xx, pp, tt):
                a = np.array([H(xx, pp, t) for t in tt])
                return a - a[0]
            dh = diff(x, ph, hmin)
            offset = H(x, ph, to) - wx
            left = np.zeros(N + 1)
            q = np.zeros((N + 1, 6))
            for nm, y, pressure, high, low, mh in hot:
                t = low + (high - low) * grid
                hmin = np.minimum(hmin, t)
                v = diff(y, pressure, t)
                if nm == 'NG':
                    left += mh * v
                else:
                    for j in {'PR to B': [2, 3], 'LR': [4], 'SR': [5]}[nm]:
                        q[:, j] += v
            self.sub.append((hmin, left, q, dh, offset))
        self.wx = wx
        self.pars = (np.array([v[1][-1] for v in self.sub]), np.array([v[2][-1] for v in self.sub]),
                     np.array([v[3][-1] + v[4] for v in self.sub]), self.tc, wx, eta, motor, fitted(),
                     self.tables[0].x, self.tables[2].x, self.tables[3].x,
                     float(self.des[0]), float(self.des[3]), float(self.des[5]), self.rating)
        pb = bounds if pbounds is None else pbounds
        self.pb = pb
        self.min = np.r_[mref[:4] * .6, 100., 85., [v[0] for v in pb], pmid[0]]
        self.max = np.r_[mref[:4] * 1.55, 200., 175., [v[1] for v in pb], pmid[1]]
        self.labels = ['motor PR MW', 'motor LR MW', 'motor SR MW', 'intercooler K'] + \
            [k + ' dry kJ/kg' for k in tags] + [k + ' approach K' for k in tags]
        # Dry-return floors h(p, Tdew + SH) on the v0.8 pressure grids, per bundle.
        self.minh = []
        for i in range(6):
            tab = self.tables[levels[i]]
            ps = np.linspace(*bounds[levels[i]], 31)
            self.minh.append(CubicSpline(ps, [H(tab.x, p, tab.sat(p) + self.sh[i]) for p in ps]))
        self.last = None

    def evaluate(self, y):
        u = self.ref + y * scales
        if self.last is not None and np.array_equal(self.last, y) and self.exact == self.way:
            return self.data
        F = economics9(u, *self.pars)
        jf = np.empty((5, 11))
        for j in range(11):
            h = 1e-5 * scales[j]
            up = u.copy(); up[j] += h
            um = u.copy(); um[j] -= h
            jf[:, j] = (economics9(up, *self.pars) - economics9(um, *self.pars)) / (2 * h)
        G = np.empty(16); G[:4] = F[1:]
        J = np.zeros((16, 11)); J[:4] = jf[1:]
        eq = np.zeros(6); jac = np.empty((6, 11)); m = u[:6]
        for i, (t, left, q, dh, off) in enumerate(self.sub):
            j = levels[i] + 6; p = u[j]; tab = self.tables[j - 6]
            ext = left + q @ m
            h = off + dh + ext / m[i]
            hj = np.zeros((len(t), 11)); hj[:, :6] = q / m[i]; hj[:, i] -= ext / (m[i] ** 2)
            cold, dhh, dpp = tab.evaluate(p, h, self.exact)
            dt = t - cold
            dtj = -dhh[:, None] * hj; dtj[:, j] -= dpp
            g, ga, gb = gapmean(dt)
            dq = np.diff(m[i] * dh + ext) / 1000
            qj = q.copy(); qj[:, i] += dh
            U = self.areas[tags[i]]
            eq[i] = 10 * (dq @ g / U - 1)
            jac[i, :] = 10 * ((dq * ga) @ dtj[:-1] + (dq * gb) @ dtj[1:]) / U
            jac[i, :6] += 10 * (g @ np.diff(qj, axis=0)) / (1000 * U)
            G[4 + i] = h[-1] - self.minh[i](p)
            J[4 + i] = hj[-1]; J[4 + i, j] -= self.minh[i](p, 1)
            ii = dt.argmin(); G[10 + i] = dt[ii] - 2
            J[10 + i, :] = dtj[ii]
        self.last = y.copy(); self.way = self.exact
        self.data = F[0], jf[0] * scales, eq, jac * scales, G, J * scales
        return self.data

    def solve_cv(self, start=None, hold=None, hold_g=None, exact=True, ftol=2e-8, maxiter=None, ineq=True):
        """As Fixed.solve, with extra equalities G[k] = value for controlled variables that are
        constraint functions (dry margin in kJ/kg, approach in K above 2 K); hold fixes u entries."""
        from scipy.optimize import minimize
        self.exact = exact
        hold = hold or {}; hold_g = hold_g or {}
        lo = (self.min - self.ref) / scales; hi = (self.max - self.ref) / scales
        for i, v in hold.items():
            lo[i] = hi[i] = (v - self.ref[i]) / scales[i]
        x0 = np.clip(((self.ref if start is None else np.array(start)) - self.ref) / scales, lo, hi)
        ks = list(hold_g); vs = np.array([hold_g[k] for k in ks])
        f = lambda i: (lambda y: self.evaluate(y)[i])
        cons = [dict(type='eq', fun=f(2), jac=f(3))] + ([dict(type='ineq', fun=f(4), jac=f(5))] if ineq else [])
        if ks:
            cons.append(dict(type='eq', fun=lambda y: self.evaluate(y)[4][ks] - vs, jac=lambda y: self.evaluate(y)[5][ks]))
        o = minimize(f(0), x0, method='SLSQP', jac=f(1), bounds=list(zip(lo, hi)), constraints=cons,
                     options=dict(maxiter=maxiter or (80 if exact else 120), ftol=ftol, disp=False))
        cost, grad, eq, jac, G, J = self.evaluate(o.x)
        x = self.ref + o.x * scales
        eqall = np.r_[eq, G[ks] - vs] if ks else eq
        active = {k: dict(slack=v, multiplier=0.) for k, v in zip(self.labels, G) if v < 1e-4}
        return dict(ok=bool(o.success and (min(G) > -1e-6 or not ineq) and max(abs(eqall)) < 2e-6), msg=o.message, nit=o.nit, u=x,
                    net_MW=cost, ratios=x[4:6] / self.f2, active=active, eq=eqall, margins=G,
                    bound_indices=np.where((abs(x - self.min) < 1e-5) | (abs(x - self.max) < 1e-5))[0])

    def robust(self, start, hold=None, hold_g=None):
        """Exact solve from a warm start; if SLSQP breaks down, a smooth-map solve and a second exact polish."""
        r = self.solve_cv(start, hold, hold_g, exact=True)
        if not accept(r):
            s = self.solve_cv(start, hold, hold_g, exact=False, ftol=1e-9)
            if min(s['margins']) > -1e-3 and max(abs(np.asarray(s['eq']))) < 1e-3:
                r2 = self.solve_cv(s['u'], hold, hold_g, exact=True)
                if accept(r2) or max(abs(np.asarray(r2['eq']))) < max(abs(np.asarray(r['eq']))):
                    r = r2
        return r


def replay9(m, result, full=False, c6ref=None):
    """Exact-property replay of a Fixed9 solution through calc(), segments and the stream ledger."""
    a = np.array(result['u']); f = a[:6]; p = a[6:]
    d = m.des
    pressure = [d[0], p[0], p[1], d[3], p[2], d[5], p[3], p[4]]
    left, B, hp = m.pars[:3]
    h = hp + (left + B @ f) / f
    t = [Th(fluids[j], p[j], h[i]) - C for i, j in enumerate(levels)]
    mix = []
    for i in [0, 2]:
        mix.append(Th(pr, p[i // 2], h[i:i + 2] @ f[i:i + 2] / sum(f[i:i + 2])) - C)
    r = calc(pressure, returns=mix + t[4:], ends=m.ends, swout=12., N=0, eta=m.eta, drive=m.motor, **m.kwp)
    if abs(r['net_MW'] - result['net_MW']) > 5e-6:
        raise ValueError(f"replay mismatch {r['net_MW']} vs {result['net_MW']}")
    br = {}; bl = blocks(r)
    for i, k in enumerate(tags):
        part = k[1:] or None
        block = bl[k[0]]; b = (*block[:6], t[i] + C, block[7])
        row = segment(b, 96, part=part)
        fine = segment(b, 384 if full else 192, part=part)
        row.update(fine_min_K=fine['min_K'], fine_location=fine['pinch_fraction_from_cold'],
                   fine_UA_delta=fine['UA_MW_K'] - m.areas[k],
                   superheat=t[i] + C - sat(levels[i], p[levels[i]]), sh_floor=m.sh[i],
                   area_error=row['UA_MW_K'] - m.areas[k], flow_error=row['m_kg_s'] - f[i])
        br[k] = row
    c1 = cooler(**m.kw)
    bal = ledger(r, br, (c1['out_C'] - m.kw['water']) if c1['feasible'] else 10.)
    # Seawater services (v0.8 rule: available UA and water are 1.20 x the v0.8 nominal requirement).
    ref6 = load8('restoration')['nominal']['water_checks']
    c6 = {}
    for k, v in bal['water'].items():
        if k == 'C1':
            continue
        maxua = 1.20 * ref6[k]['profile_UA_MW_K']; cap = 1.20 * ref6[k]['water_kg_s']
        c6[k] = dict(max_UA=maxua, max_water=cap, UA=v['profile_UA_MW_K'], water=v['water_kg_s'],
                     fraction=v['profile_UA_MW_K'] / maxua, gap=v['min_gap_K'], water_margin=cap - v['water_kg_s'],
                     duty_MW=v['duty_MW'])
    c6ok = m.approach != 6. or all(q['fraction'] <= 1 + 1e-6 and q['water_margin'] >= -1e-5 and q['gap'] >= 2 - 1e-6
                                   for q in c6.values())
    audit = dict(max_UA_error=max(abs(q['area_error']) for q in br.values()),
                 min_gap=min(q['fine_min_K'] for q in br.values()),
                 min_sh_margin=min(q['superheat'] - q['sh_floor'] for q in br.values()),
                 max_flow_error=max(abs(q['flow_error']) for q in br.values()),
                 min_motor_margin=min(m.rating - r['motor_MW']),
                 max_unit_mass=bal['max_unit_mass_kg_s'], max_unit_energy=bal['max_unit_residual_MW'],
                 max_component=max(abs(x) for item in bal['units'].values() for x in item['components_mol_s']),
                 max_loop=max(abs(q['residual_MW']) for q in bal['cycles'].values()),
                 global_MW=bal['global_residual_MW'], global_mass=bal['global_mass_kg_s'],
                 PR_cooler_vapour=r['PR_aftercooler_indicator'])
    ok = (max(audit['max_UA_error'], audit['max_flow_error']) < 1e-5 and audit['min_gap'] > 2 - 1e-5
          and audit['min_sh_margin'] > -1e-5 and audit['min_motor_margin'] >= -1e-6
          and max(abs(audit[k]) for k in ['max_unit_mass', 'max_unit_energy', 'max_component', 'max_loop',
                                          'global_MW', 'global_mass']) < 1e-6
          and r['PR_aftercooler_indicator'] < 1e-7 and c1['feasible'] and c6ok)
    out = dict(accepted=bool(ok), net_MW=r['net_MW'], motor_MW=r['motor_MW'], shaft_MW=r['shaft_MW'],
               recovered_MW=r['recovery_MW'], specific_kWh_t=r['kWh_t'], audit=audit, branches=br, c1=c1, c6=c6,
               returns_C=mix + t[4:], P=pressure, flows=r['flows'], discharge_C=r['discharge_C'])
    if full:
        out['ledger'] = bal
        out['calc'] = r
    return out


def accept(res):
    """SLSQP may stop on its iteration limit after reaching a feasible point to tolerance; the exact replay
    (replay9) is the acceptance test, so accept any point with equalities and inequalities satisfied."""
    return bool(res['ok'] or (min(res['margins']) > -1e-6 and max(abs(np.asarray(res['eq']))) < 2e-6))


def compact(r):
    return {k: r[k] for k in ['ok', 'msg', 'nit', 'u', 'net_MW', 'ratios', 'active', 'bound_indices']}


def solve9(m, starts=None, full=False):
    """Multistart SLSQP on smooth maps, then exact-property polish and replay (v0.8 dispatch.solve logic)."""
    if starts is None:
        starts = [m.ref.copy()]
        for delta in [[-.075, -.065, -.02, -.016, -.001, -.003], [.006, .008, .007, .012, .005, .003]]:
            x = m.ref.copy(); x[:6] *= 1 + np.array(delta)
            x[10] = 20. if delta[0] > 0 else 25.
            starts.append(x)
    attempts = []
    for x0 in starts:
        try:
            attempts.append(m.solve(x0))
        except Exception as ex:
            attempts.append(dict(ok=False, msg='solver error ' + str(ex)[:120], nit=0, u=np.array(x0), net_MW=np.nan,
                                 ratios=np.array([np.nan, np.nan]), active={}, bound_indices=[]))
    valid = sorted([q for q in attempts if q['ok']], key=lambda v: v['net_MW'])
    d = dict(success=False, starts=[compact(t) for t in attempts], checks=[])
    done = []
    for row in valid:
        if any(np.max(abs(row['u'] - u) / scales) < .005 for u in done):
            continue
        done.append(row['u'])
        res = m.solve(row['u'], exact=True, ftol=2e-8)
        res['ok'] = accept(res)
        if not res['ok']:
            d['checks'].append(dict(msg=res['msg'], net_MW=res['net_MW'])); continue
        try:
            chk = replay9(m, res, full)
        except Exception as ex:
            d['checks'].append(dict(error=str(ex)[:200])); continue
        if not chk['accepted']:
            d['checks'].append(dict(net_MW=res['net_MW'], audit=chk['audit'])); continue
        d.update(success=True, sol=res, replay=chk)
        break
    return d


# v0.9 design point: B and L evaporation lowered so that 10 K superheat (J06, B19) and a 3 K design
# pinch (B19) hold at the same time; all other pressures as v0.8. Design-mode returns in C.
DES9 = [26., 8.7, 3.0, 20., 2.5, 44.01325, 2.5, 15.]
RET9 = (-7., -30., -56., -83.)


def design9(des=DES9, ret=RET9, kw=None, N=96, ends=ENDS8):
    """Size the six cryogenic conductances at a design point (v0.8 cores.study logic)."""
    kw = proj({} if kw is None else kw)
    r = calc(list(des), returns=ret, ends=ends, swout=12., N=0, **kw)
    bl = blocks(r)
    ua, flows, rows = {}, {}, {}
    for k in tags:
        part = k[1:] or None
        row = segment(bl[k[0]], N, part=part)
        ua[k] = row['UA_MW_K']; flows[k] = row['m_kg_s']
        rows[k] = dict(UA_MW_K=row['UA_MW_K'], m_kg_s=row['m_kg_s'], min_K=row['min_K'], Q_MW=row['Q_MW'],
                       pinch_fraction=row['pinch_fraction_from_cold'], ret_C=row['ret_C'])
    init = np.array([flows[k] for k in tags] + [des[1], des[2], des[4], des[6], des[7]])
    return ua, init, r, rows


def continuation(build, start_u, steps=5, max_halvings=4, verbose=False):
    """Walk a parameter s from 0 to 1. build(s) returns a Fixed9 model; each solve starts from the
    previous accepted solution. Returns (result dict of solve9 at s=1 or last, list of path points)."""
    s, u, path = 0., np.array(start_u, float), []
    ds = 1. / steps
    halv = 0
    last = None
    while s < 1 - 1e-12:
        s_try = min(1., s + ds)
        m = build(s_try)
        d = solve9(m, starts=[u.copy(), m.ref.copy()])
        if d['success']:
            s, u, last = s_try, np.array(d['sol']['u']), d
            path.append(dict(s=s, net_MW=d['sol']['net_MW'], active=list(d['sol']['active'])))
            if verbose:
                print('  s=%.3f net %.4f %s' % (s, d['sol']['net_MW'], list(d['sol']['active'])), flush=True)
            halv = 0
        else:
            halv += 1
            if halv > max_halvings:
                path.append(dict(s=s_try, failed=True))
                return dict(success=False, reached=s, last=last), path
            ds /= 2
    return dict(success=True, reached=1., last=last), path
