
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
