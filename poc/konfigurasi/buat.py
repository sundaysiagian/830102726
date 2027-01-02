"""Buat file konfigurasi contoh.  python3 konfigurasi/buat.py

hash = CRC-32 atas 14 nilai float32 LE pada urutan protokol.KONFIG, sama dengan yang dihitung ulang kendali.c.
"""
import json
import struct
import sys
import zlib
from pathlib import Path

SINI = Path(__file__).resolve().parent
sys.path.insert(0, str(SINI.parent))
import protokol as P  # noqa: E402


def isi(nama, alasan, **ubah):
    k = {**P.KONFIG, 'u_awal': 40.8, **ubah}
    h = zlib.crc32(struct.pack('<14f', *[k[n] for n in P.KONFIG]))
    return dict(format='konfigurasi-alat-uji', nama=nama, tanggal='2027-01-02', versi='1', alasan=alasan, pengendali=k, hash='%08X' % h)


a = isi('Bawaan', 'Setelan awal PoC')
b = isi('Setpoint -156', 'Jarak aman lebih besar terhadap batas -155 degC', sp=-156.0, versi=2.0)
c = isi('PI lambat', 'Gain separuh, waktu integral dua kali', kc=2.0, ti=24.0, versi=3.0)
d = isi('Contoh rusak', 'Satu nilai diubah tanpa menghitung ulang hash')
d['pengendali']['kc'] = 40.0
for i, x in enumerate((a, b, c, d), 1):
    (SINI / ('%d-%s.json' % (i, x['nama'].lower().replace(' -', '-').replace(' ', '-')))).write_text(json.dumps(x, indent=1))
    print(x['nama'], x['hash'])
