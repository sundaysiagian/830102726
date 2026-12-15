"""Equation-oriented building blocks on top of srk.py: an NLP container and state blocks.

state(...) returns the molar enthalpy (and entropy for single-phase vapour) of a stream at
(T, P) with fixed overall composition z, adding its variables and equations to the NLP.
kind='V' or 'L': known single phase (compressor suction/discharge, subcooled liquid).
kind='any': phase decided by the complementarity flash in srk.py (works across dew and
bubble points, so exchanger profiles can cross phase boundaries)."""
import casadi as ca
import numpy as np
from . import srk

INF = np.inf
EPS_CC = 1e-8   # relaxation of the complementarity conditions
M_ROOT = 20.0   # relaxation weight on root selection for an absent phase


class NLP:
    def __init__(self):
        self.x, self.x0, self.lbx, self.ubx, self.xname = [], [], [], [], []
        self.g, self.lbg, self.ubg, self.gname = [], [], [], []
        self.f = 0

    def var(self, name, init, lb=-INF, ub=INF):
        v = ca.SX.sym(name)
        self.x.append(v); self.x0.append(float(init)); self.lbx.append(lb); self.ubx.append(ub); self.xname.append(name)
        return v

    def eq(self, e, name=''):
        self.g.append(e); self.lbg.append(0.0); self.ubg.append(0.0); self.gname.append(name)

    def ineq(self, e, lb=-INF, ub=INF, name=''):
        self.g.append(e); self.lbg.append(lb); self.ubg.append(ub); self.gname.append(name)

    def solve(self, opts=None, **kw):
        o = {'ipopt.print_level': 0, 'print_time': 0, 'ipopt.tol': 1e-9, 'ipopt.max_iter': 3000,
             'ipopt.mu_strategy': 'adaptive', 'ipopt.bound_push': 1e-9, 'ipopt.bound_frac': 1e-9,
             'ipopt.slack_bound_push': 1e-9, 'ipopt.slack_bound_frac': 1e-9}  # keep IPOPT from moving the (consistent) initial point off near-active bounds
        o.update(opts or {})
        S = ca.nlpsol('S', 'ipopt', {'x': ca.vertcat(*self.x), 'f': self.f, 'g': ca.vertcat(*self.g)}, o)
        r = S(x0=self.x0, lbx=self.lbx, ubx=self.ubx, lbg=self.lbg, ubg=self.ubg)
        self.sol = np.array(r['x']).ravel()
        self.status = S.stats()['return_status']
        self.fopt = float(r['f'])
        return self.status

    def value(self, expr):
        f = ca.Function('v', [ca.vertcat(*self.x)], [expr])
        return np.array(f(self.sol)).ravel()


def wilson_K(T, P):
    return [srk.Pc[i] / P * np.exp(5.373 * (1 + srk.w[i]) * (1 - srk.Tc[i] / T)) for i in range(srk.NC)]


def _isnum(v):
    return isinstance(v, (int, float, np.floating))


def state(nlp, name, z, T, P, kind='any', init=None):
    """Add one state block. z, T, P may be numbers or CasADi symbols.
    init: initial point (numbers): u (V/L), or vV, x, y, uL, uV (2P / any).
    Returns h, s and the phase variables."""
    init = init or {}
    symz = not all(_isnum(v) for v in z)
    zz = list(z) if symz else [float(v) for v in z]
    if kind in ('V', 'L'):
        A, B, *_ = srk.AB(zz, T, P)
        u = nlp.var(name + '.u' + kind, init.get('u', 0.8 if kind == 'V' else 0.01), 1e-10, 5)   # Z = B + u, u > 0 keeps log(Z - B) defined
        Z = B + u
        f, f1, f2 = srk.cubic(Z, A, B)
        nlp.eq(f, name + '.cubic')
        nlp.ineq(f1, 0, INF, name + '.root1')
        if not init.get('relax'):   # inflection-side test; dropped for a dense single root on the other side
            nlp.ineq(f2, 0 if kind == 'V' else -INF, INF if kind == 'V' else 0, name + '.root2')
        h = srk.hig(zz, T) + srk.hdep(zz, T, P, Z)
        s = srk.sig(zz, T, P) + srk.sdep(zz, T, P, Z)
        return {'h': h, 's': s, 'vV': 1.0 if kind == 'V' else 0.0, 'Z': Z, 'kind': kind}
    if kind in ('2P', 'dew', 'bub'):
        # 2P: two-phase state (separator, partially condensed stream), 0 <= vV <= 1; at a bound the state
        # sits on its dew or bubble point, and the next step relabels it. dew / bub: saturated vapour / liquid (T or P is the unknown).
        present = [i for i in range(srk.NC) if not (_isnum(zz[i]) and zz[i] == 0)]
        xi = init.get('x', [float(v) if _isnum(v) else 0.25 for v in zz]); yi = init.get('y', xi)
        if kind == 'dew':
            vV = 1.0; y = zz
            x = [nlp.var(f'{name}.x{i}', xi[i], 0, 1) if i in present else 0 for i in range(srk.NC)]
        elif kind == 'bub':
            vV = 0.0; x = zz
            y = [nlp.var(f'{name}.y{i}', yi[i], 0, 1) if i in present else 0 for i in range(srk.NC)]
        else:
            vV = nlp.var(name + '.vV', min(max(init.get('vV', 0.5), 0.0), 1.0), 0.0, 1.0)
            x = [nlp.var(f'{name}.x{i}', xi[i], 0, 1) if i in present else 0 for i in range(srk.NC)]
            y = [nlp.var(f'{name}.y{i}', yi[i], 0, 1) if i in present else 0 for i in range(srk.NC)]
            for i in present[:-1]:
                nlp.eq(zz[i] - (1 - vV) * x[i] - vV * y[i], f'{name}.bal{i}')
            nlp.eq(sum(y) - 1, name + '.sumy')
        if kind != 'bub': nlp.eq(sum(x) - 1, name + '.sumx')
        if kind == 'bub': nlp.eq(sum(y) - 1, name + '.sumy')
        uL = nlp.var(name + '.uL', init.get('uL', 0.01), 1e-10, 5)
        uV = nlp.var(name + '.uV', init.get('uV', 0.8), 1e-10, 5)
        AL, BL, *_ = srk.AB(x, T, P); AV, BV, *_ = srk.AB(y, T, P)
        ZL = BL + uL; ZV = BV + uV
        fL, fL1, fL2 = srk.cubic(ZL, AL, BL); fV, fV1, fV2 = srk.cubic(ZV, AV, BV)
        nlp.eq(fL, name + '.cubicL'); nlp.eq(fV, name + '.cubicV')
        nlp.ineq(fL1, 0, INF, name + '.rootL1'); nlp.ineq(fV1, 0, INF, name + '.rootV1')
        # inflection-side tests (liquid root left of Z = 1/3, vapour right); near the critical region a phase
        # can have a single root on the other side, and the test is dropped for it
        if not init.get('relaxL'): nlp.ineq(fL2, -INF, 0, name + '.rootL2')
        if not init.get('relaxV'): nlp.ineq(fV2, 0, INF, name + '.rootV2')
        lpL = srk.lnphi(x, T, P, ZL); lpV = srk.lnphi(y, T, P, ZV)
        for i in present:
            nlp.eq(y[i] - ca.exp(lpL[i] - lpV[i]) * x[i], f'{name}.eqm{i}')
        hL = srk.hig(x, T) + srk.hdep(x, T, P, ZL); hV = srk.hig(y, T) + srk.hdep(y, T, P, ZV)
        sL = srk.sig(x, T, P) + srk.sdep(x, T, P, ZL); sV = srk.sig(y, T, P) + srk.sdep(y, T, P, ZV)
        return {'h': (1 - vV) * hL + vV * hV, 's': (1 - vV) * sL + vV * sV, 'vV': vV, 'x': x, 'y': y, 'ZL': ZL, 'ZV': ZV, 'kind': kind}
    # two-phase capable block (experimental: may return a spurious single phase near boundaries)
    present = [i for i in range(srk.NC) if not (_isnum(zz[i]) and zz[i] == 0)]
    vV = nlp.var(name + '.vV', init.get('vV', 0.5), 0, 1)
    vL = 1 - vV
    xi = init.get('x', [float(v) if _isnum(v) else 0.25 for v in zz]); yi = init.get('y', xi)
    x = [nlp.var(f'{name}.x{i}', xi[i], 0, 1) if i in present else 0 for i in range(srk.NC)]
    y = [nlp.var(f'{name}.y{i}', yi[i], 0, 1) if i in present else 0 for i in range(srk.NC)]
    beta = nlp.var(name + '.beta', init.get('beta', 1.0), 0, 10)
    sL = nlp.var(name + '.sL', init.get('sL', 0.0), 0, INF)
    sV = nlp.var(name + '.sV', init.get('sV', 0.0), 0, INF)
    uL = nlp.var(name + '.uL', init.get('uL', 0.01), 1e-10, 5)   # Z = B + u, u > 0
    uV = nlp.var(name + '.uV', init.get('uV', 0.8), 1e-10, 5)
    for i in present[:-1]:
        nlp.eq(zz[i] - vL * x[i] - vV * y[i], f'{name}.bal{i}')
    nlp.eq(sum(x) - 1, name + '.sumx'); nlp.eq(sum(y) - 1, name + '.sumy')
    AL, BL, *_ = srk.AB(x, T, P); AV, BV, *_ = srk.AB(y, T, P)
    ZL = BL + uL; ZV = BV + uV
    fL, fL1, fL2 = srk.cubic(ZL, AL, BL); fV, fV1, fV2 = srk.cubic(ZV, AV, BV)
    nlp.ineq(fL - M_ROOT * sL, -INF, 0, name + '.cubicL+'); nlp.ineq(fL + M_ROOT * sL, 0, INF, name + '.cubicL-')
    nlp.ineq(fV - M_ROOT * sV, -INF, 0, name + '.cubicV+'); nlp.ineq(fV + M_ROOT * sV, 0, INF, name + '.cubicV-')
    # root selection; relaxed by the slack of an absent phase (its composition is fictitious)
    nlp.ineq(fL1 + M_ROOT * sL, 0, INF, name + '.rootL1'); nlp.ineq(fL2 - M_ROOT * sL, -INF, 0, name + '.rootL2')
    nlp.ineq(fV1 + M_ROOT * sV, 0, INF, name + '.rootV1'); nlp.ineq(fV2 + M_ROOT * sV, 0, INF, name + '.rootV2')
    lpL = srk.lnphi(x, T, P, ZL); lpV = srk.lnphi(y, T, P, ZV)
    for i in present:
        nlp.eq(y[i] - beta * ca.exp(lpL[i] - lpV[i]) * x[i], f'{name}.eqm{i}')
    nlp.eq(beta - 1 - sV + sL, name + '.beta')   # liquid only: sV > 0, beta > 1; vapour only: sL > 0, beta < 1
    nlp.ineq(vL * sL, -INF, EPS_CC, name + '.ccL'); nlp.ineq(vV * sV, -INF, EPS_CC, name + '.ccV')
    h = vL * (srk.hig(x, T) + srk.hdep(x, T, P, ZL)) + vV * (srk.hig(y, T) + srk.hdep(y, T, P, ZV))
    s = vL * (srk.sig(x, T, P) + srk.sdep(x, T, P, ZL)) + vV * (srk.sig(y, T, P) + srk.sdep(y, T, P, ZV))
    return {'h': h, 's': s, 'vV': vV, 'x': x, 'y': y, 'ZL': ZL, 'ZV': ZV, 'beta': beta, 'kind': 'any'}


def _AB_num(x, T, P):
    A, B = srk.AB([float(v) for v in x], T, P)[:2]
    return float(ca.DM(A)), float(ca.DM(B))


def root_num(x, T, P, kind):
    """Numeric cubic root for initialisation: smallest root for L, largest for V (only root if one)."""
    A, B = _AB_num(x, T, P)
    r = np.roots([1,B-1,A-2*B-3*B**2,B**3+B**2-A*B] if srk.PR else [1,-1,A-B-B*B,-A*B])
    r = sorted([v.real for v in r if abs(v.imag) < 1e-9 and v.real > B])
    Z = r[0] if kind == 'L' else r[-1]
    return Z, Z - B


def root_kind(z, T, P, phase):
    """Block kind for a stable single-phase state labelled phase ('V' or 'L'). A vapour-labelled
    dense supercritical fluid has a single cubic root below the inflection point Z = 1/3 and is
    handled by the 'L' block."""
    if phase == 'L': return 'L'
    Z, _ = root_num(z, T, P, 'V')
    return 'V' if Z >= 1 / 3 else 'L'


def solve_state(z, T, P, kind, init=None):
    """Solve one state block of a given kind at fixed (T, P); used for verification and initialisation."""
    nlp = NLP(); init = dict(init or {})
    if kind in ('V', 'L'):
        init['u'] = root_num(z, T, P, kind)[1]
    else:
        init['uL'] = root_num(init.get('x', z), T, P, 'L')[1]; init['uV'] = root_num(init.get('y', z), T, P, 'V')[1]
    st = state(nlp, 's', z, T, P, kind, init)
    nlp.solve()
    vV = st['vV'] if _isnum(st['vV']) else float(nlp.value(st['vV'])[0])
    return {'h': float(nlp.value(st['h'])[0]), 's': float(nlp.value(st['s'])[0]), 'vV': vV, 'status': nlp.status}


def flash_init(z, T, P, js=None):
    """Solve one state block on its own at fixed (T, P) to get a consistent initial point.
    js: optional result of the site's flashTP (phase, beta, x, y) to start from."""
    nlp = NLP()
    K = wilson_K(T, P)
    if js and js.get('phase') == '2P':
        init = {'vV': js['beta'], 'x': js['x'], 'y': js['y']}
    else:
        vV0 = 1.0 if (js and js.get('phase') == 'V') else 0.0 if js else 0.5
        y0 = np.array([z[i] * K[i] for i in range(4)]); y0 = (y0 / y0.sum()).tolist() if y0.sum() > 0 else list(z)
        x0 = np.array([z[i] / K[i] for i in range(4)]); x0 = (x0 / x0.sum()).tolist()
        if vV0 == 1.0: init = {'vV': 1.0, 'y': list(z), 'x': x0, 'beta': 0.8, 'sL': 0.2}
        elif vV0 == 0.0: init = {'vV': 0.0, 'x': list(z), 'y': y0, 'beta': 1.2, 'sV': 0.2}
        else: init = {'vV': 0.5, 'x': x0, 'y': y0}
    init['uL'] = root_num(init['x'], T, P, 'L')[1]; init['uV'] = root_num(init['y'], T, P, 'V')[1]
    st = state(nlp, 'f', z, T, P, 'any', init)
    nlp.solve()
    names = nlp.xname
    sol = dict(zip(names, nlp.sol))
    out = {'vV': sol['f.vV'], 'beta': sol['f.beta'], 'sL': sol['f.sL'], 'sV': sol['f.sV'], 'uL': sol['f.uL'], 'uV': sol['f.uV'],
           'x': [sol.get(f'f.x{i}', 0.0) for i in range(4)], 'y': [sol.get(f'f.y{i}', 0.0) for i in range(4)],
           'h': float(nlp.value(st['h'])[0]), 'status': nlp.status}
    return out
