from draw import *
W, H = 6.3, 4.52
plt.rcParams['mathtext.fontset']='custom'; plt.rcParams['mathtext.rm']='Liberation Sans'; plt.rcParams['mathtext.it']='Liberation Sans:italic'
fig, ax = canvas(W, H)
F = 7
cluster(ax, 0.05, 3.65, 6.2, 0.82, 'Laptop (milik tim)')
box(ax, 0.15, 3.72, 1.95, 0.55, 'Arsip rekaman uji (SP6)', fs=F)
box(ax, 2.7, 3.72, 3.45, 0.55, 'M1 Alat desain offline: model v10 (CasADi + IPOPT)\n→ daerah, $H_r$, $c_{s,r}$, back-off, override, PI SIMC, hash', fs=F)
cluster(ax, 0.05, 1.45, 4.85, 1.98, '', ls='-')
ax.text(2.15, 3.39, 'M3 Pengendali: ESP32-DevKitC V4', ha='left', va='top', fontsize=7.5, color='0.25', style='italic')
box(ax, 0.12, 2.62, 1.95, 0.52, 'M3.6 Perekam kejadian\n(data, mode, perintah)', fs=F)
box(ax, 2.9, 2.62, 1.92, 0.52, 'M3.5 Manajer mode\n(mesin keadaan, Gambar 3)', fs=F)
bw, bh, y1 = 1.1, 0.52, 1.55
xs = [0.12, 1.32, 2.52, 3.72]
names = ['M3.1 Tautan dan\nvalidasi data', 'M3.2 $c = H_r\\,y - c_{s,r}$\ndan nilai batas $z$', 'M3.3 PI SOC dan\nbatas, pemilih', 'M3.4 Pembatas\nmutlak, laju']
for x, n in zip(xs, names):
    box(ax, x, y1, bw, bh, n, fs=F)
for a, b in zip(xs[:-1], xs[1:]):
    arrow(ax, (a + bw, y1 + bh / 2), (b, y1 + bh / 2))
cluster(ax, 5.0, 1.45, 1.25, 1.98, 'M4 papan, M5', ls='-')
box(ax, 5.07, 1.55, 1.11, 1.55, 'OLED SPI\n128×64\n4 LED\n4 tombol\nTP1–TP4 untuk\npenganalisis logika\nM5: USB 5 V\n→ 3,3 V', fs=6.8)
ax.text(5.62, 3.15, 'Operator ↕', ha='center', va='bottom', fontsize=F)
cluster(ax, 0.05, 0.05, 6.2, 1.12, '')
ax.text(0.75, 1.13, 'M2 Kilang virtual: Jetson Orin Nano (milik tim)', ha='left', va='top', fontsize=7.5, color='0.25', style='italic')
box(ax, 0.12, 0.13, 1.5, 0.66, 'M2.3 Injeksi galat ukur\n(E1, E2), gangguan\ndan cacat data', fs=F)
box(ax, 1.9, 0.13, 1.55, 0.66, 'M2.1 Model kuasi-tunak\nEO + lag orde satu,\nlangkah 100 ms', fs=F)
box(ax, 3.72, 0.13, 1.45, 0.66, 'M2.2 Lapisan dasar\nteremulasi: PI SIMC\nSH, T_LNG, tekanan', fs=F)
box(ax, 5.35, 0.13, 0.83, 0.66, 'M2.4 Perekam\nnilai benar\ndan terukur\nI5 → arsip', fs=6.5)
arrow(ax, (3.72, 0.46), (3.45, 0.46))
arrow(ax, (1.9, 0.46), (1.62, 0.46))
arrow(ax, (5.17, 0.46), (5.35, 0.46))
# interfaces
arrow(ax, (0.6, 0.79), (0.6, y1))
ax.text(0.66, 1.31, 'I1 UART 460,8 kbaud: $y$, $z$ (28 nilai), 10 Hz', fontsize=6.8, va='center')
arrow(ax, (4.27, y1), (4.27, 0.79))
ax.text(4.33, 1.31, 'I2 UART: 17 setpoint, 1 Hz', fontsize=6.8, va='center')
arrow(ax, (4.2, 3.72), (4.2, 3.14))
ax.text(4.26, 3.53, 'I4 USB: berkas parameter', fontsize=6.8, va='center')
arrow(ax, (1.85, 3.14), (1.85, 3.72))
ax.text(1.91, 3.53, 'I4 USB: rekaman', fontsize=6.8, va='center')
arrow(ax, (0.45, 2.07), (0.45, 2.62))
ax.text(0.5, 2.34, 'data', fontsize=6.5, va='center')
arrow(ax, (1.2, 2.07), (2.95, 2.62))
ax.text(1.85, 2.42, 'status data', fontsize=6.5, va='center', rotation=17)
arrow(ax, (3.1, 2.62), (3.1, 2.07))
ax.text(3.15, 2.34, 'mode, daerah', fontsize=6.5, va='center')
arrow(ax, (2.9, 2.88), (2.07, 2.88))
ax.text(2.48, 2.93, 'kejadian', fontsize=6.5, ha='center', va='bottom')
arrow(ax, (4.82, 2.88), (5.07, 2.88), both=True)
ax.text(4.95, 2.71, 'I3', fontsize=6.5, ha='center')
fig.savefig('l1.png', dpi=300)
