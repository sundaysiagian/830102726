import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
plt.rcParams['font.family'] = 'Liberation Sans'
FS = 7.5


def canvas(w, h):
    fig = plt.figure(figsize=(w, h))
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, w); ax.set_ylim(0, h); ax.axis('off')
    return fig, ax


def box(ax, x, y, w, h, text, fs=FS, lw=0.8, ls='-', round_=True, fc='white', bold_first=False, ha='center'):
    st = 'round,pad=0,rounding_size=0.06' if round_ else 'square,pad=0'
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle=st, lw=lw, ls=ls, ec='black', fc=fc))
    if bold_first and '\n' in text:
        first, rest = text.split('\n', 1)
        ax.text(x + w / 2 if ha == 'center' else x + 0.06, y + h - 0.06, first, ha=ha, va='top', fontsize=fs, fontweight='bold')
        ax.text(x + w / 2 if ha == 'center' else x + 0.06, y + h - 0.06 - fs / 72 * 1.25, rest, ha=ha, va='top', fontsize=fs, linespacing=1.15)
    else:
        ax.text(x + w / 2, y + h / 2, text, ha='center', va='center', fontsize=fs, linespacing=1.15)
    return (x, y, w, h)


def cluster(ax, x, y, w, h, label, ls='--', fs=FS):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle='square,pad=0', lw=0.7, ls=ls, ec='0.35', fc='none'))
    ax.text(x + 0.05, y + h - 0.04, label, ha='left', va='top', fontsize=fs, color='0.25', style='italic')


def arrow(ax, p, q, label=None, lpos=0.5, dx=0.04, dy=0.0, ha='left', va='center', both=False, ls='-', fs=7, rad=0.0):
    a = FancyArrowPatch(p, q, arrowstyle='<|-|>' if both else '-|>', mutation_scale=7, lw=0.7, ls=ls, color='black',
                        connectionstyle=f'arc3,rad={rad}', shrinkA=0, shrinkB=0)
    ax.add_patch(a)
    if label:
        mx = p[0] + (q[0] - p[0]) * lpos + dx
        my = p[1] + (q[1] - p[1]) * lpos + dy
        ax.text(mx, my, label, fontsize=fs, ha=ha, va=va, linespacing=1.1)


def line(ax, pts, arrow_end=True, ls='-'):
    xs, ys = zip(*pts)
    ax.plot(xs[:-1] + (xs[-1],), ys, color='black', lw=0.7, ls=ls)
    if arrow_end:
        arrow(ax, pts[-2], pts[-1], ls=ls)
