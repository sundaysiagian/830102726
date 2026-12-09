"""Precooler: control loops for the active constraints, a first-order dynamic model, SIMC vs Ziegler-Nichols.

Active constraint at the optimum (steps 10-12, full-plant cost): C1 (T1 <= -21 C) only; C7 is inactive
and P_LP is a free degree of freedom. Pairing:
  loop 1  CV T1, NG out of NG1A      MV P_MP, MP suction pressure    TC cascaded onto the MP suction PC
  loop 2  CV F_LP, PR flow through the LP stage (best single CV of step 12)
          MV P_LP setpoint            FC cascaded onto the LP suction PC (inner loop: vapour residence time)
Loop 1 model, first order plus delay:
  gain   k = dT1/dP_MP at the operating point (central difference on the rigorous model)
  lag    tau = C_A / W_A, the heat capacity of NG1A's metal and hot fluid hold-up (Jensen 2003, Table E.4:
         mass 90 t, stream volumes) over the heat-capacity flow of its hot streams, Q_A / (T_in - T1)
  delay  theta, temperature measurement and the inner pressure loop            [ASUMSI]
Loop 2 model, first order plus delay: gain dF_LP/dP_LP with T1 held, lag C_B / W_B (NG1B metal 70 t and
hot hold-up, Table E.4), delay THETA_F; inner PC time scale = vapour residence time of NG1B's boiling side.

Run: python3 dynamics.py  -> ../results/dynamics.json, ../precooler_dynamics.png
"""
import importlib.util, json, os, sys
import numpy as np

# figure-style helpers, for render_check only: the document's other figures use the
# rcParams set below, so apply_figure_style is deliberately not called here
import glob as _glob, pathlib
_plugins = os.environ.get("CS_PLUGINS") or (os.environ["CS_WORKDIR"].rpartition("/claude-science-work/")[0] if os.environ.get("CS_WORKDIR") else os.environ.get("HOME", "")) + "/.claude/plugins/synced/*"
try:
    _hf = [f for g in ("", "~g*") for f in _glob.glob(_plugins + "/claude-science" + g + "/skills/sci-core-figure-style/kernel.py") if os.path.isfile(f) and os.access(f, os.R_OK) and (_plugins == os.environ.get("CS_PLUGINS") or os.name == "posix" and all(not s.st_mode & (0o22 if s.st_gid else 2) and s.st_uid in (0, os.getuid()) for s in map(os.stat, [f, *list(pathlib.Path(f).parents)[:8]])))]
    exec(pathlib.Path(max(_hf, key=os.path.getctime) if len({f.rpartition("/claude-science")[0] for f in _hf}) == 1 else "/helpers-not-found").read_text(encoding="utf-8"))
except OSError:
    print("figure helpers not loaded")

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, '..', '..', 'tools'))
_spec = importlib.util.spec_from_file_location('_p_steps9_12', os.path.join(HERE, 'steps9_12.py'))
S = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(S)
import precooler as P
import tuning as TU
from eos import Cubic

K = S.K
OUT = os.path.join(HERE, '..', 'results')
pr = Cubic('PR')

M_METAL_A = 90e3              # kg, NG1A, Jensen 2003 Table E.4
C_AL = 900.0                  # J/(kg K), aluminium near 300 K (Incropera, Table A.1: 903)  [Sebagian]
V_HOT_A = {'NG': 7.0, 'PR': 7.0, 'LR': 5.0, 'SR': 5.0}      # m3, Jensen 2003 Table E.4 (streams 2-5)
V_COLD_B = 14.0               # m3, NG1B stream 1 (PR evaporating, LP), Table E.4
M_METAL_B = 70e3              # kg, NG1B, Jensen 2003 Table E.4
V_HOT_B = {'NG': 10.0, 'PR': 6.0, 'LR': 4.0, 'SR': 4.0}     # m3, Jensen 2003 Table E.4 (streams 2-5)
THETA_F = 5.0                 # s, flow measurement + closed inner pressure loop        [ASUMSI]
M_LP_VAP = 505572 / 3600      # kg/s, PR evaporating in NG1B, Table E.5
THETA = 10.0                  # s, measurement + inner pressure loop                  [ASUMSI]


def hold_up_capacity(T1, Tw=12.0, vols=None):
    """Heat capacity (J/K) of the hot fluid inside a stage at its mean temperature (NG1A by default)."""
    Tm = 0.5 * (Tw + T1) + K
    phase = {'NG': 'V', 'PR': 'L', 'LR': 'V', 'SR': 'V'}
    C = 0.0; parts = {}
    for s, V in (V_HOT_A if vols is None else vols).items():
        z, Pp = P.Z[s], P.P_HOT[s]
        rho = pr.rho(z, Tm, Pp, phase[s])
        mw = float(np.dot(z, P.MW if hasattr(P, 'MW') else [28.0134, 16.0428, 30.069, 44.0956])) / 1e3
        cp = (pr.h(z, Tm + 0.5, Pp, phase[s]) - pr.h(z, Tm - 0.5, Pp, phase[s])) / mw      # J/(kg K)
        parts[s] = V * rho * cp; C += parts[s]
    return C, parts


def main():
    d = S.NOM
    Pm0 = S.pmp_for_T1(d)
    a0 = S.stageA(Pm0, d)
    T1 = a0['Tout'] - K
    dp = 0.05e5
    k = ((S.stageA(Pm0 + dp, d)['Tout']) - (S.stageA(Pm0 - dp, d)['Tout'])) / (2 * dp / 1e5)     # K/bar
    W_A = a0['Q'] / (12.0 - T1)                                                                     # W/K
    C_fl, parts = hold_up_capacity(T1)
    C_A = M_METAL_A * C_AL + C_fl
    tau = C_A / W_A
    out = dict(P_MP=Pm0 / 1e5, T1=T1, k_K_per_bar=k, Q_A_MW=a0['Q'] / 1e6, W_A_MW_per_K=W_A / 1e6,
               C_metal_MJ_per_K=M_METAL_A * C_AL / 1e6, C_fluid_MJ_per_K={s: v / 1e6 for s, v in parts.items()},
               C_A_MJ_per_K=C_A / 1e6, tau_s=tau, theta_s=THETA)
    print(f'Loop 1 (T1 -> P_MP): P_MP {Pm0/1e5:.3f} bar, T1 {T1:.2f} C, k = {k:.3f} K/bar')
    print(f'  Q_A {a0["Q"]/1e6:.1f} MW, W_A {W_A/1e6:.3f} MW/K; C metal {M_METAL_A*C_AL/1e6:.1f} + fluid {C_fl/1e6:.1f} MJ/K '
          f'({", ".join(f"{s} {v/1e6:.2f}" for s, v in parts.items())}) -> tau {tau:.1f} s, theta {THETA:.0f} s')

    res = {}
    for th in (5.0, THETA, 20.0):
        r = TU.compare(k, tau, th)
        res[th] = {n: {kk: vv for kk, vv in v.items() if kk not in ('t', 'y', 'u')} for n, v in r.items()}
        for n, v in r.items():
            print(f'  theta {th:4.0f} s {n:4s}: Kc {v["Kc"]:.4f} bar/K, tauI {v["tauI"]:.1f} s, Ms {v["Ms"]:.2f}, GM {v["GM"]:.2f}, '
                  f'PM {v["PM"]:.0f} deg, IAE sp {v["IAE_sp"]:.1f} d {v["IAE_d"]:.1f}, overshoot {v["overshoot_pct"]:.0f} %')
        if th == THETA:
            nominal = r
    out['tunings'] = {str(k_): v for k_, v in res.items()}

    # loop 2, outer: F_LP -> P_LP setpoint, at the optimum P_LP with T1 held (C1 active, C7 inactive)
    ip = json.load(open(os.path.join(OUT, 'ipopt.json')))['rigorous']
    Pl = ip['P_LP'] * 1e5
    dpl = 0.05e5
    rp, rm, r0 = S.full(a0, Pm0, Pl + dpl, d), S.full(a0, Pm0, Pl - dpl, d), S.full(a0, Pm0, Pl, d)
    kF = (rp['F_LP'] - rm['F_LP']) / (2 * dpl / 1e5)                 # t/h per bar
    Q_B = S.stageB(a0, Pl, d)['Q']
    W_B = Q_B / (T1 - r0['T2'])                                        # W/K, hot streams of NG1B
    C_flB, partsB = hold_up_capacity(r0['T2'], Tw=T1, vols=V_HOT_B)
    C_B = M_METAL_B * C_AL + C_flB
    tauF = C_B / W_B
    rF = TU.compare(kF, tauF, THETA_F)
    out['loop2'] = dict(P_LP=Pl / 1e5, F_LP=r0['F_LP'], T2=r0['T2'], k_tph_per_bar=kF, Q_B_MW=Q_B / 1e6,
                        W_B_MW_per_K=W_B / 1e6, C_metal_MJ_per_K=M_METAL_B * C_AL / 1e6,
                        C_fluid_MJ_per_K=C_flB / 1e6, tau_s=tauF, theta_s=THETA_F,
                        tunings={n: {kk: vv for kk, vv in v.items() if kk not in ('t', 'y', 'u')} for n, v in rF.items()})
    print(f'Loop 2 (F_LP -> P_LP sp): P_LP {Pl/1e5:.3f} bar, F_LP {r0["F_LP"]:.1f} t/h, k = {kF:.1f} t/h per bar')
    print(f'  Q_B {Q_B/1e6:.1f} MW, W_B {W_B/1e6:.3f} MW/K; C metal {M_METAL_B*C_AL/1e6:.1f} + fluid {C_flB/1e6:.1f} MJ/K '
          f'-> tau {tauF:.1f} s, theta {THETA_F:.0f} s')
    for n, v in rF.items():
        print(f'  {n:4s}: Kc {v["Kc"]:.5f} bar per t/h, tauI {v["tauI"]:.1f} s, Ms {v["Ms"]:.2f}, GM {v["GM"]:.2f}, '
              f'PM {v["PM"]:.0f} deg, IAE sp {v["IAE_sp"]:.1f} d {v["IAE_d"]:.1f}, overshoot {v["overshoot_pct"]:.0f} %')

    # loop 2, inner: LP suction pressure, vapour residence time on NG1B's boiling side
    Tv = P.dew_T(Pl) + S.SH_LP                     # K, vapour at the outlet (dew + superheat)
    rho_v = pr.rho(P.Z['PR'], Tv, Pl, 'V')
    tau_P = V_COLD_B * rho_v / M_LP_VAP
    out.update(P_LP=Pl / 1e5, rho_LP_vap=rho_v, tau_P_s=tau_P)
    print(f'Inner PC (P_LP): vapour {rho_v:.1f} kg/m3 in {V_COLD_B:.0f} m3, flow {M_LP_VAP:.0f} kg/s -> residence {tau_P:.2f} s '
          f'({tauF/tau_P:.0f}x faster than the F_LP loop, {tau/tau_P:.0f}x faster than loop 1)')
    json.dump(out, open(os.path.join(OUT, 'dynamics.json'), 'w'), indent=1, default=float)
    return out, nominal, rF


if __name__ == '__main__':
    out, r, rF = main()
    import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
    plt.rcParams.update({'font.size': 9, 'axes.labelsize': 9, 'xtick.labelsize': 8, 'ytick.labelsize': 8, 'axes.titlesize': 9})
    fig, (a1, a2) = plt.subplots(2, 1, figsize=(7.2, 4.6), sharex=True)
    col = {'SIMC': '#1f4ea1', 'ZN': '#c0392b'}
    for n, v in r.items():
        lab = f'{n}: $K_c$ {v["Kc"]:.3f} bar/K, $\\tau_I$ {v["tauI"]:.0f} s, $M_s$ {v["Ms"]:.2f}'
        a1.plot(v['t'], v['y'], color=col[n], lw=1.4, label=lab)
        a2.plot(v['t'], v['u'], color=col[n], lw=1.4)
    t_end = r['SIMC']['t'][-1]
    for a in (a1, a2):
        a.axvline(t_end / 2, color='0.5', lw=0.8, ls=':')
    a1.axhline(1.0, color='0.3', lw=0.8, ls='--')
    a1.set_ylabel('$T_1$ (K, perubahan)')
    a2.set_ylabel('$P_{MP}$ (bar, perubahan)')
    a2.set_xlabel('waktu (s)')
    a1.set_title(f'Loop $T_1 \\to P_{{MP}}$: setpoint naik 1 K, lalu gangguan di input pada t = {t_end/2:.0f} s')
    a1.legend(frameon=False, loc='lower right')
    fig.tight_layout()
    fig.savefig(os.path.join(HERE, '..', 'precooler_dynamics.png'), dpi=300)
    print('wrote figure')
    try:
        chk = render_check(fig, final_width_in=7.2, min_pt=7)
        print('render_check:', {k_: v for k_, v in chk.items() if v} or 'nothing found')
    except NameError:
        print('render_check: helpers not loaded')
