"""Figures for v0.9: cost against each main variable with constraint boundaries (step 9/11), the NG
intermediate-temperature contour, the PR high-pressure scan. Reads v09/results, writes v09/figures."""
import json, pathlib
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

HERE = pathlib.Path(__file__).resolve().parent
OUT, FIG = HERE / 'results', HERE / 'figures'
plt.rcParams.update({'font.size': 9, 'axes.titlesize': 9, 'axes.labelsize': 9, 'xtick.labelsize': 8,
                     'ytick.labelsize': 8, 'legend.fontsize': 8, 'axes.spines.top': False, 'axes.spines.right': False,
                     'savefig.dpi': 300, 'savefig.bbox': 'tight', 'pdf.fonttype': 42})
SHORT = {'L dry kJ/kg': 'LR superheat 10 K', 'S dry kJ/kg': 'SR superheat 10 K', 'AMR dry kJ/kg': 'PR A-MR superheat 2 K',
         'ANG dry kJ/kg': 'PR A-NG superheat 2 K', 'BNG dry kJ/kg': 'PR B-NG superheat 10 K', 'BMR dry kJ/kg': 'PR B-MR superheat 10 K',
         'L approach K': 'LIQ approach 2 K', 'S approach K': 'SUB approach 2 K', 'BNG approach K': 'B-NG approach 2 K',
         'BMR approach K': 'B-MR approach 2 K', 'ANG approach K': 'A-NG approach 2 K', 'AMR approach K': 'A-MR approach 2 K',
         'motor PR MW': 'PR motor 65 MWe', 'motor LR MW': 'LR motor 32 MWe', 'motor SR MW': 'SR motor 65 MWe', 'intercooler K': 'SR intercooler'}
NICE = {'motor PR MW': 'PR motor rating', 'motor LR MW': 'LR motor rating', 'motor SR MW': 'SR motor rating',
        'intercooler K': 'SR intercooler', 'ANG dry kJ/kg': 'A gas-bundle superheat', 'AMR dry kJ/kg': 'A refrigerant-bundle superheat',
        'BNG dry kJ/kg': 'B gas-bundle superheat (10 K)', 'BMR dry kJ/kg': 'B refrigerant-bundle superheat (10 K)',
        'L dry kJ/kg': 'LR suction superheat (10 K)', 'S dry kJ/kg': 'SR suction superheat (10 K)',
        'ANG approach K': 'A gas-bundle approach', 'AMR approach K': 'A refrigerant-bundle approach',
        'BNG approach K': 'B gas-bundle approach', 'BMR approach K': 'B refrigerant-bundle approach',
        'L approach K': 'Liquefier approach (2 K)', 'S approach K': 'Subcooler approach (2 K)'}


def sweeps():
    sw = json.loads((OUT / 'sweep9.json').read_text())
    for name, d in sw.items():
        pts = sorted(d['points'], key=lambda p: p['value'])
        feas = [p for p in pts if p['feasible']]
        if len(feas) < 3:
            continue
        x = np.array([p['value'] for p in feas]); y = np.array([p['net_MW'] for p in feas])
        x0 = d['nominal']; i0 = int(np.argmin(abs(x - x0)))
        fig, ax = plt.subplots(figsize=(3.5, 2.7))
        ax.plot(x, y, '-o', color='#1f4e79', ms=2.5, lw=1.4, label='Net shaft power, others re-optimised', zorder=3)
        i = int(np.argmin(y))
        ax.plot(x[i], y[i], marker='*', color='#c0392b', ms=9, zorder=5, label='Optimum')
        ax.margins(x=.10, y=.08)
        lo_, hi_ = ax.get_ylim(); ax.set_ylim(lo_, hi_ + .9 * (hi_ - lo_))
        lines = []
        # a constraint that becomes active moving away from the optimum: dotted line where it enters
        for step in (1, -1):
            seen = set(feas[i0]['active'])
            j = i0
            while 0 <= j + step < len(feas):
                nxt = feas[j + step]
                for c in nxt['active']:
                    if c not in seen:
                        lines.append(((feas[j]['value'] + nxt['value']) / 2, SHORT.get(c, c), '#7d3c98', ':'))
                seen |= set(nxt['active']); j += step
        # edges of the feasible range: a failed point beyond the last accepted one
        xl, xr = ax.get_xlim()
        if any((not p['feasible']) and p['value'] < x[0] for p in pts):
            ax.axvspan(xl, x[0], color='#b03a2e', alpha=.10, lw=0)
            lines.append((x[0], 'no solution beyond', '#b03a2e', '--'))
        if any((not p['feasible']) and p['value'] > x[-1] for p in pts):
            ax.axvspan(x[-1], xr, color='#b03a2e', alpha=.10, lw=0)
            lines.append((x[-1], 'no solution beyond', '#b03a2e', '--'))
        ax.set_xlim(xl, xr)
        lo_, hi_ = ax.get_ylim(); row = .085 * (hi_ - lo_)
        for n_, (xv, lab, col, ls) in enumerate(sorted(lines)):
            ax.axvline(xv, color=col, lw=.9, ls=ls, zorder=2)
            left = xv > (xl + xr) / 2
            ax.annotate(lab, xy=(xv, hi_ - (n_ + .6) * row), xytext=(-3 if left else 3, 0), textcoords='offset points',
                        va='center', ha='right' if left else 'left', fontsize=6.5, color=col,
                        bbox=dict(boxstyle='square,pad=0.1', fc='white', ec='none', alpha=.85))
        ax.set_xlabel(d['label']); ax.set_ylabel('Net shaft power (MW)')
        ax.legend(loc='upper center', bbox_to_anchor=(0.5, -0.24), ncol=2, frameon=False, fontsize=6.5)
        ax.text(0.01, -0.44, 'Dotted: constraint becomes active. Shaded: no converged solution found.', transform=ax.transAxes, fontsize=6, color='0.35')
        fig.savefig(FIG / f'cost_vs_{name}.png'); plt.close(fig)


def contour():
    g = json.loads((OUT / 'ends_grid9.json').read_text())
    ok = [r for r in g if r.get('success')]
    A = sorted({r['A_C'] for r in g}); B = sorted({r['B_C'] for r in ok})
    B = sorted(set(B) | {b for b in (-54.5, -52.) if any(r['B_C'] == b for r in g)})
    Z = np.full((len(B), len(A)), np.nan)
    for r in ok:
        if r['B_C'] in B:
            Z[B.index(r['B_C']), A.index(r['A_C'])] = r['net_MW']
    fig, ax = plt.subplots(figsize=(4.6, 2.7))
    cmap = plt.get_cmap('viridis_r').copy(); cmap.set_bad('0.88')
    pm = ax.pcolormesh(np.arange(len(A) + 1) - .5, np.arange(len(B) + 1) - .5, np.ma.masked_invalid(Z), cmap=cmap, shading='flat')
    k = np.nanargmin(Z); kb, ka = np.unravel_index(k, Z.shape)
    for ib in range(len(B)):
        for ia in range(len(A)):
            v = Z[ib, ia]
            if np.isnan(v):
                ax.text(ia, ib, 'no\nsolution', ha='center', va='center', fontsize=5.5, color='0.45')
            else:
                dark = (v - np.nanmin(Z)) / (np.nanmax(Z) - np.nanmin(Z)) > .55
                ax.text(ia, ib, f'{v:.2f}', ha='center', va='center', fontsize=6.5, color='white' if dark else 'black',
                        fontweight='bold' if (ib, ia) == (kb, ka) else 'normal')
    ax.add_patch(plt.Rectangle((ka - .5, kb - .5), 1, 1, fill=False, ec='#c0392b', lw=1.6))
    ax.set_xticks(range(len(A))); ax.set_xticklabels([f'{a:g}' for a in A])
    ax.set_yticks(range(len(B))); ax.set_yticklabels([f'{b:g}' for b in B])
    ax.set_xlabel('NG outlet of precooler A (°C)'); ax.set_ylabel('NG outlet of precooler B (°C)')
    for sp in ax.spines.values():
        sp.set_visible(False)
    cb = fig.colorbar(pm, ax=ax, pad=.02); cb.set_label('Net shaft power (MW)')
    ax.set_title('Optimum boxed in red; others re-optimised at each point', fontsize=7, loc='left', color='0.3')
    fig.savefig(FIG / 'contour_NG_intermediate.png'); plt.close(fig)


def pr_scan():
    st = json.loads((OUT / 'study9.json').read_text())
    sc = st['PR_high_pressure_scan']
    ok = [r for r in sc if r['success']]
    x = [r['P_PR_bar'] for r in ok]; y = [r['net_MW'] for r in ok]
    fig, ax = plt.subplots(figsize=(3.5, 2.6))
    ax.plot(x, y, '-o', color='#1f4e79', ms=3, lw=1.4, label='Net shaft power')
    bad = [r for r in sc if not r['success']]
    if bad:
        xb = max(r['P_PR_bar'] for r in bad)
        ax.axvspan(min(x) - .3, xb + (min(x) - xb) / 2, color='#b03a2e', alpha=.12)
        ax.axvline(xb + (min(x) - xb) / 2, color='#b03a2e', ls='--', lw=1)
        ax.annotate('PR condenser at capacity', xy=(xb + (min(x) - xb) / 2, max(y)), xytext=(3, -3), textcoords='offset points',
                    rotation=90, va='top', fontsize=7, color='#b03a2e')
    ax.plot(x[int(np.argmin(y))], min(y), '*', color='#c0392b', ms=9, label='Optimum')
    ax.set_xlabel('PR discharge pressure (bar a)'); ax.set_ylabel('Net shaft power (MW)')
    ax.margins(x=.05, y=.15); ax.legend(frameon=False, loc='lower right')
    fig.savefig(FIG / 'cost_vs_PR_discharge.png'); plt.close(fig)


if __name__ == '__main__':
    for f in (pr_scan, sweeps, contour):
        try:
            f()
        except FileNotFoundError as e:
            print('skip', f.__name__, e)
