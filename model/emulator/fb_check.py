"""Accuracy of the fallback model (fallback.py) on the v10 case set and against the emulator step responses.

Steady state: the fallback map at the v10 inputs of each case (valves as flows, Ph as set points) against the v10
outputs; J error at matched T_LNG through the tc1 gain. Dynamics: the fallback t63 per paired loop is the
dynamics.json tau by construction; reported next to the emulator t63 of results/steps.json.

    python3 -I model/emulator/fb_check.py       -> results/fallback.json
"""
import json
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import emu as E  # noqa: E402
from fallback import Fallback, ROWS  # noqa: E402
from compare import inputs, v10_outputs, KEYS  # noqa: E402


def run():
    cal = json.loads((E.DATA / 'calibration.json').read_text())
    sim = json.loads((E.DATA / 'v10_cases.json').read_text())
    geo = json.loads((E.DATA / 'v10_geo.json').read_text())
    opt = json.loads((E.DATA / 'v10_opt.json').read_text())
    zb = sim['base']['z_ng']
    y0 = E.Emulator(calib=cal, config={'pc_cv': 'Ph'}).y_true
    gT = json.loads((HERE.parent / 'v10' / 'results' / 'rga.json').read_text())['G'][4][3] * 1e6   # K/MW
    out = []
    sets = [('optimum, fixed geometry', [c for c in geo['cases'] if c['ok'] and c['kind'] == 'optimum']),
            ('optimum', [c for c in opt['cases'] if c['ok']])]
    for kind, cs in sets:
        for c in cs:
            u, d = inputs(c, cal, zb)
            fb = Fallback(dt=1.0, calib=cal)
            fb.reset_from(y0, cal['u0'], cal['d0'], pc_cv='Ph')
            for _ in range(3000):
                y = fb.step(u, d)
            yv = v10_outputs(c)
            err = {k: y[k] - yv[k] for k in ROWS if k in yv}
            dW = -err['T_LNG'] / gT                       # W_SR1 move that brings T_LNG to the v10 value
            dJ = E.costs(y['W_total'] + dW) - c['J']
            out.append(dict(kind=kind, tag=c['tag'], err=err, dJ=dJ, dJ_rel=dJ / c['J']))
            print(kind, c['tag'], ' '.join('%s %+.2f' % (k, v) for k, v in err.items()), 'dJ %+.1f' % dJ, flush=True)
    summ = {}
    for kind, _ in sets:
        rs = [r for r in out if r['kind'] == kind]
        summ[kind] = dict(n=len(rs), max_abs_err={k: max(abs(r['err'][k]) for r in rs) for k in rs[0]['err']},
                          max_abs_dJ=max(abs(r['dJ']) for r in rs), max_rel_dJ=max(abs(r['dJ_rel']) for r in rs),
                          rms_dJ=float(np.sqrt(np.mean([r['dJ'] ** 2 for r in rs]))))
        print(kind, summ[kind]['max_abs_dJ'], summ[kind]['max_rel_dJ'])
    st = json.loads((HERE / 'results' / 'steps.json').read_text())['steps']
    dyn = {k: dict(emulator_t63=v['t63'], fallback_t63=v['tau_v10'] + v['theta_v10']) for k, v in st.items()}
    (HERE / 'results' / 'fallback.json').write_text(json.dumps(dict(cases=out, summary=summ, t63=dyn), indent=1))


if __name__ == '__main__':
    run()
