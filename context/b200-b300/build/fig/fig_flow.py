from draw import *
from matplotlib.patches import Polygon
plt.rcParams['mathtext.fontset']='custom'; plt.rcParams['mathtext.rm']='Liberation Sans'; plt.rcParams['mathtext.it']='Liberation Sans:italic'
W, H = 6.3, 3.75
fig, ax = canvas(W, H)
F = 7.3
def node(x, y, w, h, t, ls='-'):
    return box(ax, x - w / 2, y - h / 2, w, h, t, fs=F, ls=ls)
def diamond(x, y, w, h, t):
    ax.add_patch(Polygon([(x - w / 2, y), (x, y + h / 2), (x + w / 2, y), (x, y - h / 2)], closed=True, fc='white', ec='black', lw=0.8))
    ax.text(x, y, t, ha='center', va='center', fontsize=F, linespacing=1.1)
def lab(x, y, t, ha='left'):
    ax.text(x, y, t, fontsize=6.8, ha=ha, va='center', style='italic')
c1 = 0.95
node(c1, 3.45, 1.7, 0.4, 'Bingkai I1 diterima\n(tiap 100 ms)')
diamond(c1, 2.8, 1.8, 0.62, 'CRC-16 benar dan\nnilai dalam rentang?')
node(c1, 2.12, 1.7, 0.36, 'simpan y, z; umur data = 0')
diamond(c1, 1.48, 1.8, 0.62, 'bingkai ke-10\n(akhir siklus 1 s)?')
diamond(c1, 0.8, 1.6, 0.52, 'mode = AUTO?')
node(c1, 0.2, 1.7, 0.36, 'integrator melacak u;\nu yang ditahan')
arrow(ax, (c1, 3.25), (c1, 3.11)); arrow(ax, (c1, 2.49), (c1, 2.3)); arrow(ax, (c1, 1.94), (c1, 1.79))
arrow(ax, (c1, 1.17), (c1, 1.06)); arrow(ax, (c1, 0.54), (c1, 0.38))
lab(c1 + 0.05, 2.4, 'ya'); lab(c1 + 0.05, 1.12, 'ya'); lab(c1 + 0.05, 0.46, 'tidak')
s = 2.65
node(s, 2.8, 1.35, 0.42, 'tandai tidak valid\n→ M3.5: BACKUP')
node(s, 2.12, 1.35, 0.5, 'tugas 10 ms terpisah:\numur data > 200 ms\n→ M3.5: BACKUP', ls='--')
node(s, 1.48, 1.35, 0.36, 'selesai, tunggu bingkai')
arrow(ax, (c1 + 0.9, 2.8), (s - 0.675, 2.8)); lab(c1 + 0.92, 2.9, 'tidak')
arrow(ax, (c1 + 0.9, 1.48), (s - 0.675, 1.48)); lab(c1 + 0.92, 1.58, 'tidak')
c3 = 5.05; w3 = 2.3
steps = [(3.45, 'tentukan daerah r: indikator batas,\nhisteresis 2e, tunda pindah ≥ 60 s'),
         (2.85, '$c = H_r\\,y - c_{s,r}$ (3 atau 4 nilai)'),
         (2.27, 'PI SOC menuju 0 dan PI batas aktif\nmenuju batas − back-off (anti-windup)'),
         (1.67, 'pemilih min/maks override: P isap SR,\nΔT_min SCHX, daya motor PR'),
         (1.07, 'pembatas mutlak dan laju 1%/s\nper setpoint'),
         (0.45, 'kirim bingkai I2 (17 setpoint);\nrekam di M3.6; selesai')]
for y, t in steps:
    node(c3, y, w3, 0.42, t)
for (ya, _), (yb, _) in zip(steps[:-1], steps[1:]):
    arrow(ax, (c3, ya - 0.21), (c3, yb + 0.21))
# AUTO yes route
line(ax, [(c1 + 0.8, 0.8), (3.75, 0.8), (3.75, 3.45), (c3 - w3 / 2, 3.45)])
lab(c1 + 0.82, 0.9, 'ya')
# manual route to send
line(ax, [(c1 + 0.85, 0.2), (3.6, 0.2), (3.6, 0.38), (c3 - w3 / 2, 0.38)])
fig.savefig('flow.png', dpi=300)
