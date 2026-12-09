"""Cost versus the candidate CVs along the active constraint C1 (T1 = -21 C held by P_MP).

Panel a: J against P_LP (top axis T2), full-plant cost and the linear price K_DOWN side by side,
         with C2, C7, the Statoil point, the optimum and the range of the plant-cost fit.
Panel b: J against F_LP (plant cost), the same lines carried over through the scan.
Writes results/cost_cv.json and ../precooler_cost_cv.png.
Run: python fig_cost_cv.py
"""
import importlib.util, json, os, sys
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

# figure-style helpers, for render_check only (document rcParams set below)
import glob as _glob, pathlib
_plugins = os.environ.get("CS_PLUGINS") or (os.environ["CS_WORKDIR"].rpartition("/claude-science-work/")[0] if os.environ.get("CS_WORKDIR") else os.environ.get("HOME", "")) + "/.claude/plugins/synced/*"
try:
    _hf = [f for g in ("", "~g*") for f in _glob.glob(_plugins + "/claude-science" + g + "/skills/sci-core-figure-style/kernel.py") if os.path.isfile(f) and os.access(f, os.R_OK) and (_plugins == os.environ.get("CS_PLUGINS") or os.name == "posix" and all(not s.st_mode & (0o22 if s.st_gid else 2) and s.st_uid in (0, os.getuid()) for s in map(os.stat, [f, *list(pathlib.Path(f).parents)[:8]])))]
    exec(pathlib.Path(max(_hf, key=os.path.getctime) if len({f.rpartition("/claude-science")[0] for f in _hf}) == 1 else "/helpers-not-found").read_text(encoding="utf-8"))
except OSError:
    print("figure helpers not loaded")

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
_spec = importlib.util.spec_from_file_location('_p_steps9_12', os.path.join(HERE, 'steps9_12.py'))
S = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(S)
from steps4_8 import K_DOWN, T2_REF
OUT = os.path.join(HERE, '..', 'results')
BOX = dict(boxstyle='round,pad=0.2', fc='w', ec='none', alpha=0.85)


def scan(n=61):
    Pm = S.pmp_for_T1(S.NOM)
    a = S.stageA(Pm, S.NOM)
    top = S.plp_max(T1=a['Tout'] - S.K)
    rows = []
    for pl in np.linspace(S.PLP_MIN, top, n):
        r = S.full(a, Pm, pl, S.NOM)
        if r is not None:
            rows.append(r)
    return dict(P_MP=Pm / 1e5, T1=a['Tout'] - S.K, plp_max=top / 1e5, rows=rows)


def main():
    sc = scan()
    v = json.load(open(S.PLANT_JSON)); lo, hi = v['range_C']
    ip = json.load(open(os.path.join(OUT, 'ipopt.json')))
    st = json.load(open(os.path.join(OUT, 'grid.json')))
    rows = sc['rows']
    PL = np.array([r['P_LP'] for r in rows]); T2 = np.array([r['T2'] for r in rows])
    W = np.array([r['W'] for r in rows]); F = np.array([r['F_LP'] for r in rows])
    Jp = np.array([r['J'] for r in rows])                       # plant cost (default in steps9_12)
    Jl = W + K_DOWN * (T2 - T2_REF) / 1e6                       # linear price, first-order check
    inr = (T2 >= lo - 1e-6) & (T2 <= hi + 1e-6)
    i_opt = int(np.nanargmin(np.where(inr, Jp, np.nan)))
    opt = ip['rigorous']; cor = ip['corner']
    stat = S.full(S.stageA(8.7e5, S.NOM), 8.7e5, 3.3e5, S.NOM)  # Statoil (8.7; 3.3) bar
    f_of = lambda p: float(np.interp(p, PL, F))
    json.dump(dict(cost=S.COST_USED, P_MP=sc['P_MP'], T1=sc['T1'], plp_max=sc['plp_max'], fit_range_C=[lo, hi],
                   K_DOWN_kW_per_K=K_DOWN / 1e3, rows=rows, J_linear=list(Jl),
                   scan_opt=dict(P_LP=PL[i_opt], F_LP=F[i_opt], J=Jp[i_opt], T2=T2[i_opt]),
                   linear_opt=dict(P_LP=PL[int(np.argmin(Jl))], J=float(Jl.min())),
                   statoil=stat), open(os.path.join(OUT, 'cost_cv.json'), 'w'), indent=1, default=float)
    print(f"C1 held: P_MP {sc['P_MP']:.3f} bar, T1 {sc['T1']:.2f} C, C7 at P_LP {sc['plp_max']:.3f} bar")
    print(f"plant-cost minimum on the scan: P_LP {PL[i_opt]:.3f} bar, F_LP {F[i_opt]:.1f} t/h, J {Jp[i_opt]:.4f} MW")
    print(f"linear-price minimum on the scan: P_LP {PL[int(np.argmin(Jl))]:.3f} bar, J {Jl.min():.4f} MW")
    print(f"Statoil (8.7; 3.3): J {stat['J']:.4f} MW, T1 {stat['T1']:.2f} C, F_LP {stat['F_LP']:.1f} t/h")

    plt.rcParams.update({'font.size': 9, 'axes.labelsize': 9, 'xtick.labelsize': 8,
                         'ytick.labelsize': 8, 'axes.titlesize': 9, 'legend.fontsize': 8})
    fig, axs = plt.subplots(1, 2, figsize=(7.2, 3.8), sharey=True)
    ylo, yhi = 58.3, 61.8

    def lines(ax, x_c2, x_c7, x_st, x_opt, x_cor, xr):
        ax.axvspan(x_c7, ax.get_xlim()[1], color='#1f4ea1', alpha=0.10, lw=0)
        ax.axvline(x_c2, color='#c0392b', lw=1.0, ls=':')
        ax.axvline(x_c7, color='#1f4ea1', lw=1.4)
        ax.axvspan(ax.get_xlim()[0], xr[0], color='0.5', alpha=0.10, lw=0)
        ax.plot(x_st, stat['J'], 'o', mfc='w', mec='k', ms=6, zorder=5)
        ax.plot(x_opt, opt['J'], '*', mfc='w', mec='k', ms=12, mew=1.0, zorder=6)
        ax.plot(x_cor, cor['J'], 's', mfc='#1f4ea1', mec='k', ms=5, zorder=6)

    ax = axs[0]
    ax.plot(PL[inr], Jp[inr], color='k', lw=1.8, label='biaya hilir dari model kilang penuh (optim/mfc)')
    ax.plot(PL, Jl, color='0.45', lw=1.2, ls='--', label=f'harga linear {K_DOWN/1e3:.0f} kW/K')
    ax.set_xlim(PL[0] - 0.1, PL[-1] + 0.25); ax.set_ylim(ylo, yhi)
    xr = (float(np.interp(lo, T2, PL)), float(np.interp(hi, T2, PL)))
    lines(ax, 2.0, sc['plp_max'], 3.3, opt['P_LP'], cor['P_LP'], xr)
    ax.text(2.04, 61.72, 'C2: $P_{LP}\\geq2$ bar', color='#c0392b', fontsize=7.5, va='top', bbox=BOX)
    ax.text(sc['plp_max'] + 0.03, 60.55, 'C7\n$\\Delta T_{min}$\n= 1 K', color='#1f4ea1', fontsize=7.5, va='bottom')
    ax.text(2.04, 61.45, 'di luar\nrentang fit', color='0.35', fontsize=7.5, va='top', bbox=BOX)
    ax.annotate(f"optimum {opt['P_LP']:.2f} bar".replace('.', ','), xy=(opt['P_LP'], opt['J']),
                xytext=(3.3, 61.25), fontsize=7.5, bbox=BOX, arrowprops=dict(arrowstyle='-', lw=0.6))
    ax.annotate('Statoil 3,3 bar', xy=(3.3, stat['J']), xytext=(2.82, 59.55), fontsize=7.5, bbox=BOX,
                arrowprops=dict(arrowstyle='-', lw=0.6))
    ax.set_xlabel('Tekanan PR tahap LP, $P_{LP}$ (bar)')
    ax.set_ylabel('J (MW), $T_1=-21$ °C ditahan')
    ax.set_title('a  J terhadap $P_{LP}$', loc='left')
    top = ax.secondary_xaxis('top', functions=(lambda p: np.interp(p, PL, T2), lambda t: np.interp(t, T2, PL)))
    top.set_xticks([-64, -60, -56, -52, -48])
    top.set_xlabel('$T_2$ (°C)', fontsize=8)
    il = int(np.argmin(Jl))
    ax.plot(PL[il], Jl[il], 'v', mfc='0.45', mec='k', ms=6, zorder=6)
    ax.annotate('minimum harga linear:\ndi batas C7', xy=(PL[il], Jl[il]), xytext=(2.1, 58.45), fontsize=7.5,
                bbox=BOX, arrowprops=dict(arrowstyle='-', lw=0.6))

    ax = axs[1]
    o = np.argsort(F)
    ax.plot(F[o][inr[o]], Jp[o][inr[o]], color='k', lw=1.8)
    ax.set_xlim(F.min() - 8, F.max() + 18)
    f_c7 = f_of(sc['plp_max']); f_c2 = f_of(2.0)
    # F_LP falls as P_LP rises: C7 sits at the low-flow end
    ax.axvspan(ax.get_xlim()[0], f_c7, color='#1f4ea1', alpha=0.10, lw=0)
    ax.axvline(f_c7, color='#1f4ea1', lw=1.4); ax.axvline(f_c2, color='#c0392b', lw=1.0, ls=':')
    f_lo, f_hi = sorted((f_of(xr[0]), f_of(xr[1])))
    ax.axvspan(f_hi, ax.get_xlim()[1], color='0.5', alpha=0.10, lw=0)
    ax.plot(stat['F_LP'], stat['J'], 'o', mfc='w', mec='k', ms=6, zorder=5)
    ax.plot(opt['F_LP'], opt['J'], '*', mfc='w', mec='k', ms=12, mew=1.0, zorder=6)
    ax.plot(cor['F_LP'], cor['J'], 's', mfc='#1f4ea1', mec='k', ms=5, zorder=6)
    ax.annotate(f"optimum {opt['F_LP']:.0f} t/h", xy=(opt['F_LP'], opt['J']), xytext=(opt['F_LP'] - 40, 60.85),
                fontsize=7.5, bbox=BOX, arrowprops=dict(arrowstyle='-', lw=0.6))
    ax.annotate('sudut C1+C7', xy=(cor['F_LP'], cor['J']), xytext=(cor['F_LP'] + 12, 61.35), fontsize=7.5,
                bbox=BOX, arrowprops=dict(arrowstyle='-', lw=0.6))
    ax.set_xlabel('Laju PR tahap LP, $F_{LP}$ (t/h)')
    ax.set_title('b  J terhadap $F_{LP}$ (biaya plant)', loc='left')

    h, l = axs[0].get_legend_handles_labels()
    fig.legend(h, l, loc='lower center', ncol=2, frameon=False, bbox_to_anchor=(0.5, 0.0))
    fig.tight_layout(rect=(0, 0.07, 1, 1))
    out = os.path.join(HERE, '..', 'precooler_cost_cv.png')
    fig.savefig(out, dpi=400)
    print('wrote', os.path.normpath(out))
    try:
        chk = render_check(fig, final_width_in=7.2, min_pt=7)
        print('render_check:', {k: v for k, v in chk.items() if v} or 'nothing found')
    except NameError:
        print('render_check: helpers not loaded')


if __name__ == '__main__':
    main()
