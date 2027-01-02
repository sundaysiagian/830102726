# PoC: one closed T_LNG loop

Demo for the proposal seminar (4 Jan 2027): first row of the PoC plan on slide 19, without the analog chain.
Moves the thesis goal only indirectly: it checks the controller logic and link of the test bench (B300 M3, Lampiran K).

| File | What |
|---|---|
| `kendali/kendali.c` | controller core (PI, modes, frames). Compiled for the ESP32 and as a DLL for the laptop |
| `pengendali.py` | laptop stand-in for the ESP32: separate process, local TCP |
| `esp32/` | ESP-IDF 5.3 firmware, USB serial 460800. `-D UJI_QEMU=1` builds for QEMU (no GPIO input there), `-D UJI_MACET=1` hangs the task after 8 s to test the watchdog |
| `kilang.py`, `kilang_model.py` | plant side: `model/emulator` at Δt 50 ms, faults, 10 Hz log, operator page `web/`, configuration files |
| `web/menu.js` | knob menu state machine, shared with the 3D bench |
| `konfigurasi/` | controller configuration files with a CRC-32 hash, made by `buat.py`; files sent from the page are saved as `impor-*.json` (not tracked) |
| `periksa.py` | one-minute check against a running demo |
| `bangun.py` | builds the offline Windows package |
| `uji/` | controller tests: `python3 bangun.py && python3 -m pytest poc/uji`; bench page: `NODE_PATH=$(npm root -g) node poc/uji/uji_bangku.js` |
| `panduan/panduan.html` | run sheet and Q&A (Bahasa Indonesia) |

Run: `python3 poc/kilang.py` and `python3 poc/pengendali.py`, then open http://127.0.0.1:8790.

Not proven here: analog error (S07, S08), model time on the Jetson (S01), UART over an hour (S12), the four superheat loops
(closed on the plant side) and c = Hy. The other 15 commands follow the v10 optimum between mode I and feed +5 %.

Robustness (checked on Linux and in QEMU, not on a real ESP32): a configuration with a valid hash but impossible values is refused,
data older than 200 ms stays old when the 32-bit clock wraps, random bytes never move u out of its limits, a hung controller
task resets the ESP32 within 1 s, and the plant reconnects after the USB link drops.

Findings for B400:
- Lampiran K rejects a frame whose sequence number jumps, so one corrupted frame costs two and trips BACKUP, while the reason
  for S12 assumes two consecutive losses.
- With a 100 ms frame period, one lost frame already puts the age at the 200 ms limit, with no room for jitter.
- Slide 17 triggers the controller scan on frame D1; slide 34 says M3 waits for its next tick. The PoC follows slide 17.

## Bangku virtual (`bangku/index.html`)

Satu halaman HTML: alat uji B300 di atas meja lab, dengan kabel, sakelar, tombol, dan multimeter yang bisa dioperasikan. Data dan algoritmanya tiruan (orde satu, kerugian J − J* karangan) dan tidak memakai `kilang_model.py` atau `kendali.c`. Kabel 1 m digambar di atas PCB M4; di rancangan B300 kabel itu keluar lewat konektor samping. Pull-up memakai usulan B400 (10 kΩ, 1 µF).

Halaman jalan tanpa internet (font disematkan). Pengujian `uji/uji_bangku.js`: panduan penuh di ukuran laptop, ponsel tegak, dan ponsel rebah, tarikan kabel yang terpotong, serta 300 rangkaian tindakan acak yang selalu bisa dipulihkan ke AUTO.

## Alat uji virtual 3D (`bangku3d/index.html`)

Meja lab 3D (three.js) yang menjalankan algoritma proyek di dalam halaman:

| Bagian | Asalnya |
|---|---|
| Kilang | port JavaScript dari `model/emulator`, beda terbesar 1,1e-4 K pada T_LNG terhadap versi Python |
| Pengendali | `kendali/kendali.c` dikompilasi ke WebAssembly, keluarannya sama byte demi byte dengan `libkendali.so` |
| SOC | c = Hy dari `model/v10/results/soc.json`, empat loop lambat 1 s |
| Rantai sinyal | DAC 12 bit, ADC 16 bit, bias, noise, dan kabel putus dihitung di `src/mesin.js` |

Yang disederhanakan: board, kabel, dan waktu boot hanya digambar; perintah SOC lewat link digital dan AO1 mengikuti loop T_LNG; FF-1 (AO2) tetap 0, jadi halaman ini tidak membuktikan klaim komposisi; "tanpa SOC" berarti perintah SOC ditahan di nilai awal, bukan jalur gas PoC; kerugian dihitung terhadap optimum tunak emulator sendiri; target rugi 0,1 % belum tercapai (`bangku3d/ALGORITMA.md`). Perubahan gangguan berupa step, waktunya dipercepat, dan pada air laut 7,5 dan 9 °C serta gas 103 % SOC sempat melewati batas ΔT 2 K beberapa menit sebelum pulih. Belum diuji di GPU ponsel fisik.

Rakit: `cd bangku3d && npm i --no-save esbuild three@0.187 && node rakit.mjs`. Uji: `node uji/uji-mesin.mjs`, `node uji/mesin-uji.mjs`, lalu `node rakit.mjs --uji` dan `node ../uji/uji_bangku3d.js`.

Lisensi: three.js (MIT); model CAD Adafruit CAD Parts (MIT); KiCad packages3D dan Espressif kicad-libraries (CC BY-SA 4.0, geometri disederhanakan); font Barlow dan VT323 (OFL 1.1). Jetson, multimeter, ponsel, dan panel dimodelkan sendiri dari ukuran umum, belum dari gambar pabrik.
