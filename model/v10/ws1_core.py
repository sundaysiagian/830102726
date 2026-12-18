"""Ratio controls FF-1/2/3 and refrigerant composition inside the v10 plant optimisation (WS1, 18 Dec 2026).

Loop k (PR, LR, SR) holds an inventory M_k (mol) of composition x_k and circulates F_k (mol/s, the wild flow of its
ratio control). Make-up enters through single valves, one per source j, flow m_kj >= 0, ratio R_kj = m_kj / F_k:
  P&ID sources: FF-1 precooled NG at the LCHX inlet (S04/S05) -> LR (enters S42); FF-2 liquefied NG at the SCHX inlet
                (S07/S08) -> SR (enters S55); FF-3 System 27 stream (S33, v10 feed without N2, basis.S27) -> PR LP header (S31).
  case B adds   pure C2 and C3 (fractionation, System 26) to PR and LR, pure C2 and N2 to SR        [ASUMSI].
Outflows: an equal withdrawal b_k at the loop composition (vapour at a compressor discharge to the fuel-gas header)
[ASUMSI], plus the inventory loss L_k at the loop composition (compressor seals, vents) [ASUMSI]. Constant
inventory: sum_j m_kj = b_k + L_k. Component balance:

    M_k dx_k/dt = sum_j m_kj (z_j - x_k)

Steady state with L_k > 0 (mode 'steady'):  x_k = sum_j w_kj z_j,  w_kj = m_kj / sum_j m_kj >= 0,  sum_j w_kj = 1,
i.e. x_k lies in the convex hull of the sources, independent of L_k and of b_k; the ratios fix where x sits, their
sum only sets how fast it gets there (t63 = M / sum_j m_kj). With one source per loop (case A) the only steady state
with make-up is x = z (the loop becomes NG), outside the +-0.1 box: case A has no steady state with R > 0.
Held with R = 0 after a move (loss neglected over the horizon; mode 'hold'): x_k = x0_k + sum_j theta_kj (z_j - x0_k),
theta >= 0, sum theta <= 1, written as weights with the base inventory x0_k as one more 'source'.

Both are written into the v10 NLP: the refrigerant compositions are decision variables (mfc option allcomp: every
component a variable, so make-up can bring a component the loop does not hold), each within +-0.1 mole fraction of
the base (CONTEXT 14.5), the weights w_kj are new variables, and the balance x_k = sum_j w_kj z_j is one equation per
component that some column brings, less one (the last follows from sum z = 1 and sum w = 1); a component that no
column brings is held at exactly zero, one that a column brings has a floor of 1e-9 (keeps x ln x defined). The PR condensation limit pr.cond is a pressure computed for
a fixed composition; with the PR composition free it is replaced by the in-model guard 'PR condenser outlet liquid'
(pr.b0 = L!, margin 0.001 K), the same condition written for the composition inside the stage (as composition.optimise).
The model is rebuilt at every accepted stage (phase kinds from the site flash at the stage point plus the stored
regime; guards by the rules of regime.py), with a trust region on the compositions. Every build starts from the
regime optimum results/mode_I_released.json (LESSONS 13-15). Peng-Robinson (choose('PR') in composition.py).
"""
import os, sys, pathlib, json, time
for _k in ['MKL_NUM_THREADS', 'OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS']:
    os.environ[_k] = '1'
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from composition import *          # noqa: F401,F403  choose('PR') at import; solve_at helpers, audit_m, summary, ...
import composition as _comp
import plant
from scipy.optimize import nnls

choose('PR')
OUT = ROOT / 'results' / 'ws1'
OUT.mkdir(exist_ok=True)
BOX = 0.1                     # +-0.1 mole fraction around the base composition (CONTEXT 14.5)
ZFREE_ALL = set(FREE) | {'z_pr', 'z_lr', 'z_sr'}
ZMIN = 1e-9                   # floor of a composition that a make-up can bring (mole fraction)


def save1(name, obj):
    def scalar(x):
        if isinstance(x, (np.ndarray, np.generic)): return x.tolist()
        raise TypeError(type(x))
    (OUT / f'{name}.json').write_text(json.dumps(obj, indent=2, default=scalar, allow_nan=False) + '\n', encoding='utf8')


def base():
    B = load('mode_I_released')
    return B


BASE = base()
P0 = BASE['p']
X0 = {c: list(P0[c]['z']) for c in LOOPS}


def unit(i):
    return [1.0 if j == i else 0.0 for j in range(4)]


def s27(p):
    z = np.array(p['ng']['z'], float); z[0] = 0.0
    return (z / z.sum()).tolist()


def sources(case, p=P0):
    """Make-up sources per loop: name -> composition (N2, C1, C2, C3)."""
    ng = list(p['ng']['z'])
    A = {'pr': {'FF-3': s27(p)}, 'lr': {'FF-1': ng}, 'sr': {'FF-2': ng}}
    if case == 'A': return A
    if case == 'B':
        return {'pr': dict(A['pr'], C2=unit(2), C3=unit(3)),
                'lr': dict(A['lr'], C2=unit(2), C3=unit(3)),
                'sr': dict(A['sr'], C2=unit(2), N2=unit(0))}
    raise ValueError(case)


def columns(case, mode, loop, cols=None, inv=None):
    """Names and compositions of the balance columns of one loop (mode 'hold' adds the base inventory; cols adds
    exchange columns x0 + (z - y_vent): make-up z against a vapour vent y_vent, linearised at the base)."""
    S = sources(case)[loop]
    names, vecs = list(S), [S[k] for k in S]
    if mode == 'hold':
        x_inv = X0[loop] if inv is None or loop not in inv else inv[loop]
        A = np.vstack([np.array(vecs, float).T, 10 * np.ones(len(vecs))]); b = np.r_[np.asarray(x_inv), 10.]
        if nnls(A, b)[1] > 1e-9:     # inventory outside the hull of the sources: one more column (else redundant)
            names = ['inventory'] + names; vecs = [list(x_inv)] + vecs
    for k, v in (cols or {}).get(loop, {}).items():
        names.append(k); vecs.append(list(v))
    return names, np.array(vecs, float)


def weights(case, mode, loop, z, cols=None, inv=None):
    """Nonnegative weights closest to composition z (start values of w)."""
    names, V = columns(case, mode, loop, cols, inv)
    A = np.vstack([V.T, 10 * np.ones(len(names))]); b = np.r_[np.asarray(z, float), 10.]
    w, _ = nnls(A, b)
    return dict(zip(names, (w / w.sum()).tolist()))


class Spec:
    """Composition specification of one optimisation: case, mode, which loops are free, trust region."""
    def __init__(self, case='B', mode='steady', loops=LOOPS, fixw=None, prguard=None, cols=None, inv=None):
        self.case, self.mode, self.loops = case, mode, tuple(loops)
        self.inv = inv                    # {loop: composition} of the inventory in mode 'hold' (default: the base X0)
        self.cols = cols or {}            # {loop: {name: vector}} extra balance columns (light-end vent exchange)
        # PR condenser: in-model liquid guard instead of pr.cond (default when the PR composition is free)
        self.prguard = ('pr' in self.loops) if prguard is None else prguard
        # {loop: {source: w}} held (grid sections); weights below 1e-7 are set to zero and the rest renormalised
        self.fixw = {}
        for c, ws in (fixw or {}).items():
            ws = {k: (v if v > 1e-7 else 0.0) for k, v in ws.items()}
            tot = sum(ws.values()) if len(ws) == len(columns(case, mode, c, cols, inv)[0]) else 1.0
            self.fixw[c] = {k: v / tot for k, v in ws.items()}


def build(p, spec, extra, dz, w0=None):
    """v10 rebuilt at p with the compositions of spec.loops free and the make-up balance added."""
    saved = dict(plant.REGIME)
    plant.REGIME.update(extra)
    try:
        free = set(FREE) | {f'z_{c}' for c in spec.loops}
        m = system(p, N=N, ua=limits(), free=free, box={'T': 200., 'P': 100., 'z': 1.0}, allcomp=True)
    finally:
        plant.REGIME.clear(); plant.REGIME.update(saved)
    n = m.nlp
    m.J_expr = n.f
    m.wvar = {}
    for c in spec.loops:
        cur = np.asarray(p[c]['z'], float)
        names, V = columns(spec.case, spec.mode, c, spec.cols, spec.inv)
        live = [j for j, nm in enumerate(names) if not (nm in spec.fixw.get(c, {}) and spec.fixw[c][nm] <= 1e-12)]
        can = [i for i in range(4) if V[live, i].max() > 1e-15]   # components some column (not held at zero) brings
        for i in range(4):
            k = n.xname.index(f'{c}.z{i}')
            if i not in can:                                     # absent from every column: exactly zero (parameter)
                n.x0[k] = n.lbx[k] = n.ubx[k] = 0.0; continue
            # floor ZMIN keeps x ln x of the ideal mixing entropy defined while IPOPT relaxes the bounds
            n.x0[k] = float(max(cur[i], ZMIN))
            n.lbx[k] = max(ZMIN, X0[c][i] - BOX, cur[i] - dz)
            n.ubx[k] = min(1.0, X0[c][i] + BOX, cur[i] + dz)
        ws = (w0 or {}).get(c) or weights(spec.case, spec.mode, c, cur, spec.cols, spec.inv)
        w = {}
        for j, nm in enumerate(names):
            lo, hi = 0.0, 1.0
            if nm in spec.fixw.get(c, {}): lo = hi = float(spec.fixw[c][nm])
            w[nm] = n.var(f'{c}.w.{nm}', float(min(max(ws.get(nm, 0.0), lo), hi)), lo, hi)
        for i in can[:-1]:
            n.eq(m.z[c][i] - sum(w[nm] * float(V[j][i]) for j, nm in enumerate(names)), f'{c}.makeup.bal{i}')
        n.eq(sum(w.values()) - 1, f'{c}.makeup.sumw')
        m.wvar[c] = w
    if spec.prguard:
        i = n.gname.index('pr.cond'); n.lbg[i] = -1e20; n.ubg[i] = 1e20
    return m


def solve_stage(p, spec, extra=None, dz=0.02, w0=None, tries=6, log=print):
    """composition.solve_at with the make-up balance (same guard rules and site check)."""
    extra = dict(extra or {})
    if spec.prguard:
        extra['pr.b0'] = 'L!'
        mfc.GUARD_MARGIN['pr.b0'] = 1e-3
    r = dict(ok=False, valid=False)
    for it in range(tries):
        m = build(p, spec, extra, dz, w0)
        st = m.solve(OPTS)
        for _ in range(2):
            if st in ACCEPT or not np.all(np.isfinite(m.nlp.sol)) or m.max_violation() > 1e-6: break
            m.nlp.x0 = list(m.nlp.sol); st = m.solve(OPTS)
        if st not in ACCEPT or m.max_violation() > 1e-6:
            return m, dict(ok=False, valid=False, status=st, extra=extra, tries=it + 1)
        au = audit_m(m)
        new = {}
        for b in au['mismatch']:
            if b[1] in ('L', 'V') and b[2] == '2P': new[b[0]] = b[1] + '!'
        for name, zz, T, Pp, kind, s_ in m.blocks:
            if kind == '2P':
                vv = m.val(s_['vV'])
                if vv < 1e-6: new[name] = 'L!'
                elif vv > 1 - 1e-6: new[name] = 'V!'
        new = {k: v for k, v in new.items() if extra.get(k, plant.REGIME.get(k)) != v}
        r = summary(m, au)
        r.update(ok=True, status=st, extra=dict(extra), tries=it + 1, w=wsol(m))
        if not new or r['valid'] and not [k for k in new if k in [b[0] for b in au['mismatch']]] and it > 0:
            return m, r
        log(f'    guards {new}')
        extra.update(new)
    return m, r


def solve_rel1(p, spec, extra=None, dz=0.02, w0=None, log=print):
    """solve_stage, then release every binding guard (gap < 1e-3 K) that is not part of the stored regime or the PR
    condenser guard, to two-phase; kept if valid and cheaper (composition.solve_rel, loops.solve_free)."""
    m, r = solve_stage(p, spec, extra, dz, w0, log=log)
    if not r.get('ok'): return m, r
    bind = [k for k, (ph, gap) in m.guards.items() if k != 'pr.b0' and m.val(gap) < 1e-3 and r['extra'].get(k) != '2P']
    if not bind: return m, r
    ex2 = dict(r['extra']); ex2.update({k: '2P' for k in bind})
    m2, r2 = solve_stage(reconstruction(m), spec, ex2, dz, r['w'], log=log)     # released, from the guarded solution
    if not (r2.get('ok') and r2.get('valid') and r2['J'] < r['J'] - 1e-3):
        m3, r3 = solve_stage(p, spec, ex2, dz, w0, log=log)                       # released, from the stage start
        if r3.get('ok') and r3.get('valid') and (not r2.get('ok') or r3['J'] < r2['J']): m2, r2 = m3, r3
    log(f'    release {bind}: ok {r2.get("ok")} valid {r2.get("valid")} J {r2.get("J", float("nan")):.3f} vs {r["J"]:.3f}')
    if r2.get('ok') and r2.get('valid') and r2['J'] < r['J'] - 1e-3:
        r2['released'] = bind
        return m2, r2
    return m, r


def wsol(m):
    return {c: {nm: float(m.val(v)) for nm, v in w.items()} for c, w in getattr(m, 'wvar', {}).items()}


def optimise(spec, p0=None, extra=None, dz=0.02, max_it=40, tol=0.02, log=print, w0=None):
    """Trust-region continuation: stage = v10 rebuilt at the current point with the compositions inside a box of
    +-dz (and +-0.1 of the base), every operating DOF free; accepted stages move the point; stops when J changes by
    less than tol USD/h with no composition on the trust-region boundary."""
    p = deepcopy(P0 if p0 is None else p0); hist = []; extra = dict(BASE['extra'] if extra is None else extra)
    Jc = None; box = dz; m = None
    for it in range(max_it):
        m1, r = solve_rel1(p, spec, extra, box, w0, log=log)
        if not r.get('ok') or not r.get('valid'):
            log(f' it {it}: rejected ({r.get("status")}, valid {r.get("valid")}, mismatch {r.get("mismatch")}), box {box:.4f} -> {box / 2:.4f}')
            box /= 2
            if box < 1e-3: break
            continue
        m = m1
        zprev = {c: np.asarray(p[c]['z']) for c in LOOPS}
        bind = [f'{c}.{COMP[i]}' for c in spec.loops for i in range(4)
                if abs(abs(r['z'][c][i] - zprev[c][i]) - box) < 1e-5
                and BOX - abs(r['z'][c][i] - X0[c][i]) > 1e-5 and r['z'][c][i] > 1e-9]
        r.update(it=it, box=box, binding=bind); hist.append(r)
        log(f' it {it}: J {r["J"]:.3f} W {r["W_MW"]:.4f} z ' + ' '.join(f'{c}:' + '/'.join(f'{v:.4f}' for v in r['z'][c]) for c in LOOPS)
            + f' binding {bind} w {fmtw(r["w"])}')
        extra = r['extra']; p = reconstruction(m); w0 = r['w']
        if Jc is not None and abs(Jc - r['J']) < tol and not bind: break
        Jc = r['J']
        if bind: box = min(box * 1.5, 0.04)
    return m, hist


def fmtw(w):
    return ' '.join(f'{c}[' + ','.join(f'{k}:{v:.4f}' for k, v in ws.items()) + ']' for c, ws in w.items())


def lam_z(m):
    """Shadow prices of the compositions at a solved model whose z are held by bounds: dJ/dz_i (USD/h per mole
    fraction), from the IPOPT bound multipliers (one more solve from the solution)."""
    n = m.nlp
    S = ca.nlpsol('s', 'ipopt', {'x': ca.vertcat(*n.x), 'f': n.f, 'g': ca.vertcat(*n.g)},
                  {'ipopt.print_level': 0, 'print_time': False, 'ipopt.tol': 1e-10, 'ipopt.sb': 'yes', 'ipopt.max_iter': 200,
                   'ipopt.bound_relax_factor': 1e-10, 'ipopt.mu_strategy': 'adaptive', 'ipopt.bound_push': 1e-9,
                   'ipopt.bound_frac': 1e-9, 'ipopt.warm_start_init_point': 'yes'})
    sol = S(x0=n.sol, lbx=n.lbx, ubx=n.ubx, lbg=n.lbg, ubg=n.ubg)
    lx = np.asarray(sol['lam_x']).ravel()
    return {c: [float(-lx[n.xname.index(f'{c}.z{i}')] * 1000) if f'{c}.z{i}' in n.xname else None for i in range(4)] for c in LOOPS}, \
        S.stats()['return_status'], float(sol['f']) * 1000
