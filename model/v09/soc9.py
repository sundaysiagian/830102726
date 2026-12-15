"""Step 12, plantwide: self-optimising control for the unconstrained degrees of freedom left after the
active constraints are controlled (v0.9 PR base, PR discharge 26 bar). Brute-force nonlinear loss: for
each disturbance the plant is re-optimised freely, then with each candidate pair of controlled variables
held at its nominal optimal value. Implementation error: each held variable is offset by its measurement
error in the unfavourable direction (worst of the four sign combinations). Errors [assumed]: flow ratio
+-1 %, pressure +-0.02 bar, temperature difference +-0.5 K (superheat converted to kJ/kg with the
nominal vapour cp of that return)."""
import sys, pathlib, time, itertools
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from core9 import *

# u = [ANG, AMR, BNG, BMR, LR, SR flows kg/s, pA, pB, pL, pS, Pm bar]; G = Fixed9 constraint functions
CAND = {'R1 (LR/NG)': ('ratio', 4), 'R2 (SR/NG)': ('ratio', 5), 'pA': ('u', 6), 'pB': ('u', 7),
        'pL': ('u', 8), 'pS': ('u', 9), 'Pm': ('u', 10),
        'SH L (LR return superheat)': ('g', 'L dry kJ/kg'), 'SH S (SR return superheat)': ('g', 'S dry kJ/kg'),
        'SH AMR (PR A refrigerant-bundle superheat)': ('g', 'AMR dry kJ/kg'),
        'dT L (liquefier warm-end approach)': ('g', 'L approach K'), 'dT S (subcooler warm-end approach)': ('g', 'S approach K')}
FLOOR = {'L dry kJ/kg': 10., 'S dry kJ/kg': 10., 'AMR dry kJ/kg': 2.}


def disturbances():
    return {'Flow-10%': dict(F=.9 * feed), 'Flow+5%': dict(F=1.05 * feed), 'Sea 3C': dict(water=3.),
            'Sea 4C': dict(water=4.), 'Sea 7.5C': dict(water=7.5), 'C2+ (0.062)': dict(X=z + np.array([-.005, .005, 0., 0.])),
            'C2- (0.054)': dict(X=z + np.array([.003, -.003, 0., 0.])), 'FeedT 33C': dict(feedT=33.)}


def main():
    t0 = time.time()
    ua, init, _, _ = design9()
    st = json.loads((OUT / 'study9.json').read_text())
    nom = st['nominal']; u0 = np.array(nom['u']); J0 = nom['net_MW']
    m0 = Fixed9('nominal', ua=ua, init=u0, sh=SH9, des=DES9); f2_0 = m0.f2
    G0 = m0.solve_cv(u0.copy())['margins']; lab = m0.labels
    sh_K = {'L dry kJ/kg': nom['superheat']['L'], 'S dry kJ/kg': nom['superheat']['S'], 'AMR dry kJ/kg': nom['superheat']['AMR']}
    cp = {k: G0[lab.index(k)] / (sh_K[k] - FLOOR[k]) for k in sh_K}
    noise = {}
    for name, (kind, ref) in CAND.items():
        noise[name] = .01 if kind == 'ratio' else (.02 if kind == 'u' else (.5 * cp[ref] if ref in cp else .5))
    out = dict(nominal=dict(net_MW=J0, u=u0, R=u0[4:6] / f2_0, G=dict(zip(lab, G0)), cp_kJ_kgK=cp),
               noise=noise, cases={})
    pairs = list(itertools.combinations(CAND, 2))
    part = OUT / 'soc9_partial.json'
    if part.exists():
        out['cases'] = json.loads(part.read_text())['cases']

    def split(hold_pairs, f2):
        hu, hg = {}, {}
        for name, val in hold_pairs:
            kind, ref = CAND[name]
            if kind == 'g':
                hg[lab.index(ref)] = val
            else:
                hu[ref] = val
        return hu, hg

    def nominal_value(name, f2):
        kind, ref = CAND[name]
        return u0[ref] / f2_0 * f2 if kind == 'ratio' else (u0[ref] if kind == 'u' else G0[lab.index(ref)])

    def shifted(name, v, sign):
        kind = CAND[name][0]
        return v * (1 + sign * noise[name]) if kind == 'ratio' else v + sign * noise[name]

    for dname, kw in disturbances().items():
        if dname in out['cases']:
            continue
        m = Fixed9(dname, kw=kw, ua=ua, init=u0, sh=SH9, des=DES9)
        free = solve9(m, starts=[u0.copy()])
        if not free['success']:
            res, _ = continuation(lambda s: Fixed9(dname, kw={k: (feed + s * (v - feed) if k == 'F' else
                                   (6. + s * (v - 6.) if k == 'water' else (z + s * (v - z) if k == 'X' else 30. + s * (v - 30.))))
                                   for k, v in kw.items()}, ua=ua, init=u0, sh=SH9, des=DES9), u0, steps=6)
            free = res['last'] if res['success'] else dict(success=False)
        if not free.get('success'):
            out['cases'][dname] = dict(success=False); print(dname, 'no free optimum', flush=True); continue
        Jd = free['sol']['net_MW']; ud = np.array(free['sol']['u'])
        row = dict(free_MW=Jd, active=list(free['sol']['active']), R=ud[4:6] / m.f2, u=ud, pairs={})
        for a, b in pairs:
            va, vb = nominal_value(a, m.f2), nominal_value(b, m.f2)
            hu, hg = split([(a, va), (b, vb)], m.f2)
            r = m.robust(ud.copy(), hu, hg)
            ok = accept(r)
            if ok:
                try:
                    ok = replay9(m, r)['accepted']
                except Exception:
                    ok = False
            worst, fails = None, []
            if ok:
                worst = r['net_MW'] - Jd
                for sa, sb in itertools.product((-1, 1), repeat=2):
                    hu2, hg2 = split([(a, shifted(a, va, sa)), (b, shifted(b, vb, sb))], m.f2)
                    rn = m.robust(np.array(r['u']), hu2, hg2)
                    if accept(rn):
                        worst = max(worst, rn['net_MW'] - Jd)
                    else:
                        fails.append([sa, sb]); worst = np.inf
            row['pairs'][f'{a} + {b}'] = dict(feasible=bool(ok), loss_kW=1000 * (r['net_MW'] - Jd) if ok else None,
                                            loss_with_noise_kW=(1000 * worst if worst is not None and np.isfinite(worst) else None),
                                            noise_infeasible=fails)
        out['cases'][dname] = row
        save('soc9_partial', dict(cases=out['cases']))
        print(dname, 'free %.3f' % Jd, row['active'], 'pairs ok %d' % sum(p['loss_with_noise_kW'] is not None for p in row['pairs'].values()),
              '%.0fs' % (time.time() - t0), flush=True)
    rank = []
    for a, b in pairs:
        key = f'{a} + {b}'
        vals = [c['pairs'][key] for c in out['cases'].values() if c.get('pairs')]
        rank.append(dict(pair=key, feasible_all=all(v['loss_with_noise_kW'] is not None for v in vals),
                         n_feasible=sum(v['feasible'] for v in vals), n_feasible_noise=sum(v['loss_with_noise_kW'] is not None for v in vals),
                         n=len(vals),
                         worst_loss_kW=max((v['loss_with_noise_kW'] for v in vals if v['loss_with_noise_kW'] is not None), default=None),
                         worst_loss_no_noise_kW=max((v['loss_kW'] for v in vals if v['loss_kW'] is not None), default=None),
                         mean_loss_kW=(float(np.mean([v['loss_with_noise_kW'] for v in vals])) if all(v['loss_with_noise_kW'] is not None for v in vals) else None)))
    rank.sort(key=lambda r: (-r['n_feasible_noise'], -r['n_feasible'], r['worst_loss_kW'] if r['worst_loss_kW'] is not None else 1e9))
    out['ranking'] = rank
    save('soc9', out)
    for r in rank[:12]:
        print(r, flush=True)
    print('done %.0fs' % (time.time() - t0))


if __name__ == '__main__':
    with threadpool_limits(limits=1):
        main()
