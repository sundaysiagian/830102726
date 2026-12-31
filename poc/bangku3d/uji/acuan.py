"""Sisi Python untuk mesin-uji.mjs: menjalankan model/emulator + poc/kilang_model.py dan libkendali.so apa adanya.
Masukan: JSON dari stdin; keluaran: JSON ke stdout."""
import ctypes
import json
import sys
import warnings
from pathlib import Path

warnings.filterwarnings('ignore')
POC = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(POC))
import kilang_model as M  # noqa: E402
import protokol as P  # noqa: E402

minta = json.load(sys.stdin)
awal = json.loads((POC / 'data' / 'awal.json').read_text())
hasil = {'kilang': {}, 'kendali': []}
for s in minta['skenario']:
    k = M.Kilang()
    if s['awal'] == 'demo':
        k.pasang(awal)
    rek = []
    for i in range(s['n']):
        for q in s['peristiwa']:
            if q['i'] == i:
                if 'gas' in q:
                    k.gas = q['gas']
                if 'Tsea' in q:
                    k.em.d['Tsea'] = q['Tsea']
                if 'ff1' in q:                       # FF-1 tidak diatur kilang_model.py; perintah terakhir ditahan emulator
                    k.em.u['ff.FF-1'] = q['ff1']
                if 'N2' in q:
                    k.em.d['N2shift'] = q['N2']
                if 'dw' in q:
                    k.w += q['dw']
        k.maju(None, s.get('gangguan'))
        if i % 10 == 9:
            rek.append([k.y, k.em.y_true])
    hasil['kilang'][s['nama']] = rek

lib = ctypes.CDLL(str(POC / 'kendali' / 'libkendali.so'))
lib.kd_ukuran.restype = ctypes.c_size_t
st = ctypes.create_string_buffer(lib.kd_ukuran())
buf = ctypes.create_string_buffer(1024)
for q in minta['kendali']:
    t = ctypes.c_uint32(q['t'])
    if q['op'] == 'mulai':
        lib.kd_mulai(st, t)
    elif q['op'] == 'terima':
        b = bytes.fromhex(q['b'])
        lib.kd_terima(st, b, len(b), t, None)
    else:
        lib.kd_periksa(st, t)
    n = lib.kd_ambil(st, buf, 1024)
    hasil['kendali'].append([buf.raw[:n].hex(), lib.kd_mode(st)])
hasil['frame'] = [P.frame(7, 1, P.floats(1.5, -155.4)).hex(), P.data_konfig(P.KONFIG).hex()]
json.dump(hasil, sys.stdout)
