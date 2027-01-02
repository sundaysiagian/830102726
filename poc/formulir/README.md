# Formulir konfigurasi alat uji

Formulir offline yang memeriksa isian dan membuat file `.json` untuk alat uji. Tambahan setelah B300 dikumpulkan.

- `Formulir-Konfigurasi.html`: satu halaman mandiri. `formulir.mjs`: modul `buatFormulir()` untuk alat uji virtual. Keduanya dibuat oleh `python3 poc/formulir/bangun.py` dari `formulir.js`, `formulir.css`, dan `formulir.isi.html`.
- `ekspor_h_cs.py`: mengambil H dan cs dari hasil model v10. Contoh keluarannya ada di `contoh/`.
- `hash`: CRC-32 atas 14 float32 little-endian `pengendali`, sama dengan frame D3 di `kendali.c`. `hash_soc`: CRC-32 atas H baris demi baris, lalu cs. Identitas, daerah, dan rasio tidak tercakup hash dan tidak dipakai PoC.
- Uji: `python3 poc/formulir/uji.py` (isi dan export di browser, lalu muat ke `kendali.c`). Perlu `poc/kendali/libkendali.so`.
