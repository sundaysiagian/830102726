"""Schematic of the three ratio stations in v0.9 (one valve on one flow each)."""
import json, pathlib
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Circle

HERE = pathlib.Path(__file__).resolve().parent
ra = json.loads((HERE / 'results' / 'ratio9.json').read_text())
R1 = ra['ratios_PR']['nominal']['R1']; R2 = ra['ratios_PR']['nominal']['R2']
NG, PR, LR, SR, MU = '#1b2838', '#127a6b', '#b35c00', '#b0262d', '#6a3d9a'
fig, ax = plt.subplots(figsize=(7.2, 4.4)); ax.set_xlim(-2, 102); ax.set_ylim(0, 62); ax.axis('off')
FS = 7


def box(x, y, w, h, t):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle='round,pad=0.3', fc='#f2f5f7', ec='#8aa0ae', lw=.8, zorder=2))
    ax.text(x + w / 2, y + h / 2, t, ha='center', va='center', fontsize=FS, zorder=3)


def line(pts, c, ls='-', lw=1.3, arrow=True):
    xs, ys = zip(*pts)
    ax.plot(xs[:-1] + (xs[-1],), ys, color=c, lw=lw, ls=ls, zorder=1)
    if arrow:
        (x0, y0), (x1, y1) = pts[-2], pts[-1]
        start = (x1 - .15 * (x1 - x0), y1 - .15 * (y1 - y0)) if ls != '-' else (x0, y0)
        ax.annotate('', xy=(x1, y1), xytext=start, arrowprops=dict(arrowstyle='->', color=c, lw=lw), zorder=1)


def valve(x, y, c, vertical=False):
    d = 1.3
    if vertical:
        ax.fill([x - d, x + d, x - d, x + d], [y + d, y + d, y - d, y - d], fc='white', ec=c, lw=1.1, zorder=4)
    else:
        ax.fill([x - d, x - d, x + d, x + d], [y - d, y + d, y - d, y + d], fc='white', ec=c, lw=1.1, zorder=4)


def bubble(x, y, t, c):
    ax.add_patch(Circle((x, y), 2.3, fc='white', ec=c, lw=1, zorder=4))
    ax.text(x, y, t, ha='center', va='center', fontsize=6, color=c, zorder=5)


def signal(a, b, c):
    ax.plot([a[0], b[0]], [a[1], b[1]], color=c, lw=.8, ls=(0, (1.5, 1.5)), zorder=1)


# NG path
names = [('Feed SW\ncooler', 2), ('Precooler\nA', 16), ('Scrub\n(outside)', 30), ('Precooler\nB', 44), ('LIQ\nSWHE', 60), ('SUB\nSWHE', 80)]
for t, x in names:
    box(x, 48, 10, 7, t)
for (_, a), (_, b) in zip(names, names[1:]):
    line([(a + 10.3, 51.5), (b - .3, 51.5)], NG)
line([(90.3, 51.5), (99, 51.5)], NG); ax.text(99, 53.3, 'LNG', ha='right', fontsize=FS)
ax.text(1.5, 51.5, 'NG', ha='right', va='center', fontsize=FS)

# R1 (LR loop below the liquefier)
bubble(57, 58, 'FT\nNG', LR); signal((57, 55.7), (57, 51.5), LR)
box(56, 26, 12, 6, 'LR compressor\n+ SW cooler')
line([(59, 32.3), (59, 47.7)], LR); bubble(59, 39.5, 'FT\nLR', LR); ax.text(57.6, 34.2, 'via\nA, B', fontsize=6, color=LR, ha='right')
line([(66, 47.7), (66, 44), (67.6, 44)], LR, arrow=False); valve(68.9, 44, LR)
line([(70.2, 44), (70.2, 44), (70.2, 47.7)], LR)
line([(63, 47.7), (63, 32.3)], LR, ls='--')
bubble(78, 36, 'FFC\nR1', LR); signal((61.3, 39.5), (75.7, 36.2), LR); signal((57, 55.7), (76.4, 37.7), LR); signal((76.6, 37.8), (69.5, 45.2), LR)
ax.text(74.5, 33.6, f'R1 = {R1:.3f}', fontsize=6.5, color=LR, ha='right', va='top')

# R2 (SR loop below the subcooler)
bubble(77, 58, 'FT\nNG', SR); signal((77, 55.7), (77, 51.5), SR)
box(56, 6, 12, 6, 'SR compressor\n+ SW coolers')
line([(68.3, 9), (82, 9), (82, 47.7)], SR); bubble(73, 9, 'FT\nSR', SR); ax.text(75.6, 7.6, 'via A, B, LIQ', fontsize=6, color=SR, va='top')
line([(86, 47.7), (86, 44), (87.6, 44)], SR, arrow=False); valve(88.9, 44, SR)
line([(90.2, 44), (90.2, 44), (90.2, 47.7)], SR)
line([(84, 47.7), (84, 3.5), (62, 3.5), (62, 5.7)], SR, ls='--')
bubble(95, 36, 'FFC\nR2', SR); signal((77, 55.7), (93.4, 37.7), SR); signal((73, 11.3), (94.2, 33.8), SR); signal((94.2, 38.2), (89.5, 45.2), SR)
ax.text(95, 32.6, f'R2 = {R2:.3f}', fontsize=6.5, color=SR, ha='center', va='top')

# PR loop with R3 at the LP suction drum
box(3, 27, 14, 6, 'PR compressor\nLP | MP + condenser')
line([(17.3, 31), (21, 31), (21, 47.7)], PR); line([(21, 37), (47, 37), (47, 47.7)], PR)
ax.add_patch(FancyBboxPatch((7.5, 13), 4, 7, boxstyle='round,pad=0.4', fc='white', ec=PR, lw=1, zorder=2))
ax.text(9.5, 11.6, 'LP suction\ndrum', fontsize=6, ha='center', va='top', color=PR)
line([(51, 47.7), (51, 22), (11.8, 17)], PR, ls='--'); line([(9.5, 20.3), (9.5, 26.7)], PR)
bubble(32, 19.7, 'FT\nPR', PR); bubble(16, 23.5, 'LC\nPR', PR)
line([(-1.5, 16.5), (2, 16.5)], MU, arrow=False); valve(3.3, 16.5, MU); line([(4.6, 16.5), (7.2, 16.5)], MU)
ax.text(-1.5, 18.6, 'from\nSystem 27', fontsize=6, color=MU, va='bottom')
bubble(24, 8, 'FFC\nR3', MU); signal((29.8, 19.2), (24, 10.3), MU); signal((16, 21.2), (22.4, 9.7), MU); signal((21.7, 8), (3.3, 15.2), MU)
ax.text(27, 8, 'R3 = make-up / PR LP return', fontsize=6.5, color=MU, va='center')
for x, t, c in [(68.9, 'LR let-down', LR), (88.9, 'SR let-down', SR)]:
    ax.text(x + 1.7, 42.2, t, fontsize=6, color=c, va='top')
fig.savefig(HERE / 'figures' / 'ratio_control_v09.png', dpi=300, bbox_inches='tight')
