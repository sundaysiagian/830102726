# Desain test bench SOC (B300)

Turunan dari `hardware/spesifikasi.md` (S01–S45) dan `hardware/pemilihan.md` (arsitektur A3, Jetson Orin Nano Super + ESP32).
Gambar di `hardware/fig/` diekspor dari slide draf 8 (`submissions/b200-b300-draf-08.pptx`).

## 1. Diagram tingkat 0 (netral solusi)

Satu blok, "test bench SOC" (`fig/level0.png`).

| Masukan | Isi | Cara masuk |
|---|---|---|
| Konfigurasi SOC | matriks H, setpoint, aturan daerah dan selektor, target rasio FF-1/2/3, setelan PI | file |
| Data model kilang | model dinamik System 25 mendekati ideal, diturunkan dari v10 | file, jarang berubah |
| Skenario gangguan | suhu air laut, laju gas masuk, komposisi gas masuk | menu di perangkat atau daftar di file |
| Injeksi gangguan sinyal | bias, noise tambahan, kabel putus, valve macet | sakelar dan kenop, saat uji berjalan |
| Perintah pengguna | mulai, berhenti, mode | tombol |
| Daya | DC, ≤ 30 W | adaptor board kilang + 5 V |

| Keluaran | Isi | Tempat |
|---|---|---|
| Laporan kerugian | USD/jam terhadap optimum | ringkasan di layar, file lengkap |
| Log CV/MV | untuk overshoot dan settling time | file, tren di ponsel |
| Peristiwa batas | batas tersentuh, pindah daerah | peringatan di layar dan log |
| Error sinyal terukur | noise, resolusi, tunda per sinyal | laporan |
| Status | berjalan, gangguan, mode | layar dan lampu |

## 2. Diagram tingkat 1 (`fig/level1.png`)

| Modul | Isi | Perangkat |
|---|---|---|
| M2 Board kilang | model dinamik mendekati ideal (`model/emulator`, Δt tetap: y = step(u, d, gangguan)); steady state-nya sama dengan v10 dan responsnya sama dengan dynamics.json; berjalan real-time 1:1, waktu hitung ≤ 10% Δt (S01); loop dasar tekanan pc1–pc3; skenario; injeksi noise dan valve macet; hitung kerugian; file dan dashboard web di ponsel; kalibrasi saluran | Jetson Orin Nano Super Developer Kit |
| M4 Rantai sinyal | DAC 12 bit → buffer → panel → kabel 1 m → filter RC (1 kΩ, 10 µF, fc ≈ 16 Hz) → ADC 16 bit; link UART 3,3 V dua arah | PCB tim |
| M3 Board pengendali | siklus kendali (bagian 3) | ESP32-DevKitC V4 |
| M5 Panel gangguan | 4 sakelar putus analog, sakelar putar bias 5 posisi + pemilih saluran (penjumlah op-amp), sakelar noise, valve macet, UART putus | PCB tim |
| M6 Daya | adaptor 19 V 45 W bawaan board kilang + adaptor 5 V untuk pengendali, keduanya di luar enclosure | — |

Data pada panah (laju dan satuan): AI1–AI4 0–3,0 V, 10 Hz; AO1–AO2 0–3,0 V; D1 120 B, 10 Hz; D2 68 B, 10 Hz; D3 ≤ 4 kB sekali muat;
D4 64 B, 1 Hz; daya 19 V ≤ 25 W ke board kilang dan 5 V ≤ 1,3 W ke sisi pengendali.

Pembagian loop: loop tekanan pc1–pc3 (τ 0,92–1,19 s [9]) dijalankan board kilang sebagai bagian field, seperti
pengendali lokal. Pengendali menjalankan 5 loop suhu (superheat sh1–sh4 dan T_LNG), lapisan SOC, selektor, dan
kendali rasio FF-1/2/3.

## 3. Dekomposisi fungsi pengendali (`fig/dekomposisi.png`)

| Fungsi | Isi | Periode |
|---|---|---|
| M3.1 Link dan validasi | CRC, nomor urut, umur data > 200 ms, rentang; kalibrasi 2 titik saat nyala | 100 ms |
| M3.2 c = Hy | kombinasi 17 pengukuran; H per daerah (R1: 4 CV, R2: 3 CV) [9] | 1 s |
| M3.3 PI dengan selektor | 5 loop cepat; selektor min/maks untuk batas dan pembatas kapasitas | 100 ms |
| M3.4 Pembatas dan back-off | batas mutlak; laju setpoint ≤ 1% rentang/s; jarak aman per batas | 100 ms |
| M3.5 Pengelola mode | INIT, MANUAL, AUTO, BACKUP, FAULT | peristiwa |
| M3.6 Log | peristiwa dan ringkasan 1 Hz ke board kilang | 1 s |
| M3.7 Kendali rasio FF-1/2/3 | PI rasio pada aliran pengisi; target dari konfigurasi | 1 s |

## 4. Diagram keadaan (`fig/keadaan.png`)

| Dari | Ke | Syarat |
|---|---|---|
| INIT | MANUAL | konfigurasi valid (hash cocok) dan kalibrasi lulus |
| MANUAL | AUTO | tombol mode dan data valid |
| AUTO | MANUAL | tombol mode (tanpa bump: PI mengikuti keluaran) [26] |
| AUTO | BACKUP | data tidak valid: umur > 200 ms, CRC salah, di luar rentang |
| BACKUP | MANUAL | data valid lagi ≥ 2 s dan dikonfirmasi pengguna |
| semua | FAULT | hash berubah, kalibrasi gagal, watchdog |
| FAULT | INIT | reset |

Di BACKUP pengendali menahan perintah valid terakhir (B100 Tabel 8 [1]).

## 5. Waktu sampling dan alasannya

- Loop cepat 100 ms: tunda terkecil loop yang ditutup pengendali θ = 0,28 s (sh3) [9]. Dengan SIMC τc = θ [14],
  sampling menambah tunda ≈ Ts/2 = 50 ms, yaitu 18% θ. Ts 50 ms (Ideal) menurunkannya ke 9%.
- Lapisan SOC dan rasio 1 s: τc lapisan atas ≥ 10 s, Ts = τc/10 [10].
- Periode hitung model Δt = 50 ms: separuh periode scan dan ≤ θ terkecil/5 (S39). Model menambah tunda rata-rata Δt/2 = 25 ms.
- ADC: 250 sampel/s [15] bergiliran di 4 saluran (62,5 sampel/s per saluran). Pengendali merata-rata 6 sampel (≈ 96 ms)
  sebelum tiap scan; filter RC fc ≈ 16 Hz menahan alias.
- Tunda jalur ukur total ≈ RC 10 + rata-rata 48 + model Δt/2 25 + scan Ts/2 50 ≈ 133 ms, yaitu ≈ 47% θ terkecil (0,28 s).
  Angka ini tidak kecil: PI disetel dengan SIMC memakai θ_eff = θ + 0,13 s. Latensi S05 (frame valid → perintah, ≈ 11 ms)
  hanya satu bagian dari tunda itu.
