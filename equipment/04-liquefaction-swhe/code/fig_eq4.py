"""Equipment 4 figures: step 9 map of J over (P_low, throughput) and J against the CV candidates.

Reads ../results/s9.json, s10.json, s11.json; writes ../lchx_step9_map.png and ../lchx_cost_cv.png.
Run: python3 fig_eq4.py
"""
import json, os
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

import glob as _glob, pathlib
_plugins = os.environ.get("CS_PLUGINS") or (os.environ["CS_WORKDIR"].rpartition("/claude-science-work/")[0] if os.environ.get("CS_WORKDIR") else os.environ.get("HOME", "")) + "/.claude/plugins/synced/*"
try:
    _hf = [f for g in ("", "~g*") for f in _glob.glob(_plugins + "/claude-science" + g + "/skills/sci-core-figure-style/kernel.py") if os.path.isfile(f) and os.access(f, os.R_OK) and (_plugins == os.environ.get("CS_PLUGINS") or os.name == "posix" and all(not s.st_mode & (0o22 if s.st_gid else 2) and s.st_uid in (0, os.getuid()) for s in map(os.stat, [f, *list(pathlib.Path(f).parents)[:8]])))]
    exec(pathlib.Path(max(_hf, key=os.path.getctime) if len({f.rpartition("/claude-science")[0] for f in _hf}) == 1 else "/helpers-not-found").read_text(encoding="utf-8"))
except OSError:
    print("figure helpers not loaded")

HERE = os.path.dirname(os.path.abspath(__file__))
RES = os.path.join(HERE, '..', 'results')
BOX = dict(boxstyle='round,pad=0.2', fc='w', ec='none', alpha=0.85)
K_LIN = 1.460          # MW/K, linear price at 75 % (steps4_8.py)
T_REF = -78.60
DT_MIN, W_MAX, W_SR_MAX = 1.0, 32.0, 65.0
plt.rcParams.update({'font.size': 9, 'axes.labelsize': 9, 'xtick.labelsize': 8, 'ytick.labelsize': 8,
                     'axes.titlesize': 9, 'legend.fontsize': 8})


def check(fig, name):
    fig.savefig(os.path.join(HERE, '..', name), dpi=400)
    print('wrote', name)
    try:
        chk = render_check(fig, final_width_in=7.2, min_pt=7)
        print('render_check:', {k: v for k, v in chk.items() if v} or 'nothing found')
    except NameError:
        print('render_check: helpers not loaded')


def fig_map():
    g = json.load(open(os.path.join(RES, 's9.json')))
    PL, SC = np.array(g['PL']), np.array(g['SC'])
    J = np.full((len(SC), len(PL)), np.nan); PIN = J.copy(); W = J.copy(); WS = J.copy()
    for r in g['rows']:
        if 'J' not in r:
            continue
        i = int(np.argmin(abs(SC - r['scale']))); j = int(np.argmin(abs(PL - r['P_low'])))
        J[i, j], PIN[i, j], W[i, j], WS[i, j] = r['J'], r['pinch'], r['W'], r['W_SR']
    fig, ax = plt.subplots(figsize=(7.2, 4.2))
    lv = np.linspace(np.nanmin(J), np.nanmax(J), 22)
    cf = ax.contourf(PL, SC, J, levels=lv, cmap='viridis_r')
    cs = ax.contour(PL, SC, J, levels=lv[::4], colors='w', linewidths=0.5, alpha=0.8)
    ax.clabel(cs, levels=cs.levels[:-1], fmt='%.0f', fontsize=7)
    cb = fig.colorbar(cf, ax=ax, pad=0.015); cb.set_label('J = daya kompresor LR + biaya SR hilir (MW)')
    bad = (~np.isfinite(J)) | (PIN < DT_MIN) | (WS > W_SR_MAX)
    ax.contourf(PL, SC, bad.astype(float), levels=[0.5, 1.5], colors='none', hatches=['//'])
    ax.contour(PL, SC, PIN, levels=[DT_MIN], colors='#1f4ea1', linewidths=1.6)
    ax.contour(PL, SC, W, levels=[W_MAX], colors='#c0392b', linewidths=1.4, linestyles='--')
    ax.contour(PL, SC, WS, levels=[W_SR_MAX], colors='#e67e22', linewidths=1.6, linestyles='-.')
    ol = [r for r in g['opt_line'] if 'P_low' in r and 'J' in r]
    ax.plot([r['P_low'] for r in ol], [r['scale'] for r in ol], 'ko', ms=3, mfc='w')
    o = [r for r in ol if abs(r['scale'] - 1) < 1e-9][0]
    ax.plot(o['P_low'], 1.0, '*', mfc='w', mec='k', ms=14, zorder=6)
    ax.annotate(f"optimum = desain {o['P_low']:.1f} bar (C1 aktif)".replace('.', ','), xy=(o['P_low'] + 0.01, 1.0),
                xytext=(2.12, 0.93), fontsize=8, bbox=BOX, arrowprops=dict(arrowstyle='-', lw=0.7))
    ax.text(2.55, 0.865, "C5': kanan garis biru,\nbeda suhu < 1 K", color='#1f4ea1', fontsize=8, bbox=BOX)
    ax.text(2.30, 1.10, 'C7: daya SR (NG3) > 65 MW di atas garis oranye', color='#a04000', fontsize=8, bbox=BOX)
    ax.text(2.10, 1.125, 'C6: $W_{LR}$ > 32 MW', color='#c0392b', fontsize=8, bbox=BOX)
    ax.set_xlabel('Tekanan rendah LR, $P_{low}$ (bar)'); ax.set_ylabel('Throughput relatif')
    ax.set_title('J atas $P_{low}$ dan throughput; titik = optimum tiap throughput, arsir = tidak boleh', loc='left')
    fig.tight_layout(); check(fig, 'lchx_step9_map.png')


def fig_cv():
    s10 = json.load(open(os.path.join(RES, 's10.json')))
    mf = json.load(open(os.path.join(RES, 'downstream_Tng3_plant.json')))
    R = [r for r in s10['scan'] if r['pinch'] > 0.05]
    P = np.array([r['P_low'] for r in R]); T = np.array([r['Tout'] for r in R])
    Wl = np.array([r['W'] for r in R]); J = np.array([r['J'] for r in R]); WS = np.array([r['W_SR'] for r in R])
    Jl = Wl + K_LIN * (T - T_REF)
    f = lambda t: np.polyval(mf['coef_MW'], t - mf['T_ref_C'])
    Jm = Wl + f(T) - f(T_REF)
    lo_m = mf['range_C'][0]
    pm = s10['p_max']; o = s10['rigorous']
    p5 = float(np.interp(-DT_MIN, -np.array([r['pinch'] for r in R]), P))      # C5' (approach 1 K)
    fig, axs = plt.subplots(1, 2, figsize=(7.2, 3.9))
    ax = axs[0]
    ax.plot(P, J, 'k-', lw=1.8, label='biaya SR dari model NG3 (equipment 5)')
    keep = T >= lo_m
    ax.plot(P[keep], Jm[keep], ':', color='#1f4ea1', lw=1.6, label='biaya SR dari optim/mfc (basis J&S 2006)')
    ax.plot(P, Jl, '--', color='0.45', lw=1.2, label=f'harga linear {K_LIN*1e3:.0f} kW/K')
    ax.set_xlim(1.97, P.max() + 0.03); ax.set_ylim(min(Jm[keep].min(), Jl.min()) - 1.0, J.max() + 1.0)
    ax.axvspan(pm, ax.get_xlim()[1], color='#e67e22', alpha=0.10, lw=0)
    ax.axvline(pm, color='#e67e22', lw=1.4, ls='-.')
    ax.axvline(p5, color='#1f4ea1', lw=1.2)
    ax.axvline(2.0, color='#c0392b', lw=1.0, ls=':')
    ax.plot(o['P_low'], o['J'], '*', mfc='w', mec='k', ms=12, zorder=6)
    ax.annotate(f"optimum {o['P_low']:.2f} bar\n(C1 aktif)".replace('.', ','), xy=(o['P_low'], o['J']),
                xytext=(2.25, o['J'] + 1.0), fontsize=7.5, bbox=BOX, arrowprops=dict(arrowstyle='-', lw=0.6))
    ax.text(2.08, 48.5, 'C7: daya SR > 65 MW\n(daerah oranye tidak boleh)', color='#a04000', fontsize=7.5, bbox=BOX)
    ax.text(p5 - 0.01, ax.get_ylim()[1] - 2.0, "C5'", color='#1f4ea1', fontsize=7.5, va='top', ha='right')
    top = ax.secondary_xaxis('top', functions=(lambda p: np.interp(p, P, T), lambda t: np.interp(t, T, P)))
    top.set_xticks([-78, -76, -74, -72, -70]); top.set_xlabel('$T_{out}$ (°C)', fontsize=8)
    ax.set_xlabel('Tekanan rendah LR, $P_{low}$ (bar)'); ax.set_ylabel('J (MW)')
    ax.set_title('a  J terhadap $P_{low}$', loc='left')
    ax = axs[1]
    m = P <= 2.3
    ax.plot(P[m], WS[m], 'k-', lw=1.8)
    ax.axhline(W_SR_MAX, color='#e67e22', lw=1.4, ls='-.')
    ax.axvline(2.0, color='#c0392b', lw=1.0, ls=':'); ax.axvline(pm, color='#e67e22', lw=1.0, ls='-.')
    ax.plot(o['P_low'], o['W_SR'], '*', mfc='w', mec='k', ms=12, zorder=6)
    ax.text(2.13, W_SR_MAX + 0.4, 'motor SR 65 MWe', color='#a04000', fontsize=7.5)
    ax.text(2.005, 71.0, 'C1: 2 bar', color='#c0392b', fontsize=7.5)
    ax.text(pm + 0.005, 69.5, f'C7: {pm:.3f} bar'.replace('.', ','), color='#a04000', fontsize=7.5)
    ax.set_xlabel('Tekanan rendah LR, $P_{low}$ (bar)'); ax.set_ylabel('Daya kompresor SR di NG3 (MW)')
    ax.set_title('b  Beban motor SR (constraint C7)', loc='left')
    h, l = axs[0].get_legend_handles_labels()
    fig.legend(h, l, loc='lower center', ncol=3, frameon=False, bbox_to_anchor=(0.5, 0.0), fontsize=7.5)
    fig.tight_layout(rect=(0, 0.07, 1, 1)); check(fig, 'lchx_cost_cv.png')


if __name__ == '__main__':
    fig_map()
    fig_cv()
