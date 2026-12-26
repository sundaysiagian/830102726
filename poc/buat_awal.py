"""Hitung data/awal.json: kilang tenang di setpoint demo -155,4 degC (gas 100 %).

    python3 buat_awal.py        (sekitar satu menit)
"""
import json
from pathlib import Path

from kilang_model import Kilang
from protokol import KONFIG

p = Kilang()
sp, kc, ti = KONFIG['sp'], KONFIG['kc'], KONFIG['ti']
i = u = p.w
for n in range(int(3000 / 0.05)):
    if n % 2 == 0:
        e = p.y['T_LNG'] - sp
        i += kc * e * 0.1 / ti
        u = i + kc * e
    p.maju(u)
print('T_LNG %.4f degC, W.SR1 %.3f MW, trim %s' % (p.t_proses, p.w, p.trim))
f = Path(__file__).resolve().parent / 'data' / 'awal.json'
f.parent.mkdir(exist_ok=True)
f.write_text(json.dumps(dict(x=p.em.get_state(), trim=p.trim, w=p.w, y=p.em.y_true)))
