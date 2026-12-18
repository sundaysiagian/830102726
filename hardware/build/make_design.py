import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from data import *
root = os.path.join(os.path.dirname(__file__), '..')
n = lambda x, d=2: f"{x:.{d}f}".replace('.', ',')
o = open(os.path.join(root, 'build', 'design_head.md'), encoding='utf-8').read()
o += "\n## 6. Daftar sinyal\n\n| Kode | Sinyal | Arah | Jenis | Rentang | Laju | Sumber |\n|---|---|---|---|---|---|---|\n"
o += "".join(f"| {' | '.join(s)} |\n" for s in SIGNALS)
o += ("\nUkuran bingkai D1: 27 × 4 B + 12 B (kepala, nomor urut, umur data, CRC-16) = 120 B, yaitu 2,6 ms pada 460,8 kbaud"
      " (10 bit per bait). D2: 68 B, 1,5 ms. Keduanya < 5 % periode pindai 100 ms.\n")
o += "\n## 7. Peta pin\n\n| Papan | Pin | Fungsi |\n|---|---|---|\n" + "".join(f"| {a} | {b} | {c} |\n" for a, b, c in PINS)
o += ("\nPin strapping ESP32 (GPIO0, 2, 5, 12, 15) tidak dipakai. Ketiga perangkat I2C di tiap papan memakai alamat berbeda,"
      " sehingga satu bus cukup.\n")
t = sum(p[1] for p in POWER); m = sum(p[2] for p in POWER)
o += "\n## 8. Anggaran daya\n\n| Bagian | Tipikal (W) | Maksimum (W) | Sumber |\n|---|---|---|---|\n"
o += "".join(f"| {a} ({r}) | {n(b,3)} | {n(c,3)} | {d} |\n" for a, b, c, r, d in POWER)
o += f"| **Total** | **{n(t,1)}** | **{n(m,1)}** | batas S36: TA ≤ 15 W, Ideal ≤ 10 W |\n"
o += "\nCatu: adaptor 19 V 45 W bawaan papan kilang [29] dan adaptor 5 V 2 A untuk pengendali, keduanya di luar kotak (S42). Maksimum 26,2 W memenuhi S39 TA ≤ 30 W; S39 Ideal ≤ 20 W hanya pada mode 15 W papan kilang bila S04 tetap lulus.\n"
o += "\n## 9. Ukuran dan massa\n\n| Bagian | Massa (g) |\n|---|---|\n" + "".join(f"| {a} | {b} |\n" for a, b in MASS)
o += f"| **Total** | **{sum(b for _, b in MASS)}** [ASUMSI, ditimbang di B400] |\n"
o += ("\nKotak 250 × 190 × 80 mm [ASUMSI] memuat papan kilang 100 × 79 × 21 mm [29]: memenuhi S37 TA dan Ideal. Massa ≈ 1,1 kg [ASUMSI]: memenuhi S38 TA dan Ideal."
      " Gambar pelat depan: `fig/kotak.png`.\n")
tot = sum(q * p for _, _, q, p, _, _, _ in BOM)
o += "\n## 10. Daftar bahan (BOM)\n\n| Butir | Kategori | Jumlah | Harga satuan | Subtotal | Waktu tunggu | Sumber |\n|---|---|---|---|---|---|---|\n"
o += "".join(f"| {a} | {c} | {q} | {rp(p) if p else 'Rp0'} | {rp(q*p) if p else 'Rp0'} | {l} | {s} |\n" for a, c, q, p, s, l, _ in BOM)
_sub, _cont, _tot, _unit = bom_totals()
o += f"\nSubtotal {rp(_sub)}; dana tak terduga {int(CONTINGENCY*100)} % {rp(_cont)}; total kas {rp(_tot)} (batas {rp(CASH_CAP)}).\n"
import csv, os
with open(os.path.join(os.path.dirname(__file__), "..", "bom.csv"), "w", newline="", encoding="utf-8") as fh:
    wr = csv.writer(fh); wr.writerow(["butir", "kategori", "jumlah", "harga_satuan_rp", "subtotal_rp", "sumber", "waktu_tunggu", "jenis"])
    for a, c, q, p, s, l, u in BOM: wr.writerow([a, c, q, p, q * p, s, l, u])
    wr.writerow(["Subtotal", "", "", "", _sub, "", "", ""]); wr.writerow([f"Dana tak terduga {int(CONTINGENCY*100)} %", "", "", "", _cont, "[ASUMSI]", "", ""]); wr.writerow(["Total kas", "", "", "", _tot, "", "", ""])
o += f"| **Total kas** | | | **{rp(tot)}** | batas Rp1.500.000, sisa {rp(1500000-tot)} |\n"
o += "\nHarga bertanda [ASUMSI] adalah perkiraan pasar daring dan dipastikan sebelum membeli.\n"
o += open(os.path.join(root, 'build', 'design_tail.md'), encoding='utf-8').read()
open(os.path.join(root, 'desain.md'), 'w', encoding='utf-8').write(o)
print('ok', rp(tot), n(t,1), n(m,1))
