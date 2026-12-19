import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from data import *
root = os.path.join(os.path.dirname(__file__), '..')
w = crit_weights()
f = lambda x: f"{x:.2f}".replace('.', ',')
ok = [x for x in ARCH if all(x[2])]
best = max(ok, key=lambda x: wsum(w, x[3]))
v = list(w); v[0] *= 0.5; tv = sum(v); v = [x / tv for x in v]
o = ["# Pemilihan arsitektur dan board (B300)", "",
 "Dibangkitkan dari `hardware/build/data.py` (make_sel.py); jangan diedit tangan.", "",
 "Urutan keputusan mengikuti Pedoman 3.3.6 [4]: arsitektur dulu, komponen sesudahnya. Bobot kriteria berasal dari bobot",
 "kebutuhan AHP B100 (CR 0,002) yang dibagikan ke kriteria menurut baris spesifikasi yang dicakup (gaya HoQ). Syarat gugur",
 "dicek lebih dulu; alternatif yang gagal tidak diberi skor.", "",
 "## 1. Kriteria dan bobot", "", "| Kode | Kriteria | Spesifikasi yang dilayani | Bobot |", "|---|---|---|---|"]
for (c, n, ids), x in zip(CRIT, w): o.append(f"| {c} | {n} | {', '.join(ids)} | {f(x)} |")
o += ["", "Syarat gugur:", ""] + [f"- {g}: {t_}" for g, t_ in GATES]
o += ["", "## 2. Alternatif arsitektur", "", "Skala: " + RUBRIC + ".", "",
      "| Alt. | Arsitektur | G1 | G2 | G3 | " + " | ".join(c[0] for c in CRIT) + " | Skor | Kekuatan |",
      "|---|---|---|---|---|" + "---|" * len(CRIT) + "---|---|"]
for a_ in ARCH:
    g_ = all(a_[2])
    o.append(f"| {a_[0]} | {a_[1]} | " + " | ".join('lulus' if g else 'gagal' for g in a_[2]) + " | " +
             (" | ".join(str(s) for s in a_[3]) + f" | {f(wsum(w, a_[3]))}" if g_ else " | ".join("–" for _ in CRIT) + " | gugur") + f" | {a_[4]} |")
o += ["", f"**Hasil: {best[0]}, {best[1].lower()} (skor {f(wsum(w, best[3]))}).** Analisis sensitivitas: bila bobot K1 dipotong setengah lalu",
      "dinormalkan ulang: " + "; ".join(f"{x[0]} {f(wsum(v, x[3]))}" for x in ok) + ".", "",
      "## 3. Board kilang", "", "Syarat gugur: S01, waktu hitung model ≤ 10% periode hitung Δt (model berjalan real-time 1:1).", "",
      "| Board | S01 | " + " | ".join(b[0] for b in PCRIT) + " | Skor | Dasar |", "|---|---|" + "---|" * len(PCRIT) + "---|---|",
      "| Bobot | | " + " | ".join(f(x) for x in PW) + " | | |"]
for p in PLANT: o.append(f"| {p[0]} | {p[1]} | " + (" | ".join(str(s) for s in p[2]) + f" | {f(wsum(PW, p[2]))}" if p[2] else " | ".join("–" for _ in PW) + " | gugur") + f" | {p[3]} |")
o += ["", "Kriteria: " + "; ".join(f"{b[0]} {b[1]}" for b in PCRIT) + ". Angka B2, B3, B6: " + "; ".join(BRUBRIC.values()) + ".", "",
      "**Hasil: Jetson Orin Nano Super Developer Kit sebagai board kilang (M2), bersyarat sampai S01 diukur di PoC.**",
      "Raspberry Pi 3B dipakai hanya bila lulus S01. Daya Jetson (7–25 W [20]) masuk dalam S30 TA ≤ 30 W.", "",
      "## 4. Board pengendali", "", "| Board | " + " | ".join(b[0] for b in BCRIT) + " | Skor | Dasar |",
      "|---|" + "---|" * len(BCRIT) + "---|---|", "| Bobot | " + " | ".join(f(x) for x in BW) + " | | |"]
for p in CTRL: o.append(f"| {p[0]} | " + " | ".join(str(s) for s in p[1]) + f" | {f(wsum(BW, p[1]))} | {p[2]} |")
o += ["", "**Hasil: ESP32-DevKitC V4 WROOM-32D sebagai board pengendali (M3).**", "",
      "## 5. Konverter terhadap S07 dan S08 (kolom TA)", "", "| Pilihan | Datasheet | Hasil |", "|---|---|---|"]
o += [f"| {a_} | {b_} | {c_} |" for a_, b_, c_ in CONV]
o += ["", "Gain error DAC MCP4725 (±2% maks.) melewati batas S07 sebelum kalibrasi; MCP4728 gugur karena hanya bisa dibeli lewat impor; tiap saluran dikalibrasi 11 titik per sesi.",
      "Error sisa setelah kalibrasi adalah salah satu efek perangkat keras yang diukur alat uji.", "",
      "## 6. Jenis sinyal", "", "0–3,0 V di dalam sistem 3,3 V; 4–20 mA dicatat sebagai pengembangan kolom Ideal.", "",
      "## Referensi", "Lihat `hardware/spesifikasi.md`."]
open(os.path.join(root, 'pemilihan.md'), 'w', encoding='utf-8').write("\n".join(o) + "\n")
