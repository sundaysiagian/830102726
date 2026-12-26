# Log masalah: modul sidang

Temuan audit kedua dan penyelesaiannya. Temuan yang serupa di halaman yang sama digabung menjadi satu baris, dan saran bahasa kecil tidak dicatat satu per satu. Nomor halaman memakai modul versi lama (73 halaman); letak baru memakai nomor subbab.

Label: TJ tidak jelas, KP konteks kurang, BA bahasa, IT istilah, IN tampak tidak selaras, VL visual.

Jumlah baris: 76. Teratasi 65, butuh keputusanmu 10, dipertahankan dengan alasan 1.

## Temuan

| Hal. lama | Kutipan | Label | Pertanyaan pembaca | Yang ditambahkan | Letak baru | Status |
|---|---|---|---|---|---|---|
| 1 | Bekal untuk memahami B100, B200, B300 | KP | Proyek apa ini? | Subjudul diperjelas dan ada penjelasan proyek dalam dua kalimat | Sampul | Teratasi |
| 1–2 | nomor di kaki dokumen; cara membalas sanggahan | BA | Maksudnya apa? | Menjadi "nomor di bagian bawah halaman" dan "cara menanggapi sanggahan penguji" | Sampul, daftar isi | Teratasi |
| 2 | empat jenis bukti | KP | Skor tim dan target masuk jenis mana? | Ditambah "keputusan dan target" dan "penilaian tim", serta contoh angka campuran | Daftar isi | Teratasi |
| 3–4 | Jadwal per malam | KP | Dari mana tahu sudah paham? | Kolom "Hasil yang harus bisa kamu tunjukkan"; bab 1–2 dibagi ke dua malam | Jadwal | Teratasi |
| 4 | emulator; kedua layar siap; Δt; log | IT | Emulator yang mana? Layar yang mana? | Emulator ESP32 dibedakan dari emulator kilang; istilah lain dijelaskan di tempat | Jadwal | Teratasi |
| 5 | tiga siklus refrigeran | KP | Apa beda refrigeran dan gas alam? Kenapa perlu kompresor? | Dua aliran dibedakan; gambar satu siklus; analogi kulkas dan batasnya | 1.1 | Teratasi |
| 5 | beda suhu di penukar panas tetap kecil | TJ | Beda suhu apa, dan apa kaitannya dengan kompresor? | Selisih suhu refrigeran dan gas umpan; akibatnya pada kerja kompresor | 1.2 | Teratasi |
| 5 | PR tahap 1/2, LR, SR | VL | Kenapa empat tahap kalau siklusnya tiga? | Precooling memakai dua tekanan dan dua penukar panas; gambar tiga siklus | 1.2 | Teratasi |
| 5, 12 | komposisi refrigeran | KP | Apa itu komposisi, bagaimana mengubahnya, dan kenapa berpengaruh ke biaya? | Tabel isi tiga campuran, mekanisme, kendali rasio, dan alasan perubahannya lambat | 1.3 | Teratasi |
| 5, 34 | sumber refrigeran tambahan | TJ | Sumbernya apa, dan ke mana kelebihannya? | Etana dan propana dijelaskan; tie-in dan jalur keluarnya ditandai | 1.3, 8.5 no. 8 | Butuh keputusanmu |
| 5 | apa pun gangguannya | IN | Benar untuk semua gangguan? | Dibatasi pada gangguan yang sudah diperhitungkan | 1.4 | Teratasi |
| 5–6 | pengguna bisa mengganggunya | KP | Mengganggu apa, dan akibatnya? | Contoh satu pengujian: air laut 6 ke 9 °C ditambah bias | 1.6 | Teratasi |
| 6 | diringkas dan SOC (panah diagram) | VL | Bagaimana model menghasilkan emulator dan file konfigurasi? | Tiga panah terpisah dengan keterangan | 1.6 | Teratasi |
| 6 | data publik | KP | Data operasi asli? | Ditulis: literatur dan data terbuka, bukan data operasi Hammerfest | 1.6 | Teratasi |
| 6 | Empat dokumen, empat pertanyaan | TJ | Kodenya kan lima? | Menjadi lima baris, B400 dan B500 dipisah, status persiapan ditulis | 1.7 | Teratasi |
| 7 | 11.663,05 + 6.556,90 | KP | Mana bahan bakar, mana emisi? Kondisi nominal itu apa? | Kedua angka diberi nama; kondisi nominal dirinci | 2.1 | Teratasi |
| 7 | 16 yang bisa diatur; 12 batas aktif | TJ | Apa saja? Kenapa ukuran penukar panas menjadi batas? | Rincian 16 besaran, tabel 12 batas beserta alasannya | 2.2 | Teratasi |
| 7, 71 | 26/12/13/9/4 dan 16/12/4 | TJ | Kenapa berbeda? | Dijelaskan sebagai dua daftar variabel yang berbeda | 2.2 | Teratasi |
| 7 | Pada 0 K gas akan mengembun | IT | Nol mutlak? | Ditulis sebagai selisih suhu 0 K | 2.2 | Teratasi |
| 7 | c = 0,6·y₁ + 0,4·y₂ | KP | Satuannya apa? Siapa menentukan c_s? Setelah 15,2 lalu apa? | Tabel y, H, c, c_s; contoh diteruskan sampai c kembali 14; kelemahannya ditulis | 2.3 | Teratasi |
| 7 | R1 dan R2 | KP | Batas tambahan apa? Kapan pindah? | Jumlah kasus, batas tambahan, dan ukuran H dijelaskan | 2.3 | Teratasi |
| 7 | pemilihan daerah operasi | TJ | Pengukuran dan ambang mana yang memicu pindah? | Ditandai di tempat | 2.3, 8.5 no. 5 | Butuh keputusanmu |
| 7, 9 | SOC menghitung setpoint | TJ | Angka c yang mana mengubah setpoint yang mana? | Ditandai di tempat dan di tabel loop | 2.3, 2.7, 8.5 no. 4 | Butuh keputusanmu |
| 8 | 242 USD/jam per 1 K dan 147,9 | TJ | Kenapa 0,4 K tidak menghasilkan 147,9? | 97 USD/jam dari suhu LNG, sisanya dari jarak aman lain | 2.4 | Teratasi |
| 8 | satu sampel terburuk; 23 dari 33 kasus | TJ | Apa artinya? Kenapa 10 kasus tidak dipakai? | Arti kasus tanpa acuan dijelaskan. Cara mengambil error berbeda antara slide 42 dan programnya, jadi ditandai | 2.4, 8.5 no. 10 | Butuh keputusanmu |
| 8 | error 0,4 K dan 3,24 mV | IN | Error siapa? | Kotak "dua error yang harus dibedakan" dengan analogi timbangan | 2.4 | Teratasi |
| 8–9 | rumus PI; grafik respons | KP | e, u, r, y itu apa? Sumbunya apa? | CV, MV, dan setpoint didefinisikan; contoh 0,4 K menjadi 1,1 MW; label sumbu | 2.5 | Teratasi |
| 9 | τ_c = kecepatan respons | IT | Kecepatan kok satuannya detik? | Menjadi konstanta waktu yang diminta, dalam detik | 2.6, 11 | Teratasi |
| 9 | contoh SIMC | KP | τ_I dan tunda baru bagaimana? | Dua contoh dihitung lengkap | 2.6 | Teratasi |
| 9 | lima loop, tiga loop, FF | KP | Tiap loop menjaga apa dan menggerakkan apa? | Tabel semua loop: CV, MV, τ, θ, board, dan periode | 2.7 | Teratasi |
| 9 | lapisan bawah sempat mencapai setpoint | IN | Selalu sempat? | Menjadi "punya waktu untuk mengejar" | 2.7 | Teratasi |
| 9–10, 20 | 31 pengukuran dan 16 perintah | TJ | Apa saja isinya? | Peta sinyal dan tabel kanal; rincian digital diberi sumber dan status | 2.8, 8.5 no. 9 | Butuh keputusanmu |
| 10 | −155 °C = 1,5 V | KP | Arah sebaliknya? Kalau ada bias? | Pemetaan dua arah, contoh bias +60 mV sampai akibatnya, contoh perintah | 2.8 | Teratasi |
| 10 | gangguan | TJ | Gangguan proses atau sinyal? | Tabel tiga jenis | 2.8 | Teratasi |
| 10 | SIL, HIL, pilot plant | KP | Beda v10 dan emulator? | Tabel foto dan video dengan statusnya | 2.10 | Teratasi |
| 10 | uji pemahaman | KP | Latihannya cukup? | Menjadi sembilan soal dengan kunci | 2.12 | Teratasi |
| 11 | P1–P5, N1–N5, bobot | IT | Kode K dan N sama? | P, N, K dijelaskan; syarat gugur dibedakan dari bobot; bobot 0,394 dihitung | 3.1 | Teratasi |
| 11 | S1, S2, S3 dan 0,403 | TJ | Bedanya bagaimana, dan dari mana skornya? | Satu kejadian untuk tiga metode; skor SOC dihitung; titik balik dijelaskan | 3.2 | Teratasi |
| 12 | Rp37,41 juta dan Rp32 juta | TJ | Selisihnya apa? | Empat komponennya ditulis | 3.3 | Teratasi |
| 12, 14 | diskonto; harga listrik | KP | Kenapa uang masa depan dikecilkan? Sama dengan J? | Contoh Rp110 menjadi Rp100; harga listrik dibedakan dari harga bahan bakar | 3.3, 3.6 | Teratasi |
| 13 | empat solusi, empat aspek | KP | Yang mana? | Disebut namanya | 3.5 | Teratasi |
| 13 | sembilan komposisi tidak dipakai | BA | Refrigerannya tidak dipakai? | Menjadi variabel komposisi yang tidak diubah selama operasi | 2.2, 3.5, argumen 5 | Teratasi |
| 14 | 95.449 MWh dan 139,52 MW | IN | Kilang yang sama? | Model, skala, dan satuannya dibedakan | 3.6 | Teratasi |
| 15 | pengoptimal setpoint menjadi alat uji | TJ | Kenapa berubah? | Rantai masalah, metode, belum diuji fisik, alat uji | 1.5, 3.7 | Teratasi |
| 16 | tabel 19 spesifikasi | KP | Cara membaca satu baris? | S07 dibaca lengkap dengan tabel ilustrasi; satu benang N3 sampai uji | 4.1, 4.2 | Teratasi |
| 16–17 | S01, S05, S06, S08, S12, S19, S20, S25, S26, S41 | TJ | Mulai dari mana, dibandingkan dengan apa? | Titik mulai, penyebut, dan pembandingnya ditulis di baris masing-masing | 4.2 | Teratasi |
| 18 | S42 95%; 3 °C | TJ | 95% dari apa? Kenapa 3 °C tidak sah? | 0,95 × 107,8% = 102,4%; arti optimum acuan | 4.4 | Teratasi |
| 19 | A3 4,20; PLC paling realistis | KP | Hitungannya? Realistis dalam hal apa? | Tabel skor lengkap dan hitungan A3, A5 | 5.1 | Teratasi |
| 20–21 | lima mode; data tidak valid | TJ | Tanda dan akibat tiap kejadian? | Tabel empat kejadian; tracking dan kalibrasi dijelaskan | 5.3 | Teratasi |
| 21 | FAULT | TJ | Berapa nilai perintahnya? | Ditandai | 5.3, 8.5 no. 1 | Butuh keputusanmu |
| 21, 34, 60 | frame atau tick | TJ | Apa yang memulai satu scan? | Dua versi ditampilkan beserta akibatnya | 2.9, 8.5 no. 2 | Butuh keputusanmu |
| 22 | ADC, DAC, op-amp | IT | Kenapa komponen ini? | Alasan LM358, MCP4728, basis 2.300 mV, dan arti 11 bit | 5.4, 5.5 | Teratasi |
| 23 | 3,24 dan 4,94 mV | TJ | Kenapa ada dua? Arti tiap sumber error? | Istilah error dan peran multimeter dijelaskan | 5.5 | Teratasi |
| 23 | 11,1 ms dan 133 ms | IN | Kenapa tidak dijumlahkan? | Dua garis waktu, analogi kasir dan bus, asal 48 ms | 2.9, 5.5 | Teratasi |
| 23 | kalibrasi 11 titik | TJ | Rumus koreksinya? | Ditandai | 5.5, 8.5 no. 6 | Butuh keputusanmu |
| 24 | L1–L4, W1; PoC satu kanal | KP | Minggu apa? Apa tahapnya? | Kode minggu dan empat tahap PoC | 5.6 | Teratasi |
| 25 | IPOPT; neraca; 0,85–1,05 ms | KP | Artinya, dan dasarnya? | Penjelasan awam dan dasar perkiraan | 6.1, 6.2 | Teratasi |
| 26–28 | ketertelusuran, BOM, DFMEA; 0 V terlihat sah | TJ | Kenapa 0 V dianggap sah? | Istilah dijelaskan; 0 V berarti −165 °C | 7.2, 7.5 | Teratasi |
| 29 | kesalahan model tidak ikut terhitung | TJ | Kenapa bisa? | Dua uji dengan tabel perlakuan, contoh angka, dan batasnya | 2.11, argumen 1 | Teratasi |
| 29–32 | tujuh argumen | KP | Harus paham apa dulu? | Tiap argumen menunjuk subbab yang perlu dipahami; isinya tetap | 8.2 | Teratasi |
| 30 | RTO, MPC, 1.710 dan 3,4 kW | IT | Bedanya apa? kW dari apa? | Definisi RTO, MPC, MPC ekonomi, dan arti kerugian dalam kW | Argumen 3 | Teratasi |
| 33 | kabel analog 1,8 s | TJ | Kenapa lambat? | Analogi ember, hitungan 1,8 s, label rangkaian | 8.4 | Teratasi |
| 33 | 5–40 kali lebih cepat | TJ | Loop yang mana? | Tabel lima loop. Untuk sh3 hasilnya 67 kali, di luar rentang yang ditulis dulu | 8.4 | Teratasi |
| 33 | laju perubahan sinyal | TJ | Ambangnya? | Ditandai | 8.4, 8.5 no. 7 | Butuh keputusanmu |
| 34 | satu frame rusak ke BACKUP | TJ | Bagaimana urutannya? | Contoh frame 7, 8, 9 | 8.4, 8.5 no. 3 | Butuh keputusanmu |
| 34 | tiga hal yang belum dijawab | KP | Hanya tiga? | Menjadi sepuluh, dengan pihak yang bisa menjawab | 8.5 | Teratasi |
| 35 | tidak bisa optimasi gagal | IN | Tidak ada kegagalan lain? | Dibatasi pada program optimasi | 9.1 | Teratasi |
| 36–42 | jawaban Q1–Q55 | BA/KP | Bisa diucapkan dan dimengerti? | Kalimat yang janggal ditulis ulang; istilah "resep" diganti; semua 55 pertanyaan tetap ada | 9.2–9.6 | Teratasi |
| 42 | kalau tidak tahu | KP | Kalau definisinya yang tidak jelas? | Dua kalimat tambahan | 9.7 | Teratasi |
| 43 | cukup dua kalimat | KP | Kalimat yang mana? | Versi dua kalimat untuk enam slide | Bab 10 | Teratasi |
| 44–67 | naskah 24 slide | BA | Terdengar wajar? | Naskah hampir semua slide disunting; slide 10 dan 15 ditulis ulang di bagian yang janggal | Bab 10 | Teratasi |
| 58 | kembali ke MANUAL tanpa lonjakan | TJ | Kenapa PI mengikuti manual mencegah lonjakan? | Mekanismenya ditulis sesuai B300, disebut rancangan | 5.3, slide 15 | Teratasi |
| 68–70 | lembar angka; daftar istilah | IT | Kondisi angkanya? | Batas umur, BACKUP, dan FAULT dipisah; 22 istilah ditambahkan | Bab 11 | Teratasi |
| 71–72 | literatur L1–L14 | KP | Artinya untuk proyek kita? | Tabel arti dan yang tidak dibuktikan untuk lima bacaan utama | 12.1 | Teratasi |
| 73 | klaim utama | KP | Boleh mengatakan apa? | Tabel "boleh dikatakan" dan "belum boleh disimpulkan"; daftar periksa 16 butir | Bab 11 | Teratasi |
| banyak | derau, galat, papan, berkas, langkah waktu | IT | Kenapa tetap error, noise, board, file? | Istilah lab dipertahankan sesuai gaya bahasa proyek, dan dijelaskan saat pertama muncul | Seluruh modul | Dipertahankan |

## Pertanyaan yang masih terbuka

Modul tidak menebak jawabannya. Daftar yang sama ada di subbab 8.5.

| No. | Pertanyaan | Yang sudah diketahui | Bisa dijawab oleh |
|---|---|---|---|
| 1 | Berapa nilai dua keluaran analog dan 14 perintah digital saat FAULT? | B200 menulis "berhenti dengan aman" tanpa angka. Draf lama menulis "perintah ke nilai aman", tetapi versi akhirnya tidak. | Kamu, disetujui pembimbing |
| 2 | Apa yang memulai satu scan: frame yang tiba atau tick 100 ms? | Slide 17 dan slide 34 berbeda. Berpengaruh ke latensi. | Kamu |
| 3 | Apakah satu frame rusak boleh membawa alat ke BACKUP? | Alasan di S12 menganggap BACKUP baru terjadi setelah dua frame berturut-turut hilang. Aturan nomor urutnya bisa membuatnya terjadi setelah satu. | Kamu |
| 4 | Tiap angka gabungan c mengubah setpoint yang mana? | B300 hanya menyebut "lapisan setpoint". Tanpa daftar ini, SOC-nya belum bisa diprogram. | Kamu dan Pak Risvan |
| 5 | Kapan pengendali pindah dari R1 ke R2? | Ada syarat waktunya (S16, S17), tetapi pengukuran dan ambangnya belum tertulis. | Kamu dan Pak Risvan |
| 6 | Bagaimana rumus koreksi kalibrasi 11 titik? | Garis lurus atau tabel. Berpengaruh ke sisa ketidaklurusan 0,60 mV. | Kamu |
| 7 | Berapa batas laju perubahan untuk mengenali kabel analog putus? | Usulan perbaikan S06, belum dihitung. | Kamu |
| 8 | Dari mana etana dan propana tambahan, dan lewat mana kelebihannya dikeluarkan? | Menentukan apakah penghematan 163,25 USD/jam mungkin tercapai. | Pak Risvan |
| 9 | Rincian isi 27 pengukuran dan 14 perintah digital | Hanya ada di catatan antarmuka emulator. B300 menulis jumlahnya saja. | Kamu dan Yoga |
| 10 | Cara error diambil pada angka 281,4 USD/jam | Keterangan di slide 42 berbeda dari program perhitungannya (subbab 2.4). | Kamu |

## Uji keterpahaman

Enam belas butir di bagian 5 audit diperiksa dengan membaca PDF hasil akhirnya saja. Pemeriksaan ini dilakukan oleh Claude, bukan oleh pembaca manusia. Durasi naskah dihitung dari jumlah kata, belum diukur dengan suara.
