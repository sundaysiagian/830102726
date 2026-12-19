import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from data import *
root = os.path.join(os.path.dirname(__file__), '..')
n = lambda x, d=2: f"{x:.{d}f}".replace('.', ',')
o = open(os.path.join(root, 'build', 'design_head.md'), encoding='utf-8').read()
o += "\n## 6. Daftar sinyal\n\n| Kode | Sinyal | Arah | Jenis | Rentang | Laju | Sumber |\n|---|---|---|---|---|---|---|\n"
o += "".join(f"| {' | '.join(s)} |\n" for s in SIGNALS)
o += ("\nUkuran frame D1: 27 × 4 B + 12 B (header, nomor urut, umur data, CRC-16) = 120 B, yaitu 2,6 ms pada 460,8 kbaud"
      " (10 bit per byte). D2: 68 B, 1,5 ms. Keduanya < 5% periode scan 100 ms.\n")
o += "\n## 7. Peta pin\n\n| Board | Pin | Fungsi |\n|---|---|---|\n" + "".join(f"| {a} | {b} | {c} |\n" for a, b, c in PINS)
o += ("\nPin strapping ESP32 (GPIO0, 2, 5, 12, 15) tidak dipakai. Ketiga perangkat I2C di tiap board memakai alamat berbeda,"
      " sehingga satu bus cukup.\n")
t = sum(p[1] for p in POWER); m = sum(p[2] for p in POWER)
o += "\n## 8. Anggaran daya\n\n| Bagian | Tipikal (W) | Maksimum (W) | Sumber |\n|---|---|---|---|\n"
o += "".join(f"| {a} ({r}) | {n(b,3)} | {n(c,3)} | {d} |\n" for a, b, c, r, d in POWER)
o += f"| **Total** | **{n(t,1)}** | **{n(m,1)}** | batas S30: TA ≤ 30 W, Ideal ≤ 20 W |\n"
o += "\nCatu: adaptor 19 V 45 W bawaan board kilang [29] dan adaptor 5 V 2 A untuk pengendali, keduanya di luar enclosure (S33). Maksimum 26,2 W memenuhi S30 TA ≤ 30 W; S30 Ideal ≤ 20 W hanya pada mode 15 W board kilang bila S01 tetap lulus.\n"
o += "\n## 9. Ukuran dan massa\n\n| Bagian | Massa (g) |\n|---|---|\n" + "".join(f"| {a} | {b} |\n" for a, b in MASS)
o += f"| **Total** | **{sum(b for _, b in MASS)}** [ASUMSI, ditimbang di B400] |\n"
o += ("\nEnclosure 250 × 190 × 80 mm [ASUMSI] memuat board kilang 100 × 79 × 21 mm [29]: memenuhi S31 TA. Massa ≈ 1,1 kg [ASUMSI]: memenuhi S32 TA dan Ideal."
      " Gambar panel depan: `fig/kotak.png`.\n")
tot = sum(q * p for _, _, q, p, _, _, _ in BOM)
o += "\n## 10. Daftar bahan (BOM)\n\n| Butir | Kategori | Jumlah | Harga satuan | Subtotal | Waktu tunggu | Sumber |\n|---|---|---|---|---|---|---|\n"
o += "".join(f"| {a} | {c} | {q} | {rp(p) if p else 'Rp0'} | {rp(q*p) if p else 'Rp0'} | {l} | {s} |\n" for a, c, q, p, s, l, _ in BOM)
_sub, _cont, _tot, _unit = bom_totals()
o += f"\nSubtotal {rp(_sub)}; dana kontingensi {int(CONTINGENCY*100)}% {rp(_cont)}; total anggaran tunai {rp(_tot)} (batas {rp(CASH_CAP)}).\n"
import csv, os
with open(os.path.join(os.path.dirname(__file__), "..", "bom.csv"), "w", newline="", encoding="utf-8") as fh:
    wr = csv.writer(fh); wr.writerow(["butir", "kategori", "jumlah", "harga_satuan_rp", "subtotal_rp", "sumber", "waktu_tunggu", "jenis"])
    for a, c, q, p, s, l, u in BOM: wr.writerow([a, c, q, p, q * p, s, l, u])
    wr.writerow(["Subtotal", "", "", "", _sub, "", "", ""]); wr.writerow([f"Dana kontingensi {int(CONTINGENCY*100)}%", "", "", "", _cont, "[ASUMSI]", "", ""]); wr.writerow(["Total anggaran tunai", "", "", "", _tot, "", "", ""])
o += f"| **Total anggaran tunai** | | | **{rp(tot)}** | batas Rp1.500.000, sisa {rp(1500000-tot)} |\n"
o += "\nHarga bertanda [ASUMSI] adalah perkiraan harga toko online dan dipastikan sebelum membeli.\n"
o += "\n### Tempat membeli (dicek 19 Des. 2026)\n\n| Kode | Komponen | Toko | Link |\n|---|---|---|---|\n" + "".join(f"| {k} | {b} | {t} | {l} |\n" for k, b, t, l in BOMLINKS)
o += open(os.path.join(root, 'build', 'design_tail.md'), encoding='utf-8').read()
open(os.path.join(root, 'desain.md'), 'w', encoding='utf-8').write(o)
print('ok', rp(tot), n(t,1), n(m,1))
