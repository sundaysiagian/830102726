"""Feed gas seawater cooler, point 3 (model), data as agreed on 4 Dec 2026.

Run: python3 model_v2.py
Steady state, lumped, counter-current, constant UA, Peng-Robinson for the gas.
"""
import numpy as np
from eos import Cubic

K = 273.15
pr = Cubic('PR')

# ---- points 1-2 (inputs/outputs)
z = [0.0275, 0.888, 0.057, 0.0275]   # N2 C1 C2 C3            [Jensen & Skogestad 2006, p.1569]
F = 1000.0                            # mol/s (model scale)    [J&S 2006, p.1569]
P_out = 61.5e5                        # Pa                      [J&S 2006, p.1569]
dP = 0.5e5                            # Pa                      [J&S 2006, p.1570, applied by analogy]
P_in = P_out + dP
T_in = 40.0 + K                       # gas inlet               [ASSUMPTION, no source]
T_out_design = 13.0 + K               # gas outlet at design    [Statoil 2001]
T_si = 5.0 + K                        # seawater inlet          [OGJ 2007]
cp_w = 3995.0                         # J/(kg K), seawater 35 g/kg, 5-15 C [CoolProp MITSW, Sharqawy et al. 2010]


def h(T, P):
    """Gas molar enthalpy, J/mol (Peng-Robinson, vapour root)."""
    return pr.h(z, T, P, 'V')


def lmtd(d1, d2):
    return (d1 - d2) / np.log(d1 / d2) if abs(d1 - d2) > 1e-9 else d1


# ---- step 6: design point -> UA
def design(dT_sw):
    Q = F * (h(T_in, P_in) - h(T_out_design, P_out))        # gas energy balance
    m = Q / (cp_w * dT_sw)                                  # seawater energy balance
    T_so = T_si + dT_sw
    d1, d2 = T_in - T_so, T_out_design - T_si               # hot end, cold end
    UA = Q / lmtd(d1, d2)                                   # rate law
    return Q, m, T_so, d1, d2, UA


# ---- operation: UA fixed, m given -> solve the 3 equations for T_out (then Q, T_so follow)
def operate(m, UA, Tin=T_in, Tsi=T_si):
    hin = h(Tin, P_in)

    def resid(Tout):
        Q = F * (hin - h(Tout, P_out))
        Tso = Tsi + Q / (m * cp_w)
        d1, d2 = Tin - Tso, Tout - Tsi
        if d1 <= 0 or d2 <= 0:
            return -1e9 if d1 <= 0 else 1e9
        return Q - UA * lmtd(d1, d2)

    lo, hi = Tsi + 1e-6, Tin - 1e-6        # bisection on T_out
    for _ in range(80):
        mid = 0.5 * (lo + hi)
        if resid(mid) > 0:
            lo = mid                        # too much heat removed for this UA -> outlet warmer
        else:
            hi = mid
    Tout = 0.5 * (lo + hi)
    Q = F * (hin - h(Tout, P_out))
    return Tout, Q, Tsi + Q / (m * cp_w)


if __name__ == '__main__':
    print('Design point (T_out = 13 C):')
    print(' dT_sw[K]  m[kg/s]  T_so[C]  dT_hot[K]  dT_cold[K]  Q[MW]   UA[kW/K]')
    for dT in (5.0, 8.6, 10.0):
        Q, m, Tso, d1, d2, UA = design(dT)
        print(f' {dT:6.1f}  {m:7.1f}  {Tso-K:7.1f}  {d1:9.1f}  {d2:10.1f}  {Q/1e6:6.3f}  {UA/1e3:8.1f}')

    dT = 8.6
    Q, m, Tso, d1, d2, UA = design(dT)
    print(f'\nChosen design dT_sw = {dT} K -> m = {m:.1f} kg/s, UA = {UA/1e3:.1f} kW/K')
    Tout, Qo, Tso_o = operate(m, UA)
    print(f'Closure check (operate at design m): T_out = {Tout-K:.3f} C, T_so = {Tso_o-K:.3f} C, Q = {Qo/1e6:.4f} MW')
    print('\nOperation with this UA, varying m:')
    for mm in (0.5 * m, m, 1.5 * m, 2 * m):
        To, Qq, Ts = operate(mm, UA)
        print(f'  m = {mm:6.1f} kg/s -> T_out = {To-K:5.2f} C, T_so = {Ts-K:5.2f} C, Q = {Qq/1e6:.3f} MW')
