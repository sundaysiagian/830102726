"""Figures for the refrigerant-composition study (FF-1, FF-2, FF-3), from model/v10/results/composition_*.json.
Run from the repository root: python3 -I equipment/06-ratio-control-composition/plots.py"""
import json, pathlib
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.tri import Triangulation, LinearTriInterpolator

HERE = pathlib.Path(__file__).resolve().parent
RES = HERE.parents[1] / 'model' / 'v10' / 'results'
def load(k):
    f = RES / f'composition_{k}.json'
    return json.loads(f.read_text()) if f.exists() else None

plt.rcParams.update({'font.size': 9, 'axes.labelsize': 9, 'axes.titlesize': 9, 'legend.fontsize': 8,
                     'xtick.labelsize': 8, 'ytick.labelsize': 8, 'axes.spines.top': False, 'axes.spines.right': False,
                     'savefig.dpi': 300, 'savefig.bbox': 'tight', 'font.family': 'DejaVu Sans'})
COL = {'pr': '#1f77b4', 'lr': '#2ca02c', 'sr': '#d62728'}
NAME = {'pr': 'PR', 'lr': 'LR', 'sr': 'SR'}
COMP = ['N2', 'C1', 'C2', 'C3']
def good(p):
    """Valid point; a point whose only flag is the site flash finding the condensed PR exactly at its bubble
    point (pr.cond active, numerical boundary) counts as valid."""
    if not p.get('ok'): return False
    if p.get('valid'): return True
    return not p.get('mismatch') and abs(p.get('dW_kW', 9)) < 1 and p.get('prLiq') == '2P'


def comma(ax):
    import matplotlib.ticker as mt
    f = mt.FuncFormatter(lambda v, _: (f'{v:g}').replace('.', ',').replace('-', '−'))
    ax.xaxis.set_major_formatter(f); ax.yaxis.set_major_formatter(f)


def fig_makeup():
    d = load('makeup')
    if not d: return None
    J0 = d['nominal']['J']
    fig, ax = plt.subplots(figsize=(6.3, 3.0))
    for r in d['directions']:
        th = [0.0] + [p['theta'] * 100 for p in r['points'] if good(p)]
        dj = [0.0] + [p['J'] - J0 for p in r['points'] if good(p)]
        lab = {'FF-3': 'FF-3: System 27 → PR', 'FF-1': 'FF-1: NG → LR', 'FF-2': 'FF-2: NG → SR'}[r['tag']]
        ax.plot(th, dj, 'o-', ms=3, lw=1.2, color=COL[r['loop']], label=lab)
    ax.axhline(0, color='0.6', lw=0.6)
    ax.set_xlabel('θ, bagian make-up dalam inventori loop (%)')
    ax.set_ylabel('ΔJ* terhadap basis (USD/jam)')
    ax.legend(frameon=False, loc='upper left')
    comma(ax)
    fig.savefig(HERE / 'fig_makeup.png'); plt.close(fig)
    return 'fig_makeup.png'


def fig_contour(c, opt_key):
    d = load(f'contour_{c}')
    if not d: return None
    J0 = d['J0']
    P = [p for p in d['points'] if good(p)]
    bad = [p for p in d['points'] if not good(p)]
    a = np.array([p['a'] for p in P]) * 100; b = np.array([p['b'] for p in P]) * 100
    v = np.array([p['J'] - J0 for p in P])
    fig, ax = plt.subplots(figsize=(5.2, 4.6))
    tri = Triangulation(a, b)
    hi = 150.0
    step = 10.0 if v.min() > -40 else 15.0
    lev = np.arange(np.floor(v.min() / step) * step, hi + step / 2, step)
    cs = ax.tricontourf(tri, np.clip(v, None, hi), levels=lev, cmap='viridis_r', extend='max')
    ax.tricontour(tri, np.clip(v, None, hi), levels=[0], colors='k', linewidths=0.8)
    import matplotlib.ticker as mt
    cb = fig.colorbar(cs, ax=ax, shrink=0.9, format=mt.FuncFormatter(lambda x, _: f'{x:g}'.replace('.', ',').replace('-', '−')))
    cb.set_label('ΔJ* terhadap basis (USD/jam)')
    ax.plot(a, b, '.', color='k', ms=2)
    if bad: ax.plot([p['a'] * 100 for p in bad], [p['b'] * 100 for p in bad], 'x', color='0.4', ms=4, label='tidak valid / tidak konvergen')
    ax.plot(0, 0, 's', mfc='w', mec='k', ms=6, label='komposisi basis (Jensen 2003)')
    i = int(np.argmin(v)); ax.plot(a[i], b[i], 'v', color='orange', ms=6, label=f'grid terbaik ({v[i]:.1f})'.replace('.', ',').replace('-', '−'))
    o = load(f'opt_{opt_key}')
    z0 = np.array(d['z0'])
    ai, bi = COMP.index(d['axes'][0]), COMP.index(d['axes'][1])
    if o and o['hist']:
        zz = np.array(o['hist'][-1]['z'][c])
        ax.plot((zz[ai] - z0[ai]) * 100, (zz[bi] - z0[bi]) * 100, '*', color='red', ms=10,
                label=f'IPOPT ({o["hist"][-1]["J"] - J0:.1f})'.replace('.', ',').replace('-', '−'))
    oa = load('opt_all')
    if oa and oa['hist']:
        zz = np.array(oa['hist'][-1]['z'][c])
        ax.plot((zz[ai] - z0[ai]) * 100, (zz[bi] - z0[bi]) * 100, 'P', color='m', ms=7, label='IPOPT, tiga loop bebas')
    mk = load('makeup')
    if mk:
        r = [r for r in mk['directions'] if r['loop'] == c][0]
        dz = (np.array(r['direction']) - z0) * 0.01 * 100
        ax.annotate('', xy=(dz[ai], dz[bi]), xytext=(0, 0), arrowprops=dict(arrowstyle='->', color='k', lw=1.4))
        ax.text(dz[ai], dz[bi] - 0.25, f'{r["tag"]}, θ = 1 %', fontsize=7, va='top', ha='center')
    ax.set_xlabel(f'perubahan fraksi mol {d["axes"][0]} (%-poin, ditukar dengan {d["ref"]})')
    ax.set_ylabel(f'perubahan fraksi mol {d["axes"][1]} (%-poin, ditukar dengan {d["ref"]})')
    ax.legend(frameon=False, fontsize=7, loc='upper center', bbox_to_anchor=(0.5, -0.16), ncol=2)
    comma(ax)
    fig.savefig(HERE / f'fig_contour_{c}.png'); plt.close(fig)
    return f'fig_contour_{c}.png'


def fig_pr():
    d = load('curve_pr')
    if not d: return None
    J0 = d['J0']
    P = sorted([p for p in d['points'] if good(p)], key=lambda p: p['a'])
    fig, ax = plt.subplots(figsize=(5.0, 3.0))
    x = np.array([p['a'] for p in P]) * 100 + d['z0'][3] * 100
    ax.plot(x, [p['J'] - J0 for p in P], 'o-', ms=3, color=COL['pr'], label='J* (grid, langkah 9)')
    o = load('opt_pr')
    if o and o['hist']:
        z = o['hist'][-1]['z']['pr']
        ax.plot(z[3] * 100, o['hist'][-1]['J'] - J0, '*', color='red', ms=10, label='IPOPT (langkah 10)')
    ax.axvline(d['z0'][3] * 100, color='0.6', lw=0.6, ls='--'); ax.text(d['z0'][3] * 100, ax.get_ylim()[1], ' basis', fontsize=7, va='top')
    ax.set_xlabel('fraksi mol C3 dalam PR (%), sisanya C2')
    ax.set_ylabel('ΔJ* terhadap basis (USD/jam)')
    ax.legend(frameon=False)
    comma(ax)
    fig.savefig(HERE / 'fig_pr_curve.png'); plt.close(fig)
    return 'fig_pr_curve.png'


if __name__ == '__main__':
    print([fig_makeup(), fig_contour('lr', 'lr'), fig_contour('sr', 'sr'), fig_pr()])
