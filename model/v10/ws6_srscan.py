"""WS6 item 1: plant optimum with the SR circulation held at a given mass flow, by continuation from the
regime optimum (each point starts from the previous one), up to the 632 t/h of the equipment 5 closure.

    cd model/v10 && OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 python3 -I ws6_srscan.py
Results: results/ws6/srscan.json.
"""
import sys, json, pathlib, functools
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import loops, plant
from composition import reconstruction
from basis import choose, ROOT
from ws6_sens import describe, tph_to_mols
print = functools.partial(print, flush=True)

STEPS = [470., 480., 490., 500., 520., 540., 560., 580., 600., 632.176]

if __name__ == '__main__':
    choose('PR')
    p0, m0, r0 = loops.start()
    b = describe(m0, r0, p0)
    rows = [dict(F_sr_tph=b['flow_tph']['sr'], fixed=False, **b)]
    p, ex = p0, {}
    for tph in STEPS:
        fix = {'F.sr': tph_to_mols(tph, p0['sr']['z'])}
        m, r = loops.solve_free(p, extra=ex, fix=fix, log=print)
        rec = describe(m, r, p); rec.update(F_sr_tph=tph, fixed=True)
        if rec.get('ok'):
            rec['dJ'] = rec['J'] - b['J']
            rec['active_added'] = sorted(set(rec['active']) - set(b['active']))
            rec['active_dropped'] = sorted(set(b['active']) - set(rec['active']))
            rec['accepted'] = bool(loops.good(r))
        rows.append(rec)
        print('SR', tph, rec.get('ok'), rec.get('accepted'), rec.get('J'), rec.get('dJ'), rec.get('active_added'),
              rec.get('active_dropped'), rec.get('suction_m3_s', {}).get('sr'))
        (ROOT / 'results' / 'ws6' / 'srscan.json').write_text(json.dumps(dict(method=__doc__, rows=rows), indent=1, default=float) + '\n')
        if not rec.get('ok'):
            break
        p, ex = reconstruction(m), r.get('extra', {})
