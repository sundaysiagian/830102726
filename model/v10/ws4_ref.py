"""WS4 step 4: the reference optimum of every SOC test case, rebuilt from the regime optimum.

    cd model/v10 && OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 python3 -I ws4_ref.py [resume]

The 33 disturbance cases of results/soc.json (feed +-3 %, cooler outlet Tsw +-3 K = seawater 3 / 9 C,
feed temperature +-2 K, N2 shift +-0.002, and their corners; then 2 % of each single step) are solved in three ways:
  rebuild  v10 rebuilt at the disturbed point (composition.at_d of results/mode_I_released.json) with the regime
           re-derived (loops.solve_free), warm-case start rule of WS6 (PR discharge raised to plant.pr_limit + 0.02 bar
           when the case raises the condensing limit above it);
  fixed    the plant NLP of the regime optimum (control.Program, phase regime fixed) warm-started at the nominal point;
  starts   the same NLP from 4 random starts (perturbation of control.Program.multistart, factor 1).
A fixed-regime point is accepted when the site replay agrees (no phase mismatch, every approach >= 2 K, power within
1 kW); a rebuilt point when loops.good() holds. The reference J of a case is the lowest accepted J; the spread
between accepted starts is recorded. Output: results/ws4/references.json.
"""
import sys, time, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import ws4_common as W
import numpy as np
from copy import deepcopy
from control import Program, resume, load, col
import loops, plant
from composition import at_d

print_ = print


def main():
    t0 = time.time()
    p0, m0, r0 = loops.start()
    extra0 = r0.get('extra', {})
    P = Program(resume())
    F0 = float(P.lo[P.ids[0]])
    soc = load('soc')
    idx = [P.names.index(k) for k in P.m.V]
    scale = np.array([.8, .8, .8, .3, .6, .25, .12, .6, .10, 1., .8, .12])
    rng = np.random.default_rng(4802)
    out = W.load4('references')['cases'] if 'resume' in sys.argv and (W.OUT / 'references.json').exists() else []
    for n, c in enumerate(soc['cases']):
        if n < len(out):   # resume: cases already solved are kept (the random starts below are drawn anew)
            continue
        d = c['d']
        row = dict(case=n, d=d, d_fraction=[d[0] / F0, d[1], d[2], d[3]], stored_J=c['optimum']['J'], stored_ok=c['optimum']['ok'], starts=[])
        # (1) rebuild at the disturbed point
        p = at_d(p0, row['d_fraction'])
        lim = plant.pr_limit(p)
        warm = p['pr']['Ph'] < lim - 1e-3
        if warm:
            p['pr'] = dict(p['pr'], Ph=lim + 0.02)
        try:
            m, r = loops.solve_free(p, extra=extra0, log=lambda *a, **k: None)
            row['starts'].append(dict(kind='rebuild', ok=bool(r.get('ok')), accepted=bool(loops.good(r)), J=r.get('J'), valid=r.get('valid'),
                                      mismatch=r.get('mismatch'), released=r.get('released'), active=loops.plant_active(m) if r.get('ok') else None,
                                      warm_start_rule=warm, pr_limit=lim))
        except Exception as e:  # recorded, the other starts still decide
            row['starts'].append(dict(kind='rebuild', ok=False, accepted=False, error=repr(e)))
        # (2) fixed regime from the nominal point, (3) four random starts
        xs = [('fixed', None)]
        for i in range(4):
            x = P.x0.copy()
            x[idx] += rng.uniform(-1., 1., len(idx)) * scale
            xs.append(('start%d' % (i + 1), np.clip(x, P.lo[:P.nn], P.hi[:P.nn])))
        for kind, x in xs:
            z, o = P.solve(d, x=x)
            rec = dict(kind=kind, ok=bool(o['ok']), J=o['J'], status=o['status'], active=o['active'])
            if o['ok']:
                a = P.audit(z)
                rec.update(mismatch=a['mismatch'], minDT=a['minDT'], dW=a['dW'])
                rec['accepted'] = not a['mismatch'] and a['minDT'] >= plant.FLOOR - .001 and abs(a['dW']) < .001
                rec['accepted_regime_flag'] = bool(a['mismatch']) and a['minDT'] >= plant.FLOOR - .001 and abs(a['dW']) < .001
            else:
                rec['accepted'] = False
            row['starts'].append(rec)
        acc = [s for s in row['starts'] if s.get('accepted')]
        fixed_ok = [s for s in row['starts'] if s['kind'] != 'rebuild' and s.get('ok') and (s.get('accepted') or s.get('accepted_regime_flag'))]
        row['accepted_starts'] = len(acc)
        if acc:
            b = min(acc, key=lambda s: s['J'])
            row.update(ok=True, J=b['J'], source=b['kind'], spread=max(s['J'] for s in acc) - b['J'], active=b['active'])
        else:
            row.update(ok=False)
        # lowest fixed-regime J (also when the site flags a phase mismatch only), for the closed-loop comparison
        row['J_fixed_regime'] = min(s['J'] for s in fixed_ok) if fixed_ok else None
        row['dJ_vs_stored'] = row['J'] - row['stored_J'] if row.get('ok') else None
        out.append(row)
        print_(n, d, 'ok', row['ok'], 'J', round(row.get('J', float('nan')), 3), 'src', row.get('source'), 'n_acc', len(acc),
               'spread', round(row.get('spread', float('nan')), 4), 'dJ_stored', row['dJ_vs_stored'] and round(row['dJ_vs_stored'], 4),
               'Jfix', row['J_fixed_regime'] and round(row['J_fixed_regime'], 3), round(time.time() - t0), flush=True)
        W.save('references', dict(method=__doc__, command='cd model/v10 && python3 -I ws4_ref.py', F0=F0, cases=out))


if __name__ == '__main__':
    main()
