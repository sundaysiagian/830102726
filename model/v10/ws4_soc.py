"""WS4 step 2-3: self-optimising control under measurement noise and back-off together.

    cd model/v10 && OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 python3 -I ws4_soc.py <level> <policy>
    level  = benchmark | instrument | design
    policy = base | margins | selectors | override

Basis: the region structure of soc_robust.py (Jacobsen & Skogestad 2011 regions, exact local H of Alstad et al. 2009,
measured active constraints held at limit +- measurement error). Test set: the 33 cases of results/soc.json, each with
the reference optimum of results/ws4/references.json (lowest of: v10 rebuilt at the disturbed point from the regime
optimum, the fixed-regime NLP from the nominal point and from 4 random starts). This adds the 10 cases that soc.json
left out (seawater 3 C = Tsw 9 C, feed -3 %, their corners); seawater 9 C (Tsw 15 C) is case 2 and its corners.
The region of a case is the active set of its lowest fixed-regime optimum.

Errors (both together): every measurement in H carries its error with the case's sign pattern (soc.json noise_sign);
every measured controlled constraint carries its error with a random sign (seed 4801 + case, as soc_robust.py) and is
set back from its limit by that error. A case is feasible when no true operating limit is crossed (validity rows of the
phase regime excepted; those points are judged by the site replay: power within 1 kW, every approach >= 2 K).
Loss = J(operating point) - J(reference optimum, true limits, no error); it contains every back-off and margin.

Policies
  base       soc_robust.py on the full case set (no margins).
  margins    robust setpoints (Govatsmark & Skogestad 2005): every crossed operating limit r gets a margin m_r; the
             region reference is re-optimised with the limit moved by m_r (a reference, not a controller: the row is not
             held); H is designed again at that reference (exact local, same measurements) and the setpoints follow it.
             m_r = 1.2 x (largest crossing over the cases of the region + margin of the reference), iterated until no
             case crosses (as in soc_robust.py with SOC_TIGHTEN > 1, but without holding the tightened row).
  selectors  a measured crossed constraint (pressure, motor power) is given a selector: when its measured value
             reaches limit -+ error, it takes over one degree of freedom, and the remaining ones are controlled by an H
             designed at the optimum of the region with that constraint held at limit -+ error (extra region). Only
             unmeasured crossed limits (exchanger area UA, approach dTN) get margins as above.
The cost of each margin is reported twice: actual (J of the robust reference - J of the region optimum) and predicted
(shadow price x margin, Lagrange multiplier of the moved limit at the robust reference).
Error patterns: WS4_DESIGN_DRAWS=k sizes the margins over k extra random patterns per case (seed tag 97);
WS4_DRAWS=k tests the final design on k fresh patterns (seed tags 98/99).
A negative loss would mean the reference is not the optimum: the case is re-solved from the operating point.
"""
import os, sys, json, time, copy, pathlib
LEVEL = sys.argv[1] if len(sys.argv) > 1 else 'benchmark'
POLICY = sys.argv[2] if len(sys.argv) > 2 else 'base'
os.environ['SOC_LEVEL'] = LEVEL
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import ws4_common as W
from soc_robust import *          # Program, resume, load, col, np, LocalR, design_h, check, solve_full, measured, CERR, ...

MAXIT = 8
DESIGN_DRAWS = int(os.environ.get('WS4_DESIGN_DRAWS', '0'))   # extra error patterns per case used to size the margins
DRAWS = int(os.environ.get('WS4_DRAWS', '0'))   # extra random error patterns per case for the final design
SAFETY = 1.05                     # margin = 1.05 x deviation of the operating point from the reference value
import soc_region
_measured0 = soc_region.measured


def measured(name):
    """soc_region.measured; with policy selectors_dT an exchanger end approach (dT0, dTN) is measured as the difference
    of two temperature elements, with the superheat error (same construction as superheat in soc_region.py)."""
    if POLICY.endswith('_dT') and name.endswith(('.dTN', '.dT0')):
        return CERR['T']
    return _measured0(name)


soc_region.measured = measured    # simulate_r backs off and adds the error on every measured held row
T0 = time.time()


def log(*a):
    print('[%4d s]' % (time.time() - T0), *a, flush=True)


def references():
    R = W.load4('references')['cases']
    out = []
    for c in R:
        fx = [s for s in c['starts'] if s['kind'] != 'rebuild' and s.get('ok') and (s.get('accepted') or s.get('accepted_regime_flag'))]
        b = min(fx, key=lambda s: s['J'])
        out.append(dict(J=c['J'], ok=c['ok'], key=tuple(sorted(b['active'])), source=c['source'], spread=c['spread'],
                        J_fixed=b['J']))
    return out


def err_of(name, value):
    e = measured(name)
    if e is None:
        return None
    return CERR['motor'] * abs(value) if e == 'motor' else e


def side(P, i, val, d):
    """+1 when row i works against its upper limit, -1 against its lower limit."""
    lo, hi = P.bounds(d)
    return 1. if abs(hi[i] - val) < abs(val - lo[i]) else -1.


class Struct:
    """Control structure of one region: held rows = region active set (+ selector rows), H at the robust reference."""

    def __init__(self, P0, d, tight, extra, base_side):
        self.tight, self.extra = dict(tight), frozenset(extra)
        lo0, hi0 = P0.bounds(d)
        Pq = copy.copy(P0)                              # selector rows held at limit -+ error
        Pq.lo, Pq.hi = P0.lo.copy(), P0.hi.copy()
        self.s = {}
        for i in self.extra:
            sg = base_side[i]
            lim = hi0[i] if sg > 0 else lo0[i]
            s = lim - sg * err_of(P0.names[i], lim)
            self.s[i] = s
            Pq.lo[i] = Pq.hi[i] = s
        Pr = copy.copy(Pq)                              # reference problem: margins on top
        Pr.lo, Pr.hi = Pq.lo.copy(), Pq.hi.copy()
        for i, m in self.tight.items():
            if base_side[i] > 0:
                Pr.hi[i] = P0.hi[i] - m
            else:
                Pr.lo[i] = P0.lo[i] + m
        x, ok, lam = solve_full(Pr, d)
        self.ok, self.x, self.lam = ok, x, lam
        self.J = float(P0.J(x))
        if not ok:
            return
        L = LocalR(Pq, x, d)                            # tightened rows sit at their margin: not held
        for i in self.extra:                            # selector rows: true limits back, so simulate_r backs off + adds error
            Pq.lo[i], Pq.hi[i] = P0.lo[i], P0.hi[i]
            L.p.lo[i], L.p.hi[i] = lo0[i], hi0[i]
        self.L, self.H = L, design_h(L)
        self.price = {P0.names[i]: float(abs(lam[i])) for i in self.tight}

    def run(self, P0, d, noise_sign, sign, n):
        L = self.L
        cn = np.array([sign(n, int(i)) for i in L.idx])
        z, ctrl = L.simulate_r(self.H, d, noise=np.asarray(noise_sign) * L.noise_used, cnoise=cn, backoff=True)
        return z, ctrl

    def _holdfun(self, idx):
        key = tuple(int(i) for i in idx)
        hf = self.__dict__.setdefault('_hf', {})
        if key not in hf:
            P = self.L.p
            e = P.v[list(key)]
            hf[key] = (ca.Function('e', [P.x], [e]), ca.Function('a', [P.x], [ca.jacobian(e, P.x)]))
        return hf[key]

    def pair(self, i):
        """Rows of H ordered by the closed-loop gain from their setpoint to constraint row i at the reference: the
        selector of i overrides the combination with the largest gain (the one whose input moves i most)."""
        pp = self.__dict__.setdefault('_pair', {})
        if i not in pp:
            L, x, k = self.L, self.x, self.H.shape[0]
            B = stack([L.a(x).sparse(), csc_matrix(self.H @ L.S)], format='csc')
            rhs = np.zeros((B.shape[0], k))
            rhs[-k:, :] = np.eye(k)
            dz = splu(B).solve(rhs)
            g = np.asarray(self._holdfun([i])[1](x).sparse().toarray()).ravel()
            gain = g @ dz
            pp[i] = (np.argsort(-abs(gain)).tolist(), gain.tolist())
        return pp[i]

    def run_override(self, P0, d, noise_sign, sign, n, extras, base_side):
        """Base structure; every selector row i in extras is held at limit -+ error (with its error) and drops the
        combination row extras[i] of H; the other combinations keep their setpoints."""
        L, P = self.L, self.L.p
        l, h = P.bounds(d)
        il = [int(i) for i in L.idx]
        t = L.t0.copy()
        for i in P.ids + [P.ic]:
            if i in il:
                t[il.index(i)] = l[i]
        for j, i in enumerate(il):
            if P.lo[i] == P.hi[i]:
                continue
            e = measured(P.names[i])
            if e is None:
                continue
            at_low = abs(t[j] - l[i]) <= abs(t[j] - h[i])
            limit = l[i] if at_low else h[i]
            err = CERR['motor'] * abs(limit) if e == 'motor' else e
            t[j] = limit + (1. if at_low else -1.) * err - sign(n, i) * err
        idx2 = sorted(il + list(extras))
        tt = []
        for i in idx2:
            if i in extras:
                sg = base_side[i]
                lim = h[i] if sg > 0 else l[i]
                err = err_of(P0.names[i], lim)
                tt.append(lim - sg * err - sign(n, i) * err)
            else:
                tt.append(t[il.index(i)])
        tt = np.array(tt)
        keep = [q for q in range(self.H.shape[0]) if q not in extras.values()]
        Hm = self.H[keep]
        target = Hm @ L.y0 - Hm @ (np.asarray(noise_sign) * L.noise_used)
        E, A = self._holdfun(idx2)
        Jc = csc_matrix(Hm @ L.S)
        z = self.x.copy()
        for _ in range(25):
            r = np.r_[col(E(z)) - tt, Hm @ z[L.sel] - target]
            if max(abs(r)) < 1e-8:
                return z, []
            if not np.isfinite(r).all():
                return None, []
            try:
                z = z - splu(stack([A(z).sparse(), Jc], format='csc')).solve(r)
            except RuntimeError:
                return None, []
        return None, []


def main():
    P0 = Program(resume())
    soc = load('soc')
    cases = soc['cases']
    ref = references()
    regions = {}
    for n, r in enumerate(ref):
        regions.setdefault(r['key'], []).append(n)
    base_signs = {}

    def sign(n, i):
        """Constraint-error sign of row i in case n: soc_robust.py's draw for the rows of the base structure."""
        if (n, i) in base_signs:
            return base_signs[(n, i)]
        rng = np.random.default_rng(np.random.SeedSequence([SIGNS_SEED, n, i]))
        base_signs[(n, i)] = float(rng.choice([-1., 1.]))
        return base_signs[(n, i)]

    out_regions, rows, draws = [], {}, []
    for key, members in regions.items():
        rep = members[0]
        d = cases[rep]['d']
        x_opt, ok, _ = solve_full(P0, d)
        assert ok
        val0 = col(P0.V(x_opt))
        lo0, hi0 = P0.bounds(d)
        base_side = {}
        S0 = Struct(P0, d, {}, (), base_side)
        for n in members:                               # soc_robust.py's constraint signs on the base rows
            draw = np.random.default_rng(SIGNS_SEED + n).choice([-1., 1.], len(S0.L.idx))
            for j, i in enumerate(S0.L.idx):
                base_signs[(n, int(i))] = float(draw[j])
        cache = {}

        def struct(tight, extra):
            k = (tuple(sorted((i, round(v, 9)) for i, v in tight.items())), frozenset(extra))
            if k not in cache:
                for i in list(tight) + list(extra):
                    base_side.setdefault(i, side(P0, i, val0[i], d))
                cache[k] = Struct(P0, d, tight, extra, base_side)
                s = cache[k]
                log('  struct rep', rep, 'tight', {P0.names[i]: round(v, 4) for i, v in tight.items()},
                    'extra', [P0.names[i] for i in extra], 'ok', s.ok, 'J', round(s.J, 2))
            return cache[k]

        def evaluate(n, tight, sel_rows, ns=None, sgn=None):
            c = cases[n]
            ns = c['noise_sign'] if ns is None else ns
            sign_ = sign if sgn is None else sgn
            extra = set()
            path = []
            over = {}
            for _ in range(4):
                S = struct(tight, extra if not POLICY.startswith('override') else ())
                if not S.ok:
                    return dict(status='reference infeasible', extra=[P0.names[i] for i in extra])
                if POLICY.startswith('override'):
                    for i in extra - set(over):
                        over[i] = [q for q in S.pair(i)[0] if q not in over.values()][0]
                    z, ctrl = S.run_override(P0, c['d'], ns, sign_, n, over, base_side)
                else:
                    z, ctrl = S.run(P0, c['d'], ns, sign_, n)
                if z is None:
                    return dict(status='Newton failed', extra=[P0.names[i] for i in extra])
                v = col(P0.V(z))
                lo, hi = P0.bounds(c['d'])
                trig = {}
                for i in sel_rows - extra:
                    sg = base_side.setdefault(i, side(P0, i, val0[i], d))
                    lim = hi[i] if sg > 0 else lo[i]
                    meas = v[i] + sign_(n, i) * err_of(P0.names[i], lim)
                    exc = sg * (meas - (lim - sg * err_of(P0.names[i], lim)))
                    if exc > 1e-9:
                        trig[i] = exc
                if not trig:
                    break
                i = max(trig, key=trig.get)
                path.append(P0.names[i])
                extra.add(i)
            rws, a, det = check(P0, z, c['d'])
            loss = float(P0.J(z)) - ref[n]['J']
            bad = bool(rws) or a['minDT'] < FLOOR - .001 or abs(a['dW']) > .001
            return dict(status='rejected' if bad else 'compared', loss=loss, J=float(P0.J(z)), z=z,
                        crossed={P0.names[i]: v for i, v in rws.items()}, crossed_idx=rws, minDT=a['minDT'], dW=a['dW'],
                        regime=det, selectors=path, controlled=ctrl)

        tight, sel_rows, hist = {}, set(), []
        for it in range(MAXIT if POLICY != 'base' else 1):
            res = {n: evaluate(n, tight, sel_rows) for n in members}
            worst = {}
            for n, r in res.items():
                for i, v in r.get('crossed_idx', {}).items():
                    worst[i] = max(worst.get(i, 0.), v)
            dfail = 0
            for k in range(DESIGN_DRAWS):               # design patterns (seed tag 97), separate from the test draws (98/99)
                def sgn_d(n, i, k=k):
                    return float(np.random.default_rng(np.random.SeedSequence([SIGNS_SEED, 97, k, n, i])).choice([-1., 1.]))
                for n in members:
                    ns = np.random.default_rng(np.random.SeedSequence([SIGNS_SEED, 96, k, n])).choice([-1., 1.], len(S0.L.names))
                    r = evaluate(n, tight, sel_rows, ns=ns, sgn=sgn_d)
                    dfail += r['status'] != 'compared'
                    for i, v in r.get('crossed_idx', {}).items():
                        worst[i] = max(worst.get(i, 0.), v)
            if DESIGN_DRAWS:
                log('  design patterns', DESIGN_DRAWS, 'failed', dfail)
            nfail = sum(r['status'] != 'compared' for r in res.values())
            L = [r['loss'] for r in res.values() if r['status'] == 'compared']
            hist.append(dict(iteration=it, margins={P0.names[i]: v for i, v in tight.items()}, selectors=[P0.names[i] for i in sel_rows],
                             failed=nfail, crossed={P0.names[i]: v for i, v in worst.items()},
                             mean=float(np.mean(L)) if L else None, worst=float(max(L)) if L else None, _tight=dict(tight)))
            log('region', rep, 'it', it, 'failed', nfail, 'of', len(members), {P0.names[i]: round(v, 4) for i, v in worst.items()},
                'mean', L and round(np.mean(L), 1), 'max', L and round(max(L), 1))
            if not worst or POLICY == 'base':
                break
            grew = False
            S = struct(tight, ())
            vref = col(P0.V(S.x))
            for i, v in worst.items():
                nm = P0.names[i]
                if not physical(nm):
                    continue
                if POLICY.startswith(('selectors', 'override')) and measured(nm) is not None and i not in sel_rows:
                    sel_rows.add(i)
                    grew = True
                    continue
                if POLICY.startswith(('selectors', 'override')) and i in sel_rows:
                    continue                            # crossed after its selector: kept visible in the result
                sg = base_side.setdefault(i, side(P0, i, val0[i], d))
                margin_ref = (hi0[i] - vref[i]) if sg > 0 else (vref[i] - lo0[i])
                amt = max(tight.get(i, 0.), SAFETY * (v + margin_ref) + 1e-4)
                if amt > tight.get(i, 0.) + 1e-9:
                    grew = True
                tight[i] = amt
            if grew and not struct(tight, ()).ok:       # no feasible reference with these margins: largest feasible step
                prev = hist[-1]['_tight']
                bad = {P0.names[i]: v for i, v in tight.items()}
                a, b = 0., 1.
                for _ in range(6):
                    mid = (a + b) / 2
                    if struct({i: prev.get(i, 0.) + mid * (v - prev.get(i, 0.)) for i, v in tight.items()}, ()).ok:
                        a = mid
                    else:
                        b = mid
                hist[-1]['note'] = 'margins %s give no feasible reference; largest feasible fraction of the step %.3f' % (bad, a)
                log('  margins', bad, 'infeasible; feasible fraction', a)
                if a < 1e-9:
                    tight = dict(prev)
                    break
                tight = {i: prev.get(i, 0.) + a * (v - prev.get(i, 0.)) for i, v in tight.items()}
            if not grew:
                break
        else:                                           # margins grew in the last pass: evaluate the final design
            res = {n: evaluate(n, tight, sel_rows) for n in members}
            L = [r['loss'] for r in res.values() if r['status'] == 'compared']
            hist.append(dict(iteration=MAXIT, margins={P0.names[i]: v for i, v in tight.items()}, selectors=[P0.names[i] for i in sel_rows],
                             failed=sum(r['status'] != 'compared' for r in res.values()), mean=float(np.mean(L)) if L else None,
                             worst=float(max(L)) if L else None, note='iteration limit'))
        # final design under further random error patterns (both signs drawn anew for every case and draw)
        for k in range(DRAWS):
            def sgn_k(n, i, k=k):
                return float(np.random.default_rng(np.random.SeedSequence([SIGNS_SEED, 99, k, n, i])).choice([-1., 1.]))
            for n in members:
                ns = np.random.default_rng(np.random.SeedSequence([SIGNS_SEED, 98, k, n])).choice([-1., 1.], len(S0.L.names))
                r = evaluate(n, tight, sel_rows, ns=ns, sgn=sgn_k)
                draws.append(dict(case=n, draw=k, status=r['status'], loss=r.get('loss'), crossed=r.get('crossed'), selectors=r.get('selectors')))
            log('  draw', k, 'region', rep, 'failed', sum(x['status'] != 'compared' for x in draws if x['draw'] == k and x['case'] in members))
        # reference check: a negative loss means the reference optimiser missed a better point
        for n, r in res.items():
            if r.get('loss') is not None and r['loss'] < -1e-3 and r['status'] == 'compared':
                z2, o2 = P0.solve(cases[n]['d'], x=r['z'])
                r['reference_check'] = dict(J_resolved=o2['J'], ok=o2['ok'])
                log('  negative loss case', n, round(r['loss'], 3), 're-solve', o2['ok'], round(o2['J'], 3))
        Sb = struct(tight, ())
        if not Sb.ok:                                   # never report a design whose reference is infeasible
            for h in reversed(hist):
                if struct(h['_tight'], ()).ok:
                    tight = dict(h['_tight'])
                    break
            Sb = struct(tight, ())
        lam_of = {P0.names[i]: float(abs(Sb.lam[i])) for i in tight}
        sel_info = []
        for i in sel_rows:
            if POLICY.startswith('override'):
                order, gain = Sb.pair(i)
                sel_info.append(dict(name=P0.names[i], overrides_H_row=order[0], gains=gain, H_row_order=order))
                continue
            Ss = struct(tight, {i})
            sel_info.append(dict(name=P0.names[i], setpoint=Ss.s.get(i), J_region_with_selector=Ss.J, J_cost_at_rep=Ss.J - S0.J,
                                 error=err_of(P0.names[i], Ss.s.get(i))))
        out_regions.append(dict(
            representative=rep, cases=members, active=S0.L.active, measurements=S0.L.names, free=S0.L.free,
            J_region_optimum=S0.J, J_reference=Sb.J, margin_cost_actual=Sb.J - S0.J,
            margins=[dict(name=P0.names[i], margin=m, side='upper' if base_side[i] > 0 else 'lower',
                          true_limit=float(hi0[i] if base_side[i] > 0 else lo0[i]), margin_at_optimum=float(abs((hi0[i] if base_side[i] > 0 else lo0[i]) - val0[i])),
                          shadow_price=lam_of[P0.names[i]], predicted_cost=lam_of[P0.names[i]] * m) for i, m in tight.items()],
            selectors=sel_info, H=Sb.H.tolist(), iterations=[{k: v for k, v in h.items() if not k.startswith('_')} for h in hist],
            backoff_prices=[dict(name=P0.names[i], price=float(abs(S0.lam[i])), error=err_of(P0.names[i], S0.L.t0[j]),
                                 predicted=None if err_of(P0.names[i], S0.L.t0[j]) is None else float(abs(S0.lam[i]) * err_of(P0.names[i], S0.L.t0[j])))
                            for j, i in enumerate(S0.L.idx) if S0.L.p.lo[i] < S0.L.p.hi[i]]))
        for n, r in res.items():
            r.pop('z', None)
            r.pop('crossed_idx', None)
            rows[n] = dict(case=n, d=cases[n]['d'], region=rep, reference_J=ref[n]['J'], reference_source=ref[n]['source'], both=r)
    rr = [rows[n] for n in sorted(rows)]
    vals = [r['both']['loss'] for r in rr if r['both']['status'] == 'compared']
    summ = dict(tested=len(rr), feasible=len(vals), failed=len(rr) - len(vals), mean=float(np.mean(vals)) if vals else None,
                worst=float(max(vals)) if vals else None, minimum=float(min(vals)) if vals else None,
                failed_cases={r['case']: list(r['both'].get('crossed', {})) or r['both']['status'] for r in rr if r['both']['status'] != 'compared'})
    # the 23 cases of soc_robust.py (valid references in soc.json) for comparison with the stored counts
    old = [n for n, c in enumerate(cases) if c['optimum']['ok']]
    v23 = [rows[n]['both']['loss'] for n in old if rows[n]['both']['status'] == 'compared']
    summ['soc_json_23'] = dict(tested=len(old), feasible=len(v23), mean=float(np.mean(v23)) if v23 else None, worst=float(max(v23)) if v23 else None)
    if DRAWS:
        dv = [x['loss'] for x in draws if x['status'] == 'compared']
        summ['draws'] = dict(draws=DRAWS, tested=len(draws), feasible=len(dv), mean=float(np.mean(dv)) if dv else None,
                             worst=float(max(dv)) if dv else None,
                             crossed=sorted({k for x in draws if x['status'] != 'compared' for k in (x.get('crossed') or {'status: ' + x['status']: 0})}))
    W.save(f'soc_{POLICY}_{LEVEL}' + (f'_design{DESIGN_DRAWS}' if DESIGN_DRAWS else '') + (f'_draws{DRAWS}' if DRAWS else ''), dict(draws=draws, method=__doc__, command='cd model/v10 && ' + (f'WS4_DESIGN_DRAWS={DESIGN_DRAWS} ' if DESIGN_DRAWS else '') + (f'WS4_DRAWS={DRAWS} ' if DRAWS else '') + f'python3 -I ws4_soc.py {LEVEL} {POLICY}', level=LEVEL,
                                         policy=POLICY, constraint_errors=CERR, summary=summ, regions=out_regions, cases=rr))
    log('SUMMARY', json.dumps({k: v for k, v in summ.items()}, default=W._scalar))


if __name__ == '__main__':
    main()
