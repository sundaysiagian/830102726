"""Fit equipment 5's NG2-outlet cost (results/ng2_cost.json) for equipment 4.

Writes ../../04-liquefaction-swhe/results/downstream_ng3model.json (cubic) and _deg2.json (quadratic), in the
format steps9_12.py of equipment 4 reads: coef_MW (polynomial in T - T_ref, MW), T_ref_C, range_C, W_ref_MW
(SR compressor power at T_ref, for the 65 MW driver constraint C7).
Run: python3 fit_ng2_cost.py
"""
import json, os
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, '..', 'results', 'ng2_cost.json')
DST = os.path.join(HERE, '..', '..', '04-liquefaction-swhe', 'results')
T_REF = -78.60

rows = [r for r in json.load(open(SRC))['rows'] if 'W' in r and r.get('status') == 'ok' or ('W' in r and r['W'] > 0)]
T = np.array([r['T_in'] for r in rows]); W = np.array([r['W'] for r in rows])
W_ref = float(np.interp(T_REF, T, W))
for deg, name in ((3, 'downstream_ng3model.json'), (2, 'downstream_ng3model_deg2.json')):
    c = np.polyfit(T - T_REF, W, deg)
    rms = float(np.sqrt(np.mean((np.polyval(c, T - T_REF) - W) ** 2)))
    dc = np.polyder(c)
    slope = {f'{t:.1f}': float(np.polyval(dc, t - T_REF)) for t in (-81.0, -78.6, -77.0, -75.0, -74.0)}
    T65 = float(np.interp(65.0, W, T))
    out = dict(source='equipment/05-subcooling-swhe/results/ng2_cost.json (NG3 model, Jensen 2003 basis)', T_ref_C=T_REF,
               degree=deg, coef_MW=list(c), range_C=[float(T.min()), float(T.max())], W_ref_MW=W_ref, fit_rms_kW=rms * 1e3,
               slope_MW_per_K=slope, T_at_65MW_C=T65, n=len(T))
    json.dump(out, open(os.path.join(DST, name), 'w'), indent=1)
    print(f"degree {deg}: rms {rms*1e3:.0f} kW, W at -78.6 C {W_ref:.3f} MW, slope (MW/K) " +
          ', '.join(f'{k}: {v:.2f}' for k, v in slope.items()) + f"; W = 65 MW at {T65:.2f} C")
