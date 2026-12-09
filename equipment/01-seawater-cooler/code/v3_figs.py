"""Figures for equipment 1 v3 (steps 9 and 11): J over (m, beta) with every constraint, and J against
the CV T_so with every constraint line on the same graph. Reads ../results/v3_grid.json and v3_steps.json.
Run: python3 v3_figs.py
"""
import json, os, sys
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

# figure-style helpers, for render_check only (the document's other figures use the rcParams below)
import glob as _glob, pathlib
_plugins = os.environ.get("CS_PLUGINS") or (os.environ["CS_WORKDIR"].rpartition("/claude-science-work/")[0] if os.environ.get("CS_WORKDIR") else os.environ.get("HOME", "")) + "/.claude/plugins/synced/*"
try:
    _hf = [f for g in ("", "~g*") for f in _glob.glob(_plugins + "/claude-science" + g + "/skills/sci-core-figure-style/kernel.py") if os.path.isfile(f) and os.access(f, os.R_OK) and (_plugins == os.environ.get("CS_PLUGINS") or os.name == "posix" and all(not s.st_mode & (0o22 if s.st_gid else 2) and s.st_uid in (0, os.getuid()) for s in map(os.stat, [f, *list(pathlib.Path(f).parents)[:8]])))]
    exec(pathlib.Path(max(_hf, key=os.path.getctime) if len({f.rpartition("/claude-science")[0] for f in _hf}) == 1 else "/helpers-not-found").read_text(encoding="utf-8"))
except OSError:
    print("figure helpers not loaded")

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import v3 as M
K = M.K
BOX = dict(boxstyle='round,pad=0.25', fc='w', ec='none', alpha=0.8)


def check(fig, name):
    try:
        chk = render_check(fig, final_width_in=7.2, min_pt=7, bbox_inches='tight')
        print(name, 'render_check:', {k: v for k, v in chk.items() if v} or 'nothing found')
    except NameError:
        print(name, 'render_check: helpers not loaded')


def main():
    g = json.load(open(os.path.join(M.RES, 'v3_grid.json')))
    st = json.load(open(os.path.join(M.RES, 'v3_steps.json')))
    ms, bs = np.array(g['ms']), np.array(g['bs'])
    shape = (len(bs), len(ms))
    A = lambda k: np.array([r[k] for r in g['grid']]).reshape(shape)
    J, Tso, C2, C4 = A('J'), A('Tso'), A('C2'), A('C4')
    opt = st['ipopt']
    plt.rcParams.update({'font.size': 9, 'axes.labelsize': 9, 'xtick.labelsize': 8, 'ytick.labelsize': 8, 'axes.titlesize': 9})

    # ---- figure 1: J over (m, beta)
    fig, ax = plt.subplots(figsize=(7.2, 4.2))
    lv = np.linspace(np.nanmin(J), np.nanpercentile(J, 95), 22)
    cf = ax.contourf(ms, bs, J, levels=lv, cmap='viridis_r', extend='max')
    cs = ax.contour(ms, bs, J, levels=lv[2::4], colors='w', linewidths=0.5, alpha=0.8)
    ax.clabel(cs, levels=cs.levels[:2], fmt='%.0f', fontsize=7)   # upper labels collide with the C2 note
    fig.colorbar(cf, ax=ax, pad=0.015).set_label('J = daya pompa + biaya suhu gas (kW)')
    c1 = ax.contour(ms, bs, Tso - 15.0, levels=[0], colors='#c0392b', linewidths=1.6)
    ax.contourf(ms, bs, Tso - 15.0, levels=[0, 1e9], colors='none', hatches=['//'])
    if np.nanmin(C2) < 0 < np.nanmax(C2):
        ax.contour(ms, bs, C2, levels=[0], colors='#8e44ad', linewidths=1.4)
        ax.contourf(ms, bs, C2, levels=[-1e9, 0], colors='none', hatches=['\\\\'])
        j = int(np.argmin(abs(ms - 0.62 * ms[-1])))
        b2 = np.interp(0.0, C2[:, j][::-1], bs[::-1])
        ax.text(ms[j], b2 + 0.035, 'C2 dilanggar (di atas garis):\npendekatan ujung dingin < 3 K', color='#8e44ad',
                fontsize=8, bbox=BOX, zorder=6, va='bottom')
    for mv, lab, ha, dx in ((M.M_MIN, 'C3 min', 'left', 8), (M.M_MAX, 'C3 maks', 'right', -8)):
        ax.axvline(mv, color='#1f4ea1', lw=1.2, ls='--')
        ax.text(mv + dx, 0.56, lab, color='#1f4ea1', fontsize=8, bbox=BOX, zorder=6, ha=ha)
    ax.text(0.47 * M.M_D, 0.03, 'C1 dilanggar:\n$T_{so} > 15$ °C', color='#c0392b', fontsize=8, bbox=BOX, zorder=6, va='bottom')
    ax.plot(opt['m'], opt['beta'], '*', mfc='w', mec='k', ms=15, mew=1.1, zorder=7, clip_on=False)
    ax.annotate(f"optimum: $\\dot m$ {opt['m']:.0f} kg/s, bypass tertutup", xy=(opt['m'], max(opt['beta'], 0.0)),
                xytext=(opt['m'] + 0.12 * M.M_D, 0.075), fontsize=8, bbox=BOX, zorder=7,
                arrowprops=dict(arrowstyle='-', lw=0.7, color='k'))
    ax.plot(M.M_D, 0.0, 'o', mfc='w', mec='k', ms=6, zorder=6, clip_on=False)
    ax.annotate('desain', xy=(M.M_D, 0.0), xytext=(M.M_D + 0.12 * M.M_D, 0.025), fontsize=8, bbox=BOX, zorder=7,
                arrowprops=dict(arrowstyle='-', lw=0.6, color='k'))
    ax.set_xlabel('Laju air laut, $\\dot m$ (kg/s)')
    ax.set_ylabel('Fraksi gas yang di-bypass, $\\beta$')
    ax.set_title('Biaya J atas dua MV: optimum di bypass tertutup dan batas C1')
    ax.set_xlim(ms[0], ms[-1]); ax.set_ylim(0, bs[-1])
    fig.tight_layout(); fig.savefig(os.path.join(HERE, '..', 'v3_step9_contour.png'), dpi=300); check(fig, 'contour')
    plt.close(fig)

    # ---- figure 2: J against the CV T_so, every constraint on one graph
    def runs(mask):
        """Index ranges of consecutive True values, so separate pieces are not joined by a line."""
        out, start = [], None
        for k_, v in enumerate(mask):
            if v and start is None: start = k_
            if not v and start is not None: out.append((start, k_)); start = None
        if start is not None: out.append((start, len(mask)))
        return out

    fig, ax = plt.subplots(figsize=(7.2, 4.3))
    cols = {0.0: '#1a1a1a', 0.1: '#1f4ea1', 0.2: '#2e86c1', 0.3: '#85c1e9'}
    for bb, col in cols.items():
        j = int(np.argmin(abs(bs - bb)))
        x, y = Tso[j], J[j]
        ok = (ms >= M.M_MIN) & (ms <= M.M_MAX) & (C2[j] >= 0)
        for a, b in runs(ok):
            ax.plot(x[a:b], y[a:b], color=col, lw=1.8 if bb == 0 else 1.1,
                    label=f'bypass $\\beta$ = {bb:.1f}' if a == runs(ok)[0][0] else None)
        for a, b in runs(~ok):
            a0, b0 = max(a - 1, 0), min(b + 1, len(x))          # touch the solid piece
            ax.plot(x[a0:b0], y[a0:b0], color=col, lw=0.8, ls=':')
        if not ok.any():
            ax.plot([], [], color=col, lw=1.1, label=f'bypass $\\beta$ = {bb:.1f}')
    ax.plot([], [], color='0.4', lw=0.8, ls=':', label='titik-titik: melanggar C2 atau C3')
    ys = ax.get_ylim(); yr = ys[1] - ys[0]
    ax.axvline(15.0, color='#c0392b', lw=1.6)
    ax.text(15.1, ys[0] + 0.33 * yr, 'C1: $T_{so}$ ≤ 15 °C', color='#c0392b', fontsize=8, bbox=BOX, zorder=6)
    for mv, lab, yf, dx, ha in ((M.M_MIN, 'C3: $\\dot m$ min', 0.56, 0.12, 'left'),
                                (M.M_MAX, 'C3: $\\dot m$ maks', 0.08, -0.12, 'right')):
        tso = np.interp(mv, ms, Tso[0])
        ax.axvline(tso, color='#1f4ea1', lw=1.1, ls='--')
        ax.text(tso + dx, ys[0] + yf * yr, lab, color='#1f4ea1', fontsize=8, bbox=BOX, zorder=6, ha=ha)
    ax.plot(opt['Tso'] - K, opt['J'], '*', mfc='w', mec='k', ms=14, mew=1.1, zorder=7)
    ax.plot([], [], ' ', label='C4 ($T_{mix}$ ≥ $-6$ °C): tidak mengikat')
    ax.set_xlabel('Suhu air laut keluar, $T_{so}$ (°C)')
    ax.set_ylabel('J (kW)')
    ax.set_title('Biaya terhadap CV $T_{so}$: minimum di garis C1, bypass hanya menambah biaya')
    ax.legend(frameon=False, loc='upper center', bbox_to_anchor=(0.5, -0.17), ncol=3, fontsize=8)
    fig.tight_layout(); fig.savefig(os.path.join(HERE, '..', 'v3_cost_vs_Tso.png'), dpi=300, bbox_inches='tight'); check(fig, 'cost vs Tso')
    plt.close(fig)


if __name__ == '__main__':
    main()
