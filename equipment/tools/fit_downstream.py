"""Turn a full-plant march (optim/mfc/downstream.py) into a plant-scale cost curve for one equipment.

V(T) = s * sum of the downstream cycles' power at the plant optimum with the interface held at T,
minus its value at T_ref. s scales the MFC model's 1 kmol/s of NG to the plant's NG flow at that
interface. The slope dV/dT at T_ref is the boundary price that k_down approximated.

Usage: python3 fit_downstream.py <march.json> <scale> <T_ref_C> <degree> <out.json> [units: MW|kW] [eta_factor]
eta_factor: the MFC model's compressors run at 90 % (J&S 2006); on the Jensen 2003 basis (75 %) the same cycles
need 0.90/0.75 = 1.2 times the work, exactly, since the cycle states do not depend on the efficiency.
Several march files can be merged by joining their paths with a comma.
"""
import json, sys
import numpy as np


def fit(src, s, T_ref, deg, units='MW', eta_factor=1.0):
    ds = [json.load(open(f)) for f in src.split(',')]
    d = ds[0]
    k, down = d['k'], d['down']
    pts = [d['centre']] + [p for x in ds for p in x['points']]
    s = s * eta_factor
    T = np.array([p['held_C'] if p['held_C'] is not None else p['Tng_C'][k] for p in pts])
    Wd = np.array([sum(p['W'][n] for n in down) for p in pts]) * s          # MW, plant scale
    Wt = np.array([p['W_MW'] for p in pts]) * s
    o = np.argsort(T); T, Wd, Wt = T[o], Wd[o], Wt[o]
    c = np.polyfit(T - T_ref, Wd, deg)
    c[-1] -= np.polyval(c, 0.0)                                              # V(T_ref) = 0
    resid = Wd - np.polyval(c, T - T_ref) - (Wd - np.polyval(c, T - T_ref)).mean()
    slope = np.polyval(np.polyder(c), 0.0)                                   # MW/K at T_ref
    mult = 1e3 if units == 'kW' else 1.0
    return dict(source=src, k=k, down=down, scale=s, eta_factor=eta_factor, T_ref_C=T_ref, degree=deg, units=units,
                coef_MW=c.tolist(), coef_kW=(c * 1e3).tolist(), slope_kW_per_K=float(slope * 1e3),
                range_C=[float(T.min()), float(T.max())], n=int(len(T)),
                fit_rms_kW=float(np.sqrt(np.mean(resid ** 2)) * 1e3),
                points=[dict(T_C=float(a), down_MW=float(b), total_MW=float(t)) for a, b, t in zip(T, Wd, Wt)])


if __name__ == '__main__':
    src, s, T_ref, deg, out = sys.argv[1], float(sys.argv[2]), float(sys.argv[3]), int(sys.argv[4]), sys.argv[5]
    units = sys.argv[6] if len(sys.argv) > 6 else 'MW'
    ef = float(sys.argv[7]) if len(sys.argv) > 7 else 1.0
    r = fit(src, s, T_ref, deg, units, ef)
    json.dump(r, open(out, 'w'), indent=1)
    print(f"k = {r['k']}: {r['n']} points, {r['range_C'][0]:.2f} to {r['range_C'][1]:.2f} C; slope at {T_ref} C = "
          f"{r['slope_kW_per_K']:.0f} kW/K; fit rms {r['fit_rms_kW']:.1f} kW; wrote {out}")
