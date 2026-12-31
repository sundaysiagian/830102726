# PoC: one closed T_LNG loop

Demo for the proposal seminar (4 Jan 2027): first row of the PoC plan on slide 19, without the analog chain.
Moves the thesis goal only indirectly: it checks the controller logic and link of the test bench (B300 M3, Lampiran K).

| File | What |
|---|---|
| `kendali/kendali.c` | controller core (PI, modes, frames). Compiled for the ESP32 and as a DLL for the laptop |
| `pengendali.py` | laptop stand-in for the ESP32: separate process, local TCP |
| `esp32/` | ESP-IDF 5.3 firmware, USB serial 460800. `-D UJI_QEMU=1` builds for QEMU (no GPIO input there), `-D UJI_MACET=1` hangs the task after 8 s to test the watchdog |
| `kilang.py`, `kilang_model.py` | plant side: `model/emulator` at Δt 50 ms, faults, 10 Hz log, operator page `web/` |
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
