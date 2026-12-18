import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from data import *
root = os.path.join(os.path.dirname(__file__), '..')
w = crit_weights()
f = lambda x: f"{x:.2f}".replace('.', ',')
o = ["# Pemilihan arsitektur dan papan (B300)", "",
 "Urutan keputusan mengikuti Pedoman 3.3.6 [4]: arsitektur dulu, komponen sesudahnya. Bobot kriteria tidak dipilih",
 "bebas: bobot = bagian baris spesifikasi (hardware/spesifikasi.md) yang dilayani kriteria itu. Tiga syarat gugur dicek",
 "lebih dulu; alternatif yang gagal tidak dinilai lanjut, tetapi skornya tetap ditampilkan agar terlihat apa yang hilang.", "",
 "## 1. Kriteria dan bobot", "", "| Kode | Kriteria | Spesifikasi yang dilayani | Bobot |", "|---|---|---|---|"]
for (c, n, ids), x in zip(CRIT, w): o.append(f"| {c} | {n} | {', '.join(ids)} | {f(x)} |")
o += ["", "Syarat gugur:", ""] + [f"- {g}: {t}" for g, t in GATES]
o += ["", "## 2. Alternatif arsitektur", "", "Skor 1 (buruk) sampai 5 (baik), dasar penilaian di kolom terakhir.", "",
      "| Alt. | Arsitektur | G1 | G2 | G3 | " + " | ".join(c[0] for c in CRIT) + " | Skor | Alasan |",
      "|---|---|---|---|---|" + "---|" * len(CRIT) + "---|---|"]
for a in ARCH:
    o.append(f"| {a[0]} | {a[1]} | " + " | ".join('lulus' if g else 'gagal' for g in a[2]) + " | " +
             " | ".join(str(s) for s in a[3]) + f" | {f(wsum(w, a[3]))} | {a[4]} |")
o += ["", "**Hasil: A3, dua papan dengan tautan analog nyata ditambah tautan digital (skor 4,21).** A4 (PLC) mendekati",
      "(4,00) tetapi gagal batas kas. A5 kehilangan satu-satunya hal yang tidak dapat ditiru perangkat lunak: galat konversi",
      "dan gangguan pada kabel analog. Kepekaan: bila bobot K1 dipotong setengah lalu dinormalkan ulang, A3 tetap teratas",
      "(A3 4,12; A4 3,88; A5 3,76).", "",
      "## 3. Papan kilang", "", "Syarat gugur: S42, model dinamik ≥ 10× waktu nyata pada langkah S04. Bobot B0–B6 [ASUMSI].", "",
      "| Papan | S42 | " + " | ".join(b[0] for b in PCRIT) + " | Skor | Catatan |", "|---|---|" + "---|" * len(PCRIT) + "---|---|",
      "| Bobot | | " + " | ".join(f(x) for x in PW) + " | | |"]
for p in PLANT: o.append(f"| {p[0]} | {p[1]} | " + " | ".join(str(s) for s in p[2]) + f" | {f(wsum(PW, p[2]))} | {p[3]} |")
o += ["", "Kriteria: " + "; ".join(f"{b[0]} {b[1]}" for b in PCRIT) + ".", "",
      "**Hasil: Jetson Orin Nano Super Developer Kit sebagai papan kilang (M2).** Papan kilang menjalankan model dinamik",
      "mendekati ideal (bukan tabel), sehingga kesetiaan model menjadi kriteria terberat dan S42 (≥ 10× waktu nyata) menjadi",
      "syarat gugur. Hanya Jetson yang diperkirakan lulus; angka ini dipastikan dengan mengukur model dinamik di papan.",
      "Raspberry Pi 3B menjadi alternatif hanya bila model dinamik memenuhi S42 di papan itu. Daya Jetson (7–25 W [20])",
      "masuk dalam S36 TA ≤ 30 W; S36 Ideal ≤ 20 W terpenuhi pada mode 15 W. Model papan Raspberry Pi kecil perlu dipastikan GOY.", "",
      "## 4. Papan pengendali", "", "| Papan | " + " | ".join(b[0] for b in BCRIT) + " | Skor | Catatan |",
      "|---|" + "---|" * len(BCRIT) + "---|---|"]
for p in CTRL: o.append(f"| {p[0]} | " + " | ".join(str(s) for s in p[1]) + f" | {f(wsum(BW, p[1]))} | {p[2]} |")
o += ["", "**Hasil: ESP32-DevKitC V4 WROOM-32D sebagai pengendali**, sama dengan B300-001. Satu inti menjalankan siklus kendali,",
      "inti lain menangani tampilan dan tautan.", "",
      "## 5. Konverter: ADC internal ESP32 tidak memenuhi S09", "",
      "| Pilihan | Angka lembar data | Terhadap S09 (≤ 0,5 % rentang) |", "|---|---|---|",
      "| ADC internal ESP32, 12 bit | galat total setelah kalibrasi ±60 mV pada 150–2.450 mV (≈ 2,6 % rentang); DNL ±7, INL ±12 LSB [17] | gagal |",
      "| ADC luar 16 bit, 4 masukan (ADS1115) | galat penguatan 0,01 % tipikal, 0,15 % maksimum; INL 1 LSB; ofset ±3 LSB [15] | lulus dengan cadangan |",
      "| DAC luar 12 bit, 4 keluaran (MCP4728) | galat penguatan ±1,25 % FSR maks, ofset 20 mV maks; INL ±13 LSB maks [16] | lulus hanya setelah kalibrasi 2 titik per saluran |",
      "| DAC internal ESP32, 8 bit, 2 keluaran | resolusi 1/256 = 0,39 % [17] | resolusi saja hampir menghabiskan S09 |", "",
      "Karena galat penguatan DAC melebihi S09, setiap saluran dikalibrasi 2 titik saat nyala: papan kilang mengirim 10 % dan 90 %",
      "rentang, pengendali membaca dengan ADC 16 bit, dan koefisien koreksi disimpan bersama konfigurasi. Inilah salah satu",
      "efek perangkat keras yang diukur alat uji: galat sisa setelah kalibrasi.", "",
      "## 6. Jenis sinyal", "", "Dasar: 0–3,0 V di dalam sistem 3,3 V. Batas atas 3,0 V memberi ruang +10 % untuk bias yang",
      "disuntikkan (S25) tanpa melewati batas masukan ADC (VDD + 0,3 V [15]). Sasaran tambahan: 4–20 mA, seperti pemancar lapangan.",
      "Keputusan ini perlu dikonfirmasi GOY.", "", "## Referensi", "Lihat `hardware/spesifikasi.md`."]
open(os.path.join(root, 'pemilihan.md'), 'w', encoding='utf-8').write("\n".join(o) + "\n")
