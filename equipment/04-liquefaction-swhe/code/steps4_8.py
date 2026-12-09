"""Liquefaction SWHE NG2 (equipment 4, LCHX): steps 4-8.

Operation mode: UA is fixed at the design value from steps 1-3, so the common hot outlet
temperature follows from the MV and the disturbances. The design point is the nominal of
steps 1-3: P_low 2.0 bar, LR flow set by the compressor's 42 m3/s (Bernocchi et al. 2007),
common hot outlet -78.60 C, UA 6.698 MW/K.

Step 7 objective:  J = W_LR + V_down(T_out),  V_down(-78.60 C) = 0
  W_LR    liquefaction compressor, adiabatic 75 % (Jensen 2003 p.18, one basis with eq. 1 and 2)
  V_down  full-plant cost of the NG2 outlet temperature: optim/mfc/downstream.py --k 3 holds it,
          re-optimises the SR cycle, SR power x 10.107 x 1.2, cubic fit
          (results/downstream_Tng3_plant.json; data -77.1 ... -67.5 C, below that extrapolated)
  k_down  first-order check: (heat per K carried by NG + SR out of NG2) / (COP of the SUB cycle),
          SR power at 75 %.
"""
import json, os, sys
import numpy as np
_here = os.path.dirname(os.path.abspath(__file__))
for _p in (_here, os.path.join(_here, '..', '..', '01-seawater-cooler', 'code')):
    sys.path.insert(0, _p)
import lchx
from lchx import K, Z, MW, HOT, KGH, T_IN, LCHX, operate, lr_power, dew_T, SH_OUT
import eos

T_LNG = -155.0                        # C, NG3 outlet (OGJ 2007; J&S active constraint)
DP = lchx.DP
P_NG3 = {'NG': 62e5 - 3.5*DP, 'SR': 38e5 - 3.5*DP}       # mean pressure in NG3 [B1 extended]
W_SR_MODEL = 3.6479 + 0.9776          # MW, SR1+SR2 in optim/mfc at the 1 kmol/s scale
TG_COLD = np.arange(115.0, 215.0 + 1e-9, 0.2)            # K, down to the LNG temperature
PLANT_JSON = os.path.join(_here, '..', 'results', os.environ.get('LCHX_FIT_FILE', 'downstream_ng3model.json'))
COST = os.environ.get('LCHX_COST', 'plant')


def v_down(Tout_C):
    """W. Full-plant cost of the NG2 outlet temperature, zero at the fit's T_ref (-78.6 C)."""
    v = json.load(open(PLANT_JSON))
    return float(np.polyval(v['coef_MW'], Tout_C - v['T_ref_C'])) * 1e6


def k_down(Tout, scale_ng):
    """(heat per K out of NG2 carried into NG3) / (COP of the SUB cycle). Returns kW/K."""
    tabs = {s: lchx.table(Z[s], P_NG3[s], TG_COLD) for s in ('NG', 'SR')}
    T0 = Tout + K
    dT = 0.5
    dHdT = sum(KGH[s]/3600*scale_ng * (np.interp(T0+dT, TG_COLD, tabs[s][0])
                                       - np.interp(T0-dT, TG_COLD, tabs[s][0])) / (2*dT)
               for s in ('NG', 'SR'))                     # W/K
    Q_schx = sum(KGH[s]/3600*scale_ng * (np.interp(T0, TG_COLD, tabs[s][0])
                                         - np.interp(T_LNG+K, TG_COLD, tabs[s][0]))
                 for s in ('NG', 'SR'))                   # W
    n_ng = KGH['NG']/3600/(Z['NG'] @ MW/1000)
    W_sr = W_SR_MODEL*1e6 * (n_ng/1000.0) * lchx.ETA_JS / lchx.ETA   # W, scaled to the plant, at 75 %
    cop = Q_schx / W_sr
    return dHdT/cop, dHdT, Q_schx, W_sr, cop


if __name__ == '__main__':
    S = LCHX()
    Tnom = S.close_on_compressor()
    dnom = S.design(Tnom, N=400)
    UA_D = dnom['UA']
    print(f"Design point (steps 1-3): P_low {S.P_low/1e5:.2f} bar, Tout {Tnom:.2f} C, "
          f"UA {UA_D/1e6:.3f} MW/K, LR {dnom['mc']*3.6:.0f} t/h")

    kd, dHdT, Q_schx, W_sr, cop = k_down(Tnom, 1.0)
    print(f"\n--- Step 7, k_down ---")
    print(f"  heat per K leaving NG2 (NG + SR): {dHdT/1e6:.3f} MW/K")
    print(f"  NG3 duty to reach {T_LNG:.0f} C: {Q_schx/1e6:.1f} MW; SR compressor {W_sr/1e6:.1f} MW "
          f"(optim/mfc {W_SR_MODEL:.3f} MW at 1 kmol/s, scaled)")
    print(f"  COP of the SUB cycle = {cop:.3f}  ->  k_down = {kd/1e3:.0f} kW/K")
    print(f"  (precooler used 1782 kW/K: 2.471 MW/K / COP 1.387)")

    def J(d, P_low, kd, Tref, scale=1.0):
        W, info = lr_power(d, P_low)
        lin = W + kd*(d['Tout'] - K - Tref)
        if COST == 'plant':                       # downstream cost scales with the plant's flow
            return W + scale*(v_down(d['Tout'] - K) - v_down(Tref)), W, dict(info, J_lin=lin)
        return lin, W, dict(info, J_lin=lin)

    print(f"\n--- Step 7, response to the MV (operation mode, UA fixed at {UA_D/1e6:.3f} MW/K) ---")
    print(f"{'P_low':>6} {'Tout C':>8} {'LR t/h':>8} {'Q MW':>7} {'W MW':>7} {'J lin MW':>9} {'J MW':>8} {'pinch':>6}")
    base = None; scan = []
    for Pb in np.round(np.arange(2.0, 3.201, 0.05), 3):
        d = operate(S, Pb*1e5, UA_D)
        if d is None:
            print(f"{Pb:6.2f}   infeasible (cold outlet warmer than the hot inlet)")
            continue
        Jv, W, info = J(d, Pb*1e5, kd, Tnom)
        if base is None: base = Jv
        print(f"{Pb:6.2f} {d['Tout']-K:8.2f} {d['mc']*3.6:8.0f} {d['Q']/1e6:7.2f} {W/1e6:7.2f} "
              f"{info['J_lin']/1e6:9.3f} {Jv/1e6:8.3f} {d['pinch']:6.2f}")
        scan.append(dict(P_low=float(Pb), Tout=float(d['Tout']-K), W=W/1e6, J=Jv/1e6, J_lin=info['J_lin']/1e6,
                         F_LR=float(d['mc']*3.6), pinch=float(d['pinch'])))
    S.P_low = lchx.P_LOW0

    print(f"\n--- Step 4, disturbances (at the nominal MV, UA fixed) ---")
    print(f"{'case':<34} {'Tout C':>8} {'W MW':>7} {'J MW':>8} {'dJ MW':>7}")
    d0 = operate(S, lchx.P_LOW0, UA_D)
    J0, W0, _ = J(d0, lchx.P_LOW0, kd, Tnom)
    print(f"{'nominal':<34} {d0['Tout']-K:8.2f} {W0/1e6:7.2f} {J0/1e6:8.2f} {0.0:7.2f}")
    cases = [('throughput 90 %', dict(scale=0.9)), ('throughput 110 %', dict(scale=1.1)),
             ('inlet -56 C (precooler colder)', dict(T_in=-56.0)),
             ('inlet -50 C (precooler warmer)', dict(T_in=-50.0)),
             ('SR flow 90 %', dict(fscale={'SR': 0.9})),
             ('SR flow 110 %', dict(fscale={'SR': 1.1}))]
    for name, kw in cases:
        S.fscale = kw.pop('fscale', {})
        d = operate(S, lchx.P_LOW0, UA_D, **kw)
        if d is None:
            print(f"{name:<34}   infeasible"); S.fscale = {}; continue
        kd_c, *_ = k_down(d['Tout']-K, kw.get('scale', 1.0))
        Jv, W, _ = J(d, lchx.P_LOW0, kd_c, Tnom, kw.get('scale', 1.0))
        print(f"{name:<34} {d['Tout']-K:8.2f} {W/1e6:7.2f} {Jv/1e6:8.2f} {(Jv-J0)/1e6:7.2f}")
        S.fscale = {}

    print(f"\n--- Step 8, constraints at the nominal ---")
    print(f"  C1 P_low >= 2 bar (J&S 2006):            {lchx.P_LOW0/1e5:.2f} bar, ACTIVE at the bound")
    print(f"  C2 superheat >= 10 K (J&S 2006):         {SH_OUT:.1f} K, ACTIVE")
    print(f"  C3 positive gap everywhere:              min {d0['dT'].min():.2f} K, satisfied")
    print(f"  C4 UA <= design {UA_D/1e6:.3f} MW/K:            {d0['UA']/1e6:.3f} MW/K, ACTIVE by construction")
    json.dump(dict(cost=COST, k_down_kW_per_K=kd/1e3, Tnom=Tnom, UA=UA_D, scan=scan),
              open(os.path.join(_here, '..', 'results', 'lchx_steps4_8.json'), 'w'), indent=1)
    print(f"  C5 cold outlet colder than hot inlet:    {dew_T(lchx.P_LOW0)+SH_OUT-K:.2f} vs {T_IN:.1f} C, "
          f"margin {T_IN-(dew_T(lchx.P_LOW0)+SH_OUT-K):.2f} K")
