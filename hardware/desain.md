# Desain test bench SOC (B300)

Turunan dari `hardware/spesifikasi.md` (S01–S45) dan `hardware/pemilihan.md` (arsitektur A3, Jetson Orin Nano Super + ESP32).
Gambar di `hardware/fig/` diekspor dari salindia draf 8 (`submissions/b200-b300-draf-08.pptx`).

## 1. Diagram tingkat 0 (netral solusi)

Satu kotak, "test bench SOC" (`fig/level0.png`).

| Masukan | Isi | Cara masuk |
|---|---|---|
| Konfigurasi SOC | matriks H, setpoint, aturan daerah dan selektor, target rasio FF-1/2/3, setelan PI | berkas |
| Data model kilang | model dinamik System 25 mendekati ideal, diturunkan dari v10 | berkas, jarang berubah |
| Skenario gangguan | suhu air laut, laju gas masuk, komposisi gas masuk | menu di perangkat atau daftar di berkas |
| Injeksi gangguan sinyal | bias, derau tambahan, putus, katup macet | sakelar dan kenop, saat uji berjalan |
| Perintah pengguna | mulai, berhenti, mode | tombol |
| Daya | DC, ≤ 30 W | adaptor papan kilang + 5 V |

| Keluaran | Isi | Tempat |
|---|---|---|
| Laporan kerugian | USD/jam terhadap optimum | ringkasan di layar, berkas lengkap |
| Log CV/MV | untuk lewatan dan waktu tunak | berkas, tren di ponsel |
| Peristiwa batas | batas tersentuh, pindah daerah | peringatan di layar dan log |
| Galat sinyal terukur | derau, resolusi, tunda per sinyal | laporan |
| Status | berjalan, gangguan, mode | layar dan lampu |

## 2. Diagram tingkat 1 (`fig/level1.png`)

| Modul | Isi | Perangkat |
|---|---|---|
| M2 Papan kilang | model dinamik mendekati ideal (`model/emulator`, langkah tetap: y = step(u, d, gangguan)), tunaknya sama dengan v10 dan responsnya dengan dynamics.json; dipacu 1:1 waktu nyata, waktu hitung ≤ 10 % langkah (S04); loop dasar tekanan pc1–pc3; skenario; injeksi derau dan katup macet; hitung kerugian; berkas dan halaman ponsel; kalibrasi saluran | Jetson Orin Nano Super Developer Kit |
| M4 Rantai sinyal | DAC 12 bit → penyangga → panel → kabel 1 m → filter RC (10 kΩ, 1 µF, fc ≈ 16 Hz) → ADC 16 bit; RS-485 dua arah | PCB tim |
| M3 Papan pengendali | siklus kendali (bagian 3) | ESP32-DevKitC V4 |
| M5 Panel gangguan | 4 sakelar putus analog, kenop bias + pemilih saluran (penjumlah op-amp), sakelar derau, katup macet, putus RS-485 | PCB tim |
| M6 Daya | adaptor 19 V 45 W bawaan papan kilang + adaptor 5 V untuk pengendali, keduanya di luar kotak | — |

Data pada panah (laju dan satuan): AI1–AI4 0–3,0 V, 10 Hz; AO1–AO2 0–3,0 V; D1 120 B, 10 Hz; D2 68 B, 10 Hz; D3 ≤ 4 kB sekali muat;
D4 64 B, 1 Hz; daya 19 V ≤ 25 W ke papan kilang dan 5 V ≤ 1,3 W ke sisi pengendali.

Pembagian loop: loop tekanan pc1–pc3 (τ 0,92–1,19 s [9]) dijalankan papan kilang sebagai bagian lapangan, seperti
pengendali lokal. Pengendali menjalankan 5 loop suhu (superheat sh1–sh4 dan T_LNG), lapisan SOC, selektor, dan
kendali rasio FF-1/2/3.

## 3. Dekomposisi fungsi pengendali (`fig/dekomposisi.png`)

| Fungsi | Isi | Periode |
|---|---|---|
| M3.1 Tautan dan validasi | CRC, nomor urut, umur data > 200 ms, rentang; kalibrasi 2 titik saat nyala | 100 ms |
| M3.2 c = Hy | kombinasi 17 pengukuran; H per daerah (R1: 4 CV, R2: 3 CV) [9] | 1 s |
| M3.3 PI dengan selektor | 5 loop cepat; selektor min/maks untuk batas dan pembatas kapasitas | 100 ms |
| M3.4 Pembatas dan back-off | batas mutlak; laju setpoint ≤ 1 % rentang/s; jarak aman per batas | 100 ms |
| M3.5 Pengelola mode | INIT, MANUAL, AUTO, BACKUP, FAULT | peristiwa |
| M3.6 Log | peristiwa dan ringkasan 1 Hz ke papan kilang | 1 s |
| M3.7 Kendali rasio FF-1/2/3 | PI rasio pada aliran pengisi; target dari konfigurasi | 1 s |

## 4. Diagram keadaan (`fig/keadaan.png`)

| Dari | Ke | Syarat |
|---|---|---|
| INIT | MANUAL | konfigurasi sah (hash cocok) dan kalibrasi lulus |
| MANUAL | AUTO | tombol mode dan data sah |
| AUTO | MANUAL | tombol mode (tanpa lonjakan: PI melacak keluaran) [26] |
| AUTO | BACKUP | data tidak sah: umur > 200 ms, CRC salah, di luar rentang |
| BACKUP | MANUAL | data sah lagi ≥ 2 s dan dikonfirmasi pengguna |
| semua | FAULT | hash berubah, kalibrasi gagal, watchdog |
| FAULT | INIT | reset |

Di BACKUP pengendali menahan perintah sah terakhir (B100 Tabel 8 [1]).

## 5. Waktu cuplik dan alasannya

- Loop cepat 100 ms: tunda terkecil loop yang ditutup pengendali θ = 0,28 s (sh3) [9]. Dengan SIMC τc = θ [14],
  pencuplikan menambah tunda ≈ Ts/2 = 50 ms, yaitu 18 % θ. Ts 50 ms (Ideal) menurunkannya ke 9 %.
- Lapisan SOC dan rasio 1 s: τc lapisan atas ≥ 10 s, Ts = τc/10 [10].
- Langkah model 10 ms: sepersepuluh periode pindai, sehingga model tidak menambah tunda yang berarti.
- ADC: 860 sampel/s [15] bergiliran di 4 saluran (≈ 4,7 ms per putaran). Pengendali merata-rata 5 putaran (≈ 23 ms)
  sebelum tiap pindai; filter RC fc ≈ 16 Hz menahan alias. Tambahan tunda ≈ 12 + 10 ms, jauh di bawah θ.

## 6. Daftar sinyal

| Kode | Sinyal | Arah | Jenis | Rentang | Laju | Sumber |
|---|---|---|---|---|---|---|
| AI1 | Suhu LNG keluar penukar subcooling, T_LNG | kilang → pengendali | analog | −165 … −145 °C → 0–3,0 V | 10 Hz | batas −155 °C [9]; harga 242,1 USD/jam per K [9] |
| AI2 | Superheat isap SR | kilang → pengendali | analog | 0 … 30 K → 0–3,0 V | 10 Hz | batas ≥ 10 K; 27,9 USD/jam per K [9] |
| AI3 | Tekanan buang PR | kilang → pengendali | analog | 15 … 30 bar → 0–3,0 V | 10 Hz | nominal 23,98 bar; 218,3 USD/jam per bar [9] |
| AI4 | Daya motor LR | kilang → pengendali | analog | 0 … 40 MW → 0–3,0 V | 10 Hz | 32,99 MWe, rating 32 [9] |
| AO1 | Perintah daya kompresor SR (MV loop T_LNG) | pengendali → kilang | analog | 0 … 100 % → 0–3,0 V | 10 Hz | pasangan T_LNG ← W_SR1 [10] |
| AO2 | Perintah bukaan katup rasio FF-1 | pengendali → kilang | analog | 0 … 100 % → 0–3,0 V | 1 Hz | FF-1 [9 ratios.json] |
| D1 | 27 pengukuran lain (SOC dan batas) | kilang → pengendali | RS-485, 460,8 kbaud | float32, ≤ 120 B per bingkai | 10 Hz | 17 + 14 = 31 sinyal [10] |
| D2 | 14 perintah lain (setpoint, FF-2, FF-3) | pengendali → kilang | RS-485 | float32, ≤ 68 B per bingkai | 10 Hz | ≈ 16 setpoint [10] |
| D3 | Konfigurasi (H, c_s, daerah, batas, PI, rasio, hash) | kilang → pengendali | RS-485 | ≤ 4 kB, sekali muat | sesuai perlu | [3] |
| D4 | Log pengendali (mode, daerah, peristiwa) | pengendali → kilang | RS-485 | 64 B per bingkai | 1 Hz | [10] |
| F1 | Sakelar gangguan (putus ×4, derau, katup macet, putus RS-485) | panel → kedua papan | digital | biner 3,3 V | saat uji | [3] |
| F2 | Sakelar putar bias 5 posisi + pemilih saluran | panel → AI1–AI4 | analog | −5, −2,5, 0, +2,5, +5 % rentang (±150 mV) | saat uji | S27 |

Ukuran bingkai D1: 27 × 4 B + 12 B (kepala, nomor urut, umur data, CRC-16) = 120 B, yaitu 2,6 ms pada 460,8 kbaud (10 bit per bait). D2: 68 B, 1,5 ms. Keduanya < 5 % periode pindai 100 ms.

## 7. Peta pin

| Papan | Pin | Fungsi |
|---|---|---|
| Jetson | pin 3 / 5 (I2C) | DAC 4 kanal 0x60, ADC 4 kanal 0x48, OLED 0x3C |
| Jetson | pin 8 / 10 (UART) | RS-485 DI / RO |
| Jetson | pin 12 | RS-485 DE/RE |
| Jetson | pin 29, 31, 33 | tombol menu, pilih, kembali |
| Jetson | pin 35, 37 | sakelar derau, sakelar katup macet |
| Jetson | pin 7, 40 | pin uji langkah model (TP1), LED status |
| ESP32 | GPIO21 / GPIO22 (I2C) | ADC 4 kanal 0x48, DAC 4 kanal 0x60, OLED 0x3C |
| ESP32 | GPIO17 / GPIO16 (UART2) | RS-485 DI / RO |
| ESP32 | GPIO4 | RS-485 DE/RE |
| ESP32 | GPIO32, GPIO33, GPIO27 | tombol mulai/berhenti, mode, konfirmasi |
| ESP32 | GPIO25, GPIO26, GPIO13 | LED AUTO, MANUAL, BACKUP/FAULT |
| ESP32 | GPIO18, GPIO19 | pin uji pindai (TP2), pin uji perintah (TP3) |
| ESP32 | GPIO35 (masukan saja) | ADC siap (ALERT/RDY) |

Pin strapping ESP32 (GPIO0, 2, 5, 12, 15) tidak dipakai. Ketiga perangkat I2C di tiap papan memakai alamat berbeda, sehingga satu bus cukup.

## 8. Anggaran daya

| Bagian | Tipikal (W) | Maksimum (W) | Sumber |
|---|---|---|---|
| Jetson Orin Nano Super Dev Kit (papan kilang) (19 V) | 10,000 | 25,000 | mode 7–25 W [20]; tipikal [ASUMSI], diukur di PoC |
| ESP32-DevKitC, Wi-Fi mati, 240 MHz (5 V) | 0,300 | 0,500 | 30–68 mA [17] + regulator [ASUMSI] |
| ADC 4 kanal ×2 (3,3 V) | 0,001 | 0,002 | ≤ 300 µA [15] |
| DAC 4 kanal ×2 (3,3 V) | 0,008 | 0,014 | 800–1.400 µA [16] |
| OLED 0,96" ×2 (3,3 V) | 0,100 | 0,200 | [ASUMSI] |
| Transceiver RS-485 ×2 (3,3 V) | 0,050 | 0,200 | [ASUMSI] |
| Penyangga dan panel gangguan (3,3 V) | 0,050 | 0,100 | [ASUMSI] |
| LED ×7 (termasuk LED daya) (3,3 V) | 0,120 | 0,230 | 7 × 10 mA × 3,3 V [ASUMSI] |
| **Total** | **10,6** | **26,2** | batas S36: TA ≤ 15 W, Ideal ≤ 10 W |

Catu: adaptor 19 V 45 W bawaan papan kilang [29] dan adaptor 5 V 2 A untuk pengendali, keduanya di luar kotak (S42). Maksimum 26,2 W memenuhi S39 TA ≤ 30 W; S39 Ideal ≤ 20 W hanya pada mode 15 W papan kilang bila S04 tetap lulus.

## 9. Ukuran dan massa

| Bagian | Massa (g) |
|---|---|
| Jetson Orin Nano Super Dev Kit (dengan pendingin) | 250 |
| ESP32-DevKitC | 10 |
| 2 PCB rantai sinyal dan panel | 80 |
| Modul ADC, DAC, RS-485, OLED | 40 |
| Sakelar, tombol, LED, konektor | 130 |
| Kotak ABS 250 × 190 × 80 mm dan pelat depan | 500 |
| Kabel dan dudukan | 100 |
| **Total** | **1110** [ASUMSI, ditimbang di B400] |

Kotak 250 × 190 × 80 mm [ASUMSI] memuat papan kilang 100 × 79 × 21 mm [29]: memenuhi S37 TA dan Ideal. Massa ≈ 1,1 kg [ASUMSI]: memenuhi S38 TA dan Ideal. Gambar pelat depan: `fig/kotak.png`.

## 10. Daftar bahan (BOM)

| Butir | Kategori | Jumlah | Harga satuan | Subtotal | Waktu tunggu | Sumber |
|---|---|---|---|---|---|---|
| ESP32-DevKitC V4 WROOM-32D (pengendali) | Elektronik | 1 | Rp0 | Rp0 | ada | milik tim; nilai ganti Rp81.500 [23] |
| Jetson Orin Nano Super Developer Kit (papan kilang) | Elektronik | 1 | Rp0 | Rp0 | ada | milik tim; harga peluncuran US$249 [20] |
| Adaptor 19 V 45 W bawaan papan kilang | Daya | 1 | Rp0 | Rp0 | ada | milik tim [29] |
| Modul ADC 16 bit 4 kanal ADS1115 | Elektronik | 2 | Rp35.000 | Rp70.000 | 2–3 hari | estimasi toko daring [ASUMSI] |
| Modul DAC 12 bit 4 kanal MCP4728 | Elektronik | 2 | Rp65.000 | Rp130.000 | 2–3 hari | estimasi toko daring [ASUMSI] |
| Modul transceiver RS-485 3,3 V (MAX3485) | Elektronik | 2 | Rp15.000 | Rp30.000 | 2–3 hari | [ASUMSI] |
| OLED 0,96 inci I2C (SSD1306) | Elektronik | 2 | Rp30.000 | Rp60.000 | 2–3 hari | [ASUMSI] |
| Op-amp rail-to-rail MCP6002 (atau setara), resistor 1 kΩ, kapasitor 10 µF | Elektronik | 1 | Rp50.000 | Rp50.000 | 2–3 hari | [ASUMSI] |
| PCB rantai sinyal + panel gangguan, 2 × 100 cm² | Elektronik | 2 | Rp120.000 | Rp240.000 | 2 minggu [ASUMSI] | Rp1.200/cm² [22] |
| Sakelar, sakelar putar bias, tombol, LED | Mekanik | 1 | Rp120.000 | Rp120.000 | 2–3 hari | [ASUMSI] |
| Sakelar daya, LED daya, polyfuse 5 V | Daya | 1 | Rp25.000 | Rp25.000 | 2–3 hari | [ASUMSI] |
| Konektor berkunci beda jenis (19 V, 5 V, analog, RS-485), kabel terpilin | Mekanik | 1 | Rp55.000 | Rp55.000 | 2–3 hari | [ASUMSI] |
| Kotak ABS, pelat depan, dudukan, kabel | Mekanik | 1 | Rp250.000 | Rp250.000 | 1 minggu | [ASUMSI] |
| Adaptor 5 V 2 A untuk pengendali dan kabel USB | Daya | 1 | Rp60.000 | Rp60.000 | 2–3 hari | [ASUMSI] |
| Kartu microSD 32 GB | Elektronik | 1 | Rp60.000 | Rp60.000 | 2–3 hari | [ASUMSI] |
| Penganalisis logika 24 MHz 8 kanal | Alat uji | 1 | Rp90.000 | Rp90.000 | 2–3 hari | [24], harga [ASUMSI] |
| ESP32-DevKitC cadangan | Cadangan | 1 | Rp81.500 | Rp81.500 | 2–3 hari | Rp81.500 [23] |

Subtotal Rp1.321.500; dana tak terduga 10 % Rp132.000; total kas Rp1.453.500 (batas Rp1.500.000).
| **Total kas** | | | **Rp1.321.500** | batas Rp1.500.000, sisa Rp178.500 |

Harga bertanda [ASUMSI] adalah perkiraan pasar daring dan dipastikan sebelum membeli.

## 11. Kotak dan pelat depan (`fig/kotak.png`)

- Kiri (sisi kilang): OLED kilang, tombol menu/pilih/kembali, panel gangguan (4 sakelar putus, kenop bias dan pemilih
  saluran, sakelar derau, katup macet, putus RS-485).
- Kanan (sisi pengendali): OLED pengendali, tombol start/stop, mode, konfirmasi, LED AUTO/MANUAL/BACKUP.
- Belakang: masukan 5 V USB-C, sakelar daya, titik uji TP1–TP4 (langkah model, pindai, perintah, AI1), celah kartu memori.
- Label tetap di kotak: "Konsep, bukan data kilang. Tidak untuk keputusan operasi."

## 12. HSE, ekonomi, kemudahan produksi

- **Keselamatan**: di dalam kotak hanya 19 V, 5 V, dan 3,3 V DC (semua tegangan ekstra-rendah, SELV [27]); adaptor bersertifikat di luar; tanpa baterai pada versi TA;
  tepi pelat dibulatkan; sekring 3 A pada masukan [ASUMSI].
- **Lingkungan**: memakai ulang papan milik tim; modul RoHS [ASUMSI]; tanpa bahan kimia atau tekanan.
- **Penggunaan**: selalu luring dan berlabel konsep; operator tidak memakainya sendirian atau untuk keputusan kilang [3] §15.
- **Panas**: papan kilang hingga 25 W [20] dengan kipas bawaan; kotak diberi lubang udara di depan kipas [ASUMSI].
- **Ekonomi**: kas Rp1.361.500 (batas Rp1,5 juta); papan milik tim Rp0. Biaya pengembangan termasuk tenaga kerja di B100:
  Rp37,41 juta [1].
- **Kemudahan produksi**: modul siap pakai di soket header; 2 PCB dua lapis; konektor berkunci; satu templat bor pelat;
  uji mandiri saat nyala (kalibrasi DAC → ADC); berkas konfigurasi dan model di kartu memori; perakitan ulang dari BOM dan berkas.
