"""Subcooling SWHE NG3: the two control loops, first-order models, SIMC vs Ziegler-Nichols.

Pairing (step 12, RGA diagonal 0.80 for T_LNG and dTw):
  loop 1  T_LNG (active constraint C1)  -> setpoint of the SR compressor suction PC (P_low)
  loop 2  free CV (env SCHX_CV2, default dTw) -> SR flow (liquid turbine 25-CT-101 / valve 25-PV-1282B)
Model per loop, first order plus delay, G(s) = k exp(-theta s) / (tau s + 1):
  gain   k = dCV/dMV at the nominal optimum, central difference on the rigorous model (steps4_12.ev),
         the other MV held.
  lag    tau = C / W_hot: heat capacity of NG3's metal over the heat-capacity flow of its hot streams,
         Q / (T_in - T_LNG). Metal mass [ASUMSI]: a large LNG coil-wound exchanger is 5 m x 55 m and
         450 t (Riviera 2023, citing Air Products); NG3 is 27 m high (Mosbergvik 2007), scaled by height.
         Aluminium c_p 650 J/(kg K) [ASUMSI]: NG3 runs at 116-195 K, between Incropera Table A.1's 100 K and
         200 K rows. Fluid hold-up not counted, so tau is a lower bound.
  delay  theta 10 s [ASUMSI]: temperature measurement + the inner pressure or flow loop.
Sensitivity: tau x0.5 and x2, theta 5 and 20 s.
Run: python3 dynamics.py -> ../results/dynamics.json, ../schx_dynamics.png
"""
import json, os, sys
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
import steps4_12 as M
import tuning as TU

OUT = os.path.join(HERE, '..', 'results')
CV2 = os.environ.get('SCHX_CV2', 'dTw')
LABEL = {'T_LNG': ('$T_{LNG}$', 'K'), 'dTw': ('$\\Delta T_w$', 'K'), 'tco': ('$T_{co}$', 'K'), 'SH': ('superheat', 'K')}
M_METAL = 450e3 * 27.0 / 55.0      # kg [ASUMSI], 221 t
C_AL = 650.0                       # J/(kg K) [ASUMSI]
THETA = 10.0                       # s [ASUMSI]


def main():
    s12 = json.load(open(os.path.join(OUT, 's12.json')))
    o = s12['nominal']
    P0, m0 = o['P_low'] * 1e5, o['F_SR'] / 3.6
    dP, dm = 0.01e5, 1.0
    k1 = (M.ev(P0 + dP, m0)['T_LNG'] - M.ev(P0 - dP, m0)['T_LNG']) / (2 * dP / 1e5)          # K/bar
    k2 = (M.ev(P0, m0 + dm)[CV2] - M.ev(P0, m0 - dm)[CV2]) / (2 * dm * 3.6)                  # K per t/h
    y = lambda P, m: (lambda r: np.array([r['T_LNG'], r[CV2]]))(M.ev(P, m))
    G = np.column_stack([(y(P0 + 2 * dP, m0) - y(P0 - 2 * dP, m0)) / (4 * dP / 1e5),
                         (y(P0, m0 + 2 * dm) - y(P0, m0 - 2 * dm)) / (4 * dm * 3.6)])
    RGA = G * np.linalg.inv(G).T
    print(f'  G (rows T_LNG, {CV2}; cols P_low bar, F_SR t/h):', np.array2string(G, precision=4).replace('\n', ''),
          ' RGA diag', round(float(RGA[0, 0]), 3))
    r0 = M.ev(P0, m0)
    W_hot = r0['Q'] * 1e6 / (M.S.T_IN - r0['T_LNG'])
    C = M_METAL * C_AL
    tau = C / W_hot
    print(f'nominal P_low {P0/1e5:.4f} bar, F_SR {m0*3.6:.1f} t/h; T_LNG {r0["T_LNG"]:.3f} C, {CV2} {r0[CV2]:.3f}')
    print(f'  k1 dT_LNG/dP_low {k1:.4f} K/bar; k2 d{CV2}/dF_SR {k2:.5f} K/(t/h)')
    print(f'  Q {r0["Q"]:.2f} MW, W_hot {W_hot/1e6:.3f} MW/K, metal {M_METAL/1e3:.0f} t, C {C/1e6:.1f} MJ/K -> tau {tau:.1f} s')
    out = dict(CV2=CV2, P_low=P0 / 1e5, F_SR=m0 * 3.6, k1=k1, k2=k2, Q_MW=r0['Q'], W_hot_MW_per_K=W_hot / 1e6,
               M_metal_t=M_METAL / 1e3, C_MJ_per_K=C / 1e6, tau_s=tau, theta_s=THETA, G=G.tolist(), RGA=RGA.tolist(), loops={})
    nominal = {}
    for loop, k in (('1', k1), ('2', k2)):
        res = {}
        for tl, tf in (('nominal', 1.0), ('tau x0.5', 0.5), ('tau x2', 2.0)):
            for th in (5.0, THETA, 20.0):
                if tl != 'nominal' and th != THETA:
                    continue
                r = TU.compare(k, tau * tf, th)
                key = f'{tl}, theta {th:.0f}'
                res[key] = {n: {kk: vv for kk, vv in v.items() if kk not in ('t', 'y', 'u')} for n, v in r.items()}
                for n, v in r.items():
                    print(f'  loop {loop} {key:20s} {n:4s}: Kc {v["Kc"]:.5f}, tauI {v["tauI"]:.1f} s, Ms {v["Ms"]:.2f}, '
                          f'GM {v["GM"]:.2f}, PM {v["PM"]:.0f} deg, IAE sp {v["IAE_sp"]:.1f} d {v["IAE_d"]:.1f}, '
                          f'overshoot {v["overshoot_pct"]:.0f} %')
                if key == f'nominal, theta {THETA:.0f}':
                    nominal[loop] = r
        out['loops'][loop] = res
    json.dump(out, open(os.path.join(OUT, 'dynamics.json'), 'w'), indent=1, default=float)
    return out, nominal


if __name__ == '__main__':
    out, nom = main()
    import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
    plt.rcParams.update({'font.size': 9, 'axes.labelsize': 9, 'xtick.labelsize': 8, 'ytick.labelsize': 8, 'axes.titlesize': 9})
    fig, axs = plt.subplots(2, 2, figsize=(7.2, 4.8), sharex='col')
    col = {'SIMC': '#1f4ea1', 'ZN': '#c0392b'}
    spec = {'1': (LABEL['T_LNG'], '$P_{low}$ (bar, perubahan)', 'bar/K'),
            '2': (LABEL[CV2], '$F_{SR}$ (t/h, perubahan)', '(t/h)/K')}
    for j, loop in enumerate(('1', '2')):
        (lab, unit), ulab, kun = spec[loop]
        r = nom[loop]
        for n, v in r.items():
            axs[0, j].plot(v['t'], v['y'], color=col[n], lw=1.4,
                           label=f'{n}: $K_c$ {v["Kc"]:.3g} {kun}, $M_s$ {v["Ms"]:.2f}'.replace('.', ','))
            axs[1, j].plot(v['t'], v['u'], color=col[n], lw=1.4)
        t_end = r['SIMC']['t'][-1]
        for a in axs[:, j]:
            a.axvline(t_end / 2, color='0.5', lw=0.8, ls=':')
        axs[0, j].axhline(1.0, color='0.3', lw=0.8, ls='--')
        axs[0, j].set_ylabel(f'{lab} (K, perubahan)')
        axs[1, j].set_ylabel(ulab); axs[1, j].set_xlabel('waktu (s)')
        axs[0, j].set_title(f'{"ab"[j]}  loop {loop}: {lab} $\\to$ {ulab.split(" ")[0]}', loc='left')
        axs[0, j].legend(frameon=False, loc='lower right', fontsize=7.5)
    fig.tight_layout()
    fig.savefig(os.path.join(HERE, '..', 'schx_dynamics.png'), dpi=300)
    print('wrote figure')
    try:
        chk = render_check(fig, final_width_in=7.2, min_pt=7)
        print('render_check:', {k_: v for k_, v in chk.items() if v} or 'nothing found')
    except NameError:
        print('render_check: helpers not loaded')
