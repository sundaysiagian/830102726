"""Light fallback plant: v10 steady-state map (linear, rga.json G and Dy at mode I) plus first-order-plus-delay
dynamics per output (dynamics.json). numpy only, about 30 us per step. Used by Emulator.step after repeated
non-finite steps (cfg fail_limit) and on its own as the low-cost bench model (bench.py --model fallback).

Outputs not covered by the map (cooler duties, cold-side temperatures, compressor discharge temperatures, ...)
hold the value they had when the fallback took over.
"""
import json
import math
from pathlib import Path

import numpy as np

from emu import costs, MOTOR  # noqa: E402

HERE = Path(__file__).resolve().parent
V10 = HERE.parent / 'v10' / 'results'
COMPS = ['PR1', 'PR2', 'LR', 'SR1', 'SR2']
VALVES = ['pr1', 'pr2', 'lr', 'sr']
LOOPS = ['pr', 'lr', 'sr']
# rga.json rows and the emulator signal names
ROWS = ['sh1', 'sh2', 'sh3', 'sh4', 'T_LNG', 'pr.Pl', 'lr.Pl', 'sr.Pl', 'Tng1', 'Tng2', 'Tng3', 'sr.Pm']


class Fallback:
    def __init__(self, dt=0.1, calib=None):
        cal = calib if calib is not None else json.loads((HERE / 'data' / 'calibration.json').read_text())
        rga = json.loads((V10 / 'rga.json').read_text())
        dyn = json.loads((V10 / 'dynamics.json').read_text())['loops']
        self.cal = cal
        self.dt = float(dt)
        self.G = np.array(rga['G'])          # y (12) per u (12): W in W, F in mol/s, Ph in bar
        self.Dy = np.array(rga['Dy'])        # y (12) per d: feed mol/s, Tsw K, Tin K, N2 mole fraction
        # time constants and delays per row: paired loop of dynamics.json; SOC rows take the section loop
        tl = {'sh1': 'sh1', 'sh2': 'sh2', 'sh3': 'sh3', 'sh4': 'sh4', 'T_LNG': 'tc1', 'pr.Pl': 'pc1', 'lr.Pl': 'pc2',
              'sr.Pl': 'pc3', 'Tng1': 'sh1', 'Tng2': 'sh2', 'Tng3': 'sh3', 'sr.Pm': 'pc3'}
        self.tau = np.array([dyn[tl[r]]['tau'] for r in ROWS])
        self.theta = np.array([dyn[tl[r]]['theta'] for r in ROWS])
        self.a = np.exp(-self.dt / self.tau)
        self.nd = np.maximum(1, np.round(self.theta / self.dt).astype(int))
        self.Fn = cal['Fnom']; self.Fng0 = cal['Fng0']
        self.u0 = cal['u0']; self.d0 = cal['d0']
        self.y = None

    def _du(self, u, d):
        du = [(u['W.' + c] - self.u0['W.' + c]) * 1e6 for c in COMPS]
        du += [(u['v.' + v] - self.u0['v.' + v]) / 50.0 * self.Fn[v] for v in VALVES]
        du += [self.Ph[c] - self.u0['Ph.' + c] for c in LOOPS]
        dd = [(d['feed'] - self.d0['feed']) * self.Fng0, d['Tsea'] - self.d0['Tsea'], d['Tfeed'] - self.d0['Tfeed'],
              d['N2shift'] - self.d0['N2shift']]
        return np.array(du), np.array(dd)

    def reset_from(self, y, u, d, pc_cv='Ph'):
        """Start from the current emulator outputs y at inputs u, d (the map is centred on mode I; the offset
        between y and the map at (u, d) is kept as a bias so the hand-over is bumpless)."""
        self.pc_cv = pc_cv
        self.y = dict(y)
        self.Ph = {c: y[c + '.Ph'] for c in LOOPS}
        du, dd = self._du(u, d)
        ymap = self.G @ du + self.Dy @ dd
        yv = np.array([y[r] for r in ROWS])
        self.bias = yv - ymap
        self.state = yv.copy()
        L = int(self.nd.max()) + 1
        self.buf = np.repeat(yv[None, :], L, axis=0)
        self.k = 0
        return self.y

    def step(self, u, d):
        if self.pc_cv == 'Pl':
            # field loops hold the suction pressure: Ph moves to reach the set point, the map then follows
            for i, c in enumerate(LOOPS):
                err = u['sp.pc%d' % (i + 1)] - self.state[5 + i]
                g = self.G[5 + i, 9 + i]
                if abs(g) > 1e-6:
                    self.Ph[c] += self.dt / 4.0 * err / g
        else:
            for c in LOOPS:
                self.Ph[c] += (u['Ph.' + c] - self.Ph[c]) * (1 - math.exp(-self.dt / 2.0))
        du, dd = self._du(u, d)
        target = self.G @ du + self.Dy @ dd + self.bias
        self.state = self.a * self.state + (1 - self.a) * target
        L = self.buf.shape[0]
        self.buf[self.k % L] = self.state
        out = self.buf[(self.k - self.nd + 1) % L, np.arange(len(ROWS))]
        self.k += 1
        y = self.y
        for r, v in zip(ROWS, out):
            y[r] = float(v)
        for c in LOOPS:
            y[c + '.Ph'] = self.Ph[c]
        for v in VALVES:
            y['F.' + v] = u['v.' + v] / 50.0 * self.Fn[v]
        W = sum(u['W.' + c] for c in COMPS)
        y['motor.pr'] = (u['W.PR1'] + u['W.PR2']) / MOTOR; y['motor.lr'] = u['W.LR'] / MOTOR
        y['motor.sr'] = (u['W.SR1'] + u['W.SR2']) / MOTOR
        y['W_total'] = W
        y['J'] = costs(W)
        y['T.sea'] = d['Tsea']; y['T.feed'] = d['Tfeed']; y['F.ng'] = d['feed'] * self.Fng0
        return dict(y)
