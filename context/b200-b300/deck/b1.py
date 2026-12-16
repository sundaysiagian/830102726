S = []

S.append(dict(sid='isi', tab=None, num='Struktur Presentasi', label='', title='Daftar Isi', src='Sumber: [3], [4]', body='''
<div class="row" style="gap:40px">
<div class="col" style="gap:14px">
<p class="h3b">Penelusuran</p>
<p class="tx">Rantai Monev: submasalah, objective, need</p>
<p class="tx">Dari need ke spesifikasi, rancangan, dan uji</p>
<p class="tx">Yang berubah sejak Monev</p>
<p class="h3b" style="margin-top:22px">Penutup</p>
<p class="tx">Kesimpulan dan arahan yang kami minta</p>
<p class="tx">Lampiran: mode kegagalan (B300 L6) dan referensi</p>
</div>
<div class="col" style="gap:14px">
<p class="h3b">B200 Spesifikasi, revisi 002</p>
<p class="tx"><b>2.1</b>   Spesifikasi Produk: definisi, kondisi uji, SP1–SP8</p>
<p class="tx"><b>2.2</b>   Tabel Spesifikasi Produk</p>
<p class="tx"><b>2.3</b>   Verifikasi: alat ukur, prosedur, kriteria lulus</p>
<p class="tx"><b>L4</b>   Bukti realisme dari model saat ini</p>
</div>
<div class="col" style="gap:14px">
<p class="h3b">B300 Desain Sistem, revisi 001</p>
<p class="tx"><b>2</b>   Konsep Sistem: tiga arsitektur, AHP, sistem terpilih</p>
<p class="tx"><b>3.1</b>   Dekomposisi fungsi dan antarmuka</p>
<p class="tx"><b>3.2</b>   Tingkah laku: mode, siklus kendali, aliran data</p>
<p class="tx"><b>3.2.4</b>   Keputusan desain, anggaran waktu dan galat</p>
<p class="tx"><b>4</b>   Jadwal Pengerjaan; <b>L5</b> biaya</p>
</div>
</div>
<p class="info" style="margin-top:40px">Label merah-biru di kiri atas setiap slide adalah nomor subbab atau lampiran di dokumen B200 atau B300, sehingga setiap angka dan klaim dapat dicek langsung di dokumen.</p>
''', notes='''
Urutan presentasi mengikuti dokumen: penelusuran dari Monev, lalu B200 (spesifikasi dan verifikasi), lalu B300 (konsep, desain, jadwal). Bila ditanya letak sebuah angka, lihat label kiri atas slide.
'''))

S.append(dict(sid='jejak-monev', tab='Penelusuran', num='B100 2.1.4–2.1.5', label='Kebutuhan dan Tujuan Proyek (Monev hlm. 17)',
              title='Rantai Monev: submasalah, objective, dan need', src='Sumber: [1], [2]', body='''
<div class="lead"><p class="lead-k">PERMASALAHAN UTAMA</p><p class="lead-v">Operasi pendingin MFC menjauh dari optimum saat kondisi berubah, sementara komposisi refrigeran dianggap tetap dan belum dapat diatur tanpa melanggar batas proses.</p></div>
<div class="row" style="margin-top:22px;gap:24px">
<div class="col3">
<p class="hdr m">Submasalah</p>
<div class="cell m"><p class="code m">P1</p><p class="ct3"><i>Economic loss</i> bertambah saat kondisi berubah.</p></div>
<div class="cell m"><p class="code m">P2</p><p class="ct3">Kelayakan penyesuaian pada MFC belum diketahui.</p></div>
<div class="cell m"><p class="code m">P3</p><p class="ct3">Data dan tenggat perintah belum ditetapkan.</p></div>
<div class="cell m"><p class="code m">P4</p><p class="ct3">Cara penggunaan belum dirancang.</p></div>
<div class="cell m"><p class="code m">P5</p><p class="ct3">Manfaat belum terbukti pada prototipe.</p></div>
</div>
<div class="col3">
<p class="hdr b">Objective</p>
<div class="cell b"><p class="code b">O1</p><p class="ct3"><i>Economic loss</i> tetap kecil ketika <i>disturbance</i> berubah.</p></div>
<div class="cell b"><p class="code b">O2</p><p class="ct3">Setiap penyesuaian ekonomi memenuhi seluruh batas proses.</p></div>
<div class="cell b"><p class="code b">O3</p><p class="ct3">Perintah tersedia tepat waktu dengan sumber daya yang ada.</p></div>
<div class="cell b"><p class="code b">O4</p><p class="ct3">Pengguna memahami status dan dapat beralih mode.</p></div>
<div class="cell b"><p class="code b">O5</p><p class="ct3">Kinerja dan batasnya dapat diperiksa melalui uji berulang.</p></div>
</div>
<div class="col3">
<p class="hdr t">Need</p>
<div class="cell t"><p class="code t">N1</p><p class="ct3">Biaya operasi dekat nilai terbaik pada kondisi yang sama.</p></div>
<div class="cell t"><p class="code t">N2</p><p class="ct3">Batas daya, suhu, tekanan, dan fasa selalu terpenuhi.</p></div>
<div class="cell t"><p class="code t">N3</p><p class="ct3">Perintah terkirim sebelum tenggat dari data yang valid.</p></div>
<div class="cell t"><p class="code t">N4</p><p class="ct3">Status mudah dibaca dan kendali dapat diambil alih.</p></div>
<div class="cell t"><p class="code t">N5</p><p class="ct3">Konfigurasi dan hasil uji terekam dan dapat diulang.</p></div>
</div>
</div>
<p class="mut" style="margin-top:16px">Teks P, O, dan N disalin tanpa perubahan dari B100 Rev. 2 dan slide Monev. O1 menjawab P1, N1 diturunkan dari O1, dan seterusnya.</p>
''', notes='''
Slide ini sama dengan slide Monev halaman 17, tanpa perubahan kata. Seluruh spesifikasi B200 diturunkan dari lima need ini; slide berikutnya menunjukkan ke mana masing-masing need dibawa.
'''))

S.append(dict(sid='jejak-b200b300', tab='Penelusuran', num='B200 L1 · B300 L1', label='Matriks Penelusuran',
              title='Dari need ke spesifikasi, rancangan, dan uji', src='Sumber: [1], [3], [4], [6]–[8]', body='''
<p class="tx">Setiap need memiliki paling sedikit satu spesifikasi, setiap spesifikasi dipenuhi paling sedikit satu modul, dan setiap modul memenuhi paling sedikit satu spesifikasi. Setiap spesifikasi ditulis agar dapat ditelusuri, tidak ambigu, terukur, abstrak, dan realistis [6]–[8].</p>
<table class="tbl" style="margin-top:20px">
<tr><th style="width:21%">B100 (need → fungsi)</th><th style="width:19%">Spesifikasi B200</th><th style="width:42%">Rancangan B300</th><th style="width:18%">Uji B500</th></tr>
<tr><td class="k">N1 → F1 Penyesuaian operasi</td><td>SP1 Kinerja ekonomi (a)–(e)</td><td>M1 optimasi offline: daerah, H_r, back-off, komposisi · M3.2–M3.3 c = H_r·y dan PI · M3.7 lapisan komposisi</td><td>T-SP1 pada D × E1, E2; komposisi 7 hari</td></tr>
<tr class="z"><td class="k">N2 → F2 Pembatasan operasi (syarat gugur)</td><td>SP2 Batas proses; SP8a</td><td>M3.3 pemilih override · M3.4 pembatas mutlak dan laju · back-off</td><td>T-SP2, T-SP8a</td></tr>
<tr><td class="k">N3 → F3 Pembaruan perintah (syarat gugur)</td><td>SP3 Tenggat perintah; SP8b</td><td>M3.1 tautan DMA · siklus kendali 1 s · anggaran waktu 2,2 ms</td><td>T-SP3 (1 jam), uji 8 jam</td></tr>
<tr class="z"><td class="k">N4 → F4 Status dan mode</td><td>SP4 Status dan kemudahan; SP5 Cadangan</td><td>M3.5 mesin keadaan dan pengawas 10 ms · M4 papan operator</td><td>T-SP4, T-SP5</td></tr>
<tr><td class="k">N5 → F5 Perekaman hasil</td><td>SP6 Rekaman; SP7 Konsistensi model</td><td>M3.6 dan M2.4 perekam · hash CRC-32 · audit model di M1</td><td>T-SP6, T-SP7</td></tr>
<tr class="z"><td class="k">Tabel 8 B100; Monev: galat sensor ±5%</td><td>SP8 Ketahanan dan uji batas</td><td>M2.3 injeksi galat dan cacat data · M3.1 penolakan masukan</td><td>T-SP8</td></tr>
</table>
''', notes='''
Baca dari kiri ke kanan. Contoh: N1 (biaya dekat nilai terbaik) menjadi fungsi F1, dispesifikasikan sebagai SP1, dipenuhi modul M1, M3.2, M3.3, dan M3.7, dan diuji pada T-SP1. N2 dan N3 adalah syarat gugur sejak Monev (kategori Kano: must have), sehingga SP2 dan SP3 tidak boleh gagal satu kali pun.
'''))

S.append(dict(sid='sejak-monev', tab='Penelusuran', num='B200 Sejarah · 1.1', label='Catatan Perbaikan Dokumen',
              title='Yang berubah sejak Monev, dan dasarnya', src='Sumber: [1]–[4], [11], [19]–[21], [28]', body='''
<table class="tbl">
<tr><th style="width:15%">Butir</th><th style="width:27%">Saat Monev (B100 Rev. 2)</th><th style="width:43%">Sekarang (B200 dan B300)</th><th style="width:15%">Dasar</th></tr>
<tr><td class="k">Mencari optimum</td><td>Model tunak dioptimasi pada skenario uji</td><td>Optimum dicari dengan IPOPT pada model terpadu; skenario menjadi himpunan uji D dan T27</td><td>B200 1.2; [11]</td></tr>
<tr class="z"><td class="k">Ukuran kinerja</td><td><i>Economic loss</i> pada model awal</td><td>Biaya operasi J dalam USD/jam (bahan bakar dan CO₂); kerugian = J − J_opt</td><td>B200 2.1, L2</td></tr>
<tr><td class="k">Model kilang</td><td>Model awal, persamaan keadaan SRK</td><td>Skala Hammerfest, Peng–Robinson, dibangun alat demi alat dengan 12 langkah</td><td>B200 L4</td></tr>
<tr class="z"><td class="k">Komposisi refrigeran</td><td>Dianggap tetap: bagian dari masalah utama</td><td>Variabel operasi lambat: FF-1/2/3 pada pengisian minimum, komposisi ditahan di x*(0) bila sumber komponen tersedia</td><td>B200 SP1(d)–(e); [28]</td></tr>
<tr><td class="k">Manfaat komposisi</td><td>2,22% pada model akademik (Tabel A5 B100)</td><td>0,90% (163,25 USD/jam) pada skala Hammerfest, dengan luas penukar kalor tetap dan batas motor LR aktif</td><td>B200 L4; [28]</td></tr>
<tr class="z"><td class="k">Rating motor</td><td>65/32/65 MWe</td><td>65/32/65 MW daya poros; satu sumber menulis MWe, sedang dikonfirmasi</td><td>B200 SP2; [19]–[21]</td></tr>
<tr><td class="k">Ketahanan</td><td>Tabel 8 B100; masukan Monev</td><td>SP8 baru: ketidakpastian model, uji batas, dan bias ±5% pada satu sensor</td><td>B200 SP8</td></tr>
</table>
''', notes='''
Angka 2,22% di Monev berasal dari model akademik 1 kmol/s. Pada model skala Hammerfest, luas penukar kalor dibatasi, batas motor LR dan batas kondensasi PR aktif, sehingga manfaat komposisi menjadi 0,90%. Arah pemodelan per alat (12 langkah) dan Peng–Robinson berasal dari arahan pembimbing industri.
'''))

SLIDES = S
