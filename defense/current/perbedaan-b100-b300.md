# Perbedaan deck dengan dokumen yang sudah ditandatangani

Jawaban dasar: **"Spesifikasi dan arsitektur tetap. Yang berubah adalah usulan perbaikan rinci untuk B400."**

Semua batas S01–S45, arsitektur A3, pilihan board, skor matriks, dan anggaran tunai Rp1.247.500 sama dengan B200 dan B300.

## Slide utama

| Slide | Dokumen | Deck | Jawaban satu kalimat |
|---|---|---|---|
| 2 | B100 dan B300 tidak memuat perkenalan kilang dan Equinor dalam satu halaman; B300 menulis sasaran TRL 4 | perkenalan kilang, angka publik, dan acuan TRL 7 | "Sasarannya tetap TRL 4 seperti di B200 dan B300. TRL 7 hanya menjelaskan mengapa hasil TA tidak dipakai langsung di kilang." |
| 3 | B100: pengguna ditulis tanpa riwayat | riwayat singkat pengguna dari sumber publik | "Penggunanya sama; riwayatnya kami tampilkan supaya jelas asal kebutuhannya." |
| 4 | B100: operasi menjauh dari optimum saat kondisi kilang berubah; studi yang ada, termasuk SOC, menganggap komposisi refrigeran tetap | pertanyaan yang sama dengan dua sebab: kondisi berubah, dan pengendali tidak sempurna; SOC belum disebut | "Masalahnya sama, yaitu jarak dari optimum. Sebab pertama dijawab SOC di B100, dan sebab kedua diukur alat uji di B200 dan B300." |
| 6, 7 | B100 hlm. 15 dan 19 sudah menyebut alat uji HIL, Jetson, dan ESP32 sebagai implementasi awal | HIL muncul di slide 8, board muncul di slide 20 | "B100 menulis komponen final diputuskan pada B300, jadi pilihannya kami jelaskan di bagian B300." |
| 8 | B100: produknya prototipe pengatur setpoint untuk insinyur kendali dan operator | B200 dan B300: produknya alat uji HIL untuk peneliti dan perancang struktur kendali | "B200 dan B300 yang ditandatangani memang menetapkan alat uji; slide 8 menunjukkan hubungannya dengan B100." |
| 9 | B200 Tabel 1: karakteristik, kebutuhan dengan bobot, dan daftar nomor spesifikasi | karakteristik dan kebutuhan yang sama, ditambah kolom "Artinya bagi alat uji"; nomor spesifikasinya ada di slide 23 | "Karakteristiknya sama. Kolom artinya menjelaskan hubungan kebutuhan dengan spesifikasi." |
| 10 | B300 Subbab 2.1: skenario penggunaan ada di B300 | skenario penggunaan ditampilkan di bagian B200, tanpa menyebut board | "Cara pakainya kami tampilkan lebih dulu, supaya asal spesifikasinya jelas." |
| 11, 12 | B200 Tabel 2 dan Lampiran B: nama lengkap dan alasan rinci, sebagian menyebut hitungan desain | nama spesifikasi dan alasannya diringkas dari sisi kebutuhan; targetnya sama | "Targetnya sama. Hitungan desainnya kami bahas di B300, slide 21." |
| 12 | B200: hasil di luar batas spesifikasi kinerja adalah temuan tentang struktur kendali atau model | 5 dari 26 spesifikasi kinerja sebagai contoh, dengan keterangan "diuji dan dilaporkan" | "Maknanya sama. Ke-26 spesifikasi tetap diuji, dan daftar lengkapnya ada di Lampiran C1–C6." |
| 14 | B300 Subbab 2.1: isi panah menyebut file ≤ 4 kB dan tampilan di layar, LED, ponsel | level 0 hanya memuat masukan, luaran, dan batas kinerja; rinciannya ada di level 1 dan Lampiran C10 | "Level 0 menjelaskan apa yang masuk dan keluar. Bentuk file dan tampilannya baru dibahas di level 1." |
| 17 | B300 Tabel 3: fungsi, masukan, dan luaran modul | isi yang sama diringkas, ditambah kolom alasan hardware atau software | "Pembagian modulnya sama. Alasan pembagian hardware dan software kami tuliskan supaya keputusannya jelas." |
| 18 | B200/B300 tidak memuat gambaran SOC dalam satu halaman | satu slide tentang 17 pengukuran, c = Hy, dan 12 perintah | "Isinya rangkuman sistem kendali yang diuji, bukan spesifikasi baru." |
| 107 (tautan dari 21) | B300: kabel putus dideteksi dengan pull-up 100 kΩ dan C 10 µF | nilai itu butuh 1,8–2,4 s, belum memenuhi S06 300 ms; usulan di Lampiran AJ | "Hitungan kami menunjukkan nilai awal itu terlalu lambat, sehingga di B400 kami usulkan 10 kΩ dan 1 µF, lalu diukur di PoC." |
| 21 | B300 Tabel B2: 11,1 ms, ditulis "frame valid → perintah" | 11,1 ms yang sama, ditulis sejak frame D1 mulai dikirim; sejak frame valid diterima 8,5 ms | "Angkanya sama; waktu kirim D1 2,6 ms ikut dihitung, jadi titik awalnya kami sebut dengan tepat." |
| 22 | B300: MCP6002/LMV358 | MCP6002 | "MCP6002 sudah tertulis di B300; kami memilih satu tipe yang tersedia di toko lokal." |
| 22 | B300: kedua board Rp0, milik tim | harga toko ditampilkan; nilai sistem Rp12.899.000 | "Anggaran tunai tetap Rp1.247.500; harga board kami tampilkan supaya nilai alatnya jelas." |
| 22, 69 | B300: harga 19 Des. | harga 30 Des. juga dicantumkan, anggaran menjadi Rp1.414.789 | "Harga microSD naik, tetapi jumlahnya masih di bawah Rp1,5 juta." |
| 25 | B300: Gantt chart tanpa kurva S | kurva S ditambahkan, dihitung dari 720 jam-orang di WBS | "Kurva S diminta di pedoman. Datanya dari beban kerja WBS yang sama." |
| 25 | B300: jalur kritis perangkat keras | jalur kritis perangkat keras dan jalur model kilang (2.1, 3.5) | "Kedua jalur punya float satu minggu atau kurang, jadi keduanya kami pantau." |
| 25, 26, 119 | B300: Idulfitri ≈ 9 Mar. (KHGT Muhammadiyah); PCB dipesan di W2, risiko menulis "pesan di W3" | Idulfitri 10–11 Mar., libur bersama Nyepi 8–15 Mar. menurut SKB Tiga Menteri; sasaran pesan PCB 21 Jan., paling lambat 29 Jan. | "Milestone Monev dan tanda tangan tetap; pemesanan PCB kami majukan beberapa hari karena 5–6 Februari libur Imlek." |
| 27, 75 | B200 Lampiran C: penghematan komposisi 163,25 USD/jam | ditambah syaratnya: perlu sumber etana, propana, dan nitrogen, sebelum biaya pengadaan | "Angkanya sama; kami menyebutkan syaratnya agar tidak dibaca sebagai penghematan yang pasti." |

## Lampiran

| Slide | Dokumen | Deck | Jawaban satu kalimat |
|---|---|---|---|
| 42, 54, 60 | B300: tinggi enclosure 80 mm; Jetson 100 × 79 × 21 mm | 90 mm termasuk kaki; Jetson 103 × 90,5 × 34,8 mm termasuk pendingin | "Datasheet dengan pendingin lebih tinggi, tetapi ruang bebasnya masih 33 mm dari syarat 15 mm." |
| 44, 62, 118 | B100: dua board Rp4 juta, satu alat Rp5,082 juta | Rp11,765 juta dan Rp13,099 juta | "B100 memakai nilai pengganti; angka terbaru memakai harga toko untuk tipe yang dipilih di B300." |
| 46, 47 | B300: libur sampai 11 Jan. | L4 dihitung sampai 17 Jan. | "W1 tetap 18 Januari; minggu L4 dihitung penuh sampai sehari sebelumnya." |
| 52, 116 | B200: alasan S14 adalah penyetelan SIMC, nilai TA masih asumsi | alasan dirinci; dihitung juga bahwa S38 tidak menjamin S14 | "Simulasi menunjukkan S38 tidak menjamin S14, jadi overshoot diuji langsung; batasnya tetap 15%." |
| 41, 63 | B300: nomor frame yang melompat = tidak valid | dicatat sebagai frame hilang; BACKUP bila umur data > 200 ms | "Satu frame hilang belum berbahaya; yang memicu BACKUP adalah umur data, sesuai S06." |
| 52, 65 | nomor dokumen Rosemount dan akurasinya | 00813-0100-4001, hlm. 76 | "Kami menunjuk halaman yang memuat angka akurasinya." |
| 92 | B300 Subbab 2.1: respons tiap loop model dinamik sama dengan model proses | lima loop 6–67 kali lebih cepat; disesuaikan di B400 | "Nilai steady state-nya cocok, sedangkan kecepatannya belum, sehingga penyetelan ulang masuk pekerjaan B400." |
| 107–108, 111 | tidak ada di B300 | usulan kabel putus dan jadwal hitungan 25 ms | "Ini usulan untuk B400, bukan perubahan rancangan B300." |
