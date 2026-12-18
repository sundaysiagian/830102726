# Spesifikasi test bench SOC (B200)

Sumber tunggal tabel: `hardware/build/data.py` (dibangkitkan oleh `make_spec.py`; versi CSV: `hardware/spesifikasi.csv`).
Dasar keputusan: `context/decisions-2026-12-18-testbench.md` [3] dan catatan 17 Des. [2].

## Apa yang dispesifikasikan

Produk TA adalah **test bench sistem kendali**: perangkat yang menjalankan model kilang dinamik mendekati ideal di satu
papan dan struktur kendali self-optimizing control (SOC) di papan lain, keduanya dihubungkan kabel sinyal nyata.
Spesifikasi di bawah menggambarkan perangkat itu (ketelitian, waktu, kinerja kendali, ukuran, daya). Kerugian ekonomi
(SP1 lama) adalah keluaran yang diukur perangkat, bukan spesifikasi; perkiraannya ada di bagian akhir.

Aturan penulisan:
- satu baris, satu besaran, satu angka;
- kolom **TA** adalah angka yang diuji di alat uji pada B500; kolom **Ideal** adalah sasaran bila sumber daya
  tidak dibatasi (acuan untuk pengembangan lanjut bersama pembimbing industri);
- setiap angka bersumber atau diberi tanda [ASUMSI];
- tidak ada nama komponen (spesifikasi abstrak, Pedoman 3.3.5 [4]).

Istilah:
- **Rentang**: selisih nilai terbesar dan terkecil yang dapat dibawa satu saluran.
- **Nilai sebenarnya**: nilai di dalam model kilang di papan, sebelum melewati saluran sinyal.
- **Kapasitas**: laju gas masuk tertinggi yang masih menghasilkan titik operasi yang memenuhi semua batas proses
  di model v10. Pada air laut 9 °C kapasitas itu sekitar 107,8 % laju nominal; motor prapendingin mencapai batasnya
  mulai 104,0 % [9, borders.json]. Angka 110 % adalah kondisi uji beban lebih yang ditetapkan tim di B100
  (Tabel A4) untuk menguji perilaku pengendali di atas kapasitas. Angka itu bukan permintaan dari kilang.
- **Suhu air laut** adalah gangguan (masukan skenario), bukan variabel yang dikendalikan.

## Register spesifikasi
