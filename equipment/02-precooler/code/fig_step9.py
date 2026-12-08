"""Step 9 figure: J over the two PR pressures, with every constraint on one plot.

Reads results/grid.json (step 9) and results/ipopt.json, writes ../precooler_step9_contour.png.
Run: python fig_step9.py
"""
import importlib.util, json, os, sys
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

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
    ax.clabel(cs, fmt='%.0f', fontsize=7)
    cb = fig.colorbar(cf, ax=ax, pad=0.015)
    cb.set_label('J = daya kompresor PR + harga $T_2$ (MW)')

    # infeasible: NG1B cannot run at all (no solution on the grid)
    ax.contourf(PM, PL, np.isnan(J).astype(float), levels=[0.5, 1.5],
                colors='none', hatches=['//'], edgecolor='0.45')
    ax.contour(PM, PL, np.isnan(J).astype(float), levels=[0.5], colors='0.35', linewidths=0.8)

    # C1: T1 = -21 C, a vertical line in P_MP
    pm_c1 = np.interp(T1_MAX, np.nanmean(T1, axis=0), PM)
    ax.axvline(pm_c1, color='#c0392b', lw=1.6)
    ax.text(pm_c1 + 0.05, PLMAX_PLOT - 0.12, 'C1 dilanggar: $T_1 > -21$ °C\n(gas ke kolom terlalu hangat)',
            color='#c0392b', fontsize=8, va='top')

    # C7: dew(P_LP) + superheat = T1(P_MP); with C1 active it caps P_LP
    t1_of_pm = np.nanmean(T1, axis=0)
    c7 = [plp_max(T1=t1)/1e5 for t1 in t1_of_pm]
    ax.plot(PM, c7, color='#1f4ea1', lw=1.6)
    ax.text(PM[0] + 0.08, 3.62, 'C7: PR tahap LP keluar lebih hangat\ndari suhu masuk sisi panas',
            color='#1f4ea1', fontsize=8, va='bottom')

    ax.axhline(2.0, color='#c0392b', lw=1.0, ls=':')
    ax.text(PM[-1] - 0.05, 2.04, 'C2: $P_{LP} \\geq 2$ bar', color='#c0392b',
            fontsize=8, ha='right', va='bottom')

    ax.plot(8.7, 3.3, 'o', mfc='w', mec='k', ms=7, zorder=5)
    ax.annotate('titik operasi Statoil (8,7; 3,3) bar', xy=(8.74, 3.3), xytext=(9.15, 3.08),
                fontsize=8, va='center', arrowprops=dict(arrowstyle='-', lw=0.7, color='k'))
    oc = ip['corner']
    ax.plot(oc['P_MP'], oc['P_LP'], '*', mfc='w', mec='k', ms=15, mew=1.1, zorder=5)
    ax.annotate(f"optimum ({oc['P_MP']:.2f}; {oc['P_LP']:.2f}) bar\nC1 dan C7 aktif",
                xy=(oc['P_MP'] - 0.04, oc['P_LP']), xytext=(8.05, 4.28), fontsize=8,
                va='center', ha='left', arrowprops=dict(arrowstyle='-', lw=0.7, color='k'))

    ax.set_xlabel('Tekanan PR tahap MP, $P_{MP}$ (bar)')
    ax.set_ylabel('Tekanan PR tahap LP, $P_{LP}$ (bar)')
    ax.set_title('Biaya J atas dua tekanan PR: optimum di sudut C1 dan C7')
    ax.set_xlim(PM[0], PM[-1]); ax.set_ylim(PL[0], PLMAX_PLOT)
    fig.tight_layout()
    out = os.path.join(HERE, '..', 'precooler_step9_contour.png')
    fig.savefig(out, dpi=400)
    print('wrote', os.path.normpath(out))


if __name__ == '__main__':
    main()
