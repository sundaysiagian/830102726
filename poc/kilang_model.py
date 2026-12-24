"""Sisi board kilang (M2) untuk PoC: emulator System 25 (model/emulator) dengan T_LNG dikendalikan dari luar.

Hanya W.SR1 yang datang dari pengendali. Perintah lain dijaga di sini supaya kilang tetap di titik yang wajar:
- lima belas perintah lain mengikuti titik optimum v10 untuk laju gas yang sedang berlaku (interpolasi antara
  mode I dan kasus feed+5 di v10_opt.json, dengan lag 15 s);
- empat loop superheat sh1-sh4 ditutup dengan PI kecil di sisi kilang. Pada alat uji lengkap keempatnya pindah ke
  board pengendali.
"""
import copy
import json
import sys
from pathlib import Path

AKAR = Path(__file__).resolve().parent
for _p in (AKAR / 'model' / 'emulator', AKAR.parent / 'model' / 'emulator'):
    if (_p / 'emu.py').exists():
        sys.path.insert(0, str(_p))
        break
import emu as E  # noqa: E402

DT = 0.05                                       # s, S39 TA
RENTANG_T = (-165.0, -145.0)                    # degC, AI1
# superheat: (sinyal, gain %/K, Ti s); trim dibatasi +-6 % bukaan
SUPERHEAT = {'pr1': ('sh1', -0.12, 12.0), 'pr2': ('sh2', -0.10, 12.0), 'lr': ('sh3', -0.15, 12.0),
             'sr': ('sh4', -0.30, 15.0)}
# 31 sinyal ukur, urutan D1. Empat yang pertama lewat jalur analog AI1-AI4 pada alat uji.
SINYAL = ['T_LNG', 'sh4', 'pr.Ph', 'motor.lr',
          'Tng1', 'Tng2', 'Tng3', 'pr.Pm', 'pr.Pl', 'lr.Ph', 'lr.Pl', 'sr.Ph', 'sr.Pm', 'sr.Pl', 'F.pr1', 'F.pr2',
          'F.lr', 'F.sr', 'PR.Tmix', 'LR.T2', 'SR1.T2', 'sh1', 'sh2', 'sh3', 'motor.pr', 'motor.sr',
          'pr.cond_margin', 'minDT', 'W_total', 'J', 'Tsw']


def _optimum_gas5(cal):
    """Perintah optimum v10 untuk laju gas 105 % (semua kecuali W.SR1)."""
    c = {c['tag']: c for c in json.loads((E.DATA / 'v10_opt.json').read_text())['cases']}['feed+5']
    u = {'W.' + k: c['W'][k] for k in E.COMPS if k != 'SR1'}
    u.update({'v.' + k: 50.0 * c['F'][k] / cal['Fnom'][k] for k in E.VALVES})
    u.update({'Ph.' + k: c['P'][k]['Ph'] for k in E.LOOPS})
    return u


class Kilang:
    def __init__(self, w_awal=None):
        self.em = E.Emulator(dt=DT, config={'valve_mode': 'flow', 'pc_cv': 'Ph'})
        self.y = self.em.reset()
        self.u0 = dict(self.em.u)
        self.u5 = _optimum_gas5(self.em.cal)
        self.sp_sh = {v: self.y[s[0]] for v, s in SUPERHEAT.items()}
        self.trim = {v: 0.0 for v in SUPERHEAT}
        self.f = 0.0                            # bagian jalan menuju titik gas 105 %
        self.gas = 1.0
        self.w = self.u0['W.SR1'] if w_awal is None else float(w_awal)
        self.k = 0

    def ikuti(self, asal):
        """Ambil alih keadaan `asal`; dipakai untuk pembanding 'perintah ditahan'. Cepat (tanpa memuat tabel lagi)."""
        self.em.set_state(asal.em.get_state())
        self.em.buf, self.em.bufi = copy.deepcopy(asal.em.buf), dict(asal.em.bufi)
        self.em.y_true = dict(asal.em.y_true)
        for a in ('trim', 'f', 'gas', 'w', 'k', 'y'):
            setattr(self, a, copy.deepcopy(getattr(asal, a)))

    def pasang(self, a):
        """Mulai dari keadaan tersimpan (data/awal.json): sudah tenang di setpoint demo."""
        self.em.set_state(a['x'])
        self.trim, self.w = dict(a['trim']), a['w']
        self.k = 1
        self.em.y_true.update(a['y'])
        self.maju()
        for k, b in self.em.buf.items():          # tunda ukur berisi nilai awal
            b[:] = [self.em.y_true[k]] * len(b)
        self.maju()

    def maju(self, w=None, gangguan=None):
        """Maju satu DT. w = perintah daya kompresor SR (MW); None = perintah terakhir ditahan."""
        if w is not None:
            self.w = float(w)
        self.f += ((self.gas - 1.0) / 0.05 - self.f) * DT / 15.0
        u = {k: self.u0[k] + self.f * (self.u5[k] - self.u0[k]) for k in self.u5}
        yb = self.em.y_true if self.k else self.y
        for v, (s, kc, ti) in SUPERHEAT.items():
            e = self.sp_sh[v] - yb[s]
            self.trim[v] = min(6.0, max(-6.0, self.trim[v] + kc * e * DT / ti))
            u['v.' + v] += min(6.0, max(-6.0, self.trim[v] + kc * e))
        u['W.SR1'] = self.w
        self.y = self.em.step(u, {'feed': self.gas}, gangguan or {})
        self.k += 1
        return self.y

    @property
    def t_proses(self):
        """T_LNG di keluaran penukar, tanpa tunda ukur dan tanpa gangguan sensor."""
        return self.em.y_true['T_LNG']

    @property
    def w_terpakai(self):
        return self.em.act['W.SR1']
