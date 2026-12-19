import os, sys, re
sys.path.insert(0, os.path.dirname(__file__))
from data import *
root = os.path.join(os.path.dirname(__file__), '..')
el = lambda s: ELEM_OVR.get(s[0], ELEM[s[1]])
o = ["# Rencana uji B500 dan pemisahan verifikasi–validasi", "",
 "Verifikasi menjawab \"apakah alat uji memenuhi spesifikasinya?\" dan dilakukan tim terhadap S01–S45.",
 "Validasi menjawab \"apakah alat uji memenuhi kebutuhan pengguna?\" dan dilakukan bersama pengguna. Keduanya dipisah [4, 7].", "",
 "## 1. Verifikasi (tim, di alat uji)", "",
 "Urutan: uji unit (modul) → uji integrasi (antarmuka AI/AO/D1–D4) → uji sistem (S01–S45) → uji ketahanan 8 jam [ASUMSI].",
 "Instrumen: penganalisis logika 24 MHz [24], multimeter 4½ digit (lab, [ASUMSI]), meter daya USB, timbangan, stopwatch, skrip hitung ulang.", "",
 "| ID | Besaran | Lulus bila (TA) | Prosedur | Alat | Jumlah ulangan |", "|---|---|---|---|---|---|"]
for s in SPECS: o.append(f"| {s[0]} | {s[2]} | {s[3]}; {s[7]} | {s[5]} | {s[6]} | {RUNS[s[0]]} |")
o += ["", "## 2. Validasi (pengguna)", "",
 "| Tingkat (Pedoman [4]) | Kegiatan | Status |", "|---|---|---|",
 "| Masalah | Pak Risvan menilai apakah masalah dan kebutuhan (alat uji untuk menguji struktur kendali sebelum ke DCS) sesuai dengan pekerjaannya | pertanyaan dikirim 18 Des. 2026; **menunggu konfirmasi** |",
 "| Pemangku kepentingan / ahli | Pak Risvan meninjau spesifikasi TA dan Ideal | direncanakan setelah jawaban di atas |",
 "| Prototipe | Pak Risvan memuat satu struktur SOC, menjalankan 3 skenario, dan menilai apakah laporan kerugian menjawab pertanyaannya | direncanakan B500 |",
 "| Lapangan | tidak dilakukan: alat uji tidak terhubung ke kilang (TRL ≈ 4) | di luar batas TA |", "",
 "Tidak ada jawaban pengguna yang ditulis sebelum diterima."]
open(os.path.join(root,'rencana-uji.md'),'w',encoding='utf-8').write("\n".join(o)+"\n")
t = ["# Ketertelusuran B100 → B200 → B300 → B500", "",
 "Rantai: masalah P → tujuan O → kebutuhan N → fungsi F (B100 rev 2 [1]) → spesifikasi (hardware/spesifikasi.md) →",
 "elemen desain (hardware/desain.md) → uji (hardware/rencana-uji.md). Batasan B100 (kas, tegangan rendah, tanpa data kilang)",
 "menurunkan spesifikasi fisik S30–S36.", "",
 "| P | O | N | F | Spesifikasi | Elemen desain | Uji B500 |", "|---|---|---|---|---|---|---|"]
for p, oo, nn, f in B100:
    k = nn.split()[0]
    ss = [s for s in SPECS if s[9].startswith(k)]
    for s in ss: t.append(f"| {p} | {oo} | {nn} | {f} | {s[0]} {s[2]} | {el(s)} | T-{s[0]} |")
for s in SPECS:
    if s[9].startswith("Batasan"): t.append(f"| batasan B100 | | | | {s[0]} {s[2]} | {el(s)} | T-{s[0]} |")
cnt = {b[2].split()[0]: sum(1 for s in SPECS if s[9].startswith(b[2].split()[0])) for b in B100}
t += ["", "Cek celah: " + ", ".join(f"{k} → {v} spesifikasi" for k, v in cnt.items()) +
      f"; batasan → {sum(1 for s in SPECS if s[9].startswith('Batasan'))}. Tidak ada kebutuhan tanpa spesifikasi, tidak ada spesifikasi tanpa asal."]
open(os.path.join(root,'traceability.md'),'w',encoding='utf-8').write("\n".join(t)+"\n")
print(cnt)
