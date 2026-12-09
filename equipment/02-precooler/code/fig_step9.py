"""Step 9 figure: J over the two PR pressures, with every constraint on one plot.

Reads results/grid.json (step 9) and results/ipopt.json, writes ../precooler_step9_contour.png.
Run: python fig_step9.py
"""
import importlib.util, json, os, sys
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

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
import precooler as P
# load this folder's steps9_12 by path: the seawater cooler has a module of the same name
# and its folder is on sys.path, so a plain import can pick up the wrong one
_spec = importlib.util.spec_from_file_location('_p_steps9_12', os.path.join(HERE, 'steps9_12.py'))
_s = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(_s)
plp_max, SH_LP, T1_MAX, K = _s.plp_max, _s.SH_LP, _s.T1_MAX, _s.K
OUT = os.path.join(HERE, '..', 'results')
PLMAX_PLOT = 4.6                      # bar, trim the mostly-infeasible top of the grid
BOX = dict(boxstyle='round,pad=0.25', fc='w', ec='none', alpha=0.78)


def main():
    g = json.load(open(os.path.join(OUT, 'grid.json')))
    ip = json.load(open(os.path.join(OUT, 'ipopt.json')))
    PM, PL = np.array(g['PM']), np.array(g['PL'])
    keep = PL <= PLMAX_PLOT + 1e-9
    PL = PL[keep]
    J = np.full((len(PL), len(PM)), np.nan)
    T1 = np.full((len(PL), len(PM)), np.nan)
    for r in g['rows']:
        if 'J' not in r or r['P_LP'] > PLMAX_PLOT + 1e-9:
            continue
        i = int(np.argmin(abs(PL - r['P_LP']))); j = int(np.argmin(abs(PM - r['P_MP'])))
        J[i, j] = r['J']; T1[i, j] = r['T1']

    plt.rcParams.update({'font.size': 9, 'axes.labelsize': 9, 'xtick.labelsize': 8,
                         'ytick.labelsize': 8, 'axes.titlesize': 9})
    fig, ax = plt.subplots(figsize=(7.2, 4.3))
    lv = np.linspace(np.nanmin(J), np.nanpercentile(J, 97), 22)
    cf = ax.contourf(PM, PL, J, levels=lv, cmap='viridis_r', extend='max')
    cs = ax.contour(PM, PL, J, levels=lv[::4], colors='w', linewidths=0.5, alpha=0.8)
    ax.clabel(cs, levels=cs.levels[:-1], fmt='%.0f', fontsize=7)   # the top level runs along the bottom spine
    cb = fig.colorbar(cf, ax=ax, pad=0.015)
    cb.set_label('J = daya kompresor PR + biaya hilir dari $T_2$ (MW)')

    # infeasible: NG1B cannot run at all (no solution on the grid)
    ax.contourf(PM, PL, np.isnan(J).astype(float), levels=[0.5, 1.5],
                colors='none', hatches=['//'], edgecolor='0.45')
    ax.contour(PM, PL, np.isnan(J).astype(float), levels=[0.5], colors='0.35', linewidths=0.8)

    # C1: T1 = -21 C, a vertical line in P_MP
    pm_c1 = np.interp(T1_MAX, np.nanmean(T1, axis=0), PM)
    ax.axvline(pm_c1, color='#c0392b', lw=1.6)
    ax.text(pm_c1 + 0.08, 2.52, 'C1 dilanggar: $T_1 > -21$ °C\n(gas ke kolom terlalu hangat)',
            color='#c0392b', fontsize=8, va='bottom', zorder=6, bbox=BOX)

    # C7: dew(P_LP) + superheat = T1(P_MP); with C1 active it caps P_LP
    t1_of_pm = np.nanmean(T1, axis=0)
    c7 = [plp_max(T1=t1)/1e5 for t1 in t1_of_pm]
    ax.fill_between(PM, c7, PLMAX_PLOT, color='w', alpha=0.5, zorder=2, lw=0)
    ax.plot(PM, c7, color='#1f4ea1', lw=1.6, zorder=3)
    ax.text(PM[0] + 0.08, 3.02, 'C7: PR tahap LP keluar lebih hangat\ndari suhu masuk sisi panas',
            color='#1f4ea1', fontsize=8, va='top', zorder=6, bbox=BOX)

    ax.axhline(2.0, color='#c0392b', lw=1.0, ls=':')
    ax.text(PM[0] + 0.08, 2.05, 'C2: $P_{LP} \\geq 2$ bar', color='#c0392b',
            fontsize=8, ha='left', va='bottom', zorder=6, bbox=BOX)

    ax.plot(8.7, 3.3, 'o', mfc='w', mec='k', ms=7, zorder=5)
    ax.annotate('titik operasi Statoil (8,7; 3,3) bar', xy=(8.74, 3.3), xytext=(9.15, 3.08),
                fontsize=8, va='center', zorder=6, bbox=BOX,
                arrowprops=dict(arrowstyle='-', lw=0.7, color='k'))
    oc, op = ip['corner'], ip['rigorous']
    ax.plot(oc['P_MP'], oc['P_LP'], 's', mfc='#1f4ea1', mec='k', ms=6, zorder=5)
    ax.annotate(f"sudut C1 dan C7 ({oc['P_MP']:.2f}; {oc['P_LP']:.2f}) bar".replace('.', ','),
                xy=(oc['P_MP'] - 0.04, oc['P_LP']), xytext=(7.68, 4.42), fontsize=8,
                va='center', ha='left', zorder=6, bbox=BOX,
                arrowprops=dict(arrowstyle='-', lw=0.7, color='k'))
    ax.plot(op['P_MP'], op['P_LP'], '*', mfc='w', mec='k', ms=15, mew=1.1, zorder=6)
    ax.annotate(f"optimum ({op['P_MP']:.2f}; {op['P_LP']:.2f}) bar\nhanya C1 aktif".replace('.', ','),
                xy=(op['P_MP'] + 0.05, op['P_LP']), xytext=(9.15, 3.72), fontsize=8,
                va='center', ha='left', zorder=6, bbox=BOX,
                arrowprops=dict(arrowstyle='-', lw=0.7, color='k'))
    # C1 violated to the right of the line
    ax.axvspan(pm_c1, PM[-1], color='w', alpha=0.35, zorder=2, lw=0)
    ax.set_xlabel('Tekanan PR tahap MP, $P_{MP}$ (bar)')
    ax.set_ylabel('Tekanan PR tahap LP, $P_{LP}$ (bar)')
    ax.set_title('Biaya J atas dua tekanan PR: optimum pada C1, $P_{LP}$ di dalam daerah layak')
    ax.set_xlim(PM[0], PM[-1]); ax.set_ylim(PL[0], PLMAX_PLOT)
    fig.tight_layout()
    out = os.path.join(HERE, '..', 'precooler_step9_contour.png')
    fig.savefig(out, dpi=400)
    print('wrote', os.path.normpath(out))
    try:
        chk = render_check(fig, final_width_in=7.2, min_pt=7)
        print('render_check:', {k: v for k, v in chk.items() if v} or 'nothing found')
    except NameError:
        print('render_check: helpers not loaded')


if __name__ == '__main__':
    main()
