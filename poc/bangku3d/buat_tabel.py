"""Susun src/tabel.js dari data emulator (model/emulator/data) untuk kilang.js.

    python3 poc/bangku3d/buat_tabel.py

Semua titik tabel Peng-Robinson dipertahankan (tidak ada titik P atau T yang dibuang atau disampel ulang) kecuali suhu
di luar jendela penukar, yang tidak pernah dibaca emulator karena suhu node dijepit ke jendela itu (emu.py EXWIN).
Nilai dibulatkan ke KUANTUM lalu disimpan sebagai selisih kedua sepanjang T dengan kode Rice, jadi satu-satunya
kesalahan tabel adalah pembulatan setengah kuantum.
"""
import base64
import json
from pathlib import Path

import numpy as np

SINI = Path(__file__).resolve().parent
EMU = SINI.parents[1] / 'model' / 'emulator' / 'data'
V10 = SINI.parents[1] / 'model' / 'v10' / 'results'
KUANTUM = {'h': 0.02, 's': 1e-4}         # J/mol dan J/mol/K
# batas bawah dan atas T (K) yang bisa dibaca tiap tabel
JENDELA = {'hot.ng': (100, 310), 'hot.pr': (180, 310), 'hot.lr': (145, 310), 'hot.sr': (100, 310),
           'cold.prMP': (210, 310), 'cold.prLP': (185, 285), 'cold.lr': (150, 250), 'cold.sr': (100, 200)}
LEBIH = 24                               # hasil bagi >= LEBIH ditulis utuh 32 bit


class Bit:
    def __init__(self):
        self.b = []

    def tulis(self, v, n):
        self.b.append(np.array([(v >> i) & 1 for i in range(n - 1, -1, -1)], np.uint8))

    def baris(self, d):
        """Satu baris bilangan bulat, kode Rice dengan parameter k yang mengikuti rata-rata nilai sebelumnya."""
        A, N = 16, 1
        for v in np.where(d >= 0, 2 * d, -2 * d - 1).tolist():
            k = 0
            while (N << k) < A and k < 24:
                k += 1
            q = v >> k
            if q >= LEBIH:
                self.b.append(np.ones(LEBIH, np.uint8)); self.tulis(v, 32)
            else:
                self.b.append(np.r_[np.ones(q, np.uint8), np.uint8(0)])
                if k:
                    self.tulis(v & ((1 << k) - 1), k)
            A += min(v, 1 << 24); N += 1
            if N == 8:
                A >>= 1; N >>= 1

    def base64(self):
        a = np.packbits(np.concatenate(self.b))
        return base64.b64encode(a.tobytes()).decode(), len(a)


def f64(a):
    return base64.b64encode(np.asarray(a, '<f8').tobytes()).decode()


def main():
    z = np.load(EMU / 'tables.npz')
    T0, dT = float(z['T0']), float(z['dT'])
    bit, isi = Bit(), []
    maks = {}
    for k in z.files:
        if z[k].ndim != 3:
            continue
        a = z[k]
        j0, j1 = 0, a.shape[2]
        if k[:-2] in JENDELA:
            lo, hi = JENDELA[k[:-2]]
            j0, j1 = int(round((lo - T0) / dT)), int(round((hi - T0) / dT)) + 1
        q = KUANTUM[k[-1]]
        b = np.rint(a[:, :, j0:j1] / q).astype(np.int64)
        maks[k] = float(np.abs(b * q - a[:, :, j0:j1]).max())
        for c in b:
            for r in c:
                d = np.r_[r[0], r[1] - r[0], np.diff(r, 2)]
                bit.tulis(int(d[0]) & 0xFFFFFFFF, 32); bit.tulis(int(d[1]) & 0xFFFFFFFF, 32)
                bit.baris(d[2:])
        isi.append(dict(nama=k, bentuk=list(a.shape), j0=j0, j1=j1, q=q))
    data, n = bit.base64()
    cal = json.loads((EMU / 'calibration.json').read_text())
    opt = {c['tag']: c for c in json.loads((EMU / 'v10_opt.json').read_text())['cases']}['feed+5']
    out = dict(
        T0=T0, dT=dT, nT=int(z['nT']), dtheta=float(z['theta'][1] - z['theta'][0]), isi=isi, data=data,
        P={k[:-2]: z[k].tolist() for k in z.files if k.endswith('.P')}, vapT=z['vap.T'].tolist(), vapLnP=z['vap.lnP'].tolist(),
        dew={k[:-4]: f64(z[k]) for k in z.files if k.endswith('.dew') and k.startswith('cold')},
        bubpr=f64(z['hot.pr.bub']),
        kal={k: cal[k] for k in ('UA', 'split', 'volumes', 'Fnom', 'u0', 'd0', 'Fng0', 'inventory_mol', 'theta_src', 'x0comp',
                                 'dir', 'delays_s', 'ranges', 'pc_tuning', 'ncell', 'x0')},
        gas5=dict(W=opt['W'], F=opt['F'], P=opt['P']),
        awal=json.loads((SINI.parent / 'data' / 'awal.json').read_text()))
    soc = json.loads((V10 / 'soc.json').read_text())
    g = SINI / 'src' / 'soc_data.js'
    g.write_text('// Dibuat oleh buat_tabel.py dari model/v10/results/soc.json. Jangan disunting.\nexport default ' + json.dumps(dict(
        nama=soc['y'], y0=soc['y0'], independen=soc['independent'], H={k: soc[k]['H'] for k in ('benchmark', 'spec_screen')},
        rugiLokal={k: soc[k]['metrics'][0] for k in ('benchmark', 'spec_screen')})) + ';\n')
    f = SINI / 'src' / 'tabel.js'
    f.write_text('// Dibuat oleh buat_tabel.py dari model/emulator/data. Jangan disunting.\nexport default '
                 + json.dumps(out, separators=(',', ':')) + ';\n')
    print('%s: %d byte (tabel %d byte biner)' % (f, f.stat().st_size, n))
    print('pembulatan terbesar: h %.4f J/mol, s %.6f J/mol/K' % (
        max(v for k, v in maks.items() if k.endswith('h')), max(v for k, v in maks.items() if k.endswith('.s'))))


if __name__ == '__main__':
    main()
