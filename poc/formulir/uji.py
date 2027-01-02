"""Uji formulir dari ujung ke ujung: isi di browser, export, lalu muat ke kendali.c lewat frame D3.

    python3 poc/formulir/uji.py        perlu node + playwright dan poc/kendali/libkendali.so
"""
import binascii
import json
import struct
import subprocess
import sys
import tempfile
from pathlib import Path

SINI = Path(__file__).resolve().parent
sys.path[:0] = [str(SINI.parent), str(SINI.parent / 'uji'), str(SINI)]
import protokol as P  # noqa: E402
from ekspor_h_cs import ambil  # noqa: E402
from test_kendali import Board  # noqa: E402

crc = lambda v: '%08X' % binascii.crc32(struct.pack('<%df' % len(v), *v))  # noqa: E731
with tempfile.TemporaryDirectory() as t:
    subprocess.run(['node', str(SINI / 'uji.cjs'), str(SINI), t], check=True)
    for nama in ('bawaan', 'contoh', 'impor', 'pecahan'):
        d = json.loads((Path(t) / (nama + '.json')).read_text())
        k = d['pengendali']
        assert list(k) == list(P.KONFIG) and len(d['soc']['H']) == 4
        assert d['hash'] == crc(list(k.values())), nama
        assert d['hash_soc'] == crc([x for r in d['soc']['H'] for x in r] + d['soc']['cs']), nama
        muatan = P.data_konfig(k)
        assert d['hash'] == '%08X' % struct.unpack('<I', muatan[-4:])
        b = Board()
        b.kirim(P.D3, muatan)
        b.maju(150)
        assert P.MODE[int(b.d4['mode'])] == 'MANUAL', nama       # kendali.c menghitung ulang hash dan menerima
        rusak = Board()
        rusak.kirim(P.D3, P.floats(*dict(k, sp=k['sp'] - 0.1).values()) + muatan[-4:])
        rusak.maju(150)
        assert P.MODE[int(rusak.d4['mode'])] == 'FAULT', nama    # satu nilai diubah tanpa hash baru: ditolak
        print('%-8s %s  %s  diterima kendali.c, versi yang diubah ditolak' % (nama, d['hash'], d['hash_soc']))
        if nama == 'bawaan':
            assert k == dict(P.KONFIG, u_awal=40.8) and d['soc'] == {x: ambil()[x] for x in ('H', 'cs')} and not d['data_dummy']
        if nama == 'impor':
            assert d['soc'] == {x: ambil('spec_screen')[x] for x in ('H', 'cs')}
print('LULUS')
