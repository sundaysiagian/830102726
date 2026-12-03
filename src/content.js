/* Equipment knowledge base: physics, inputs/outputs, constraints, phase behaviour. */
(function (root) {
  const EQ = {
    compressor: {
      title: 'Kompresor refrigeran',
      count: '5 casing: PR (casing LP + HP), LR (1), SR (2 tingkat dengan intercooler)',
      what: 'Kompresor sentrifugal menaikkan tekanan uap refrigeran yang keluar dari heat exchanger, supaya refrigeran nanti bisa membuang panas ke air laut pada suhu di atas suhu air laut. Hampir semua energi yang dibeli kilang masuk di sini.',
      physics: [
        'Neraca energi aliran tunak: daya poros W = F·(h₂ − h₁). Untuk mesin ideal (isentropik) s₂ = s₁. Mesin nyata butuh kerja lebih besar: h₂ = h₁ + (h₂ₛ − h₁)/η, dengan η efisiensi isentropik (90 % di Jensen dan Skogestad).',
        'Kerja naik bersama rasio tekanan P₂/P₁ dan suhu suction. Tekanan suction yang lebih rendah (penguapan lebih dingin) atau tekanan discharge yang lebih tinggi (air laut lebih hangat) sama-sama menambah daya.',
        'Impeller hanya tahan uap. Tetesan cairan mengikis sudu. Itu sebabnya setiap suction punya knock-out drum dan uap harus datang dalam keadaan superheated.',
        'Di Hammerfest kompresor digerakkan motor listrik (kilang LNG all-electric). P&ID menunjukkan pengendali kecepatan (SC) dan pengendali daya (JC) di setiap motor.'
      ],
      inputs: ['Uap superheated dari suction drum (T₁, P₁, laju F, komposisi z)', 'Daya poros dari motor listrik (kecepatan adalah masukan yang dimanipulasi)'],
      outputs: ['Uap panas bertekanan tinggi (T₂, P₂) ke seawater cooler', 'Kebutuhan daya listrik → bahan bakar yang dibakar di turbin gas → biaya dan CO₂ di J'],
      constraints: [
        ['Superheat di suction ≥ 10 K (+ margin)', 'Menjaga uap suction jauh dari titik embunnya supaya tidak ada cairan di impeller. Di Jensen dan Skogestad batas ini aktif di keempat suction.'],
        ['Batas surge (laju minimum pada head tertentu)', 'Di bawah batas ini aliran berbalik secara periodik dan merusak mesin. Katup recycle anti-surge melindunginya. Belum ada di model steady state kita.'],
        ['Stonewall / choke (laju maksimum)', 'Laju tidak bisa melewati batas sonik di impeller.'],
        ['Kecepatan maksimum dan rating daya motor', 'Batas mekanis dan kapasitas power island (5 × turbin gas ISO ~43 MW untuk seluruh kilang).'],
        ['Tekanan dan suhu discharge maksimum', 'Tekanan desain casing dan seawater cooler.']
      ],
      phase: 'Uap masuk dan uap keluar. Discharge berada jauh di atas titik embunnya. Oleh karena itu, saat didinginkan, superheat dibuang dulu (desuperheating), baru setelah itu bisa mengembun.',
      calc: 'compressor'
    },
    swcooler: {
      title: 'Seawater cooler dan kondensor',
      count: '6 di gambar: feed gas cooler, kondensor PR (2 seri), LR cooler, SR intercooler dan aftercooler',
      what: 'Heat exchanger shell-and-tube yang membuang panas yang dipompa oleh siklus refrigerasi ke air laut. Air laut di Melkøya adalah heat sink seluruh kilang, jadi suhunya menentukan seberapa keras kompresor harus bekerja.',
      physics: [
        'Neraca energi: Q = F·(h_in − h_out). h_out ditentukan oleh suhu keluar T_out ≈ T_sw + approach.',
        'Refrigeran precooling (etana/propana) diembunkan di sini. Campuran mengembun dalam rentang suhu, dari titik embun sampai titik gelembung pada tekanan itu.',
        'Supaya keluar dalam keadaan cair penuh pada T_out, tekanan PR minimal sama dengan tekanan gelembungnya pada T_out. Itulah sebabnya tekanan kondensasi mengikuti suhu air laut.',
        'LR dan SR hanya didinginkan di sini dan tetap berupa uap. Keduanya terlalu ringan untuk mengembun pada suhu air laut. Keduanya baru mengembun nanti di precooler dan liquefaction heat exchanger.'
      ],
      inputs: ['Discharge kompresor yang panas (uap)', 'Air laut pada T_sw (disturbance: suhu Laut Barents berubah menurut musim)'],
      outputs: ['PR: cairan jenuh atau subcooled pada T_sw + approach', 'LR, SR: uap yang sudah didinginkan pada T_sw + approach', 'Panas ke laut'],
      constraints: [
        ['T_out ≥ T_sw + approach minimum', 'Panas hanya bisa mengalir dari yang panas ke yang dingin.'],
        ['PR keluar dalam keadaan mengembun penuh (h_out ≤ h_bubble)', 'PR dua fasa di masukan heat exchanger akan membuat thermosiphon drum kekurangan cairan. Ini mengikat tekanan tinggi PR ke suhu air laut.'],
        ['Laju air laut maksimum (kapasitas pompa)', 'Jensen dan Skogestad menganggap “pendinginan maksimum” aktif di 4 lokasi.'],
        ['Getaran tube dan fouling', 'Hammerfest pernah berkali-kali shutdown karena kegagalan tube di seawater exchanger yang baru (getaran akibat aliran).']
      ],
      phase: 'PR: uap superheated → titik embun → dua fasa → titik gelembung → cair. LR/SR: uap → uap yang lebih dingin.',
      calc: 'seawater'
    },
    pfhe: {
      title: 'Precooling heat exchanger (plate-fin aluminium brazed)',
      count: '2 core di gambar: NG precooler dan refrigerant precooler (LR + SR), masing-masing dilayani thermosiphon drum MP dan LP',
      what: 'Mendinginkan gas umpan dan dua refrigeran yang lebih dingin daripada suhu air laut sampai sekitar −50 °C, memakai refrigeran precooling yang mendidih di dua level tekanan.',
      physics: [
        'Setiap aliran panas melepas Q = F·(h_in − h_out). PR yang mendidih menyerap Q yang sama (neraca energi per heat exchanger).',
        'Di Hammerfest ada dua core terpisah: NG precooler (hanya NG) dan refrigerant precooler (LR, SR, dan PR cair). Model membagi laju PR ke keduanya menurut beban dan mengecek pinch masing-masing.',
        'Dua level tekanan (MP ≈ 6.5 bar, LP ≈ 2 bar di Jensen dan Skogestad) memberi dua rentang suhu didih. Kurva pendinginan gas jadi lebih dekat diikuti daripada dengan satu level sehingga beda suhu yang terbuang lebih sedikit.',
        'Thermosiphon drum: PR cair mengalir karena gravitasi dari drum ke core, sebagian mendidih, lalu campuran dua fasa naik kembali ke drum. Katup kendali level yang mengisi drum adalah tempat tekanan turun, jadi katup itu bekerja sebagai katup JT.',
        'Beda suhu sepanjang heat exchanger: ΔT(Q) = T_hot(Q) − T_cold(Q). Nilai minimumnya (pinch) harus tetap positif di semua titik, tidak hanya di kedua ujung.'
      ],
      inputs: ['Panas: gas umpan, PR cair, uap LR, uap SR (semuanya ≈ T_sw)', 'Dingin: PR dari drum MP dan LP'],
      outputs: ['NG pada ≈ −50 °C ke liquefaction SWHE', 'LR mengembun sebagian atau penuh, SR mengembun sebagian', 'Uap PR MP dan LP ke suction drum kompresor'],
      constraints: [
        ['Approach minimum ΔT_min > 0 sepanjang heat exchanger', 'Temperature cross membuat beban yang ditetapkan mustahil dicapai. Dalam praktik dibutuhkan beberapa kelvin supaya luasnya terbatas.'],
        ['Superheat uap PR ≥ 10 K di keluaran heat exchanger', 'Melindungi kompresor (lihat kompresor).'],
        ['Beda suhu maksimum antar-aliran', 'Core aluminium brazed bisa retak karena tegangan termal lokal yang besar.'],
        ['Level drum di antara batasnya', 'Terlalu rendah: core kering. Terlalu tinggi: cairan terbawa ke kompresor.']
      ],
      phase: 'NG: gas mendingin. Pada sekitar −50 °C dan 60 bar komponen terberatnya mulai mengembun (model SRK kita memberi ≈ 4 % cairan pada −51.5 °C). Di kilang, scrub column membuangnya di sini. Di model kita umpan dianggap sudah di-scrub. LR mengembun, SR mengembun sebagian, PR mendidih.',
      calc: 'hx:PCHX1|PCHX2'
    },
    lchx: {
      title: 'Liquefaction SWHE (spiral-wound)',
      count: '1 di gambar (kotak kiri dengan kumparan ungu, merah, dan kuning)',
      what: 'Mencairkan gas yang sudah didinginkan dari sekitar −50 °C sampai sekitar −80 °C pada sekitar 60 bar. Refrigeran liquefaction (LR) mendidih di sisi shell. NG, LR, dan SR mengalir di bundel tube.',
      physics: [
        'Spiral-wound heat exchanger: banyak tube digulung mengelilingi inti, dan refrigeran di sisi shell turun sebagai lapisan tipis sambil menguap.',
        'Loop LR di dalam heat exchanger: LR di-subcool di bundel tube-nya sendiri, di-flash di katup JT, dipisahkan di drum, lalu kedua fasanya diumpankan ke puncak shell dan mendidih sambil turun. Ini loop yang mendinginkan dirinya sendiri.',
        'Pada 60 bar gas berada di atas cricondenbar-nya. Oleh karena itu, gas tidak mendidih atau mengembun pada satu suhu. Entalpinya turun terus-menerus dan densitasnya naik dari seperti gas menjadi seperti cairan.'
      ],
      inputs: ['NG hasil precooling (kuning) pada ≈ −52 °C, 96 % uap', 'LR cair dan SR (dua fasa/cair) dari precooling', 'LR setelah katup JT ke sisi shell'],
      outputs: ['NG cair pada ≈ −75 °C (emas) ke subcooling SWHE', 'SR yang di-subcool sampai ≈ −80 °C', 'LR yang sudah menguap ke suction drum LR'],
      constraints: [
        ['ΔT_min > 0 sepanjang heat exchanger', 'Komposisi yang dipublikasikan Jensen dan Skogestad memberi temperature cross −2.3 K dengan model SRK kita. Kasus dasar menggeser komposisi LR/SR dalam ±0.1 sehingga semua approach positif (di sini 0.97 K).'],
        ['Superheat LR ≥ 10 K di keluaran shell', 'Perlindungan kompresor.'],
        ['Level separator', 'Mengumpankan cairan dan uap ke distributor shell dengan rasio yang tepat.']
      ],
      phase: 'LR: cair → (JT) dua fasa ≈ 4 % uap → mendidih → uap superheated. NG: fluida superkritis yang rapat seperti gas → rapat seperti cairan, tanpa titik didih.',
      calc: 'hx:LCHX'
    },
    schx: {
      title: 'Subcooling SWHE (spiral-wound)',
      count: '1 di gambar (kotak kanan dengan kumparan merah dan kuning)',
      what: 'Men-subcool gas cair dari sekitar −80 °C sampai −155 °C, supaya hanya sedikit yang ter-flash saat tekanannya diturunkan ke tangki.',
      physics: [
        'Konstruksinya sama dengan liquefaction heat exchanger. Refrigeran subcooling (N₂/metana/etana) di-subcool di bundel tube-nya, diekspansi di liquid expander (dan bypass JT), dipisahkan, lalu mendidih di sisi shell.',
        'Makin dingin LNG keluar, makin sedikit gas yang ter-flash nanti (end flash, di luar batas kita), tetapi kompresor SR butuh kerja lebih besar.'
      ],
      inputs: ['NG2 pada ≈ −80 °C', 'SR dari liquefaction heat exchanger', 'SR setelah expander/JT ke sisi shell'],
      outputs: ['Produk LNG: cairan subcooled pada −155 °C, batas model', 'SR yang sudah menguap ke suction drum SR'],
      constraints: [
        ['T_LNG ≤ −155 °C', 'Spesifikasi produk di keluaran (active constraint: lebih dingin menambah daya, lebih hangat memberi flash terlalu banyak).'],
        ['ΔT_min > 0', 'Kelayakan heat exchanger.'],
        ['Superheat SR ≥ 10 K', 'Perlindungan kompresor.']
      ],
      phase: 'SR: cair → dua fasa setelah ekspansi → mendidih mulai sekitar −156 °C → uap superheated pada sekitar −81 °C.',
      calc: 'hx:SCHX'
    },
    jtvalve: {
      title: 'Katup JT (choke) dan katup kendali level',
      count: '4 fungsi JT di model (PR MP, PR LP, LR, SR) + katup bypass di sekitar kedua expander',
      what: 'Katup menurunkan tekanan refrigeran tanpa mengambil kerja. Sebagian cairan ter-flash menjadi uap dan suhunya turun ke suhu didih pada tekanan yang baru. Di sinilah efek refrigerasi dibuat.',
      physics: [
        'Isentalpik: h_out = h_in (tanpa kerja, kehilangan panas diabaikan).',
        'Keluarannya dicari dengan flash P–h: pada tekanan yang lebih rendah, cari T dan fraksi uap β sehingga entalpinya sama dengan entalpi masuk.',
        'Makin subcooled cairan yang masuk, makin kecil β setelah katup dan makin banyak cairan yang tersisa untuk mendidih di heat exchanger.'
      ],
      inputs: ['Cairan refrigeran subcooled (T, P_high)', 'Bukaan katup (satu derajat kebebasan)'],
      outputs: ['Refrigeran dua fasa yang dingin pada P_low (T turun ke suhu gelembung/didih)'],
      constraints: [
        ['Bukaan 0–100 %', 'Bisa jenuh. Di Hammerfest katup ini digerakkan pengendali level drum.'],
        ['Cairan di masukan', 'Uap di masukan memberi efek refrigerasi yang buruk dan aliran yang tidak stabil.']
      ],
      phase: 'Cair → dua fasa. Contoh dari titik nominal: LR dari −77.1 °C, 18.6 bar ke 2.2 bar memberi −82.1 °C dan 4 % uap.',
      calc: 'valve'
    },
    expander: {
      title: 'Liquid expander dengan generator (SR dan LNG)',
      count: '2 di gambar: expander SR (merah) dan expander LNG (emas), masing-masing dengan generator (G) dan katup bypass JT paralel',
      what: 'Turbin hidraulik menggantikan sebagian penurunan tekanan di katup. Turbin mengambil kerja dari cairan, jadi cairan keluar lebih dingin dan dengan flash lebih sedikit daripada setelah katup, dan generator mengembalikan listrik.',
      physics: [
        'Ekspansi isentropik dengan efisiensi η: h_out = h_in − η·(h_in − h_out,s). Daya yang diperoleh W = F·(h_in − h_out).',
        'Dibanding katup (h_out = h_in), entalpi keluar yang lebih rendah berarti fraksi uap setelah ekspansi lebih kecil.',
        'Ini salah satu perbedaan praktis dari model MFC akademik Jensen dan Skogestad, yang hanya memakai katup.'
      ],
      inputs: ['Cairan subcooled bertekanan tinggi', 'Kecepatan/beban yang diatur generator'],
      outputs: ['Cairan (sedikit flash) pada tekanan lebih rendah', 'Daya listrik ke jaringan kilang'],
      constraints: [
        ['Keluaran tetap sebagian besar cair', 'Uap di dalam turbin menurunkan efisiensi dan bisa merusak. Katup bypass mengambil sisa penurunan tekanan.'],
        ['Batas kecepatan', 'Batas generator dan bantalan.']
      ],
      phase: 'Cair → cair dengan sedikit fraksi uap. Expander LNG berada setelah batas model. Expander SR bisa dinyalakan (mati di kasus dasar, katup JT mengambil seluruh penurunan tekanan).',
      calc: 'expander'
    },
    drum: {
      title: 'Drum: akumulator, thermosiphon drum, separator, suction drum',
      count: 'Akumulator PR, 4 thermosiphon drum PR, 2 unit samping PR, 3 suction drum kompresor, separator LR dan SR',
      what: 'Bejana tempat uap dan cairan terpisah karena gravitasi. Drum menyimpan inventori, menentukan fasa yang keluar dari setiap nozzle, dan melindungi alat.',
      physics: [
        'Neraca komponen: F·z = L·x + V·y, dan uap serta cairan keluar dalam kesetimbangan (T dan P sama, fugasitas sama).',
        'Level cairan adalah variabel integrasi: aliran masuk dikurangi aliran keluar mengubah level. Level harus dikendalikan (pengendali level di P&ID).',
        'Inventori refrigeran (charge) sebagian besar ada di drum ini. Jensen dan Skogestad menghitung 3 derajat kebebasan “active charge”.'
      ],
      inputs: ['Refrigeran dua fasa atau cair'],
      outputs: ['Uap jenuh (atas)', 'Cairan jenuh (bawah)'],
      constraints: [
        ['Level di antara alarm rendah dan tinggi', 'Rendah: gas lolos ke bawah. Tinggi: cairan terbawa ke kompresor.'],
        ['Suction drum: tidak ada cairan ke kompresor', 'Perlindungan terakhir sebelum impeller.']
      ],
      phase: 'Memisahkan aliran dua fasa menjadi uap dan cairan yang setimbang.',
      calc: null
    },
    nru: {
      title: 'Kolom nitrogen removal (NRU) dan end flash',
      count: 'Kolom packed pada sekitar 1.3 bar dan −158 °C (angka di P&ID), reboiler dipanaskan LNG, heat exchanger gas end-flash',
      what: 'Setelah expander, LNG berada pada tekanan rendah. Nitrogen adalah komponen paling volatil, jadi paling dulu ter-flash. Kolom ini membuang nitrogen dari LNG supaya produk memenuhi spesifikasi jual, dan gas kaya nitrogen dipakai sebagai bahan bakar.',
      physics: [
        'Flash tekanan rendah: pada 1.3 bar LNG mendidih sekitar −160 °C. Uapnya kaya N₂ dan metana.',
        'Reboiler memakai LNG masuk yang lebih hangat sebagai sumber panas (integrasi panas) untuk mendidihkan cairan di dasar dan membuang lebih banyak N₂.',
        'Gas end-flash dipanaskan terhadap dirinya sendiri (pemulihan dingin) lalu dikirim ke sistem fuel gas. Ini menghubungkan ujung dingin kilang ke turbin gas: gas flash yang dibakar adalah gas yang tidak dijual.',
        'Model kita memperlakukannya sebagai satu flash kesetimbangan (penyederhanaan).'
      ],
      inputs: ['LNG subcooled dari expander'],
      outputs: ['Produk LNG ke tangki', 'Gas end-flash kaya N₂ ke fuel gas / kompresi (system 27)'],
      constraints: [
        ['Kandungan N₂ di LNG sesuai spesifikasi jual', 'Batas tepatnya tidak ada di gambar, perlu dikonfirmasi.'],
        ['Gas end-flash ≤ kebutuhan fuel gas', 'Kelebihan gas flash harus dikompresi ulang atau dibakar di flare.']
      ],
      phase: 'Cairan subcooled → cairan mendidih pada 1.3 bar. Uapnya kaya N₂.',
      calc: 'expander'
    },
    scrub: {
      title: 'Scrub column (pemisahan hidrokarbon berat)',
      count: 'Kolom dengan reboiler, reflux drum, dan pompa (garis cokelat)',
      what: 'Memisahkan hidrokarbon yang lebih berat yang bisa membeku atau yang dijual sebagai kondensat/LPG. Kolom ini berada di luar lingkup System 25 yang dimodelkan dan ditampilkan abu-abu sebagai orientasi.',
      physics: ['Distilasi pada sekitar 60 bar di antara dua tahap precooling. Produk atasnya adalah gas ringan (kuning) yang masuk ke liquefaction.'],
      inputs: ['Umpan hasil precooling yang sebagian mengembun'],
      outputs: ['Gas ringan ke liquefaction', 'Kondensat ke fraksionasi (system 26/27)'],
      constraints: [['Di luar lingkup yang dimodelkan', 'Umpan ke System 25 dianggap sudah di-scrub.']],
      phase: 'Distilasi dua fasa.',
      calc: null
    },
    takeoff: {
      title: 'Ratio control: make-up refrigeran',
      count: '3 ratio controller (FF), masing-masing satu katup: NG → LR di liquefaction SWHE, NG → SR di subcooling SWHE, System 27 → PR di jalur precooling',
      what: 'Pengendali rasio menjaga laju make-up sebanding dengan sirkulasi refrigeran: setpoint F_make-up = r · F_refrigerant. Laju yang diukur adalah laju “wild”. Pengendali menggerakkan satu katup, yaitu katup di jalur make-up. Make-up mengganti refrigeran yang hilang lewat seal dan vent, dan merupakan cara operator menggeser komposisi loop, yang di model akademik dianggap pilihan desain yang tetap.',
      physics: [
        'Pencampuran: komposisi loop yang baru z_new = (1 − r)·z_ref + r·z_gas, dengan r fraksi inventori loop yang diganti.',
        'Gas umpan kaya metana. Jadi menambahkannya menurunkan suhu gelembung dan suhu embun refrigeran pada tekanan tertentu (campuran lebih ringan).',
        'Refrigeran yang lebih ringan mendidih lebih dingin pada tekanan yang sama, tetapi butuh tekanan lebih tinggi untuk mengembun. Setiap batas fasa (superheat, kondensasi penuh, approach temperature) ikut bergeser bersama r.'
      ],
      inputs: ['FF-1: NG di masukan liquefaction SWHE. FF-2: NG di masukan subcooling SWHE. FF-3: produk cair tanpa N₂ dari System 27 (nitrogen removal)', 'Setpoint rasio r', 'Sirkulasi refrigeran yang diukur (laju wild)'],
      outputs: ['Loop refrigeran dengan komposisi yang bergeser'],
      constraints: [
        ['Batas komposisi', 'Setiap fraksi mol boleh bergeser dalam ±0.1 dari nilai dasarnya. Kotak ±0.01 terlalu sempit: 3 dari 5 koordinat berakhir di tepinya.'],
        ['Batas fasa bergeser bersama komposisi', 'Hitung ulang superheat, tekanan kondensasi, dan pinch setiap kali r berubah.']
      ],
      phase: 'Menggeser seluruh phase envelope refrigeran. Coba di halaman Termodinamika dan model.',
      calc: 'takeoff'
    },
    gtg: {
      title: 'Power island: generator turbin gas dan motor',
      count: '5 turbin gas GE LM6000PD, masing-masing 43 MW pada kondisi ISO (di luar System 25). Motor listrik di setiap kompresor',
      what: 'Kompresor digerakkan motor listrik. Saat ini listriknya berasal dari lima turbin gas di Melkøya yang membakar gas kilang sendiri. Listrik dari daratan (Snøhvit Future, operasi elektrik mulai 2030) ditetapkan nol di kasus dasar.',
      physics: [
        'Bahan bakar yang dibutuhkan: Q_fuel,LHV = W_el / η_GT. Turbin kelas LM6000 mencapai sekitar 39–41 % (LHV) dalam simple cycle pada kondisi ISO.',
        'Gas dibeli dan dijual atas dasar higher heating value (HHV) dalam MMBtu: Q_fuel,HHV = 1.109·Q_fuel,LHV, dan 1 MWh = 3.412 MMBtu.',
        'CO₂ dari pembakaran gas alam: 53.06 kg per MMBtu (HHV). Biayanya dibayar lewat EU ETS (Norwegia membebaskan instalasi ETS dari pajak CO₂ domestiknya mulai Maret 2026).',
        'Generator expander mengembalikan daya sehingga bahan bakar yang dibakar berkurang.'
      ],
      inputs: ['Fuel gas sendiri (termasuk gas end-flash)', 'Udara'],
      outputs: ['Listrik ke motor', 'CO₂ di gas buang', 'Pemulihan panas hot-oil untuk panas proses'],
      constraints: [
        ['Daya yang tersedia (5 unit, bergantung pada kondisi lingkungan)', 'Jensen dan Skogestad menguji batas daya 90–100 %.'],
        ['Impor listrik = 0 di kasus dasar', 'Pasokan dari daratan terbatas.']
      ],
      phase: '—',
      calc: 'econ'
    }
  };
  const ORDER = ['compressor', 'swcooler', 'pfhe', 'lchx', 'schx', 'jtvalve', 'drum', 'takeoff', 'expander', 'gtg'];
  root.CONTENT = { EQ, ORDER };
})(typeof window !== 'undefined' ? window : globalThis);
