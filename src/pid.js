/* Snøhvit System 25 (liquefaction) simplified flowsheet (Statoil drawing, SAT a.s, rev 0).
   Layout follows the original sheet (coordinates in a 1820 x 1340 frame).
   Equipment carries descriptive ids.
   Each element: eq = equipment page it opens; st = model state key used for live T/P on hover. */
(function (root) {
  const L = []; // lines
  const E = []; // equipment
  const T = []; // text labels
  const ln = (cls, pts, o = {}) => L.push(Object.assign({ cls, pts }, o));
  const eq = (type, id, x, y, o = {}) => E.push(Object.assign({ type, id, x, y }, o));
  const tx = (x, y, s, o = {}) => T.push(Object.assign({ x, y, s }, o));

  // ---------- Feed (left). Scrub column removed from scope: feed goes straight to liquefaction ----------
  ln('feed', [[60, 268], [235, 268], [235, 300]], { name: 'Gas umpan kering dari pretreatment', st: 'feed', arrow: true });
  eq('cooler', 'feed-sw', 235, 318, { eq: 'swcooler', name: 'Seawater cooler gas umpan' });
  ln('feed', [[235, 336], [235, 572]], { name: 'Gas umpan ke NG precooler', st: 'feed', arrow: true });
  ln('feed', [[235, 670], [235, 780], [450, 780], [450, 1065], [735, 1065], [735, 1012]], { name: 'NG hasil precooling ke sisi tube liquefaction SWHE', st: 'ng2', arrow: true, key: 'ng1line' });
  tx(60, 255, 'Gas umpan kering');
  // ---------- Precooling cycle (blue) ----------
  eq('pfhe', 'pc-ng', 215, 570, { w: 75, h: 100, eq: 'pfhe', name: 'NG precooler (plate-fin, dua level tekanan PR)' });
  eq('pfhe', 'pc-ref', 470, 570, { w: 150, h: 100, eq: 'pfhe', name: 'Refrigerant precooler (plate-fin): mendinginkan LR dan SR' });
  eq('drumV', 'td1', 312, 555, { eq: 'drum', name: 'Thermosiphon drum PR, level MP (NG precooler)', h: 50 });
  eq('drumV', 'td2', 318, 690, { eq: 'drum', name: 'Thermosiphon drum PR, level LP (NG precooler)', h: 50 });
  eq('drumV', 'td3', 640, 560, { eq: 'drum', name: 'Thermosiphon drum PR, level MP (refrigerant precooler)', h: 50 });
  eq('drumV', 'td4', 628, 690, { eq: 'drum', name: 'Thermosiphon drum PR, level LP (refrigerant precooler)', h: 50 });
  eq('valve', 'lv1', 280, 560, { eq: 'jtvalve', name: 'Katup level control PR (MP), berfungsi sebagai katup JT' });
  eq('valve', 'lv2', 282, 700, { eq: 'jtvalve', name: 'Katup level control PR (LP), berfungsi sebagai katup JT' });
  eq('valve', 'lv3', 609, 560, { eq: 'jtvalve', name: 'Katup level control PR (MP), berfungsi sebagai katup JT' });
  eq('valve', 'lv4', 603, 700, { eq: 'jtvalve', name: 'Katup level control PR (LP), berfungsi sebagai katup JT' });
  eq('drumH', 'pr-acc', 665, 215, { eq: 'drum', name: 'Akumulator PR (refrigeran precooling yang terkondensasi)' });
  eq('auxhx', 'pr-aux1', 485, 360, { eq: 'drum', name: 'Flash drum PR dengan side exchanger (fungsi perlu dikonfirmasi)' });
  eq('auxhx', 'pr-aux2', 635, 360, { eq: 'drum', name: 'Flash drum PR dengan side exchanger (fungsi perlu dikonfirmasi)' });
  eq('cooler', 'pr-c1', 1035, 185, { eq: 'swcooler', name: 'Desuperheater/kondensor air laut PR (1)' });
  eq('cooler', 'pr-c2', 800, 185, { eq: 'swcooler', name: 'Kondensor air laut PR (2)' });
  eq('drumV', 'pr-sd-mp', 965, 395, { eq: 'drum', name: 'Suction drum PR, MP', h: 60 });
  eq('drumV', 'pr-sd-lp', 965, 555, { eq: 'drum', name: 'Suction drum PR, LP', h: 60 });
  eq('comp', 'pr-k1', 1112, 625, { eq: 'compressor', name: 'Kompresor PR, casing LP', pw: 'pr1', below: true });
  eq('comp', 'pr-k2', 1152, 625, { eq: 'compressor', name: 'Kompresor PR, casing MP/HP', pw: 'pr2' });
  eq('motor', 'pr-m', 1062, 650, { eq: 'gtg', name: 'Motor listrik dengan kontrol kecepatan (SC) dan daya (JC)' });
  // liquid distribution
  ln('pr', [[640, 232], [615, 232], [615, 310], [455, 310], [455, 345]], { name: 'PR terkondensasi dari akumulator', st: 'prLiq', arrow: true });
  ln('pr', [[615, 310], [615, 345]], { name: 'PR terkondensasi', st: 'prLiq', arrow: true });
  ln('pr', [[455, 400], [455, 450], [255, 450], [255, 560], [300, 560]], { name: 'PR cair ke drum MP NG precooler', st: 'prSub1', arrow: true });
  ln('pr', [[255, 560], [255, 700], [306, 700]], { name: 'PR cair ke drum LP NG precooler', st: 'prSub1', arrow: true });
  ln('pr', [[600, 400], [590, 400], [590, 560], [628, 560]], { name: 'PR cair ke drum MP refrigerant precooler', st: 'prSub1', arrow: true });
  ln('pr', [[590, 560], [590, 700], [616, 700]], { name: 'PR cair ke drum LP refrigerant precooler', st: 'prSub2', arrow: true });
  // thermosiphon loops (drum <-> exchanger)
  ln('pr', [[312, 580], [312, 600], [290, 600]], { name: 'PR cair ke heat exchanger (MP), mendidih', st: 'prJT1', thin: true, arrow: true });
  ln('pr', [[290, 620], [372, 620], [372, 545], [324, 545]], { name: 'PR dua fasa kembali ke drum (MP)', st: 'prJT1', thin: true, arrow: true });
  ln('pr', [[318, 715], [318, 655], [290, 655]], { name: 'PR cair ke heat exchanger (LP), mendidih', st: 'prJT2', thin: true, arrow: true });
  ln('pr', [[640, 585], [640, 610], [620, 610]], { name: 'PR cair ke heat exchanger (MP), mendidih', st: 'prJT1', thin: true, arrow: true });
  ln('pr', [[628, 715], [628, 655], [620, 655]], { name: 'PR cair ke heat exchanger (LP), mendidih', st: 'prJT2', thin: true, arrow: true });
  // vapour headers
  ln('pr', [[312, 530], [312, 400], [953, 400]], { name: 'Header uap PR MP ke suction drum MP', st: 'prMPv', arrow: true });
  ln('pr', [[640, 535], [640, 400]], { name: 'Uap PR MP', st: 'prMPv' });
  ln('pr', [[318, 665], [345, 665], [345, 760], [540, 760], [540, 740], [900, 740], [900, 560], [953, 560]], { name: 'Header uap PR LP ke suction drum LP', st: 'prLPv', arrow: true });
  ln('pr', [[628, 665], [655, 665], [655, 740]], { name: 'Uap PR LP', st: 'prLPv' });
  // compressors
  ln('pr', [[977, 560], [1040, 560], [1040, 625], [1096, 625]], { name: 'Uap LP ke casing LP', st: 'prLPv', arrow: true });
  ln('pr', [[1128, 625], [1136, 625]], { name: 'Discharge casing LP + uap MP', st: 'prMix' });
  ln('pr', [[977, 395], [1132, 395], [1132, 610]], { name: 'Uap MP ke casing HP (side stream)', st: 'prMPv', arrow: true });
  ln('pr', [[1168, 625], [1185, 625], [1185, 185], [1053, 185]], { name: 'Discharge kompresor PR ke seawater cooler', st: 'prDis', arrow: true });
  ln('pr', [[1017, 185], [818, 185]], { name: 'PR di antara seawater cooler', st: 'prDis', arrow: true });
  ln('pr', [[782, 185], [690, 185], [690, 200]], { name: 'PR terkondensasi ke akumulator', st: 'prLiq', arrow: true });
  ln('pr', [[345, 760], [345, 790], [430, 790]], { name: 'PR ke sistem lain (refrigeran ke heat exchanger 26-/27-)', thin: true, arrow: true });
  ln('s27', [[770, 525], [838, 525]], { name: 'Dari System 27 (nitrogen removal): produk cair tanpa N₂, komposisinya berbeda dari PR' });
  ln('s27', [[862, 525], [905, 525], [905, 545]], { name: 'Dari System 27 setelah katup rasio, masuk ke jalur precooling', arrow: true });
  eq('valve', 'rv-27', 850, 525, { eq: 'takeoff', name: 'Katup rasio FF-3: make-up System 27 ke PR' });
  eq('takeoff', 'ff-3', 850, 488, { eq: 'takeoff', name: 'Ratio controller FF-3: make-up System 27 / sirkulasi PR' });
  ln('sig', [[850, 504], [850, 515]], { name: 'Keluaran FF-3 ke katupnya' });
  tx(430, 805, 'PR ke sistem 26 / 27', { small: true }); tx(700, 545, 'Dari System 27', { small: true });

  // ---------- Liquefaction cycle (purple) ----------
  eq('comp', 'lr-k', 1355, 625, { eq: 'compressor', name: 'Kompresor LR', pw: 'lr' });
  eq('motor', 'lr-m', 1300, 650, { eq: 'gtg', name: 'Motor listrik dengan kontrol kecepatan (SC) dan daya (JC)' });
  eq('cooler', 'lr-c', 1375, 240, { eq: 'swcooler', name: 'Seawater cooler LR' });
  eq('drumV', 'lr-sd', 1345, 770, { eq: 'drum', name: 'Suction drum LR', h: 60 });
  eq('swhe', 'lchx', 680, 930, { w: 95, h: 82, eq: 'lchx', name: 'Liquefaction exchanger (spiral-wound)', coils: ['lr', 'sr', 'lng'] });
  eq('drumH', 'lr-drum', 610, 855, { eq: 'drum', name: 'Separator LR setelah katup JT, mengumpan sisi shell' });
  eq('valve', 'lr-jt', 655, 900, { eq: 'jtvalve', name: 'Katup JT LR' });
  ln('lr', [[1371, 610], [1375, 610], [1375, 258]], { name: 'Discharge kompresor LR', st: 'lrDis', arrow: true });
  ln('lr', [[1375, 222], [1375, 125], [512, 125], [512, 1020], [695, 1020], [695, 1012]], { name: 'LR (didinginkan, lalu di-precool) ke sisi tube liquefaction exchanger', st: 'lr2', arrow: true });
  ln('lr', [[695, 930], [695, 900], [667, 900]], { name: 'LR subcooled ke katup JT', st: 'lr3', arrow: true });
  ln('lr', [[643, 900], [600, 900], [600, 878]], { name: 'LR setelah katup JT ke separator', st: 'lrJT', arrow: true });
  ln('lr', [[640, 840], [700, 840], [700, 930]], { name: 'Uap dan cairan LR ke sisi shell (menguap)', st: 'lrJT', arrow: true, thin: true });
  ln('lr', [[760, 1012], [760, 1085], [1070, 1085], [1070, 765], [1333, 765]], { name: 'LR yang sudah menguap ke suction drum', st: 'lrRet', arrow: true });
  ln('lr', [[1345, 740], [1345, 641]], { name: 'Uap LR ke kompresor', st: 'lrRet', arrow: true });

  // ---------- Subcooling cycle (red) ----------
  eq('comp', 'sr-k1', 1612, 625, { eq: 'compressor', name: 'Kompresor SR, tingkat 1', pw: 'sr1', below: true });
  eq('comp', 'sr-k2', 1648, 625, { eq: 'compressor', name: 'Kompresor SR, tingkat 2', pw: 'sr2' });
  eq('motor', 'sr-m', 1555, 650, { eq: 'gtg', name: 'Motor listrik dengan kontrol kecepatan (SC) dan daya (JC)' });
  eq('cooler', 'sr-ic', 1615, 550, { eq: 'swcooler', name: 'Intercooler air laut SR' });
  eq('cooler', 'sr-ac', 1665, 300, { eq: 'swcooler', name: 'Aftercooler air laut SR' });
  eq('drumV', 'sr-sd', 1592, 725, { eq: 'drum', name: 'Suction drum SR', h: 60 });
  eq('swhe', 'schx', 960, 930, { w: 78, h: 82, eq: 'schx', name: 'Subcooling exchanger (spiral-wound)', coils: ['sr', 'lng'] });
  eq('drumH', 'sr-drum', 885, 850, { eq: 'drum', name: 'Separator SR setelah expander/JT, mengumpan sisi shell' });
  eq('turb', 'sr-exp', 880, 1180, { eq: 'expander', name: 'Liquid expander SR dengan generator' });
  eq('valve', 'sr-byp', 960, 1250, { eq: 'jtvalve', name: 'Katup bypass JT SR (paralel dengan expander)' });
  ln('sr', [[1596, 625], [1585, 625], [1585, 550], [1597, 550]], { name: 'Discharge tingkat 1 ke intercooler', st: 'srDis1', thin: true, arrow: true });
  ln('sr', [[1633, 550], [1640, 550], [1640, 610]], { name: 'SR dari intercooler ke tingkat 2', st: 'srIC', thin: true, arrow: true });
  ln('sr', [[1664, 625], [1665, 625], [1665, 318]], { name: 'Discharge SR tingkat 2', st: 'srDis2', arrow: true });
  ln('sr', [[1665, 282], [1665, 100], [482, 100], [482, 1040], [715, 1040], [715, 1012]], { name: 'SR (didinginkan, di-precool) ke sisi tube liquefaction exchanger', st: 'sr2', arrow: true });
  ln('sr', [[715, 930], [715, 885], [825, 885], [825, 1050], [980, 1050], [980, 1012]], { name: 'SR keluar dari liquefaction exchanger ke sisi tube subcooling exchanger', st: 'sr3', arrow: true });
  ln('sr', [[980, 930], [980, 790], [1057, 790], [1057, 1250], [975, 1250]], { name: 'SR subcooled ke expander/bypass', st: 'sr4', arrow: true });
  ln('sr', [[945, 1250], [868, 1250], [868, 1222]], { name: 'SR lewat katup bypass', st: 'srJT', thin: true });
  ln('sr', [[1057, 1150], [895, 1150], [890, 1160]], { name: 'SR subcooled ke masukan expander', st: 'sr4', arrow: true, thin: true });
  ln('sr', [[868, 1205], [845, 1205], [845, 820], [885, 820], [885, 835]], { name: 'SR setelah expander ke separator', st: 'srJT', arrow: true });
  ln('sr', [[905, 868], [905, 905], [965, 905], [965, 930]], { name: 'SR ke sisi shell (menguap)', st: 'srJT', arrow: true, thin: true });
  ln('sr', [[1038, 1000], [1245, 1000], [1245, 825], [1475, 825], [1475, 720], [1580, 720]], { name: 'SR yang sudah menguap ke suction drum', st: 'srRet', arrow: true });
  ln('sr', [[1592, 698], [1592, 641], [1596, 641]], { name: 'Uap SR ke tingkat 1', st: 'srRet', arrow: true });

  // ---------- LNG path (gold) ----------
  ln('lng', [[740, 930], [740, 905], [790, 905], [790, 1060], [1018, 1060], [1018, 1012]], { name: 'NG2 (cair) ke subcooling exchanger', st: 'ng3', arrow: true, key: 'ng2line' });
  ln('lng', [[1018, 930], [1018, 900], [1265, 900], [1265, 1100]], { name: 'Produk LNG, −155 °C, keluar dari batas model', st: 'ng4', arrow: true, key: 'ng3line' });
  eq('boundary', 'lng-out', 1265, 1125, { eq: 'schx', name: 'Batas model: produk LNG (end flash, NRU, dan storage di luar model)' });
  tx(1285, 1130, 'Produk LNG (ke end flash / NRU / storage, di luar model)', { small: true });

  // ---------- Ratio controls (one valve per ratio, on the make-up line) ----------
  // FF-1: NG at the liquefaction SWHE inlet -> LR loop
  ln('feed', [[620, 1065], [620, 1058]], { name: 'Take-off NG untuk make-up LR', thin: true });
  eq('valve', 'rv-1', 620, 1043, { eq: 'takeoff', name: 'Katup rasio FF-1: make-up NG ke LR', v: true });
  ln('feed', [[620, 1030], [620, 1021]], { name: 'Make-up NG bergabung ke jalur LR', thin: true, arrow: true });
  eq('takeoff', 'ff-1', 582, 1043, { eq: 'takeoff', name: 'Ratio controller FF-1: make-up NG / sirkulasi LR (liquefaction SWHE)' });
  ln('sig', [[598, 1043], [610, 1043]], { name: 'Keluaran FF-1 ke katupnya' });
  // FF-2: liquefied NG at the subcooling SWHE inlet -> SR loop
  ln('lng', [[790, 990], [797, 990]], { name: 'Take-off NG untuk make-up SR', thin: true });
  eq('valve', 'rv-2', 808, 990, { eq: 'takeoff', name: 'Katup rasio FF-2: make-up NG ke SR' });
  ln('lng', [[819, 990], [825, 990]], { name: 'Make-up NG bergabung ke jalur SR', thin: true, arrow: true });
  eq('takeoff', 'ff-2', 808, 953, { eq: 'takeoff', name: 'Ratio controller FF-2: make-up NG / sirkulasi SR (subcooling SWHE)' });
  ln('sig', [[808, 969], [808, 980]], { name: 'Keluaran FF-2 ke katupnya' });

  // ---------- Power island (off-sheet) ----------
  eq('gtgbox', 'gtg', 160, 150, { eq: 'gtg', name: 'Power island: 5 generator gas turbine (di luar System 25)' });

  // ---------- Control structure (Skogestad): CV ↔ MV tags ----------
  // kind: 'act' = active constraint, 'soc' = unconstrained DOF (self-optimizing CV still to select), 'reg' = regulatory
  const G = [];
  const tag = (id, x, y, t, kind, ax, ay, cv, mv, note) => G.push({ id, x, y, t, kind, ax, ay, cv, mv, note });
  tag('sh1', 262, 528, 'SH', 'act', 280, 552, 'Superheat uap PR MP = 10 K', 'Katup level/choke PR MP', 'Aktif: superheat lebih kecil menghemat daya, tapi suction harus tetap kering [JS2006].');
  tag('sh2', 262, 735, 'SH', 'act', 282, 708, 'Superheat uap PR LP = 10 K', 'Katup level/choke PR LP', 'Aktif, sama seperti di atas.');
  tag('sh3', 628, 930, 'SH', 'act', 650, 905, 'Superheat LR yang keluar dari liquefaction SWHE = 10 K', 'Katup JT LR', 'Aktif, sama seperti di atas.');
  tag('sh4', 1000, 1282, 'SH', 'act', 970, 1255, 'Superheat SR yang keluar dari subcooling SWHE = 10 K', 'Katup JT / expander SR', 'Aktif, sama seperti di atas.');
  tag('pc1', 1000, 590, 'PC', 'act', 977, 570, 'Tekanan rendah PR = 2 bar', 'Active charge (inventori PR di akumulator)', 'Aktif: tekanan terendah yang diizinkan meminimalkan kerja kompresi [JS2006].');
  tag('pc2', 1380, 800, 'PC', 'act', 1357, 785, 'Tekanan rendah LR = 2 bar', 'Active charge (inventori LR)', 'Aktif, sama seperti di atas.');
  tag('pc3', 1555, 760, 'PC', 'act', 1580, 740, 'Tekanan rendah SR = 2 bar', 'Active charge (inventori SR)', 'Aktif, sama seperti di atas.');
  tag('sw1', 1062, 160, 'SW', 'act', 1048, 172, 'Keluaran kondensor PR pada suhu minimum', 'Laju air laut (terbuka penuh)', 'Aktif: pendinginan maksimum selalu optimal [JS2006].');
  tag('sw2', 1402, 215, 'SW', 'act', 1388, 228, 'Keluaran cooler LR pada suhu minimum', 'Laju air laut (terbuka penuh)', 'Aktif.');
  tag('sw3', 1642, 525, 'SW', 'act', 1628, 538, 'Keluaran intercooler SR pada suhu minimum', 'Laju air laut (terbuka penuh)', 'Aktif.');
  tag('sw4', 1692, 275, 'SW', 'act', 1678, 288, 'Keluaran aftercooler SR pada suhu minimum', 'Laju air laut (terbuka penuh)', 'Aktif.');
  tag('tc1', 1300, 960, 'TC', 'act', 1265, 960, 'Suhu LNG = −155 °C', 'Kecepatan kompresor SR tingkat 1', 'Aktif: lebih dingin dari yang dibutuhkan memakan daya [JS2006].');
  tag('so1', 182, 600, 'TC', 'soc', 215, 600, 'Suhu NG setelah level MP (−17 °C)', 'Kecepatan kompresor PR (casing HP)', 'DOF tak terkendala: CV harus dipilih dengan self-optimizing control (B300). Pairing ini ilustratif.');
  tag('so2', 182, 655, 'TC', 'soc', 215, 655, 'Suhu NG setelah level LP (−52 °C)', 'Kecepatan kompresor PR (casing LP)', 'DOF tak terkendala, sama seperti di atas.');
  tag('so3', 765, 878, 'TC', 'soc', 740, 905, 'Suhu NG setelah liquefaction SWHE (−75 °C)', 'Kecepatan kompresor LR', 'DOF tak terkendala, sama seperti di atas.');
  tag('so4', 1580, 515, 'PC', 'soc', 1615, 532, 'Tekanan menengah SR (28 bar)', 'Kecepatan kompresor SR tingkat 2', 'DOF tak terkendala, sama seperti di atas.');

  root.PID = { L, E, T, G, W: 1820, H: 1340 };
})(typeof window !== 'undefined' ? window : globalThis);
