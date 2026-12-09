"""NG2 with the SR flow that closes NG3 (equipment 5: 632.176 t/h) instead of Table E.5 (463.642 t/h).

UA at the design value, LR at 10 K superheat; P_low 1.6-2.0 bar. The LR suction volume is scaled from
the 42 m3/s design point (ideal gas, same suction temperature). Writes ../results/probe_sr632.json.
Run: python3 probe_sr632.py
"""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import steps9_12 as M

sr = 632.176 / 463.642
out = []
for P in (1.6e5, 1.7e5, 1.8e5, 1.9e5, 2.0e5):
    for f in (1.0, sr):
        r = M.ev(P, dict(M.NOM, sr=f))
        if r is None:
            print(P / 1e5, f, 'none'); continue
        V = 42.0 * r['F_LR'] / 522.6289 * (2.0e5 / P)
        print(f"P_low {P/1e5:.2f} bar, SR x{f:.3f}: T_out {r['Tout']:.2f} C, LR {r['F_LR']:.0f} t/h (~{V:.1f} m3/s), "
              f"W_LR {r['W']:.2f} MW, Q {r['Q']:.2f} MW, pinch {r['pinch']:.2f} K")
        out.append(dict(r, sr=f, V_est=V))
json.dump(out, open(os.path.join(HERE, '..', 'results', 'probe_sr632.json'), 'w'), indent=1, default=float)
