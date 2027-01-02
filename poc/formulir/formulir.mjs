// Dibuat oleh bangun.py. Jangan disunting; sunting formulir.js, .css, dan .isi.html.
const BAWAAN = {"pengendali": {"sp": -155.4, "kc": 4.0, "ti": 12.0, "ts": 0.1, "u_min": 30.0, "u_maks": 53.0, "laju": 0.65, "y_min": -165.0, "y_maks": -145.0, "umur_ms": 200.0, "tahan_ms": 10000.0, "pulih_ms": 2000.0, "u_awal": 40.8, "versi": 1.0}, "soc": {"H": [[-0.10065471489916698, -0.08054647558587336, -0.04598776839651238, -0.040325495375207424, -0.3384663241057211, -0.029461311748729107, -0.11021675319847309, 0.0, 0.29667735217696467, -0.11404797238955278, -0.0020298432316584723, -0.0007695118098588038, -0.0005039814787296505, 0.0003679172355573343, -0.1342735770995369, -0.023135996051227143, 0.8868540454445681], [12.142907638735025, 7.369417915401412, 0.998180711667821, 4.592374875856543, 30.970098998595535, -0.6387269906458216, 5.576811858648739, 0.0, 1.772093953836033, 5.5717886028992565, -0.2070787822998536, 0.6102413109861308, 0.11953119817966548, -0.19577542338746545, 20.55378557724487, -5.4037697219932, -0.6758360909500383], [14.801434936874212, 17.002594943111646, 18.440053507099957, 4.93977170269873, 65.79681172497276, 8.224951676259607, 34.19861657149978, 0.0, 10.52864036852174, 33.10397751900934, -0.062252272349157825, -0.21202474300229004, 0.19684638778071636, 0.5957591176153451, 14.07483969716665, 4.349283370990075, -4.0153825559177365], [-0.15054917832314108, -0.32278935571975603, -0.058463249300940816, -0.05402486014048926, -1.292035670475187, 0.10232002035554169, -0.22987214275421222, 0.0, -0.06819098011341643, -0.21440495578354493, -0.0022175356847692184, -0.0011512905284936997, -0.008282621726905538, 0.004564524875948484, -0.07424775385688696, 0.45735848790147376, 0.0260064797005494]], "cs": [210.08814899931062, 9591.900420152051, 18814.73647294267, -25.741245529401592]}, "y": ["Tng1", "Tng2", "Tng3", "pr.Pm", "pr.Pl", "lr.Ph", "lr.Pl", "sr.Ph", "sr.Pm", "sr.Pl", "F.pr1", "F.pr2", "F.lr", "F.sr", "PR.Tmix", "LR.T2", "SR1.T2"], "sumber": "model kilang v10"};
const CSS = ":host{all:initial;display:block;container-type:inline-size;color-scheme:light;--ink:#14202a;--ink2:#52606b;--garis:#cfd6db;--latar:#eef1f3;--merah:#a8201a;--kuning:#7a4b00;--hijau:#17693a;--fokus:#e07b00}\n*{box-sizing:border-box;min-width:0}\n.akar{min-height:100%;background:var(--latar);color:var(--ink);font:500 15px/1.45 Barlow,system-ui,sans-serif}\nsub{line-height:0}\n[hidden]{display:none!important}\nheader{background:#fff;border-bottom:1px solid var(--garis)}\n.lebar{max-width:1160px;margin:0 auto;padding:0 24px}\nheader .lebar{display:flex;align-items:center;gap:8px;padding-top:12px;padding-bottom:12px;flex-wrap:wrap}\nh1{font-size:20px;line-height:1.25;font-weight:700;margin:0 auto 0 0}\nh2{font-size:17px;font-weight:700;margin:0 0 12px}\nh3{font-size:15px;font-weight:600;margin:20px 0 8px}\np{margin:0}\nbutton{font:600 15px/1.2 Barlow,system-ui,sans-serif;min-height:40px;padding:0 14px;border:1px solid #8b98a2;border-radius:6px;background:#fff;color:var(--ink);cursor:pointer}\nbutton:hover{background:#eef1f3}\nbutton.utama{background:var(--ink);border-color:var(--ink);color:#fff;width:100%;min-height:46px;font-size:16px}\nbutton.utama:hover{background:#2b3d4c}\n:is(button,input,textarea,summary,a):focus-visible{outline:3px solid var(--fokus);outline-offset:1px}\n.pesan{border-bottom:1px solid var(--garis);background:#fff}\n.pesan .lebar{padding-top:10px;padding-bottom:10px;display:flex;gap:16px;align-items:center;justify-content:space-between;flex-wrap:wrap}\n.pesan p{flex:1 1 420px;max-width:80ch}\n#contoh{background:#fff3d6;border-color:#e3c98d}\n#kabar.salah{color:var(--merah)}\nmain.lebar{display:grid;grid-template-columns:minmax(0,1fr) 350px;gap:24px;align-items:start;padding-top:20px;padding-bottom:40px}\nform{background:#fff;border:1px solid var(--garis);border-radius:8px}\nsection{padding:20px 24px;border-top:1px solid var(--garis)}section:first-child{border-top:0}\n.ket{color:var(--ink2);max-width:72ch}\nh2+.ket{margin:-8px 0 14px}\n.kisi{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:14px 20px;align-items:start}\n.dua{grid-column:span 2}.penuh{grid-column:1/-1}\nlabel{display:block;font-weight:600;margin-bottom:4px}\n.isi{display:flex;align-items:center;border:1px solid #8b98a2;border-radius:6px;background:#fff}\n.isi:focus-within{outline:3px solid var(--fokus);outline-offset:1px}\n.isi input{border:0;outline:0!important;background:none}\n.isi span{flex:none;color:var(--ink2);padding-right:10px;white-space:nowrap}\ninput,textarea{font:500 16px/1.3 Barlow,system-ui,sans-serif;color:var(--ink);width:100%;min-height:40px;padding:8px 10px;border:1px solid #8b98a2;border-radius:6px;background:#fff;font-variant-numeric:tabular-nums}\ntextarea{display:block;resize:vertical;min-height:64px}\n.f small{display:block;color:var(--ink2);font-size:13px;margin-top:4px}\n.f small.galat{color:var(--merah);font-weight:600}.f small.awas{color:var(--kuning);font-weight:600}\n.f.salah :is(.isi,input,textarea){border-color:var(--merah)}.f.salah .isi input{border:0}\n.f.salah :is(.isi,.f>input,textarea){background:#fdf1f0}\n.centang{display:flex;gap:10px;align-items:flex-start;font-weight:600;margin:0}\n.centang input{width:22px;height:22px;min-height:0;margin:0;flex:none;accent-color:var(--ink)}\n.impor{display:flex;gap:12px;align-items:center;flex-wrap:wrap}\ndetails{margin-top:12px}summary{cursor:pointer;font-weight:600;padding:4px 0}\n.gulung{overflow-x:auto;margin-top:8px}\ntable{border-collapse:collapse;width:100%;font-variant-numeric:tabular-nums}\nth,td{text-align:left;padding:5px 10px 5px 0;border-bottom:1px solid #e3e8eb;vertical-align:top;font-weight:500}\nthead th{font-weight:600;border-color:var(--garis)}\n.h :is(th,td):nth-child(n+3){text-align:right;white-space:nowrap}.h tr:last-child>*{font-weight:700}\naside{background:#fff;border:1px solid var(--garis);border-radius:8px;position:sticky;top:16px;max-height:calc(var(--tinggi-formulir,100vh) - 32px);overflow:auto}\naside>div{padding:16px 18px;border-top:1px solid var(--garis)}aside>div:first-child{border-top:0}\naside h2{margin-bottom:8px}\n.baik{color:var(--hijau);font-weight:600}.buruk{color:var(--merah);font-weight:600}\n#daftar{list-style:none;padding:0;margin:8px 0 0}#daftar li{margin:6px 0}\n#daftar a{color:var(--merah)}#daftar a.awas{color:var(--kuning)}\n#ubah{table-layout:auto}#ubah td:nth-child(n+2){white-space:nowrap;text-align:right}#ubah td:last-child{font-weight:700;padding-right:0}\n.kode{display:grid;grid-template-columns:1fr auto;gap:6px 12px;align-items:baseline;margin:0 0 8px}\n.kode dd{margin:0;text-align:right;font-size:20px;font-weight:700;letter-spacing:.06em}\naside .ket{font-size:13px}\n#hasil{margin-top:12px}\n@container (max-width:940px){main.lebar{grid-template-columns:minmax(0,1fr)}aside{position:static;max-height:none}}\n@container (max-width:600px){.lebar{padding-left:14px;padding-right:14px}section{padding:18px 14px}.kisi{grid-template-columns:repeat(2,minmax(0,1fr));gap:14px 12px}h1{width:100%}}\n@container (max-width:380px){.kisi{grid-template-columns:minmax(0,1fr)}.dua{grid-column:auto}}\n", ISI = "<div class=\"akar\">\n<header><div class=\"lebar\"><h1>Formulir konfigurasi alat uji</h1>\n<button type=\"button\" id=\"buka\">Buka file</button><button type=\"button\" id=\"draf\">Simpan draf</button>\n<input type=\"file\" id=\"fbuka\" accept=\".json\" hidden></div></header>\n<div class=\"pesan\" id=\"contoh\"><div class=\"lebar\"><p><b>Isi formulir ini contoh.</b> Nama, alasan, dan pemeriksanya data dummy. H dan c<sub>s</sub> berasal dari model kilang v10 dan belum diuji di perangkat fisik.</p><button type=\"button\" id=\"kosong\">Mulai dari konfigurasi bawaan</button></div></div>\n<div class=\"pesan\" id=\"kabarw\" hidden><div class=\"lebar\"><p id=\"kabar\" role=\"status\"></p></div></div>\n<main class=\"lebar\">\n<form id=\"form\" novalidate autocomplete=\"off\">\n<section><h2>Identitas</h2><div class=\"kisi\" id=\"s-id\"></div></section>\n<section><h2>Pengendali suhu LNG</h2><p class=\"ket\">Pengendali proportional-integral (PI) menjaga suhu LNG (T_LNG) dengan mengubah daya kompresor siklus subcooling (SR).</p>\n<div class=\"kisi\" id=\"s-pi\"></div><h3>Batas perintah daya kompresor SR</h3><div class=\"kisi\" id=\"s-u\"></div>\n<h3>Rentang sensor T_LNG yang dianggap sah</h3><div class=\"kisi\" id=\"s-y\"></div><h3>Batas waktu</h3><div class=\"kisi\" id=\"s-t\"></div></section>\n<section id=\"soc\" tabindex=\"-1\"><h2>Matriks H dan setpoint c<sub>s</sub></h2><p class=\"ket\">Self-Optimizing Control (SOC) menjaga gabungan pengukuran c = Hy di nilai c<sub>s</sub>. H dan c<sub>s</sub> dihitung skrip, lalu diimpor bersama dari satu file .json atau .csv.</p>\n<div class=\"impor\"><button type=\"button\" id=\"impor\">Impor H dan c<sub>s</sub></button><span id=\"asal\"></span><input type=\"file\" id=\"fimpor\" accept=\".json,.csv,.txt\" hidden></div>\n<div class=\"f\"><small class=\"galat\" id=\"gsoc\" role=\"alert\" hidden></small></div>\n<details><summary>Lihat isi H dan c<sub>s</sub></summary><div class=\"gulung\"><table class=\"h\" id=\"th\"></table></div></details></section>\n<section><h2>Daerah operasi dan rasio</h2><p class=\"ket\">Bagian ini ikut tersimpan di file, tetapi PoC belum memakainya.</p>\n<div class=\"kisi\" id=\"s-d\"></div><h3>Bukaan valve rasio aliran pengisi refrigeran</h3><div class=\"kisi\" id=\"s-r\"></div></section>\n<section><h2>Pemeriksaan sebelum dipakai</h2><div class=\"kisi\" id=\"s-p\"></div></section>\n</form>\n<aside aria-label=\"Hasil pemeriksaan dan export\">\n<div><h2>Hasil pemeriksaan</h2><p id=\"status\" role=\"status\"></p><ul id=\"daftar\"></ul></div>\n<div><h2 id=\"judulubah\"></h2><p class=\"ket\" id=\"sama\">Tidak ada perbedaan.</p><table id=\"ubah\"></table></div>\n<div><h2>Kode hash</h2><dl class=\"kode\"><dt>Pengendali</dt><dd id=\"h1\"></dd><dt>H dan c<sub>s</sub></dt><dd id=\"h2\"></dd></dl>\n<p class=\"ket\">Hash adalah sidik digital isi file. Hash membuktikan file utuh, bukan bahwa nilainya benar. Identitas, daerah, rasio, dan pemeriksaan tidak tercakup.</p></div>\n<div><button type=\"button\" class=\"utama\" id=\"export\">Export file .json</button><p id=\"hasil\" role=\"status\"></p></div>\n</aside></main>\n</div>\n";
const f32 = Math.fround, FORMAT = 'konfigurasi-alat-uji';

/* ---- hash: sama dengan kd_crc32 di kendali.c, atas float32 little-endian */
function crc32(b) {
  let c = 0xFFFFFFFF;
  for (const x of b) { c ^= x; for (let i = 0; i < 8; i++) c = c & 1 ? (c >>> 1) ^ 0xEDB88320 : c >>> 1; }
  return (~c >>> 0).toString(16).toUpperCase().padStart(8, '0');
}
function hash(v) {
  const d = new DataView(new ArrayBuffer(4 * v.length));
  v.forEach((x, i) => d.setFloat32(4 * i, x, true));
  return crc32(new Uint8Array(d.buffer));
}
const URUT = ['sp', 'kc', 'ti', 'ts', 'u_min', 'u_maks', 'laju', 'y_min', 'y_maks', 'umur_ms', 'tahan_ms', 'pulih_ms', 'u_awal', 'versi'];
const hashP = p => hash(URUT.map(k => p[k])), hashS = s => hash([...s.H.flat(), ...s.cs]);

/* ---- isian: [bagian, kunci, label, satuan, jenis, keterangan, kelas] */
const DAFTAR = [
  ['s-id', 'nama', 'Nama konfigurasi', '', 'teks', '', 'dua'],
  ['s-id', 'versi', 'Versi', '', 'angka', 'Bilangan bulat mulai dari 1'],
  ['s-id', 'pembuat', 'Dibuat oleh', '', 'teks', '', 'dua'],
  ['s-id', 'tanggal', 'Tanggal', '', 'tanggal', ''],
  ['s-id', 'alasan', 'Alasan perubahan', '', 'panjang', '', 'penuh'],
  ['s-pi', 'sp', 'Setpoint T_LNG', '°C', 'angka', 'Paling tinggi −155 °C'],
  ['s-pi', 'kc', 'Gain, Kc', 'MW/K', 'angka', 'Lebih dari 0'],
  ['s-pi', 'ti', 'Waktu integral, Ti', 's', 'angka', 'Lebih dari 0'],
  ['s-u', 'u_min', 'Daya terendah', 'MW', 'angka', ''],
  ['s-u', 'u_maks', 'Daya tertinggi', 'MW', 'angka', 'Rentang sinyal 0 sampai 65 MW'],
  ['s-u', 'laju', 'Laju perubahan di AUTO', 'MW/s', 'angka', ''],
  ['s-u', 'u_awal', 'Daya awal di MANUAL', 'MW', 'angka', 'PoC menggantinya dengan daya yang sedang berjalan'],
  ['s-y', 'y_min', 'Suhu terendah', '°C', 'angka', ''],
  ['s-y', 'y_maks', 'Suhu tertinggi', '°C', 'angka', 'Rentang sensor −165 sampai −145 °C'],
  ['s-t', 'ts', 'Periode hitung', 's', 'angka', ''],
  ['s-t', 'umur_ms', 'Umur data terbesar', 'ms', 'angka', 'Data yang lebih lama memicu BACKUP'],
  ['s-t', 'tahan_ms', 'Lama BACKUP', 'ms', 'angka', 'Setelah itu alat masuk FAULT'],
  ['s-t', 'pulih_ms', 'Data sah sebelum pulih', 'ms', 'angka', 'Syarat keluar dari BACKUP'],
  ['s-d', 'd_nama', 'Nama daerah', '', 'teks', 'Rentang kondisi dengan batas aktif yang sama'],
  ['s-d', 'gas_min', 'Laju gas terendah', '%', 'angka', ''],
  ['s-d', 'gas_maks', 'Laju gas tertinggi', '%', 'angka', ''],
  ['s-d', 'laut_min', 'Air laut terendah', '°C', 'angka', ''],
  ['s-d', 'laut_maks', 'Air laut tertinggi', '°C', 'angka', ''],
  ['s-r', 'ff1', 'FF-1, ke siklus LR', '%', 'angka', 'Liquefaction'],
  ['s-r', 'ff2', 'FF-2, ke siklus SR', '%', 'angka', 'Subcooling'],
  ['s-r', 'ff3', 'FF-3, ke siklus PR', '%', 'angka', 'Precooling'],
  ['s-p', 'diuji', 'Nilai ini sudah diuji di simulasi dan semua batas proses terpenuhi', '', 'centang', '', 'penuh'],
  ['s-p', 'pemeriksa', 'Diperiksa oleh', '', 'teks', 'Orang kedua, bukan pembuatnya', 'dua'],
];
const INFO = Object.fromEntries(DAFTAR.map(d => [d[1], { label: d[2], satuan: d[3], jenis: d[4], ket: d[5] }]));
const IDENTITAS = ['nama', 'pembuat', 'tanggal', 'alasan', 'pemeriksa', 'diuji'];
const NILAI = DAFTAR.map(d => d[1]).filter(k => !IDENTITAS.includes(k));
const MAKNA = {
  Tng1: ['Gas setelah precooler MP', 'K'], Tng2: ['Gas setelah precooler LP', 'K'], Tng3: ['Gas setelah penukar liquefaction', 'K'],
  'pr.Pm': ['Tekanan isap MP, siklus PR', 'bar'], 'pr.Pl': ['Tekanan isap LP, siklus PR', 'bar'], 'lr.Ph': ['Tekanan keluar, siklus LR', 'bar'],
  'lr.Pl': ['Tekanan isap, siklus LR', 'bar'], 'sr.Ph': ['Tekanan keluar, siklus SR', 'bar'], 'sr.Pm': ['Tekanan antartingkat, siklus SR', 'bar'],
  'sr.Pl': ['Tekanan isap, siklus SR', 'bar'], 'F.pr1': ['Aliran valve MP, siklus PR', 'mol/s'], 'F.pr2': ['Aliran valve LP, siklus PR', 'mol/s'],
  'F.lr': ['Aliran valve, siklus LR', 'mol/s'], 'F.sr': ['Aliran valve, siklus SR', 'mol/s'], 'PR.Tmix': ['Suhu isap kompresor PR 2', 'K'],
  'LR.T2': ['Suhu keluar kompresor LR', 'K'], 'SR1.T2': ['Suhu keluar kompresor SR 1', 'K'],
};
const DUMMY = {
  nama: 'Contoh setpoint −155,6 °C', pembuat: 'Operator Dummy', pemeriksa: 'Pemeriksa Dummy',
  alasan: 'Data dummy. Jarak T_LNG ke batas −155 °C diperbesar untuk uji bias sensor.',
};
const LAIN = { d_nama: 'R1', gas_min: 100, gas_maks: 103, laut_min: 6, laut_maks: 9, ff1: 0, ff2: 0, ff3: 0 };

/* ---- angka Indonesia: koma desimal, tanpa pemisah ribuan */
const tulis = v => String(v).replace('.', ',').replace('-', '−');
function baca(s) {
  s = s.trim().replace(/[−–]/g, '-');
  if (!s) return { galat: 'Wajib diisi.' };
  if (/^-?[1-9]\d{0,2}(\.\d{3})+$/.test(s)) return { galat: 'Titik bisa berarti ribuan atau desimal. Tulis tanpa titik, pakai koma untuk desimal.' };
  if (!/^-?(\d+([.,]\d*)?|[.,]\d+)$/.test(s)) return { galat: 'Isi dengan angka, misalnya 4 atau 0,65.' };
  return { v: +s.replace(',', '.') + 0 };
}

/* Pasang formulir di `root` (shadow root sendiri). simpan(namaFile, teksJson) dipanggil saat export.
 * awal = { namaFile, teks } untuk langsung membuka file; tombol dan pesanSimpan(namaFile) mengganti teksnya;
 * wajibUji: false membuat centang uji simulasi tidak wajib (diuji_simulasi: false tersimpan di file);
 * tanpa simpanDraf, tombol draf disembunyikan. Tinggi area gulir bisa diisi lewat --tinggi-formulir. */
export function buatFormulir(root, { simpan, simpanDraf, awal, wajibUji = true, tombol = 'Export file .json',
  pesanSimpan = n => n + ' dibuat. Salin dari folder unduhan ke folder config di USB.' } = {}) {
const akar = root.shadowRoot || root.attachShadow({ mode: 'open' });
akar.innerHTML = '<style>' + CSS + '</style>' + ISI;
const $ = id => akar.getElementById(id);

/* ---- keadaan */
const salin = o => JSON.parse(JSON.stringify(o));
let soc, sumber, dasar, tersimpan = '';
const nilaiBawaan = () => ({ ...BAWAAN.pengendali, ...LAIN });
const dasarBawaan = () => ({ judul: 'konfigurasi bawaan', nilai: nilaiBawaan(), soc: salin(BAWAAN.soc), bawaan: true });

function hariIni() { const d = new Date(); return [d.getFullYear(), d.getMonth() + 1, d.getDate()].map(x => String(x).padStart(2, '0')).join('-'); }
function isi(o) {
  for (const k in o) if (INFO[k]) {
    if (INFO[k].jenis === 'centang') $(k).checked = !!o[k];
    else $(k).value = typeof o[k] === 'number' ? tulis(o[k]) : o[k];
  }
}
const isian = () => Object.fromEntries(DAFTAR.map(([, k, , , j]) => [k, j === 'centang' ? $(k).checked : $(k).value]));

/* ---- pemeriksaan: batas yang sama dengan wajar() di kendali.c, ditambah rentang sinyal dan B300 */
function periksa() {
  const g = {}, w = {}, v = {}, t = {};
  for (const k in INFO) {
    const j = INFO[k].jenis;
    if (j === 'angka') { const r = baca($(k).value); if (r.galat) g[k] = r.galat; else v[k] = r.v; }
    else if (j === 'centang') { t[k] = $(k).checked; if (!t[k] && wajibUji) g[k] = 'Uji dulu nilainya di simulasi, lalu centang.'; }
    else { t[k] = $(k).value.trim(); if (!t[k]) g[k] = 'Wajib diisi.'; }
  }
  const s = (k, buruk, teks) => { if (!g[k] && buruk) g[k] = teks; };
  const a = (k, aneh, teks) => { if (!g[k] && v[k] !== undefined && aneh) w[k] = teks; };
  const x = Object.fromEntries(Object.entries(v).map(([k, n]) => [k, f32(n)]));
  s('versi', !(Number.isInteger(v.versi) && v.versi >= 1 && v.versi <= 9999), 'Bilangan bulat dari 1 sampai 9999.');
  for (const k of ['kc', 'ti', 'ts']) s(k, !(x[k] > 0), 'Harus lebih dari 0.');
  for (const k of ['kc', 'ti', 'ts']) s(k, x[k] > 1e6, 'Terlalu besar.');
  s('u_min', x.u_min < 0, 'Di luar rentang sinyal 0 sampai 65 MW.');
  s('u_maks', x.u_maks > 65, 'Di luar rentang sinyal 0 sampai 65 MW.');
  s('u_maks', x.u_min >= x.u_maks, 'Harus lebih besar daripada daya terendah.');
  s('laju', x.laju < 0, 'Tidak boleh negatif.');
  s('laju', x.laju > 65, 'Terlalu besar.');
  s('u_awal', x.u_awal < x.u_min || x.u_awal > x.u_maks, 'Harus di antara daya terendah dan tertinggi.');
  s('y_min', x.y_min < -165, 'Di luar rentang sensor −165 sampai −145 °C.');
  s('y_maks', x.y_maks > -145, 'Di luar rentang sensor −165 sampai −145 °C.');
  s('y_maks', x.y_min >= x.y_maks, 'Harus lebih tinggi daripada suhu terendah.');
  s('sp', x.sp > -155, 'Batas produk: paling tinggi −155 °C.');
  s('sp', x.sp < x.y_min || x.sp > x.y_maks, 'Harus di dalam rentang sensor yang sah.');
  s('umur_ms', !(x.umur_ms > 0), 'Harus lebih dari 0.');
  for (const k of ['tahan_ms', 'pulih_ms']) s(k, x[k] < 0, 'Tidak boleh negatif.');
  for (const k of ['umur_ms', 'tahan_ms', 'pulih_ms']) s(k, x[k] > 1e6, 'Paling besar 1000000 ms.');
  s('gas_min', v.gas_min < 0, 'Tidak boleh negatif.');
  s('gas_maks', v.gas_min >= v.gas_maks, 'Harus lebih besar daripada laju gas terendah.');
  s('laut_maks', v.laut_min >= v.laut_maks, 'Harus lebih tinggi daripada suhu air laut terendah.');
  for (const k of ['ff1', 'ff2', 'ff3']) s(k, v[k] < 0 || v[k] > 100, 'Isi 0 sampai 100%.');
  s('pemeriksa', t.pemeriksa && t.pemeriksa.toLowerCase() === (t.pembuat || '').toLowerCase(), 'Harus orang lain, bukan pembuatnya.');
  const beda = bandingkan(v);
  s('versi', beda.some(b => b[0] !== 'Versi') && v.versi <= dasar.nilai.versi, 'Isinya berbeda dari versi ' + dasar.nilai.versi + '. Pakai versi yang lebih tinggi.');
  a('laju', x.laju > f32(0.65), 'Rancangan membatasi laju pada 0,65 MW/s.');
  a('ts', x.ts !== f32(0.1), 'Data sensor datang setiap 0,1 s.');
  a('umur_ms', v.umur_ms > 200, 'B300 menetapkan paling lama 200 ms.');
  a('tahan_ms', v.tahan_ms > 10000, 'B300 menetapkan paling lama 10000 ms.');
  a('pulih_ms', v.pulih_ms < 2000, 'B300 menetapkan paling singkat 2000 ms.');
  a('gas_min', v.gas_min < 100, 'Di luar rentang uji 100 sampai 103%.');
  a('gas_maks', v.gas_maks > 103, 'Di luar rentang uji 100 sampai 103%.');
  a('laut_min', v.laut_min < 6, 'Di luar rentang uji 6 sampai 9 °C.');
  a('laut_maks', v.laut_maks > 9, 'Di luar rentang uji 6 sampai 9 °C.');
  return { g, w, v, t, beda };
}
function bandingkan(v) {
  const o = [], n = dasar.nilai;
  for (const k of NILAI) {
    const baru = k === 'd_nama' ? $(k).value.trim() : v[k];
    if (baru !== undefined && baru !== n[k]) o.push([INFO[k].label, typeof n[k] === 'number' ? tulis(n[k]) : n[k], typeof baru === 'number' ? tulis(baru) : baru]);
  }
  const h = soc.H.flat().filter((x, i) => x !== dasar.soc.H.flat()[i]).length, c = soc.cs.filter((x, i) => x !== dasar.soc.cs[i]).length;
  if (h) o.push(['Matriks H', '', h + ' dari 68 angka']);
  if (c) o.push(['Setpoint cs', '', c + ' dari 4 angka']);
  return o;
}

/* ---- tampilan */
function el(t, teks, kelas) { const e = document.createElement(t); if (teks !== undefined) e.textContent = teks; if (kelas) e.className = kelas; return e; }
function bangunIsian() {
  for (const [tempat, k, label, satuan, jenis, ket, kelas] of DAFTAR) {
    const f = el('div', undefined, 'f ' + (kelas || '')); f.id = 'f-' + k;
    const i = document.createElement(jenis === 'panjang' ? 'textarea' : 'input'), l = el('label');
    i.id = k; l.htmlFor = k;
    i.setAttribute('aria-describedby', 'k-' + k);
    if (jenis === 'centang') { i.type = 'checkbox'; l.className = 'centang'; l.append(i, el('span', label)); f.append(l); }
    else {
      l.textContent = label; f.append(l);
      if (jenis === 'tanggal') i.type = 'date';
      if (jenis === 'angka') i.inputMode = 'text';
      if (jenis === 'teks') i.maxLength = 80;
      if (jenis === 'panjang') { i.maxLength = 300; i.rows = 3; }
      if (satuan) { const b = el('div', undefined, 'isi'); b.append(i, el('span', satuan)); f.append(b); } else f.append(i);
    }
    const s = el('small', ket); s.id = 'k-' + k; f.append(s);
    $(tempat).append(f);
  }
}
const ringkas = x => x === 0 ? '0' : tulis(Number(x.toPrecision(5)));
function gambarH() {
  const t = $('th'), kepala = el('tr');
  for (const x of ['Pengukuran', 'Satuan', 'c1', 'c2', 'c3', 'c4']) { const c = el('th', x); c.scope = 'col'; kepala.append(c); }
  const a = el('thead'), b = el('tbody'); a.append(kepala);
  BAWAAN.y.forEach((n, j) => {
    const r = el('tr'), c = el('th', MAKNA[n][0]); c.scope = 'row'; c.title = n;
    r.append(c, el('td', MAKNA[n][1]), ...soc.H.map(x => el('td', ringkas(x[j])))); b.append(r);
  });
  const r = el('tr'), c = el('th', 'Setpoint cs'); c.scope = 'row'; r.append(c, el('td', ''), ...soc.cs.map(x => el('td', ringkas(x)))); b.append(r);
  t.replaceChildren(a, b);
  $('asal').textContent = 'H 4 × 17 dan 4 nilai cs, dari ' + sumber;
}
function segarkan() {
  const p = periksa(), urut = o => Object.keys(INFO).filter(k => o[k]), salah = urut(p.g), awas = urut(p.w);
  for (const k in INFO) {
    const s = $('k-' + k);
    $('f-' + k).classList.toggle('salah', !!p.g[k]);
    $(k).setAttribute('aria-invalid', p.g[k] ? 'true' : 'false');
    s.textContent = p.g[k] || p.w[k] || (k === 'diuji' && !wajibUji ? 'Boleh dikosongkan. File akan ditandai belum diuji.' : INFO[k].ket); s.className = p.g[k] ? 'galat' : p.w[k] ? 'awas' : '';
  }
  $('status').textContent = salah.length ? salah.length + ' isian perlu dilengkapi atau diperbaiki' : 'Semua isian lolos pemeriksaan' + (awas.length ? ', ' + awas.length + ' perlu dicek lagi' : '');
  $('status').className = salah.length ? 'buruk' : 'baik';
  $('daftar').replaceChildren(...[...salah, ...awas].map(k => {
    const l = el('li'), a = el('a', k === 'diuji' ? 'Uji di simulasi' : INFO[k].label, p.g[k] ? '' : 'awas');
    a.href = '#' + k; a.onclick = e => { e.preventDefault(); tuju(k); }; l.append(a); return l;
  }));
  $('judulubah').textContent = 'Perbedaan dengan ' + dasar.judul;
  $('sama').hidden = !!p.beda.length;
  $('ubah').replaceChildren(...p.beda.map(b => { const r = el('tr'); r.append(...b.map(x => el('td', x))); return r; }));
  const utuh = URUT.every(k => p.v[k] !== undefined && !p.g[k]);
  $('h1').textContent = utuh ? hashP(p.v) : 'belum ada'; $('h2').textContent = hashS(soc);
  $('contoh').hidden = !dummy();
  return p;
}
const dummy = () => Object.keys(DUMMY).some(k => $(k).value === DUMMY[k]);
function tuju(k) { const e = $(k); e.scrollIntoView({ block: 'center' }); e.focus({ preventScroll: true }); }
function kabar(teks, salah) { $('kabar').textContent = teks; $('kabar').className = salah ? 'salah' : ''; $('kabarw').hidden = !teks; if (teks) $('kabarw').scrollIntoView({ block: 'nearest' }); }
function sudahUbah() { $('hasil').textContent = ''; }

/* ---- impor H dan cs */
function daftarAngka(a, n, nama) {
  if (!Array.isArray(a) || a.length !== n) throw Error(nama + ' harus berisi ' + n + ' angka, file ini berisi ' + (Array.isArray(a) ? a.length : 0) + '.');
  return a.map(x => { if (typeof x !== 'number' || !Number.isFinite(f32(x))) throw Error(nama + ' berisi isian kosong atau bukan angka.'); return x + 0; });
}
function susunSoc(d) {
  if (!d || !Array.isArray(d.H) || !d.cs) throw Error('File harus berisi H dan cs sekaligus.');
  if (d.H.length !== 4) throw Error('H harus 4 × 17, file ini berisi ' + d.H.length + ' baris.');
  let H = d.H.map((r, i) => daftarAngka(r, 17, 'Baris ' + (i + 1) + ' dari H'));
  const cs = daftarAngka(d.cs, 4, 'cs');
  if (d.y) {                                     // urutan pengukuran di file boleh berbeda
    const p = BAWAAN.y.map(n => d.y.indexOf(n)), asing = d.y.filter(n => !BAWAAN.y.includes(n));
    if (d.y.length !== 17 || asing.length || p.includes(-1)) throw Error('Nama pengukuran tidak cocok: ' + (asing.join(', ') || 'ada yang hilang atau ganda') + '.');
    H = H.map(r => p.map(j => r[j]));
  }
  if (H.some(r => r.every(x => x === 0))) throw Error('Ada baris H yang semuanya nol.');
  return { H, cs };
}
function bacaCsv(teks) {
  const baris = teks.replace(/^\uFEFF/, '').split(/\r?\n/).filter(x => x.trim());
  const pisah = baris[0].includes(';') ? ';' : baris[0].includes('\t') ? '\t' : ',';
  const sel = baris.map(b => b.split(pisah).map(x => x.trim().replace(/^"|"$/g, '')));
  if (sel[0].length !== 5) throw Error('CSV harus berisi 5 kolom: pengukuran, c1, c2, c3, c4.');
  const angka = x => { const s = pisah === ',' ? x : x.replace(',', '.'); return s && Number.isFinite(+s) ? +s : null; };
  const y = [], kolom = []; let cs = null;
  for (const r of sel.slice(1)) {
    const v = [1, 2, 3, 4].map(i => angka(r[i] || ''));
    if (r[0].toLowerCase() === 'cs') cs = v; else { y.push(r[0]); kolom.push(v); }
  }
  return { y, H: [0, 1, 2, 3].map(i => kolom.map(k => k[i])), cs };
}
async function impor(berkas) {
  const g = $('gsoc');
  try {
    const teks = await berkas.text();
    let d;
    if (/^\s*[{[]/.test(teks)) { try { d = JSON.parse(teks); } catch { throw Error('File .json ini rusak atau terpotong.'); } if (d.soc) d = { ...d.soc }; }
    else d = bacaCsv(teks);
    soc = susunSoc(d); sumber = berkas.name; g.hidden = true;
    batalUji(); gambarH(); sudahUbah(); segarkan();
  } catch (e) { g.textContent = berkas.name + ' tidak diimpor. ' + e.message + ' H dan cs yang lama tetap dipakai.'; g.hidden = false; }
}
function batalUji() { $('diuji').checked = false; }

/* ---- file konfigurasi */
function susun(p) {
  const v = p.v, t = p.t, s = salin(soc), pengendali = Object.fromEntries(URUT.map(k => [k, v[k]]));
  return {
    format: FORMAT, nama: t.nama, tanggal: t.tanggal, versi: String(v.versi), alasan: t.alasan, pembuat: t.pembuat, pemeriksa: t.pemeriksa,
    diuji_simulasi: t.diuji, data_dummy: dummy(), pengendali, hash: hashP(pengendali), soc: s, hash_soc: hashS(s), sumber_soc: sumber,
    daerah: { nama: t.d_nama, gas_min: v.gas_min, gas_maks: v.gas_maks, laut_min: v.laut_min, laut_maks: v.laut_maks },
    rasio: { ff1: v.ff1, ff2: v.ff2, ff3: v.ff3 },
  };
}
const aman = s => s.toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/^-+|-+$/g, '').slice(0, 40).replace(/-$/, '') || 'konfigurasi';
function keluarkan() {
  const p = segarkan(), k = Object.keys(INFO).find(x => p.g[x]);
  if (k) { $('hasil').className = 'buruk'; $('hasil').textContent = 'File belum dibuat. Perbaiki dulu isian yang ditandai merah.'; return tuju(k); }
  const o = susun(p), teks = JSON.stringify(o, null, 1), nama = aman(o.nama) + '-v' + o.versi + '-' + o.hash + '.json';
  simpan(nama, teks);
  tersimpan = potret();
  $('hasil').className = 'baik';
  $('hasil').textContent = pesanSimpan(nama) + ' Catat kedua kode hash, lalu cocokkan dengan layar alat.';
}
function keluarkanDraf() {
  const o = { format: FORMAT, status: 'draf', isian: isian(), soc, sumber_soc: sumber, pembanding: dasar }, n = 'draf-' + aman($('nama').value) + '.json';
  simpanDraf(n, JSON.stringify(o, null, 1)); tersimpan = potret(); kabar(n + ' dibuat. Draf tidak punya hash, jadi alat uji akan menolaknya.');
}
async function buka(berkas) {
  try {
    let d; try { d = JSON.parse(await berkas.text()); } catch { throw Error('File ini bukan .json yang utuh.'); }
    if (!d || d.format !== FORMAT) throw Error('File ini bukan konfigurasi alat uji.');
    if (d.status === 'draf') {
      const s = susunSoc(d.soc), b = d.pembanding;
      if (!d.isian || !b || !b.nilai) throw Error('Isi draf tidak lengkap.');
      const bs = susunSoc(b.soc);
      isi(d.isian); soc = s; sumber = d.sumber_soc || berkas.name; dasar = { ...b, soc: bs };
      kabar('Draf ' + berkas.name + ' dibuka.');
    } else {
      const p = d.pengendali;
      if (!p || URUT.some(k => typeof p[k] !== 'number')) throw Error('Setelan pengendali tidak lengkap.');
      const s = d.soc ? susunSoc(d.soc) : salin(BAWAAN.soc), sama = (a, b) => String(a || '').toUpperCase() === b;
      if (!sama(d.hash, hashP(p)) || (d.soc && !sama(d.hash_soc, hashS(d.soc)))) throw Error('Hash tidak cocok, berarti isinya berubah setelah file dibuat.');
      const r = d.daerah || {}, n = { ...LAIN, ...(r.nama && { d_nama: String(r.nama) }) };
      for (const [o, ks] of [[r, ['gas_min', 'gas_maks', 'laut_min', 'laut_maks']], [d.rasio || {}, ['ff1', 'ff2', 'ff3']]]) for (const k of ks) if (typeof o[k] === 'number') n[k] = o[k];
      const nilai = { ...Object.fromEntries(URUT.map(k => [k, p[k]])), ...n };
      const t = k => typeof d[k] === 'string' ? d[k] : '';
      isi({ ...nilai, nama: t('nama'), tanggal: hariIni(), alasan: '', pembuat: t('pembuat'), pemeriksa: '', diuji: false });
      soc = s; sumber = d.soc ? berkas.name : BAWAAN.sumber; dasar = { judul: berkas.name, nilai, soc: salin(s) };
      kabar(berkas.name + ' dibuka dan hash-nya cocok. Ubah nilainya, naikkan versi, lalu isi alasan perubahan.');
    }
    $('gsoc').hidden = true; gambarH(); sudahUbah(); segarkan(); tersimpan = potret();
  } catch (e) { kabar(berkas.name + ' tidak dibuka. ' + e.message, true); }
}
const potret = () => JSON.stringify([isian(), soc]);

/* ---- mulai */
bangunIsian();
soc = salin(BAWAAN.soc); sumber = BAWAAN.sumber; dasar = dasarBawaan();
isi({ ...nilaiBawaan(), ...DUMMY, tanggal: hariIni(), sp: -155.6, versi: 2, diuji: false });
$('export').textContent = tombol; $('draf').hidden = !simpanDraf;
gambarH(); segarkan(); tersimpan = potret();

$('form').addEventListener('input', e => { if (NILAI.includes(e.target.id)) batalUji(); sudahUbah(); segarkan(); });
$('form').addEventListener('submit', e => e.preventDefault());
$('form').addEventListener('keydown', e => { if (e.key === 'Enter' && e.target.tagName === 'INPUT') e.preventDefault(); });
$('export').onclick = keluarkan; $('draf').onclick = keluarkanDraf;
for (const [t, f, kerja] of [['buka', 'fbuka', buka], ['impor', 'fimpor', impor]]) {
  $(t).onclick = () => $(f).click();
  $(f).onchange = async () => { const b = $(f).files[0]; if (b) await kerja(b); $(f).value = ''; };
}
$('kosong').onclick = () => {
  soc = salin(BAWAAN.soc); sumber = BAWAAN.sumber; dasar = dasarBawaan();
  isi({ ...nilaiBawaan(), nama: '', pembuat: '', pemeriksa: '', alasan: '', tanggal: hariIni(), diuji: false });
  gambarH(); sudahUbah(); segarkan(); kabar('Formulir berisi konfigurasi bawaan. Isi identitasnya, lalu ubah nilai yang perlu.'); $('nama').focus({ preventScroll: true });
};
if (awal) buka(new File([awal.teks], awal.namaFile));
return { berubah: () => potret() !== tersimpan, buka: (namaFile, teks) => buka(new File([teks], namaFile)) };
}
