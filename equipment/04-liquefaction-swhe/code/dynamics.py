"""Liquefaction SWHE NG2: control loop for the chosen CV, first-order model, SIMC vs Ziegler-Nichols.

Pairing (step 12): CV -> setpoint of the liquefaction compressor suction PC (P_low).
Model, first order plus delay:
  gain   k = dCV/dP_low at the optimum (central difference on the rigorous model, steps9_12.ev)
  lag    tau = C / W_hot: heat capacity of NG2's metal over the heat-capacity flow of its hot streams,
         Q / (T_in - T_out). Metal mass 180 t [ASUMSI]: a typical large LNG coil-wound exchanger is
         5 m x 55 m and 450 t (Riviera 2023, citing Air Products); NG2 is 5 m x 22 m (Mosbergvik 2007),
         scaled by height. Aluminium c_p 800 J/(kg K) near 200 K (Incropera, Table A.1: 797 at 200 K).
         The fluid hold-up is not counted (volumes unknown), so tau is a lower bound.
  delay  theta 10 s [ASUMSI]: temperature measurement + the inner pressure loop.
Sensitivity: tau x0.5 and x2, theta 5 and 20 s.
Run: LCHX_CV=Tout python3 dynamics.py  -> ../results/dynamics_Tout.json, ../lchx_dynamics_Tout.png (also dTw)
"""
import importlib.util, json, os, sys
import numpy as np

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
import steps9_12 as M
import tuning as TU

OUT = os.path.join(HERE, '..', 'results')
CV = os.environ.get('LCHX_CV', 'dTw')
LABEL = {'dTw': ('$\\Delta T_w$', 'K'), 'Tout': ('$T_{out}$', 'K'), 'F_LR': ('$F_{LR}$', 't/h'),
         'W': ('$W_{LR}$', 'MW'), 'P_low': ('$P_{low}$', 'bar')}
M_METAL = 180e3          # kg [ASUMSI], see the docstring
C_AL = 800.0             # J/(kg K), aluminium near 200 K
THETA = 10.0             # s [ASUMSI]


def main():
    s12 = json.load(open(os.path.join(OUT, 's12.json')))
    P0 = s12['nominal']['P_low'] * 1e5
    dp = 0.01e5
    rp, rm, r0 = M.ev(P0 + dp), M.ev(P0 - dp), M.ev(P0)
    k = (rp[CV] - rm[CV]) / (2 * dp / 1e5)                       # CV unit per bar
    W_hot = r0['Q'] * 1e6 / (M.T_IN - r0['Tout'])                # W/K
    C = M_METAL * C_AL
    tau = C / W_hot
    print(f'Loop CV {CV} -> P_low: P_low {P0/1e5:.4f} bar, {CV} {r0[CV]:.3f}, k = {k:.4f} per bar')
    print(f'  Q {r0["Q"]:.2f} MW, W_hot {W_hot/1e6:.3f} MW/K, C metal {C/1e6:.1f} MJ/K -> tau {tau:.1f} s, theta {THETA:.0f} s')
    res = {}
    for tl, tf in (('nominal', 1.0), ('tau x0.5', 0.5), ('tau x2', 2.0)):
        for th in (5.0, THETA, 20.0):
            if tl != 'nominal' and th != THETA:
                continue
            r = TU.compare(k, tau * tf, th)
            key = f'{tl}, theta {th:.0f}'
            res[key] = {n: {kk: vv for kk, vv in v.items() if kk not in ('t', 'y', 'u')} for n, v in r.items()}
            for n, v in r.items():
                print(f'  {key:20s} {n:4s}: Kc {v["Kc"]:.5f} bar/unit, tauI {v["tauI"]:.1f} s, Ms {v["Ms"]:.2f}, '
                      f'GM {v["GM"]:.2f}, PM {v["PM"]:.0f} deg, IAE sp {v["IAE_sp"]:.1f} d {v["IAE_d"]:.1f}, '
                      f'overshoot {v["overshoot_pct"]:.0f} %')
            if key == f'nominal, theta {THETA:.0f}':
                nominal = r
    out = dict(CV=CV, P_low=P0 / 1e5, y0=r0[CV], k=k, Q_MW=r0['Q'], W_hot_MW_per_K=W_hot / 1e6,
               C_MJ_per_K=C / 1e6, tau_s=tau, theta_s=THETA, tunings=res)
    json.dump(out, open(os.path.join(OUT, f'dynamics_{CV}.json'), 'w'), indent=1, default=float)
    return out, nominal


if __name__ == '__main__':
    out, r = main()
    import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
    plt.rcParams.update({'font.size': 9, 'axes.labelsize': 9, 'xtick.labelsize': 8, 'ytick.labelsize': 8, 'axes.titlesize': 9})
    fig, (a1, a2) = plt.subplots(2, 1, figsize=(7.2, 4.6), sharex=True)
    col = {'SIMC': '#1f4ea1', 'ZN': '#c0392b'}
    lab, unit = LABEL[CV]
    for n, v in r.items():
        a1.plot(v['t'], v['y'], color=col[n], lw=1.4,
                label=f'{n}: $K_c$ {v["Kc"]:.4f} bar/{unit}, $\\tau_I$ {v["tauI"]:.0f} s, $M_s$ {v["Ms"]:.2f}')
        a2.plot(v['t'], v['u'], color=col[n], lw=1.4)
    t_end = r['SIMC']['t'][-1]
    for a in (a1, a2):
        a.axvline(t_end / 2, color='0.5', lw=0.8, ls=':')
    a1.axhline(1.0, color='0.3', lw=0.8, ls='--')
    a1.set_ylabel(f'{lab} ({unit}, perubahan)')
    a2.set_ylabel('$P_{low}$ (bar, perubahan)')
    a2.set_xlabel('waktu (s)')
    a1.set_title(f'Loop {lab} $\\to P_{{low}}$: setpoint naik 1 {unit}, lalu gangguan di input pada t = {t_end/2:.0f} s')
    a1.legend(frameon=False, loc='lower right')
    fig.tight_layout()
    fig.savefig(os.path.join(HERE, '..', f'lchx_dynamics_{CV}.png'), dpi=300)
    print('wrote figure')
    try:
        chk = render_check(fig, final_width_in=7.2, min_pt=7)
        print('render_check:', {k_: v for k_, v in chk.items() if v} or 'nothing found')
    except NameError:
        print('render_check: helpers not loaded')
