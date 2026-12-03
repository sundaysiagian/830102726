/* Per-equipment model equations, parameters with sources, model units for the in/out table, plausibility.
   Tokens in text: [KEY] → numbered citation from the Sources page, [asumsi] → assumption marker.
   All equations are steady state: every accumulation term d(·)/dt is zero. */
(function (root) {
  const EQX = {
    compressor: {
      eqs: [
        'Massa: F<sub>in</sub> = F<sub>out</sub> = F (steady state, tanpa akumulasi)',
        'Keluaran isentropik: s(T<sub>1</sub>, P<sub>1</sub>, z) = s(T<sub>2s</sub>, P<sub>2</sub>, z) → h<sub>2s</sub> (flash P–S) [SVNA]',
        'Keluaran nyata: h<sub>2</sub> = h<sub>1</sub> + (h<sub>2s</sub> − h<sub>1</sub>) / η<sub>s</sub> [SVNA]',
        'Daya poros: W = F · (h<sub>2</sub> − h<sub>1</sub>). Suhu keluar dari flash P–H pada (P<sub>2</sub>, h<sub>2</sub>)',
        'Constraint suction: T<sub>1</sub> − T<sub>dew</sub>(P<sub>1</sub>, z) ≥ 10 K'
      ],
      params: [
        ['Efisiensi isentropik η<sub>s</sub>', '0.90', '[JS2006]'],
        ['Superheat suction', '10 K', '[JS2006]'],
        ['Tekanan rendah, semua siklus', '2.0 bar', '[JS2006]'],
        ['PR: tekanan menengah / tinggi', '6.45 / 15.03 bar', '[JS2006]'],
        ['LR: tekanan tinggi', '20.58 bar', '[JS2006]'],
        ['SR: tekanan antara / tinggi', '28.38 / 56.99 bar', '[JS2006]'],
        ['Efisiensi motor dan drive', '1.0 (rugi tidak dihitung)', '[asumsi]']
      ],
      units: ['pr1', 'pr2', 'lr', 'sr1', 'sr2'],
      plaus: 'Total 10.86 MW pada 1 kmol/s, dibanding 10.896 MW di makalah [JS2006]. Diskalakan ke Hammerfest (×11.7), ini sekitar 127 MW kompresi, sesuai angka kilang [OGJ2007]. η<sub>s</sub> = 0.90 termasuk optimistis untuk mesin sentrifugal besar [asumsi]. Nilai yang lebih rendah menaikkan setiap daya dan suhu discharge secara sebanding.'
    },
    swcooler: {
      eqs: [
        'Energi: Q = F · (h<sub>in</sub> − h<sub>out</sub>), h<sub>out</sub> = h(T<sub>out</sub>, P<sub>in</sub> − ΔP<sub>sw</sub>, z)',
        'Pendinginan maksimum (aktif): T<sub>out</sub> = T<sub>sw</sub> + approach, laju air laut terbuka penuh [JS2006]',
        'Kondensasi penuh PR: P<sub>h,PR</sub> − ΔP<sub>sw</sub> ≥ P<sub>bubble</sub>(T<sub>out</sub>, z<sub>PR</sub>)',
        'Seluruh kilang: Σ Q<sub>sw</sub> = Σ W + F<sub>NG</sub>(h<sub>feed</sub> − h<sub>LNG</sub>) (dicek di peta aliran)'
      ],
      params: [
        ['Suhu keluar refrigeran', '11 °C', '[JS2006]'],
        ['Penurunan tekanan, seawater cooler', '0.5 bar', '[JS2006]'],
        ['Rentang suhu air laut di halaman Metode', '4–18 °C', '[asumsi]']
      ],
      units: ['swPR', 'swLR', 'swSRic', 'swSRac'],
      plaus: 'Kondensor PR membawa 18.7 dari 24.2 MW panas yang dibuang. Loop PR mengangkat panas dari kedua precooler ke air laut. Air laut Arktik adalah alasan kilang MFC bisa memakai tiga refrigeran campuran, bukan precooling propana [LINDE].'
    },
    pfhe: {
      eqs: [
        'Per core dan per level: Σ<sub>panas j</sub> F<sub>j</sub>(h<sub>j,in</sub> − h<sub>j,out</sub>) = F<sub>PR,core</sub>(h<sub>PR,out</sub> − h<sub>PR,valve</sub>)',
        'Katup sebelum core bersifat isentalpik: h<sub>PR,valve</sub> = h<sub>PR,cair masuk</sub>',
        'Keluaran PR: T<sub>PR,out</sub> = T<sub>dew</sub>(P<sub>level</sub>, z<sub>PR</sub>) + 10 K',
        'Pembagian menurut beban: F<sub>PR,NG</sub> = F<sub>PR,level</sub> · Q<sub>NG</sub> / (Q<sub>NG</sub> + Q<sub>refrigeran</sub>)',
        'Kelayakan: ΔT(Q) = T<sub>hot</sub>(Q) − T<sub>cold</sub>(Q) > 0 di setiap Q (composite curve, 60 titik)'
      ],
      params: [
        ['Keluaran NG, level MP', '−17.3 °C (makalah: 255.9 K)', '[JS2006]'],
        ['Keluaran NG, level LP', '−51.5 °C (makalah: 221.7 K)', '[JS2006]'],
        ['Penurunan tekanan, aliran panas', '0.5 bar per heat exchanger', '[JS2006]'],
        ['Penurunan tekanan, refrigeran mendidih', '0.2 bar', '[JS2006]'],
        ['Komposisi PR C₂ / C₃', '0.377 / 0.623', '[JS2006]'],
        ['Jenis core', 'Plate-fin aluminium brazed', '[CHART]']
      ],
      units: ['NGPC-MP', 'RPC-MP', 'NGPC-LP', 'RPC-LP'],
      plaus: 'NG precooler di level LP punya pinch 0.39 K. Ini layak, tetapi core nyata butuh beberapa kelvin supaya luasnya terbatas [asumsi]. Menaikkan suhu keluaran NG di level LP adalah salah satu keputusan optimizer, dan pinch ini akan menjadi pembatas di sana.'
    },
    lchx: {
      eqs: [
        'Sisi tube (3 aliran didinginkan): Q = F<sub>NG</sub>Δh<sub>NG</sub> + F<sub>LR</sub>Δh<sub>LR</sub> + F<sub>SR</sub>Δh<sub>SR</sub>, semuanya keluar pada suhu yang sama [JS2006]',
        'Sisi shell: Q = F<sub>LR</sub>(h<sub>LR,return</sub> − h<sub>LR,setelah JT</sub>), dengan h<sub>LR,setelah JT</sub> = h<sub>LR,keluar tube</sub>',
        'Laju LR mengikuti neraca ini: F<sub>LR</sub> = (F<sub>NG</sub>Δh<sub>NG</sub> + F<sub>SR</sub>Δh<sub>SR</sub>) / (Δh<sub>shell</sub> − Δh<sub>LR,tube</sub>)',
        'Return LR: T = T<sub>dew</sub>(2 bar, z<sub>LR</sub>) + 10 K. Kelayakan ΔT(Q) > 0'
      ],
      params: [
        ['Suhu keluaran NG / tube', '−74.9 °C (makalah: 196.1 K = −77.1 °C)', '[JS2006]'],
        ['Komposisi LR C₁ / C₂ / C₃', '0.045 / 0.860 / 0.095 (makalah 0.040 / 0.830 / 0.130. Dalam 0.035 darinya, semua approach positif dengan SRK)', '[JS2006]'],
        ['Tekanan tinggi / rendah LR', '20.58 / 2.0 bar', '[JS2006]'],
        ['Jenis heat exchanger', 'Spiral (coil)-wound, Linde, dibuat untuk Snøhvit', '[OGJ2007]']
      ],
      units: ['LCHX'],
      plaus: 'Coil-wound heat exchanger mengerjakan liquefaction di sebagian besar kilang LNG [AIRPROD]. Linde membuat unit untuk Snøhvit [OGJ2007]. Approach minimum 0.97 K ketat untuk desain, tetapi konsisten dengan makalah, yang mengoptimasi suhu keluaran heat exchanger secara bebas.'
    },
    schx: {
      eqs: [
        'Sisi tube (2 aliran didinginkan): Q = F<sub>NG</sub>Δh<sub>NG</sub> + F<sub>SR</sub>Δh<sub>SR</sub>',
        'Sisi shell: Q = F<sub>SR</sub>(h<sub>SR,return</sub> − h<sub>SR,setelah ekspansi</sub>)',
        'Spesifikasi produk (aktif): T<sub>LNG</sub> = −155 °C [JS2006]',
        'Return SR: T = T<sub>dew</sub>(2 bar, z<sub>SR</sub>) + 10 K. Kelayakan ΔT(Q) > 0'
      ],
      params: [
        ['Keluaran LNG', '−155 °C, ≈ 59.5 bar (makalah: 55.1 bar)', '[JS2006]'],
        ['Komposisi SR N₂ / C₁ / C₂', '0.062 / 0.506 / 0.432 (makalah 0.046 / 0.530 / 0.425)', '[JS2006]'],
        ['Tekanan antara / tinggi SR', '28.38 / 56.99 bar', '[JS2006]']
      ],
      units: ['SCHX'],
      plaus: 'N₂ ada di SR hanya supaya tekanan rendah tetap 2 bar pada −157 °C [JS2006]. Kompresor SR adalah konsumen terbesar (5.1 dari 10.9 MW). Subcooling dari −75 ke −155 °C adalah bagian refrigerasi yang paling mahal.'
    },
    jtvalve: {
      eqs: [
        'Isentalpik: h<sub>out</sub> = h<sub>in</sub> (tanpa kerja, tanpa panas) [SVNA]',
        'Tekanan keluar: P<sub>out</sub> = P<sub>low</sub> + ΔP<sub>cold</sub>',
        'Keadaan keluar dari flash P–H. Fraksi uap β dari Rachford–Rice: Σ<sub>i</sub> z<sub>i</sub>(K<sub>i</sub> − 1)/(1 + β(K<sub>i</sub> − 1)) = 0 [RR]',
        'Masukan harus cair saja (dicek): β<sub>in</sub> = 0'
      ],
      params: [
        ['Tekanan setelah katup', 'P<sub>low</sub> + 0.2 bar', '[JS2006]'],
        ['Nilai K', 'Rasio fugasitas SRK, K<sub>i</sub> = φ<sub>i</sub><sup>L</sup>/φ<sub>i</sub><sup>V</sup>', '[SOAVE]']
      ],
      units: ['lvMP', 'lvLP', 'jtLR', 'jtSR'],
      plaus: 'Fraksi uap setelah katup 1–6 %. Setiap refrigeran di-subcool sebelum diekspansi, jadi sebagian besar masih cair dan mendidih di heat exchanger. Itulah tujuan melewatkan refrigeran ke core yang lebih dingin lebih dulu.'
    },
    drum: {
      eqs: [
        'Total: F = V + L. Komponen: F z<sub>i</sub> = V y<sub>i</sub> + L x<sub>i</sub>',
        'Kesetimbangan: y<sub>i</sub> = K<sub>i</sub>(T, P, x, y) x<sub>i</sub>, dari fugasitas yang sama (SRK) [SOAVE]',
        'Fraksi uap β = V/F dari Rachford–Rice [RR]. Adiabatik: h<sub>F</sub>F = h<sub>V</sub>V + h<sub>L</sub>L',
        'Steady state: level dan tekanan konstan, dM/dt = F<sub>in</sub> − F<sub>out</sub> = 0. Versi dinamik mempertahankan suku ini dan hanya diperlukan untuk menyetel pengendali level.'
      ],
      params: [
        ['Tekanan separator (LR, SR)', '2.2 bar', '[JS2006]'],
        ['Holdup bejana, setpoint level', 'tidak diperlukan pada steady state', '[asumsi]']
      ],
      units: [],
      special: 'separators',
      plaus: 'Di coil-wound heat exchanger, uap dan cairan yang sudah dipisahkan diumpankan lewat distributor terpisah ke shell supaya bundel terbasahi merata. Setelah itu kedua fasa mendidih bersama [AIRPROD].'
    },
    takeoff: {
      eqs: [
        'Hukum rasio: F<sub>make-up</sub> = r · F<sub>wild</sub> (wild = sirkulasi refrigeran, diukur) [SEBORG]',
        'Satu katup per rasio, di jalur make-up. Pengendali laju menggerakkannya supaya mencapai r · F<sub>wild</sub> [SEBORG]',
        'Steady state: make-up = kehilangan. Pandangan komposisi di model: z<sub>loop</sub> = (1 − r) z<sub>loop,0</sub> + r z<sub>source</sub>, r = fraksi inventori yang diganti',
        'Setiap batas fasa (superheat, kondensasi, pinch) dihitung ulang dengan z<sub>loop</sub> yang baru'
      ],
      params: [
        ['Sumber FF-1: NG di masukan liquefaction SWHE', 'komposisi umpan N₂ / C₁ / C₂ / C₃ 0.0275 / 0.888 / 0.057 / 0.0275', '[JS2006]'],
        ['Sumber FF-2: NG di masukan subcooling SWHE', 'komposisi sama (tidak ada pemisahan di jalur NG model)', '[JS2006]'],
        ['Sumber FF-3: System 27 (nitrogen removal), produk cair tanpa N₂', '0 / 0.913 / 0.059 / 0.028 (umpan dengan N₂ dikeluarkan)', '[STATOIL25]'],
        ['Rasio r kasus dasar', '0 / 0 / 0', '[asumsi]'],
        ['Keluaran yang menjaga inventori setiap loop tetap (vent / bleed)', 'masih harus diidentifikasi di gambar', '[asumsi]']
      ],
      units: [],
      special: 'ratio',
      plaus: 'Komposisi adalah salah satu dari 13 derajat kebebasan optimasi Jensen &amp; Skogestad (9 komposisi), tetapi ditahan tetap saat operasi [JS2006]. Ratio controller adalah pegangan kilang untuk mengaturnya.'
    },
    expander: {
      eqs: ['h<sub>out</sub> = h<sub>in</sub> − η(h<sub>in</sub> − h<sub>out,s</sub>). W = F(h<sub>in</sub> − h<sub>out</sub>) [SVNA]'],
      params: [['Efisiensi expander', '0.80', '[asumsi]'], ['Expander SR di kasus dasar', 'mati (katup JT mengambil seluruh penurunan tekanan)', '[JS2006]']],
      units: [],
      plaus: 'Expander LNG berada setelah batas model. Expander SR bisa dinyalakan di halaman Model.'
    },
    gtg: {
      eqs: [
        'Kebutuhan listrik: W<sub>el</sub> = Σ W<sub>comp</sub> / η<sub>drive</sub> − W<sub>expander</sub> − P<sub>grid</sub>, P<sub>grid</sub> = 0',
        'Bahan bakar: Q<sub>fuel,LHV</sub> = W<sub>el</sub> / η<sub>GT</sub>. Q<sub>fuel,HHV</sub> = 1.109 · Q<sub>fuel,LHV</sub>',
        'CO₂: ṁ<sub>CO₂</sub> = EF · Q<sub>fuel,HHV</sub>'
      ],
      params: [
        ['Efisiensi turbin gas η<sub>GT</sub> (LM6000, simple cycle)', '0.40 (data sheet 39.3–41.3 %)', '[GELM6000]'],
        ['HHV / LHV', '1.109', '[ETB]'],
        ['Faktor emisi EF', '53.06 kg CO₂ / MMBtu (HHV)', '[EPA]'],
        ['Harga gas', '9 USD / MMBtu', '[asumsi]'],
        ['Harga izin emisi EU', '86.69 EUR / t', '[PLATTS]'],
        ['Kurs', '1.10 USD / EUR', '[FX]']
      ],
      units: [],
      plaus: 'Lima unit LM6000PD masing-masing sekitar 43 MW menggerakkan seluruh kilang [GE2004]. Perkiraan kompresi kita 127 MW masuk ke dalamnya, dengan sisa untuk utilitas.'
    }
  };
  root.EQX = EQX;
})(typeof window !== 'undefined' ? window : globalThis);
