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
| M4 Rantai sinyal | DAC 12 bit → buffer → panel → kabel 1 m → filter RC (10 kΩ, 1 µF, fc ≈ 16 Hz) → ADC 16 bit; RS-485 dua arah | PCB tim |
| M3 Board pengendali | siklus kendali (bagian 3) | ESP32-DevKitC V4 |
| M5 Panel gangguan | 4 sakelar putus analog, kenop bias + pemilih saluran (penjumlah op-amp), sakelar noise, valve macet, RS-485 putus | PCB tim |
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
- Periode hitung model Δt = 10 ms: sepersepuluh periode scan, sehingga model tidak menambah tunda yang berarti.
- ADC: 860 sampel/s [15] bergiliran di 4 saluran (≈ 4,7 ms per putaran). Pengendali merata-rata 5 putaran (≈ 23 ms)
  sebelum tiap scan; filter RC fc ≈ 16 Hz menahan alias. Tambahan tunda ≈ 12 + 10 ms, jauh di bawah θ.

## 6. Daftar sinyal

| Kode | Sinyal | Arah | Jenis | Rentang | Laju | Sumber |
|---|---|---|---|---|---|---|
| AI1 | Suhu LNG keluar penukar subcooling, T_LNG | kilang → pengendali | analog | −165 … −145 °C → 0–3,0 V | 10 Hz | batas −155 °C [9]; harga 242,1 USD/jam per K [9] |
| AI2 | Superheat suction SR | kilang → pengendali | analog | 0 … 30 K → 0–3,0 V | 10 Hz | batas ≥ 10 K; 27,9 USD/jam per K [9] |
| AI3 | Tekanan discharge PR | kilang → pengendali | analog | 15 … 30 bar → 0–3,0 V | 10 Hz | nominal 23,98 bar; 218,3 USD/jam per bar [9] |
| AI4 | Daya motor LR | kilang → pengendali | analog | 0 … 40 MW → 0–3,0 V | 10 Hz | 32,99 MWe, rating 32 [9] |
| AO1 | Perintah daya kompresor SR (MV loop T_LNG) | pengendali → kilang | analog | 0 … 100% → 0–3,0 V | 10 Hz | pasangan T_LNG ← W_SR1 [10] |
| AO2 | Perintah bukaan valve rasio FF-1 | pengendali → kilang | analog | 0 … 100% → 0–3,0 V | 1 Hz | FF-1 [9 ratios.json] |
| D1 | 27 pengukuran lain (SOC dan batas) | kilang → pengendali | RS-485, 460,8 kbaud | float32, ≤ 120 B per frame | 10 Hz | 17 + 14 = 31 sinyal [10] |
| D2 | 14 perintah lain (setpoint, FF-2, FF-3) | pengendali → kilang | RS-485 | float32, ≤ 68 B per frame | 10 Hz | ≈ 16 setpoint [10] |
| D3 | Konfigurasi (H, c_s, daerah, batas, PI, rasio, hash) | kilang → pengendali | RS-485 | ≤ 4 kB, sekali muat | sesuai perlu | [3] |
| D4 | Log pengendali (mode, daerah, peristiwa) | pengendali → kilang | RS-485 | 64 B per frame | 1 Hz | [10] |
| F1 | Sakelar gangguan (kabel putus ×4, noise, valve macet, RS-485 putus) | panel → kedua board | digital | biner 3,3 V | saat uji | [3] |
| F2 | Sakelar putar bias 5 posisi + pemilih saluran | panel → AI1–AI4 | analog | −5, −2,5, 0, +2,5, +5% rentang (±150 mV) | saat uji | S21 |

Ukuran frame D1: 27 × 4 B + 12 B (header, nomor urut, umur data, CRC-16) = 120 B, yaitu 2,6 ms pada 460,8 kbaud (10 bit per byte). D2: 68 B, 1,5 ms. Keduanya < 5% periode scan 100 ms.

## 7. Peta pin

| Board | Pin | Fungsi |
|---|---|---|
| Jetson | pin 3 / 5 (I2C bus 1) | DAC AI1 0x60, DAC AI2 0x61, ADC 4 kanal 0x48, OLED 0x3C |
| Jetson | pin 27 / 28 (I2C bus 0) | DAC AI3 0x60, DAC AI4 0x61 |
| Jetson | pin 8 / 10 (UART) | RS-485 DI / RO |
| Jetson | pin 12 | RS-485 DE/RE |
| Jetson | pin 29, 31, 33 | tombol menu, pilih, kembali |
| Jetson | pin 35, 37 | sakelar noise, sakelar valve macet |
| Jetson | pin 7, 40 | pin uji siklus model (TP1), LED status |
| ESP32 | GPIO21 / GPIO22 (I2C) | ADC 4 kanal 0x48, DAC AO1 0x60, DAC AO2 0x61, OLED 0x3C |
| ESP32 | GPIO17 / GPIO16 (UART2) | RS-485 DI / RO |
| ESP32 | GPIO4 | RS-485 DE/RE |
| ESP32 | GPIO32, GPIO33, GPIO27 | tombol mulai/berhenti, mode, konfirmasi |
| ESP32 | GPIO25, GPIO26, GPIO13 | LED AUTO, MANUAL, BACKUP/FAULT |
| ESP32 | GPIO18, GPIO19 | pin uji scan (TP2), pin uji perintah (TP3) |
| ESP32 | GPIO35 (masukan saja) | ADC siap (ALERT/RDY) |

Pin strapping ESP32 (GPIO0, 2, 5, 12, 15) tidak dipakai. Ketiga perangkat I2C di tiap board memakai alamat berbeda, sehingga satu bus cukup.

## 8. Anggaran daya

| Bagian | Tipikal (W) | Maksimum (W) | Sumber |
|---|---|---|---|
| Jetson Orin Nano Super Dev Kit (board kilang) (19 V) | 10,000 | 25,000 | mode 7–25 W [20]; tipikal [ASUMSI], diukur di PoC |
| ESP32-DevKitC, Wi-Fi mati, 240 MHz (5 V) | 0,300 | 0,500 | 30–68 mA [17] + regulator [ASUMSI] |
| ADC 4 kanal ×2 (3,3 V) | 0,001 | 0,002 | ≤ 300 µA [15] |
| DAC MCP4725 ×6 (3,3 V) | 0,004 | 0,008 | 6 × 210–400 µA [16] |
| OLED 0,96" ×2 (3,3 V) | 0,100 | 0,200 | [ASUMSI] |
| Transceiver RS-485 ×2 (3,3 V) | 0,050 | 0,200 | [ASUMSI] |
| Buffer op-amp dan panel gangguan (3,3 V) | 0,050 | 0,100 | [ASUMSI] |
| LED ×7 (termasuk LED daya) (3,3 V) | 0,120 | 0,230 | 7 × 10 mA × 3,3 V [ASUMSI] |
| **Total** | **10,6** | **26,2** | batas S30: TA ≤ 30 W, Ideal ≤ 20 W |

Catu: adaptor 19 V 45 W bawaan board kilang [29] dan adaptor 5 V 2 A untuk pengendali, keduanya di luar enclosure (S33). Maksimum 26,2 W memenuhi S30 TA ≤ 30 W; S30 Ideal ≤ 20 W hanya pada mode 15 W board kilang bila S01 tetap lulus.

## 9. Ukuran dan massa

| Bagian | Massa (g) |
|---|---|
| Jetson Orin Nano Super Dev Kit (dengan pendingin) | 250 |
| ESP32-DevKitC | 10 |
| 2 PCB rantai sinyal dan panel | 80 |
| Modul ADC, DAC, RS-485, OLED | 40 |
| Sakelar, tombol, LED, konektor | 130 |
| Enclosure ABS 250 × 190 × 80 mm dan panel depan | 500 |
| Kabel dan dudukan | 100 |
| **Total** | **1110** [ASUMSI, ditimbang di B400] |

Enclosure 250 × 190 × 80 mm [ASUMSI] memuat board kilang 100 × 79 × 21 mm [29]: memenuhi S31 TA. Massa ≈ 1,1 kg [ASUMSI]: memenuhi S32 TA dan Ideal. Gambar panel depan: `fig/kotak.png`.

## 10. Daftar bahan (BOM)

| Butir | Kategori | Jumlah | Harga satuan | Subtotal | Waktu tunggu | Sumber |
|---|---|---|---|---|---|---|
| ESP32-DevKitC V4 WROOM-32D (pengendali) | Elektronik | 1 | Rp0 | Rp0 | ada | milik tim; nilai ganti Rp81.500 [23] |
| Jetson Orin Nano Super Developer Kit (board kilang) | Elektronik | 1 | Rp0 | Rp0 | ada | milik tim; harga peluncuran US$249 [20] |
| Adaptor 19 V 45 W bawaan board kilang | Daya | 1 | Rp0 | Rp0 | ada | milik tim [29] |
| Modul ADC 16 bit 4 kanal ADS1115 | Elektronik | 2 | Rp25.000 | Rp50.000 | 2–3 hari | Tokopedia [T4] |
| Modul DAC 12 bit MCP4725 (4 kilang, 2 pengendali) | Elektronik | 6 | Rp21.000 | Rp126.000 | 2–3 hari | Tokopedia [T2] |
| Modul transceiver RS-485 3,3 V (MAX3485) | Elektronik | 2 | Rp74.990 | Rp149.980 | 2–3 hari | Tokopedia [T3] |
| OLED 0,96 inci I2C (SSD1306) | Elektronik | 2 | Rp35.000 | Rp70.000 | 2–3 hari | Tokopedia [T5] |
| Op-amp MCP6002/LMV358 (bukan LM358), R 1 kΩ, C 10 µF | Elektronik | 1 | Rp50.000 | Rp50.000 | 1 hari | Jaya Plaza [ASUMSI] |
| PCB rantai sinyal + panel gangguan, 2 × 100 cm² | Elektronik | 2 | Rp120.000 | Rp240.000 | 2 minggu | Rp1.200/cm² [22] |
| Sakelar, sakelar putar bias, tombol, LED | Mekanik | 1 | Rp120.000 | Rp120.000 | 2–3 hari | Tokopedia [T10]; Jaya Plaza [ASUMSI] |
| Sakelar daya, LED daya, polyfuse 5 V | Daya | 1 | Rp25.000 | Rp25.000 | 2–3 hari | Jaya Plaza [ASUMSI] |
| Konektor berkunci beda jenis (19 V, 5 V, analog, RS-485), kabel twisted pair | Mekanik | 1 | Rp55.000 | Rp55.000 | 2–3 hari | Tokopedia [T6] [T7] |
| Enclosure ABS ±250 × 190 × 80 mm, panel depan, dudukan | Mekanik | 1 | Rp250.000 | Rp250.000 | 1 minggu | Jaya Plaza [ASUMSI] |
| Adaptor 5 V 2 A untuk pengendali dan kabel USB | Daya | 1 | Rp60.000 | Rp60.000 | 2–3 hari | Tokopedia [T11] [ASUMSI] |
| Kartu microSD 32 GB | Elektronik | 1 | Rp88.000 | Rp88.000 | 2–3 hari | Tokopedia [T8] |
| Logic analyzer 24 MHz 8 kanal (pinjam lab) | Alat uji | 1 | Rp0 | Rp0 | ada | pinjam lab [24]; Tokopedia [T9] |
| ESP32-DevKitC cadangan (dibeli bila board rusak) | Cadangan | 1 | Rp0 | Rp0 | 1 hari | Tokopedia Rp115.000 [T1] |

Subtotal Rp1.283.980; dana kontingensi 10% Rp128.500; total anggaran tunai Rp1.412.480 (batas Rp1.500.000).
| **Total anggaran tunai** | | | **Rp1.283.980** | batas Rp1.500.000, sisa Rp216.020 |

Harga bertanda [ASUMSI] adalah perkiraan harga toko online dan dipastikan sebelum membeli.

### Tempat membeli (dicek 19 Des. 2026)

| Kode | Komponen | Toko | Link |
|---|---|---|---|
| T1 | ESP32-DevKitC V4 (cadangan) | CNC Store Bandung | https://www.tokopedia.com/cncstorebandung/esp32-esp-32-devkitc-v4-wroom-32d-wifi-bluetooth-plus-kabel-micro-usb |
| T2 | DAC MCP4725 12 bit | Akhishop Electronics | https://www.tokopedia.com/akhishop/mcp4725-i2c-dac-breakout-module |
| T3 | RS-485 MAX3485 3,3 V | 23shoppingcentre | https://www.tokopedia.com/23shoppingcentre/max3485-3-3v-5v-rs485-to-ttl-module-converter-serial-uart-arduino-rpi |
| T4 | ADC ADS1115 16 bit | Jogjarobotika | https://www.tokopedia.com/jogjarobotika/ads1115-module-i2c-16-bit-adc-4-channel-adc-analog-to-digital-module-1730825830861145181 |
| T5 | OLED 0,96 inci SSD1306 | Beetrona | https://www.tokopedia.com/beetrona/module-display-oled-128x64-lcd-12c-0-96-inch-arduino-putih |
| T6 | Konektor GX16 | DW-Store Online | https://www.tokopedia.com/dw-store/socket-jack-plug-konektor-aviation-cb-gx16-gx-16-2p-3p-4p-5p-6p-7p-8p-male-2p |
| T7 | Soket DC barrel panel 5,5 × 2,1 | ichibot | https://www.tokopedia.com/ichibot/socket-power-dc-dengan-baut-untuk-box-dc-022-dc-5-5-x-2-1mm |
| T8 | microSD 32 GB | Jayjayshop | https://www.tokopedia.com/jay-jays/sandisk-ultra-microsdhc-xc-card-uhs-i-class-10-a1-120mb-s-sdsqua4-32gb |
| T9 | Logic analyzer 24 MHz 8 kanal | Akhishop Electronics | https://www.tokopedia.com/akhishop/usb-logic-analyze-24m-8ch |
| T10 | Sakelar toggle | arduino-robot | https://www.tokopedia.com/arduino-robot/saklar-toggle-rocker-on-off-lampu-dot-led-12v |
| T11 | Adaptor 5 V 2 A | kedaicomp | https://www.tokopedia.com/kedaicomp/adaptor-5v-2a-adapter-power-supply-5-volt-2amper-adaptor-dc-5v-2a |
| – | Op-amp MCP6002/LMV358, sakelar putar, tombol, LED, polyfuse, standoff M3, enclosure ABS | Jaya Plaza | Jaya Plaza |
| – | PCB dua lapis | JLCPCB (dikirim ke Indonesia) | https://jlcpcb.com |

## 11. Enclosure dan panel depan (`fig/kotak.png`)

- Kiri (sisi kilang): OLED kilang, tombol menu/pilih/kembali, panel gangguan (4 sakelar putus, kenop bias dan pemilih
  saluran, sakelar noise, valve macet, RS-485 putus).
- Kanan (sisi pengendali): OLED pengendali, tombol start/stop, mode, konfirmasi, LED AUTO/MANUAL/BACKUP.
- Belakang: masukan 5 V USB-C, sakelar daya, test point TP1–TP4 (siklus model, scan, perintah, AI1), celah kartu memori.
- Label tetap di enclosure: "Konsep, bukan data kilang. Tidak untuk keputusan operasi."

## 12. HSE, ekonomi, kemudahan produksi

- **Keselamatan**: di dalam enclosure hanya 19 V, 5 V, dan 3,3 V DC (semua tegangan ekstra-rendah, SELV [27]); adaptor bersertifikat di luar; tanpa baterai pada versi TA;
  tepi pelat dibulatkan; sekring 3 A pada masukan [ASUMSI].
- **Lingkungan**: memakai ulang board milik tim; modul RoHS [ASUMSI]; tanpa bahan kimia atau tekanan.
- **Penggunaan**: selalu offline dan berlabel konsep; operator tidak memakainya sendirian atau untuk keputusan kilang [3] §15.
- **Panas**: board kilang hingga 25 W [20] dengan kipas bawaan; enclosure diberi lubang udara di depan kipas [ASUMSI].
- **Ekonomi**: anggaran tunai Rp1.412.480 (batas Rp1,5 juta); board milik tim Rp0. Biaya pengembangan termasuk tenaga kerja di B100:
  Rp37,41 juta [1].
- **Kemudahan produksi**: modul siap pakai di soket header; 2 PCB dua lapis; konektor berkunci; satu templat bor panel;
  uji mandiri saat nyala (kalibrasi DAC → ADC); file konfigurasi dan model di kartu memori; perakitan ulang dari BOM dan file.
