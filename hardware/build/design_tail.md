
## 11. Enclosure dan panel depan (`fig/kotak.png`)

- Kiri (sisi kilang): OLED kilang, tombol menu/pilih/kembali, panel gangguan (4 sakelar putus, sakelar putar bias dan pemilih
  saluran, sakelar noise, valve macet, UART putus).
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
