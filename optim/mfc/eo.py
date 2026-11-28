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
             'ipopt.mu_strategy': 'adaptive'}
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


def state(nlp, name, z, T, P, kind='any', init=None):
    """init: dict with optional keys T, P, vV, x, y, ZL, ZV (numbers) for the initial point."""
    init = init or {}
    zz = [float(v) for v in z]
    if kind in ('V', 'L'):
        A, B, *_ = srk.AB(zz, T, P)
        Zi = init.get('ZV' if kind == 'V' else 'ZL', 0.9 if kind == 'V' else 0.05)
        u = nlp.var(name + '.u' + kind, max(Zi - init.get('B', 0.0), 1e-3), 1e-10, 5)   # Z = B + u, u > 0 keeps log(Z - B) defined
        Z = B + u
        f, f1, f2 = srk.cubic(Z, A, B)
        nlp.eq(f, name + '.cubic')
        nlp.ineq(f1, 0, INF, name + '.root1')
        nlp.ineq(f2, 0 if kind == 'V' else -INF, INF if kind == 'V' else 0, name + '.root2')
        h = srk.hig(zz, T) + srk.hdep(zz, T, P, Z)
        s = srk.sig(zz, T, P) + srk.sdep(zz, T, P, Z)
        return {'h': h, 's': s, 'vV': 1.0 if kind == 'V' else 0.0, 'Z': Z}
    if kind == '2P':
        # known two-phase state (separator, partially condensed exchanger outlet): no slacks
        present = [i for i in range(srk.NC) if zz[i] > 0]
        vV = nlp.var(name + '.vV', init.get('vV', 0.5), -0.2, 1.2)   # validity 0 < vV < 1 checked after the solve
        vL = 1 - vV
        xi = init.get('x', zz); yi = init.get('y', zz)
        x = [nlp.var(f'{name}.x{i}', xi[i], 0, 1) if i in present else 0 for i in range(srk.NC)]
        y = [nlp.var(f'{name}.y{i}', yi[i], 0, 1) if i in present else 0 for i in range(srk.NC)]
        uL = nlp.var(name + '.uL', init.get('uL', 0.01), 1e-10, 5)
        uV = nlp.var(name + '.uV', init.get('uV', 0.8), 1e-10, 5)
        for i in present[:-1]:
            nlp.eq(zz[i] - vL * x[i] - vV * y[i], f'{name}.bal{i}')
        nlp.eq(sum(x) - 1, name + '.sumx'); nlp.eq(sum(y) - 1, name + '.sumy')
        AL, BL, *_ = srk.AB(x, T, P); AV, BV, *_ = srk.AB(y, T, P)
        ZL = BL + uL; ZV = BV + uV
        fL, fL1, fL2 = srk.cubic(ZL, AL, BL); fV, fV1, fV2 = srk.cubic(ZV, AV, BV)
        nlp.eq(fL, name + '.cubicL'); nlp.eq(fV, name + '.cubicV')
        nlp.ineq(fL1, 0, INF, name + '.rootL1'); nlp.ineq(fL2, -INF, 0, name + '.rootL2')
        nlp.ineq(fV1, 0, INF, name + '.rootV1'); nlp.ineq(fV2, 0, INF, name + '.rootV2')
        lpL = srk.lnphi(x, T, P, ZL); lpV = srk.lnphi(y, T, P, ZV)
        for i in present:
            nlp.eq(lpV[i] + ca.log(y[i] + 1e-300) - lpL[i] - ca.log(x[i] + 1e-300), f'{name}.eqm{i}')
        h = vL * (srk.hig(x, T) + srk.hdep(x, T, P, ZL)) + vV * (srk.hig(y, T) + srk.hdep(y, T, P, ZV))
        s = vL * (srk.sig(x, T, P) + srk.sdep(x, T, P, ZL)) + vV * (srk.sig(y, T, P) + srk.sdep(y, T, P, ZV))
        return {'h': h, 's': s, 'vV': vV, 'x': x, 'y': y, 'ZL': ZL, 'ZV': ZV}
    # two-phase capable block (experimental: may return a spurious single phase near boundaries)
    present = [i for i in range(srk.NC) if zz[i] > 0]
    vV = nlp.var(name + '.vV', init.get('vV', 0.5), 0, 1)
    vL = 1 - vV
    xi = init.get('x', zz); yi = init.get('y', zz)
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
    return {'h': h, 'vV': vV, 'x': x, 'y': y, 'ZL': ZL, 'ZV': ZV, 'beta': beta}


def _AB_num(x, T, P):
    A, B = srk.AB([float(v) for v in x], T, P)[:2]
    return float(ca.DM(A)), float(ca.DM(B))


def root_num(x, T, P, kind):
    """Numeric cubic root for initialisation: smallest root for L, largest for V (only root if one)."""
    A, B = _AB_num(x, T, P)
    r = np.roots([1, -1, A - B - B * B, -A * B])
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
        Z, u = root_num(z, T, P, kind); init['Z' + kind] = Z; init['B'] = Z - u
    else:
        init['uL'] = root_num(init.get('x', z), T, P, 'L')[1]; init['uV'] = root_num(init.get('y', z), T, P, 'V')[1]
    st = state(nlp, 's', z, T, P, kind, init)
    nlp.solve()
    return {'h': float(nlp.value(st['h'])[0]), 's': float(nlp.value(st['s'])[0]), 'vV': float(nlp.value(ca.DM(st['vV']) if kind in ('V','L') else st['vV'])[0]) if kind not in ('V','L') else st['vV'],
            'status': nlp.status, 'Z': float(nlp.value(st['ZV'] if kind == '2P' else st['Z'])[0]) if kind != '2P' else None}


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
