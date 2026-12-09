"""Equipment 1 v3: control loops for the active constraints, a first-order model, SIMC vs Ziegler-Nichols.

Active at the optimum (v3_steps.py): C1 (T_so <= 15 C, held with a 0.5 K back-off) and the bypass at its
closed bound. Pairing:
  loop 1  CV T_so, seawater outlet     MV seawater flow m (TC cascaded onto the seawater FC)
  bypass  closed; it is an override only if a lower limit on the gas temperature ever appeared (C4 never binds)
Loop 1 model, first order plus delay:
  gain   k = dT_so/dm at the operating point (central difference, rigorous model)
  lag    tau = C / (m c_w): heat capacity of the water and tube metal in the exchanger over the water's
         heat-capacity flow. The geometry is not published, so it is built from the design UA with an assumed
         overall coefficient and tube size                                                    [ASUMSI]
  delay  theta: temperature measurement (thermowell) and valve                                [ASUMSI]
Run: python3 v3_dynamics.py  -> ../results/v3_dynamics.json, ../v3_dynamics.png
"""
import json, os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, '..', '..', 'tools'))
import v3 as M
import tuning as TU

K = M.K
U_OVERALL = 400.0        # W/(m2 K), gas (62 bar) outside, seawater inside tubes        [ASUMSI]
D_O, T_W = 0.01905, 0.00124   # m, 3/4 in tube, 18 BWG wall                              [ASUMSI]
RHO_W, RHO_TI, C_TI = 1025.0, 4500.0, 523.0   # seawater, titanium tube (kg/m3, J/(kg K))  [ASUMSI]
THETA = 10.0             # s                                                              [ASUMSI]


def main():
    st = json.load(open(os.path.join(M.RES, 'v3_steps.json')))
    m0 = st['ipopt']['m']
    dm = 0.01 * m0
    k = (M.operate(m0 + dm, 0.0)['Tso'] - M.operate(m0 - dm, 0.0)['Tso']) / (2 * dm)     # K per kg/s
    A = M.UA_D / U_OVERALL
    d_i = D_O - 2 * T_W
    V_w = A * d_i**2 / (4 * D_O)                         # water inside tubes per outer area
    V_m = A * (D_O**2 - d_i**2) / (4 * D_O)              # tube wall
    C = V_w * RHO_W * M.CP_W + V_m * RHO_TI * C_TI
    W = m0 * M.CP_W
    tau = C / W
    out = dict(m=m0, k_K_per_kgs=k, A_m2=A, V_water_m3=V_w, M_tube_kg=V_m * RHO_TI, C_MJ_per_K=C / 1e6,
               W_MW_per_K=W / 1e6, tau_s=tau, theta_s=THETA, residence_s=V_w * RHO_W / m0)
    print(f'loop T_so -> m at m {m0:.1f} kg/s: k = {k:.4f} K per kg/s; area {A:.0f} m2, water {V_w:.2f} m3, '
          f'tube {V_m*RHO_TI/1e3:.1f} t -> C {C/1e6:.1f} MJ/K, W {W/1e6:.3f} MW/K, tau {tau:.1f} s '
          f'(water residence {V_w*RHO_W/m0:.1f} s), theta {THETA:.0f} s')
    res = {}
    for th in (5.0, THETA, 20.0):
        r = TU.compare(k, tau, th)
        res[str(th)] = {n: {kk: vv for kk, vv in v.items() if kk not in ('t', 'y', 'u')} for n, v in r.items()}
        for n, v in r.items():
            print(f'  theta {th:4.0f} s {n:4s}: Kc {v["Kc"]:.2f} (kg/s)/K, tauI {v["tauI"]:.1f} s, Ms {v["Ms"]:.2f}, '
                  f'GM {v["GM"]:.2f}, PM {v["PM"]:.0f} deg, IAE sp {v["IAE_sp"]:.1f} d {v["IAE_d"]:.1f}, overshoot {v["overshoot_pct"]:.0f} %')
        if th == THETA:
            nominal = r
    out['tunings'] = res
    json.dump(out, open(os.path.join(M.RES, 'v3_dynamics.json'), 'w'), indent=1, default=float)
    return out, nominal


if __name__ == '__main__':
    out, r = main()
    import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
    plt.rcParams.update({'font.size': 9, 'axes.labelsize': 9, 'xtick.labelsize': 8, 'ytick.labelsize': 8, 'axes.titlesize': 9})
    fig, (a1, a2) = plt.subplots(2, 1, figsize=(7.2, 4.6), sharex=True)
    col = {'SIMC': '#1f4ea1', 'ZN': '#c0392b'}
    for n, v in r.items():
        a1.plot(v['t'], -v['y'], color=col[n], lw=1.4,
                label=f'{n}: $K_c$ {abs(v["Kc"]):.1f} (kg/s)/K, $\\tau_I$ {v["tauI"]:.0f} s, $M_s$ {v["Ms"]:.2f}')
        a2.plot(v['t'], -v['u'], color=col[n], lw=1.4)
    t_end = r['SIMC']['t'][-1]
    for a in (a1, a2):
        a.axvline(t_end / 2, color='0.5', lw=0.8, ls=':')
    a1.axhline(-1.0, color='0.3', lw=0.8, ls='--')
    a1.set_ylabel('$T_{so}$ (K, perubahan)')
    a2.set_ylabel('$\\dot m$ (kg/s, perubahan)')
    a2.set_xlabel('waktu (s)')
    a1.set_title(f'Loop $T_{{so}} \\to \\dot m$: setpoint turun 1 K, lalu gangguan di input pada t = {t_end/2:.0f} s')
    a1.legend(frameon=False, loc='upper right', fontsize=8)
    fig.tight_layout()
    fig.savefig(os.path.join(HERE, '..', 'v3_dynamics.png'), dpi=300)
    print('wrote figure')
