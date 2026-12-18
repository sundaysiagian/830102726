#!/usr/bin/env python3
"""Plant-side runs of model v10 for the let-down devices (equipment 25-31): the SR liquid expander 25-CT-101 and its
JT bypass 25-PV-1282B, the LR JT valve, and the four PR level valves lv1-lv4.

    cd <repo> && OMP_NUM_THREADS=1 python3 -I equipment/tools/ws2d/v10runs.py <task>
    tasks: base | prices | dist | expander | expcont | soc | socexp | wide    (results: equipment/tools/ws2d/runs/<task>.json)

Every run starts from the corrected mode I optimum (model/v10/results/mode_I_released.json through loops.start(),
Peng-Robinson: composition.choose('PR')). Each point is the plant NLP of that start, warm-started, checked with the
site flash (valid = phases agree, PR liquid at the condenser outlet, model power = site power within 1 kW). A point
that is not valid on the fast path, with only plain variables (or flows given as a ratio to the feed) held, is
solved again by rebuilding v10 at its operating point (loops.solve_free); for seawater cases the rebuild start has
its PR discharge pressure raised to the condensing limit + 0.02 bar when it lies below it (warm-case start rule,
model/v10/ws6_sens.py). Nothing is written to model/v10/results.

Valve flows. v10 has one valve per PR level (valves pr1, pr2) and splits each level between the NG precooler core
(branch variable F.NGPC-MP / F.NGPC-LP, set by that core's duty) and the refrigerant precooler core (F.pr1 - F.NGPC-MP,
F.pr2 - F.NGPC-LP). The four level valves lv1-lv4 carry these four branch flows.

Holds. 'F.x' a v10 variable; 'R:F.x' the flow as a ratio to the feed (held as F.x = R * feed of the case);
'D:a|b' the difference a - b of two variables (an extra equality row); 'SH:c' the superheat row c.superheat of
cold stream c held at a value (bounds of the row; rebuild: p['shmin'][c]).

Expander. In the v10 basis the SR lets down through the bypass (isenthalpic valve sr). With the expander in line a
fraction phi of F.sr passes the expander: the SR let-down equation 'sr.valve' (h_out - h_in) / 1e3 = 0 becomes
(h_out - h_in) / 1e3 = -phi w / 1e3, w = eta (h_in - h_s(P_out)) the specific work of the expander at its inlet state
(T_ng4, P_SR,h - 2.5 bar) and outlet pressure (P_SR,l + 0.2 bar), Peng-Robinson (site thermo.js expand). w is
updated from the solved state and the plant re-solved until it moves by less than 0.01 J/mol. The site check runs
with the site model's SR expander at the same effective efficiency (phi eta), so the audit compares like with like.
The recovered power phi F.sr w eta_gen is credited at the electricity value of the power island.
"""
import os, sys, json, time, pathlib
for _k in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS'):
    os.environ[_k] = '1'
ROOT = pathlib.Path(__file__).resolve().parents[3]
V10 = ROOT / 'model' / 'v10'
sys.path.insert(0, str(V10))
from copy import deepcopy
import numpy as np
import casadi as ca
import loops                                   # noqa: E402  (imports composition -> choose('PR'))
from loops import Fast, reconstruction, solve_free, good, at_d, OPV, ACCEPT, col
import plant
from optim.mfc import mfc as MFCMOD, site

OUT = pathlib.Path(__file__).resolve().parent / 'runs'
OUT.mkdir(exist_ok=True)
K0 = 273.15
CE = plant.costs(1.0, 0, [0, 1, 0, 0])['I']          # USD/h per MW shaft (130.59)
CE_E = CE * plant.MOTOR                              # USD/h per MWe delivered by a generator (motor demand offset)
ETA_GEN = 0.95                                       # [ASUMSI] generator + drive efficiency of 25-CT-101
ETA_EXP = 0.80                                       # [ASUMSI] isentropic efficiency (v10 p['etaExp'] = 0.8)

# ---- expander hook: the SR let-down row is shifted by the expander work in every model built while EXPW is set
EXPW = {'w': 0.0}
_build = MFCMOD.MFC.build


def _build_exp(self):
    _build(self)
    if EXPW['w']:
        i = self.nlp.gname.index('sr.valve')
        self.nlp.lbg[i] = self.nlp.ubg[i] = -EXPW['w'] / 1e3


MFCMOD.MFC.build = _build_exp

NAMES = sorted(set(OPV) | {'F.NGPC-MP', 'F.NGPC-LP', 'pr1.Tv', 'pr2.Tv', 'lr.Tv', 'sr.Tv', 'pr1.Tdew', 'pr2.Tdew',
                           'lr.Tdew', 'sr.Tdew', 'pr1.Tout', 'pr2.Tout', 'lr.Tout', 'sr.Tout', 'feed'})
DPSW, DPHOT, DPCOLD = 0.5, 0.5, 0.2


def valve_states(v):
    """Inlet and outlet of the four v10 let-down valves at one solved point (K, bar, mol/s)."""
    out = {}
    for ck, cyc, k, lev, F in (('pr1', 'pr', 1, 'Pm', v['F.pr1']), ('pr2', 'pr', 2, 'Pl', v['F.pr2']),
                               ('lr', 'lr', 3, 'Pl', v['F.lr']), ('sr', 'sr', 4, 'Pl', v['F.sr'])):
        out[ck] = dict(T1=v['Tng%d' % k], P1=v[cyc + '.Ph'] - DPSW - DPHOT * k, P2=v[f'{cyc}.{lev}'] + DPCOLD,
                       T2=v[ck + '.Tv'], F=F, superheat=v[ck + '.Tout'] - v[ck + '.Tdew'])
    b = dict(lv1=v['F.NGPC-MP'], lv3=v['F.pr1'] - v['F.NGPC-MP'], lv2=v['F.NGPC-LP'], lv4=v['F.pr2'] - v['F.NGPC-LP'])
    return out, b


class Plant:
    def __init__(self):
        self.F = Fast('pr')
        self.P = P = self.F.P
        self.m0 = self.F.m0
        self.xn = P.n.xname
        self.FN = float(P.x0[self.xn.index('feed')])
        self.J0 = self.F.r0['J']
        self.isv = P.names.index('sr.valve')
        self.keys = list(self.m0.W)
        self.Wf = ca.Function('W', [P.x], [ca.vertcat(*[self.m0.W[k] for k in self.keys])])
        self.solvers = {}
        self.base = self.point(P.x0, dict(src='base', valid=True, J=self.J0, status='base'))

    # ---------------------------------------------------------------- expressions
    def expr(self, name):
        x = self.P.x; xi = self.xn.index
        if name.startswith('D:'):
            a, b = name[2:].split('|'); return x[xi(a)] - x[xi(b)]
        if name.startswith('R:'):
            return x[xi(name[2:])] / x[xi('feed')]
        if name.startswith('SH:'):
            c = name[3:]; return x[xi(c + '.Tout')] - x[xi(c + '.Tdew')]
        return x[xi(name)]

    def value(self, name, z):
        return float(ca.Function('e', [self.P.x], [self.expr(name)])(z))

    def solver(self, names):
        key = tuple(names)
        if key not in self.solvers:
            g = ca.vertcat(self.P.g, *[self.expr(h) for h in names]) if names else self.P.g
            self.solvers[key] = ca.nlpsol('h%d' % len(self.solvers), 'ipopt', {'x': self.P.x, 'f': self.P.n.f, 'g': g},
                                          dict(loops.FAST_OPTS, **{'ipopt.max_iter': 300}))
        return self.solvers[key]

    def point(self, z, rec):
        v = {k: float(z[self.xn.index(k)]) for k in NAMES}
        Wv = col(self.Wf(z)) / 1e6
        W = dict(zip(self.keys, Wv.tolist()))
        vs, br = valve_states(v)
        rec.update(x=v, W=W, W_MW=float(Wv.sum()), valves=vs, branches=br)
        return rec

    # ---------------------------------------------------------------- one plant optimum
    def solve(self, d=(0., 0., 0., 0.), hold=None, x0=None, rebuild=True, expw=0.0, phieta=0.0):
        """Plant optimum under d = (feed fraction, dTsw K, dTin K, N2 shift) with hold {name: value}; expw = phi w
        (J/mol) shifts the SR let-down row (expander), phieta the effective efficiency for the site check."""
        hold = dict(hold or {})
        P = self.P
        dd = (d[0] * self.FN, d[1], d[2], d[3])
        l, h = P.bounds(dd)
        a = P.nn
        l[self.isv] = h[self.isv] = -expw / 1e3
        plain = {}
        rows = []
        for k, val in hold.items():
            if k.startswith('R:'):
                plain[k[2:]] = val * self.FN * (1 + d[0])
            elif k.startswith('SH:'):
                i = P.names.index(k[3:] + '.superheat'); l[i] = h[i] = val; rows.append(k)
            elif k in self.xn:
                plain[k] = val
            else:
                rows.append(k)
        for k, val in plain.items():
            i = self.xn.index(k); l[i] = h[i] = val
        ex = [k for k in rows if not k.startswith('SH:')]
        S = self.solver(ex)
        lg = np.r_[l[a:], [hold[k] for k in ex]]; ug = np.r_[h[a:], [hold[k] for k in ex]]
        sol = S(x0=P.x0 if x0 is None else x0, lbx=l[:a], ubx=h[:a], lbg=lg, ubg=ug)
        z = col(sol['x']); st = S.stats()['return_status']
        v = col(P.V(z)); vio = float(max(0., max(l - v), max(v - h)))
        vio = max([vio] + [abs(self.value(k, z) - hold[k]) for k in ex])
        rec = dict(src='fast', status=st, ok=bool(st in ACCEPT and vio < 1e-6), violation=vio, d=list(d), hold=hold, expw=expw)
        if rec['ok']:
            bp = self.m0.base['p']; keep = (bp.get('srExpander'), bp.get('etaExp'))
            if phieta: bp['srExpander'], bp['etaExp'] = True, phieta
            try: au = P.audit(z)
            finally: bp['srExpander'], bp['etaExp'] = keep
            rec.update(J=float(P.J(z)), mismatch=[str(t) for t in au['mismatch']], dW_kW=float(au['dW']) * 1000, prLiq=au['pr_phase'])
            rec['valid'] = (not au['mismatch']) and abs(rec['dW_kW']) < 1 and au['pr_phase'] in ('L', '2P')
            rec['active'] = [P.names[i] + ('+' if h[i] - v[i] < v[i] - l[i] else '-')
                             for i in np.where((h > l) & (np.minimum(h - v, v - l) < 1e-5))[0]
                             if loops._KEEP.search(P.names[i]) and not loops._DROP.search(P.names[i])]
            self.point(z, rec)
            if rec['valid']: return z, rec
        if rebuild and not ex:
            return None, self.rebuild(d, plain, hold, expw, phieta, rec)
        return None, rec

    def rebuild(self, d, plain, hold, expw, phieta, fast):
        p = at_d(reconstruction(self.m0), d)
        lim = plant.pr_limit(p)
        if p['pr']['Ph'] < lim - 1e-3: p['pr'] = dict(p['pr'], Ph=lim + 0.02)     # warm-case start rule (WS6)
        sh = {k[3:]: v for k, v in hold.items() if k.startswith('SH:')}
        if sh: p['shmin'] = dict(p.get('shmin', {}), **sh)
        if phieta: p['srExpander'], p['etaExp'] = True, phieta
        p = loops.with_fix(p, plain)
        EXPW['w'] = expw
        try:
            m, r = solve_free(p, extra=self.F.r0.get('extra', {}), fix=plain or None, log=lambda *s: None)
        finally:
            EXPW['w'] = 0.0
        rr = dict(src='rebuild', status=r.get('status'), ok=bool(r.get('ok')), d=list(d), hold=hold, expw=expw,
                  fast=dict(status=fast.get('status'), valid=fast.get('valid')))
        if r.get('ok'):
            xn = m.nlp.xname; zz = np.asarray(m.nlp.sol)
            v = {k: float(zz[xn.index(k)]) for k in NAMES}
            W = {k: float(m.val(m.W[k])) / 1e6 for k in m.W}
            vs, br = valve_states(v)
            rr.update(valid=good(r), J=r['J'], mismatch=r.get('mismatch'), dW_kW=r.get('dW_kW'), prLiq=r.get('prLiq'),
                      active=loops.plant_active(m), x=v, W=W, W_MW=sum(W.values()), valves=vs, branches=br)
            if sh:      # a superheat held through its lower bound: valid only if it stays at the bound
                rr['sh_at_bound'] = all(abs(vs[c]['superheat'] - val) < 1e-3 for c, val in sh.items())
                rr['valid'] = rr['valid'] and rr['sh_at_bound']
        return rr


def dump(name, obj):
    def scal(x):
        if isinstance(x, (np.ndarray, np.generic)): return x.tolist()
        raise TypeError(type(x))
    (OUT / f'{name}.json').write_text(json.dumps(obj, indent=1, default=scal) + '\n')


def load(name):
    f = OUT / f'{name}.json'
    return json.loads(f.read_text()) if f.exists() else {}


# ------------------------------------------------------------------------------------------------ tasks
def task_base(PL):
    dump('base', dict(method=__doc__, J=PL.J0, FN=PL.FN, point=PL.base, shadow=PL.F.shadow(), CE=CE, CE_e=CE_E,
                      eta=PL.F.p0['eta'], p=PL.F.p0))
    print('base', PL.J0, PL.base['branches'])


# Unit DOFs: the flow through each device, held at x* (1 + k delta); the rest of the plant re-optimised.
PRICE = [('F.NGPC-MP', (-3, -2, -1, 1, 2, 3)), ('D:F.pr1|F.NGPC-MP', (-3, -2, -1, 1, 2, 3)),
         ('F.NGPC-LP', (-3, -2, -1, 1, 2, 3)), ('D:F.pr2|F.NGPC-LP', (-3, -2, -1, 1, 2, 3)),
         ('F.pr1', (-3, -2, -1, 1, 2, 3)), ('F.pr2', (-3, -2, -1, 1, 2, 3)),
         ('F.lr', (-3, -2, -1, 1, 2, 3)), ('F.sr', (-3, -2, -1, 1, 2, 3))]
DELTA = 0.005


def task_prices(PL):
    res = load('prices')
    for var, ks in PRICE:
        if var in res: continue
        x0 = PL.value(var, PL.P.x0)
        delta = DELTA * x0
        rows = [dict(k=0, v=x0, **PL.base)]
        for sgn in (1, -1):
            zf = PL.P.x0
            for k in sorted([k for k in ks if k * sgn > 0], key=abs):
                z, rec = PL.solve(hold={var: x0 + k * delta}, x0=zf)
                rec.update(k=k, v=x0 + k * delta)
                rows.append(rec)
                print('price', var, k, rec.get('src'), rec.get('valid'), round(rec.get('J', float('nan')), 3), rec.get('active'), flush=True)
                if not rec.get('ok'): break
                if z is not None: zf = z
        rows.sort(key=lambda r: r['k'])
        res[var] = dict(var=var, x0=x0, delta=delta, points=rows)
        dump('prices', res)


DIST = [('Tsw9', (0., -3., 0., 0.)), ('Tsw15', (0., 3., 0., 0.)), ('feed-5', (-0.05, 0., 0., 0.)), ('feed+5', (0.05, 0., 0., 0.)),
        ('feed-10', (-0.10, 0., 0., 0.)), ('feed+10', (0.10, 0., 0., 0.))]
SOCD = ['nominal', 'Tsw9', 'Tsw15', 'feed-10', 'feed+10']


def task_dist(PL):
    res = {'nominal': PL.base}
    zs = {'nominal': PL.P.x0}
    for tag, d in DIST:
        x0 = zs.get('feed+5') if tag == 'feed+10' else zs.get('feed-5') if tag == 'feed-10' else None
        z, rec = PL.solve(d=d, x0=x0)
        res[tag] = rec; zs[tag] = z
        print('dist', tag, rec.get('src'), rec.get('valid'), rec.get('J'), rec.get('active'), flush=True)
        dump('dist', res)


def exp_work(v, phi, eta, z_sr):
    """Specific expander work (J/mol of SR in the loop, phi of it through the expander) at a solved state."""
    T1, P1, P2 = v['Tng4'], v['sr.Ph'] - DPSW - 4 * DPHOT, v['sr.Pl'] + DPCOLD
    e = site.call('expand', pts=[[list(z_sr), T1, P1 * 1e5, P2 * 1e5, eta]])[0]
    return phi * float(e['w'])


def exp_solve(PL, phi, eta, d=(0., 0., 0., 0.), hold=None, x0=None, w0=None, rebuild=True):
    """Plant optimum with a fraction phi of the SR through the expander (fixed-point on the specific work)."""
    zsr = PL.F.p0['sr']['z']
    v = PL.base['x'] if w0 is None else None
    w = w0 if w0 is not None else exp_work(v, phi, eta, zsr)
    z = x0; rec = {}
    for it in range(8):
        z1, rec = PL.solve(d=d, hold=hold, x0=z, expw=w, phieta=phi * eta, rebuild=rebuild)
        if not rec.get('ok') or 'x' not in rec: break
        w1 = exp_work(rec['x'], phi, eta, zsr)
        rec['iter'] = it; rec['w_used'] = w; rec['w_state'] = w1
        if z1 is not None: z = z1
        if abs(w1 - w) < 0.01: break
        w = w1
    if rec.get('ok') and 'x' in rec:
        F = rec['x']['F.sr']
        rec['W_exp_MW'] = F * rec['w_used'] / 1e6
        rec['P_gen_MWe'] = rec['W_exp_MW'] * ETA_GEN
        rec['credit_USD_h'] = rec['P_gen_MWe'] * CE_E
        rec['J_net'] = rec['J'] - rec['credit_USD_h']
    return z, rec


def task_expander(PL):
    """Expander share phi = 0 ... 1 at eta 0.80; eta 0.75 / 0.85 at phi = 1; phi = 1 under the disturbances."""
    res = load('expander')
    res.setdefault('phi', {})
    z = PL.P.x0
    for phi in (0.25, 0.5, 0.75, 1.0):
        k = f'{phi:.2f}'
        if k in res['phi']: continue
        z1, rec = exp_solve(PL, phi, ETA_EXP, x0=z)
        res['phi'][k] = rec
        if z1 is not None: z = z1
        print('exp phi', phi, rec.get('src'), rec.get('valid'), rec.get('J'), rec.get('J_net'), rec.get('W_exp_MW'), flush=True)
        dump('expander', res)
    res.setdefault('eta', {})
    for eta in (0.75, 0.85):
        k = f'{eta:.2f}'
        if k in res['eta']: continue
        z1, rec = exp_solve(PL, 1.0, eta, x0=z)
        res['eta'][k] = rec
        print('exp eta', eta, rec.get('src'), rec.get('valid'), rec.get('J'), rec.get('J_net'), flush=True)
        dump('expander', res)
    res.setdefault('dist', {})
    dist = load('dist')
    for tag, d in DIST:
        if tag in res['dist']: continue
        if tag in ('feed+10', 'feed-10'):
            z0 = None
        else:
            z0 = None
        z1, rec = exp_solve(PL, 1.0, ETA_EXP, d=d, x0=z0, w0=exp_work(dist[tag]['x'], 1.0, ETA_EXP, PL.F.p0['sr']['z']) if tag in dist and 'x' in dist[tag] else None)
        if not rec.get('valid') and tag.startswith('feed'):
            half = (d[0] / 2, 0., 0., 0.)
            zh, _ = exp_solve(PL, 1.0, ETA_EXP, d=half)
            z1, rec = exp_solve(PL, 1.0, ETA_EXP, d=d, x0=zh)
        res['dist'][tag] = rec
        print('exp dist', tag, rec.get('src'), rec.get('valid'), rec.get('J'), rec.get('J_net'), flush=True)
        dump('expander', res)


# Candidate CVs per unit; noise: flow 1 %, ratio sqrt(2) %, temperature (superheat) 1 K, high-side pressure 1 bar.
# A CV that sits on an active constraint (superheat >= 10 K, P_SR,h <= 60 bar) is held at the limit plus its noise
# (back-off), and tested at setpoint and setpoint +- noise.
CVS = {
    'lv1': ['F.NGPC-MP', 'R:F.NGPC-MP', 'SH:pr1'],
    'lv3': ['D:F.pr1|F.NGPC-MP', 'F.pr1', 'R:F.pr1'],
    'lv2': ['F.NGPC-LP', 'R:F.NGPC-LP', 'SH:pr2'],
    'lv4': ['D:F.pr2|F.NGPC-LP', 'F.pr2', 'R:F.pr2'],
    'lr-jt': ['F.lr', 'R:F.lr', 'SH:lr'],
    'sr-byp': ['F.sr', 'R:F.sr', 'SH:sr', 'sr.Ph'],
}
CVS_EXP = ['F.sr', 'R:F.sr', 'SH:sr', 'sr.Ph']


def setpoint_noise(PL, cv):
    c0 = PL.value(cv, PL.P.x0)
    if cv.startswith('SH:'): return 10.0 + 1.0, 1.0
    if cv == 'sr.Ph': return 60.0 - 1.0, 1.0
    if cv.startswith('R:'): return c0, 0.01 * np.sqrt(2) * abs(c0)
    return c0, 0.01 * abs(c0)


def case_optima(PL, exp=False):
    D = dict(DIST)
    out, zs = {}, {}
    for tag in SOCD:
        if tag == 'nominal' and not exp:
            z, rec = PL.P.x0, dict(PL.base)
        else:
            d = D.get(tag, (0., 0., 0., 0.))
            if exp and tag.startswith('feed'):
                z, rec, _ = exp_cont(PL, d[0])
                if z is None:
                    z, rec = exp_solve(PL, 1.0, ETA_EXP, d=d)
            elif exp:
                z, rec = exp_solve(PL, 1.0, ETA_EXP, d=d)
                if not rec.get('valid') and tag.startswith('feed'):
                    zh, _ = exp_solve(PL, 1.0, ETA_EXP, d=(d[0] / 2, 0, 0, 0)); z, rec = exp_solve(PL, 1.0, ETA_EXP, d=d, x0=zh)
            else:
                z, rec = PL.solve(d=d)
                if not rec.get('valid') and tag.startswith('feed'):
                    zh, _ = PL.solve(d=(d[0] / 2, 0, 0, 0)); z, rec = PL.solve(d=d, x0=zh)
        out[tag] = rec; zs[tag] = z
        print('opt', tag, exp, rec.get('src'), rec.get('valid'), rec.get('J'), flush=True)
    return out, zs


def task_soc(PL, exp=False):
    name = 'socexp' if exp else os.environ.get('WS2D_SOC_NAME', 'soc')
    res = load(name)
    D = dict(DIST); D['nominal'] = (0., 0., 0., 0.)
    opt, zs = case_optima(PL, exp)
    res['_optimum'] = {k: {kk: v.get(kk) for kk in ('J', 'J_net', 'valid', 'src', 'active', 'x', 'valves', 'branches', 'W_exp_MW', 'credit_USD_h', 'w_used')} for k, v in opt.items()}
    dump(name, res)
    cvs = {'sr-exp': CVS_EXP} if exp else CVS
    only = os.environ.get('WS2D_SOC_UNITS')
    if only and not exp: cvs = {u: c for u, c in cvs.items() if u in only.split(',')}
    pick = os.environ.get('WS2D_SOC_CVS')          # JSON {unit: [cv, ...]}: a subset of the candidates (time limit)
    if pick:
        pick = json.loads(pick); cvs = {u: [c for c in cvs[u] if c in pick[u]] for u in cvs if u in pick}
    for unit, cands in cvs.items():
        out = res.get(unit, {})
        for cv in cands:
            if cv in out: continue
            sp, s = setpoint_noise(PL, cv)
            rows = []
            for tag in SOCD:
                o = opt[tag]
                if not o.get('valid'):
                    rows.append(dict(case=tag, note='no valid optimum')); continue
                got = {}
                for sgn in (0, 1, -1):
                    x0 = got[0][0] if sgn and got.get(0) and got[0][0] is not None else zs[tag]
                    hold = {cv: sp + sgn * s}
                    if exp:
                        z, rec = exp_solve(PL, 1.0, ETA_EXP, d=D[tag], hold=hold, x0=x0, w0=o.get('w_used'))
                    else:
                        z, rec = PL.solve(d=D[tag], hold=hold, x0=x0)
                    got[sgn] = (z if rec.get('valid') else None, rec)
                for sgn in (0, 1, -1):
                    rec = got[sgn][1]
                    Jk = 'J_net' if exp else 'J'
                    L = (rec[Jk] - o[Jk]) if rec.get('valid') else None
                    rows.append(dict(case=tag, setpoint=sp, noise=sgn * s, value=sp + sgn * s, valid=rec.get('valid'), src=rec.get('src'),
                                     status=rec.get('status'), J=rec.get(Jk), loss=L, active=rec.get('active'),
                                     valves=rec.get('valves'), branches=rec.get('branches')))
                    print('soc', unit, cv, tag, sgn, rec.get('src'), rec.get('valid'), None if L is None else round(L, 3), flush=True)
            out[cv] = dict(cv=cv, setpoint=sp, sigma=s, nominal_value=PL.value(cv, PL.P.x0), rows=rows)
            res[unit] = out
            dump(name, res)


EXPZ = {}


def exp_cont(PL, target, step=0.01):
    """Expander plant optimum at feed fraction target, by continuation in the feed from the nominal expander optimum
    (fast path only, warm start from the previous step); returns (z, rec, path) with the last valid step."""
    if 'nom' not in EXPZ:
        z = PL.P.x0
        for phi in (0.25, 0.5, 0.75, 1.0):
            z1, r = exp_solve(PL, phi, ETA_EXP, x0=z, rebuild=False)
            if r.get('valid') and z1 is not None: z = z1
        if not (r.get('valid') and z1 is not None):
            z1, r = exp_solve(PL, 1.0, ETA_EXP, x0=z)
        print('expcont nominal', r.get('src'), r.get('valid'), r.get('J_net'), z1 is not None, flush=True)
        EXPZ['nom'] = (z1 if z1 is not None else z, r)
    z, rec = EXPZ['nom']
    n = int(round(abs(target) / step)); sg = 1 if target > 0 else -1
    path = []
    for k in range(1, n + 1):
        d = (sg * k * step, 0., 0., 0.)
        z1, r = exp_solve(PL, 1.0, ETA_EXP, d=d, x0=z, w0=rec.get('w_used'), rebuild=False)
        path.append(dict(f=d[0], valid=r.get('valid'), J_net=r.get('J_net'), status=r.get('status')))
        if not r.get('valid') or z1 is None: break
        z, rec = z1, r
    rec = dict(rec, route='continuation in feed from the nominal expander optimum, step %.2f' % step)
    return (z if abs(rec['d'][0] - target) < 1e-9 else None), rec, path


def task_expcont(PL):
    res = load('expcont')
    for tag, tgt in (('feed-5', -0.05), ('feed+5', 0.05), ('feed-10', -0.10), ('feed+10', 0.10)):
        if tag in res: continue
        z, rec, path = exp_cont(PL, tgt)
        rec['path'] = path; rec['reached'] = abs(rec['d'][0] - tgt) < 1e-9
        res[tag] = rec
        print('expcont', tag, rec['reached'], rec.get('valid'), rec.get('J_net'), rec.get('active'), flush=True)
        dump('expcont', res)


WIDE = ('F.NGPC-MP', 'D:F.pr1|F.NGPC-MP', 'F.NGPC-LP', 'D:F.pr2|F.NGPC-LP', 'F.lr', 'F.sr')
WFR = (0.02, 0.05, 0.10, 0.20, 0.35)


def task_wide(PL):
    """The unit flows held over a wide range (fractions of x*), outward from the optimum with warm starts, to find
    where the plant can no longer hold its limits (the ends of the unit's feasible range)."""
    res = load('wide')
    for var in WIDE:
        if var in res: continue
        x0 = PL.value(var, PL.P.x0)
        rows = [dict(f=0.0, v=x0, **PL.base)]
        for sgn in (1, -1):
            zf = PL.P.x0
            for f in WFR:
                z, rec = PL.solve(hold={var: x0 * (1 + sgn * f)}, x0=zf)
                rec.update(f=sgn * f, v=x0 * (1 + sgn * f))
                rows.append(rec)
                print('wide', var, sgn * f, rec.get('src'), rec.get('valid'), round(rec.get('J', float('nan')), 2), flush=True)
                if not rec.get('valid'): break
                if z is not None: zf = z
        rows.sort(key=lambda r: r['f'])
        res[var] = dict(var=var, x0=x0, points=rows)
        dump('wide', res)


if __name__ == '__main__':
    t0 = time.perf_counter()
    tasks = sys.argv[1:] or ['base', 'prices', 'dist', 'expander', 'soc', 'socexp']
    PL = Plant()
    print('plant ready', round(time.perf_counter() - t0, 1), 's', PL.J0, flush=True)
    for t in tasks:
        dict(base=task_base, prices=task_prices, dist=task_dist, expander=task_expander, soc=task_soc,
             socexp=lambda P: task_soc(P, exp=True), wide=task_wide, expcont=task_expcont)[t](PL)
        print('done', t, round(time.perf_counter() - t0, 1), 's', flush=True)
