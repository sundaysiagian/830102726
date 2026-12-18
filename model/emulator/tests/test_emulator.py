"""Emulator tests. Run from the repository root:  python3 -m pytest -q model/emulator/tests"""
import copy
import json
import math
import sys
import time
from pathlib import Path

import numpy as np
import pytest

HERE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(HERE))
import emu as E  # noqa: E402
from fallback import Fallback  # noqa: E402

CAL = json.loads((HERE / 'data' / 'calibration.json').read_text())
BASE = json.loads((HERE / 'data' / 'v10_cases.json').read_text())['base']
TAB = E.Tables()


def make(**cfg):
    return E.Emulator(dt=cfg.pop('dt', 0.1), calib=CAL, tables=TAB, config=cfg)


def finite(y):
    return all(math.isfinite(v) for v in y.values())


def test_mode_I_steady_state():
    em = make()
    y = em.y_true
    assert abs(y['T_LNG'] - (BASE['Tng_K'][4] - 273.15)) < 0.01
    for k, v in (('sh1', 'pr1'), ('sh2', 'pr2'), ('sh3', 'lr'), ('sh4', 'sr')):
        assert abs(y[k] - BASE['superheat'][v]) < 0.5, k
    for c in ('pr', 'lr', 'sr'):
        for p in ('Ph', 'Pl'):
            assert abs(y[c + '.' + p] - BASE['P'][c][p]) < 0.01, (c, p)
    assert abs(y['J'] - BASE['J']) < 0.01


def test_newton_steady_state_converges():
    em = make(pc_cv='Ph')
    x, info = E.steady_state(em, CAL['u0'], CAL['d0'], x0=CAL['x0'])
    assert info['residual'] < 1e-6 and info['iterations'] <= 10


def test_hold_drift():
    em = make()
    y0 = dict(em.y_true)
    for _ in range(3000):                      # 300 s
        em.step()
    for k in ('T_LNG', 'sh1', 'sh2', 'sh3', 'sh4', 'Tng1', 'Tng2', 'Tng3'):
        assert abs(em.y_true[k] - y0[k]) < 0.02, k
    assert em.flags['nan_restores'] == 0 and em.flags['input_clipped'] == 0


def test_bad_inputs_are_held_or_clipped():
    em = make()
    y = em.step({'v.sr': float('nan'), 'W.SR1': 1e9, 'Ph.pr': -5, 'sp.pc1': None}, {'Tsea': float('inf')})
    assert finite(y)
    assert em.u['W.SR1'] + em.u['W.SR2'] <= E.RATED[2] + 1e-9        # SR train shaft limit
    assert em.u['v.sr'] == CAL['u0']['v.sr']                          # NaN command holds the last valid one
    assert em.d['Tsea'] == CAL['d0']['Tsea']
    assert em.flags['input_clipped'] >= 1


def test_faults():
    em = make()
    for _ in range(20):
        em.step()
    yt = em.y_true
    y = em.step(faults={'T_LNG': {'bias': 2.0}})
    assert abs(y['T_LNG'] - em.y_true['T_LNG'] - 2.0) < 0.05          # bias on top of the delayed value
    y1 = em.step(faults={'sh4': {'freeze': True}})
    u = dict(em.u); u['v.sr'] = 55.0
    for _ in range(30):
        y2 = em.step(u, faults={'sh4': {'freeze': True}})
    assert y2['sh4'] == y1['sh4'] and abs(em.y_true['sh4'] - y1['sh4']) > 0.1
    y3 = em.step(faults={'sh4': {'cut': True}})
    assert y3['sh4'] == CAL['ranges']['y']['sh4'][0]
    ys = [em.step(faults={'sr.Pl': {'noise': 0.05}})['sr.Pl'] for _ in range(200)]
    assert 0.02 < np.std(ys) < 0.1
    a0 = em.act['v.lr']
    u = dict(em.u); u['v.lr'] = 70.0
    em.step(u, faults={'stuck.v.lr': True})
    assert em.act['v.lr'] == a0
    assert finite(yt)


def test_nan_state_recovery_and_fallback():
    em = make()
    for _ in range(10):
        em.step()
    good = copy.deepcopy(em.good)
    em.x['Tw'][2, 3] = float('nan')
    y = em.step()
    assert finite(y) and em.flags['nan_restores'] == 1
    assert np.array_equal(em.x['Tw'], good['Tw'])             # restored to the last good state
    # persistent failure: the step raises every time -> after fail_limit steps the fallback takes over
    orig = em.rates

    def broken(*a, **k):
        raise FloatingPointError('test')
    em.rates = broken
    for _ in range(em.cfg['fail_limit'] + 3):
        y = em.step()
        assert finite(y)
    em.rates = orig
    assert em.use_fallback and em.flags['fallback_steps'] >= 1


def test_disturbance_corners_run_without_failure():
    for d in ({'Tsea': 9.0, 'feed': 1.1}, {'Tsea': 3.0, 'feed': 0.9}, {'Tfeed': 17.0, 'N2shift': 0.01}):
        em = make(dt=0.5)
        for _ in range(1200):                   # 600 s
            y = em.step(None, d)
        assert finite(y) and em.flags['nan_restores'] == 0 and not em.use_fallback, d


def test_ratio_controls_move_composition():
    em = make(dt=1.0, comp_speedup=100.0)
    x0 = em.y_true['x.lr.C1']
    for _ in range(300):
        em.step({'ff.FF-1': 100.0})
    assert em.y_true['x.lr.C1'] > x0 and em.y_true['F.FF-1'] > 0


def test_pl_field_loops_track():
    em = make()
    u = dict(em.u); u['sp.pc1'] += 0.03
    for _ in range(1500):
        em.step(u)
    assert abs(em.y_true['pr.Pl'] - u['sp.pc1']) < 0.01


def test_fallback_alone():
    fb = Fallback(dt=0.1, calib=CAL)
    y0 = make().y_true
    fb.reset_from(y0, CAL['u0'], CAL['d0'], pc_cv='Ph')     # Ph held: open-loop gain of rga.json
    u = dict(CAL['u0']); u['W.SR1'] += 1.0
    for _ in range(10000):                     # 1000 s
        y = fb.step(u, CAL['d0'])
    assert finite(y)
    g = json.loads((HERE.parent / 'v10' / 'results' / 'dynamics.json').read_text())['loops']['tc1']['k']
    assert abs((y['T_LNG'] - y0['T_LNG']) - g) < 0.05 * abs(g) + 0.02


def test_signals_listed_in_interface_exist():
    em = make()
    y = em.step()
    text = (HERE / 'interface.md').read_text()
    for k in y:
        assert '`%s`' % k in text, k
    for k in em.u:
        assert '`%s`' % k in text, k


def test_speed_per_step():
    em = make()
    t0 = time.perf_counter()
    for _ in range(200):
        em.step()
    assert (time.perf_counter() - t0) / 200 < 0.01          # 10 ms: RTF >= 10 at dt 0.1 s even on a loaded host
