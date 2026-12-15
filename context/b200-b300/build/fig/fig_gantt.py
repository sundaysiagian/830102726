import json, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
plt.rcParams['font.family'] = 'Liberation Sans'
d = json.load(open('calc.json'))
T = d['tasks']
fig, ax = plt.subplots(figsize=(6.3, 3.3))
fig.subplots_adjust(left=0.47, right=0.98, top=0.92, bottom=0.2)
n = len(T)
for i, t in enumerate(T):
    y = n - 1 - i
    crit = t['float'] == 0
    ax.barh(y, t['dur'], left=17 + t['es'], height=0.62, color='0.15' if crit else '0.72', edgecolor='black', lw=0.4)
    if t['float'] > 0:
        ax.barh(y, t['float'], left=17 + t['ef'], height=0.18, color='none', edgecolor='0.4', lw=0.5, hatch='////')
    lab = f"{t['id']}  {t['name']}  [{t['who']}]"
    ax.text(16.75, y, lab, ha='right', va='center', fontsize=7)
ax.plot([17 + 6], [n - 1 - 7], marker='D', ms=0)
for wk, lab in [(23, 'B400'), (32.97, 'B500')]:
    ax.axvline(wk, color='black', lw=0.6, ls='--')
    ax.text(wk, n - 0.2, lab, ha='center', va='bottom', fontsize=7, fontweight='bold')
ax.set_xlim(17, 33)
ax.set_ylim(-0.7, n - 0.1)
ax.set_xticks([x + 0.5 for x in range(17, 33)])
ax.set_xticklabels([str(x) for x in range(17, 33)], fontsize=6.8)
ax.set_yticks([])
ax.set_xlabel('Minggu proyek (minggu 17 = minggu pertama EL4091)', fontsize=7)
for s in ('top', 'right', 'left'):
    ax.spines[s].set_visible(False)
ax.grid(axis='x', color='0.9', lw=0.4)
ax.set_axisbelow(True)
from matplotlib.patches import Patch
ax.legend(handles=[Patch(fc='0.15', ec='black', lw=0.4, label='jalur kritis (float 0)'), Patch(fc='0.72', ec='black', lw=0.4, label='tugas lain'),
                   Patch(fc='none', ec='0.4', hatch='////', lw=0.5, label='float')], loc='upper left', bbox_to_anchor=(-0.9, -0.1),
          fontsize=6.5, frameon=False, ncol=3, handlelength=1.4)
fig.savefig('gantt.png', dpi=300)
# S-curve and network for appendix
import numpy as np
weeks = np.arange(17, 33)
plan = np.zeros(len(weeks))
for t in T:
    k = 2 if t['who'] == 'B+Y' else 1
    for w in range(t['es'], t['ef']):
        plan[w] += k
cum = np.cumsum(plan) / plan.sum() * 100
fig2, ax2 = plt.subplots(figsize=(3.4, 2.1))
fig2.subplots_adjust(left=0.17, right=0.97, top=0.95, bottom=0.2)
ax2.plot(weeks + 1, cum, color='black', lw=1.1, marker='o', ms=2.5)
ax2.set_xlabel('Akhir minggu ke-', fontsize=7); ax2.set_ylabel('Kemajuan rencana kumulatif (%)', fontsize=7)
ax2.tick_params(labelsize=6.5); ax2.set_ylim(0, 102); ax2.set_xlim(17.5, 33.5)
ax2.grid(color='0.9', lw=0.4)
for s in ('top', 'right'):
    ax2.spines[s].set_visible(False)
fig2.savefig('scurve.png', dpi=300)
print('person-weeks', plan.sum(), [round(c, 1) for c in cum])
