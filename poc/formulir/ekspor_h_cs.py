"""Ekspor H (4 x 17) dan cs dari hasil model v10 ke file yang diimpor formulir konfigurasi.

    python3 poc/formulir/ekspor_h_cs.py                  H dengan noise acuan
    python3 poc/formulir/ekspor_h_cs.py --set spec_screen --keluar H-cs.csv

cs = H @ y0, dengan y0 = pengukuran di titik optimum nominal. Semua suhu dalam kelvin.
"""
import argparse
import csv
import json
from pathlib import Path

AKAR = Path(__file__).resolve().parents[2]


def ambil(nama_set='benchmark', sumber=AKAR / 'model/v10/results/soc.json'):
    d = json.loads(Path(sumber).read_text())
    H = [[v + 0.0 for v in r] for r in d[nama_set]['H']]            # -0.0 menjadi 0.0
    return dict(sumber='model v10, soc.json, ' + nama_set, y=d['y'], H=H,
                cs=[sum(a * b for a, b in zip(r, d['y0'])) for r in H])


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--set', default='benchmark', choices=['benchmark', 'spec_screen'])
    ap.add_argument('--keluar', default='H-cs.json')
    a = ap.parse_args()
    d = ambil(a.set)
    if a.keluar.endswith('.csv'):
        with open(a.keluar, 'w', newline='', encoding='utf-8') as f:
            w = csv.writer(f)
            w.writerow(['pengukuran', 'c1', 'c2', 'c3', 'c4'])
            for j, n in enumerate(d['y']):
                w.writerow([n] + [repr(r[j]) for r in d['H']])
            w.writerow(['cs'] + [repr(v) for v in d['cs']])
    else:
        Path(a.keluar).write_text(json.dumps(d, indent=1), encoding='utf-8')
    print('Tersimpan:', a.keluar)


if __name__ == '__main__':
    main()
