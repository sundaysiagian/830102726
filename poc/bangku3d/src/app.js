/* Penghubung antara keadaan alat (mesin.js) dan adegan 3D (meja.js): layar, petunjuk, sentuhan, dan papan ketik. */
import { buatMesin, K, f, jepit, LAMA_BANDING } from './mesin.js';
import { buatMeja } from './meja.js';
import { tulisLcd } from './bagian.js';
import { buatFormulir } from '../../formulir/formulir.mjs';

const $ = i => document.getElementById(i), kv = $('k');
const G = { i: -1, f: 'bebas', key: '', z: '', th: 0, tanda: null };
const pesan = (t, g) => { if (g || G.f === 'bebas' || G.f === 'hasil' && performance.now() - G.th > 1500) $('pesan').textContent = t; };
const gagal = t => { $('tunggu').hidden = false; $('tunggu').textContent = t; };
const SALAM = 'Alat uji ini sedang menjaga suhu LNG. Coba ganggu.';
const MC = { OFF: '#555', INIT: '#8a6500', MANUAL: '#44525d', AUTO: '#1c7c3c', BACKUP: '#b35300', FAULT: '#c0261a' };
const INFO = { kotak: 'Enclosure ABS 250 × 190 × 80 mm, tutupnya dilepas.', jetson: 'Jetson Orin Nano Super: board kilang. Pada alat jadi, board ini menghitung model kilang dan mengeluarkan nilai ukur lewat DAC.', esp: 'ESP32-DevKitC V4: board pengendali. Kode C di halaman ini sama dengan kode di firmware ESP32.', daya: 'Board daya: 5 V untuk pengendali, 19 V untuk board kilang. Titik emasnya bisa diukur.', m4: 'M4, rantai sinyal analog 0–3,0 V. Empat sinyal ukur dan dua perintah lewat kabel di tengah.', dac: 'MCP4725: DAC 12 bit, mengubah angka menjadi tegangan. Satu modul untuk satu sinyal, 0,81 mV per kode.', adc: 'ADS1115: ADC 16 bit 4 kanal, membaca tegangan menjadi angka, 0,125 mV per kode.', m5: 'M5, board di belakang panel: menambahkan bias dan noise, serta membuka kontak kabel.', panel: 'Panel depan: layar, tombol, sakelar gangguan, dan lampu status.', o1: 'Layar board kilang: keadaan model dan suhu LNG yang sebenarnya.', o2: 'Layar pengendali: nilai yang terbaca pengendali. Tekan PILIH untuk ganti tampilan.', usb: 'Soket USB untuk file konfigurasi, tersambung ke port USB Jetson di dalam enclosure.', dmm: 'Multimeter 4½ digit. Ketuk titik emas mana pun untuk mengukur tegangannya.' };

function jalan() {
  const M = buatMesin(pesan), { X } = M, PARKIR = [-999, -999]; X.r = PARKIR; X.b = PARKIR;
  const J = buatMeja(kv, M);

  /* ---------- layar ponsel, 85 x 176 mm ---------- */
  const pc = J.kaca.material.map.userData.ctx, GAS = [100, 101.5, 103], LAUT = [6, 7.5, 9], BIRU = '#1767b0', JINGGA = '#c75f00', TINTA = '#14202a', ABU = '#4d5b66';
  const tombolHp = [...GAS.map((v, i) => ({ a: 'gas' + v, l: 'Laju gas ' + f(v, 1) + '%', r: [6 + i * 24.6, 122, 23.4, 12.5], t: String(v).replace('.', ',') + '%', on: () => X.gas === v })), ...LAUT.map((v, i) => ({ a: 'laut' + v, l: 'Air laut ' + f(v, 1) + ' °C', r: [6 + i * 24.6, 147, 23.4, 12.5], t: String(v).replace('.', ',') + ' °C', on: () => X.laut === v }))];
  const tx = (s, x, y, u = 4.6, w = TINTA, rata = 'left', tebal = 600) => { pc.font = `${tebal} ${u}px Barlow, Arial, sans-serif`; pc.fillStyle = w; pc.textAlign = rata; pc.textBaseline = 'alphabetic'; pc.fillText(s, x, y); };
  const garis = (p, w, l, putus) => { if (p.length < 2) return; pc.beginPath(); p.forEach(([a, b], i) => i ? pc.lineTo(a, b) : pc.moveTo(a, b)); pc.strokeStyle = w; pc.lineWidth = l; pc.lineJoin = 'round'; pc.setLineDash(putus || []); pc.stroke(); pc.setLineDash([]); };
  let laju = 1, Jl = [M.y.J, M.y.T_LNG], tenang = true, tCek = 0;
  function ponsel() {
    pc.fillStyle = '#fbfcfc'; pc.fillRect(0, 0, 85, 176);
    if (!M.jet()) { tx('Menunggu board kilang', 42.5, 80, 5, ABU, 'center'); return; }
    const T = M.y.T_LNG, x0 = 6, x1 = 62, y0 = 44, y1 = 84, W = M.W, h = M.hasil, luar = T > -155;
    tx('Suhu LNG', 6, 18, 4.6, ABU); tx(f(T) + ' °C', 6, 32, 14, !X.run ? ABU : luar ? '#c0261a' : TINTA, 'left', 700);
    pc.fillStyle = '#edf1f3'; pc.fillRect(x0, y0, x1 - x0, y1 - y0);
    if (W || h) {
      const d = (W || h).d, atas = Math.max(4.5, ...d.map(z => z[1])) + .4, sx = t => x0 + (x1 - x0) * t / LAMA_BANDING, sy = v => y1 - (y1 - y0) * jepit(v, 0, atas) / atas;
      tx('ΔT terkecil di penukar kalor', 6, 40.5, 4.2, TINTA); garis([[x0, sy(2)], [x1, sy(2)]], '#c0261a', .6, [1.6, 1.2]); tx('batas 2 K', x1 + 1.4, sy(2) + 1.3, 3.8, '#c0261a');
      garis(d.map(z => [sx(z[0]), sy(z[2])]), JINGGA, 1.3); garis(d.map(z => [sx(z[0]), sy(z[1])]), BIRU, 1.3);
      if (d.length > 3) { const e = d[d.length - 1]; let a = sy(e[1]), b = sy(e[2]); if (Math.abs(a - b) > 4) { if (Math.abs(b - sy(2)) < 4.4) b = sy(2) + (b > sy(2) ? 4.4 : -4.4); tx('SOC', x1 + 1.4, a + 1.3, 3.8, BIRU); tx('tanpa SOC', x1 + 1.4, b + 1.3, 3.8, JINGGA); } }
      tx('0', x0, y1 + 4.6, 3.6, ABU); tx('40 menit', x1, y1 + 4.6, 3.6, ABU, 'right');
    } else {
      const H = M.H, rentang = 60, ys = H.flatMap(z => [z[1], z[2]]), lo = Math.min(-155.8, ...ys) - .05, hi = Math.max(-154.85, ...ys) + .05, sx = t => jepit(x1 - (x1 - x0) * (M.now - t) / (rentang * Math.max(1, X.laju / 2)), x0, x1), sy = v => y1 - (y1 - y0) * (v - lo) / (hi - lo);
      tx('60 detik terakhir', 6, 40.5, 4.2, TINTA); garis([[x0, sy(-155)], [x1, sy(-155)]], '#c0261a', .6, [1.6, 1.2]); tx('batas', x1 + 1.4, sy(-155) + 1.3, 3.8, '#c0261a');
      garis(H.map(z => [sx(z[0]), sy(z[2])]), JINGGA, .9); garis(H.map(z => [sx(z[0]), sy(z[1])]), BIRU, 1.3);
      if (H.length) { const e = H[H.length - 1], a = sy(e[1]), b = sy(e[2]); if (Math.abs(a - b) > 4) { tx('sebenarnya', x1 + 1.4, a + 1.3, 3.8, BIRU); tx('terbaca', x1 + 1.4, b + 1.3, 3.8, JINGGA); } else tx('LNG', x1 + 1.4, a + 1.3, 3.8, BIRU); }
    }
    tx('Kerugian terhadap optimum', 6, 98, 4.6);
    const nilai = r => r.langgar.length ? 'di luar batas' : r.rugi === null ? 'tidak tersedia' : f(Math.max(0, r.rugi), 0) + ' USD/jam';
    if (h) { tx('Dengan SOC', 6, 105, 4.4, BIRU); tx(nilai(h.soc), 79, 105, 4.8, TINTA, 'right'); tx('Tanpa SOC', 6, 111.5, 4.4, JINGGA); tx(nilai(h.tetap), 79, 111.5, 4.8, h.tetap.langgar.length ? '#c0261a' : TINTA, 'right'); }
    else if (W) tx(`Menghitung, menit ${Math.floor(W.t / 60)} dari 40`, 6, 106, 4.4, ABU);
    else { const r = M.rugi(), a = X.run && X.mode === 'AUTO'; tx('Dengan SOC', 6, 106, 4.4, BIRU); tx(!a ? 'SOC ditahan' : !tenang ? 'berubah' : r.langgar.join() === 'T_LNG' ? 'belum di setpoint' : nilai(r), 79, 106, 4.8, TINTA, 'right'); }
    tx('Laju gas masuk', 6, 119, 4.4, ABU); tx('Suhu air laut', 6, 144, 4.4, ABU);
    for (const b of tombolHp) { const on = b.on(); pc.beginPath(); pc.roundRect(...b.r, 2); pc.fillStyle = on ? TINTA : '#fff'; pc.fill(); pc.strokeStyle = TINTA; pc.lineWidth = .45; pc.stroke(); tx(b.t, b.r[0] + b.r[2] / 2, b.r[1] + 8.2, 5.2, on ? '#fff' : TINTA, 'center'); }
    tx(laju > 1.5 ? `Waktu dipercepat ${Math.round(laju)}×` : X.run ? 'Waktu normal' : 'Model berhenti', 42.5, 168.5, 4, laju > 1.5 || !X.run ? '#8a2b06' : ABU, 'center');
  }
  /* ---------- layar kecil panel, 36 x 22 mm ---------- */
  function oled(i, baris) { const t = J.oled[i], k = JSON.stringify(baris); if (t.kunci === k) return; t.kunci = k; const c = t.userData.ctx; c.fillStyle = '#010304'; c.fillRect(0, 0, 36, 22); c.fillStyle = '#c4ecff'; c.textAlign = 'left'; c.textBaseline = 'alphabetic'; c.font = '5.6px VT323, monospace'; baris.forEach((s, n) => c.fillText(s, 1.4, 5 + n * 5)); t.needsUpdate = true; }
  /* alasan FAULT dalam dua baris berisi paling banyak 15 huruf, dipotong di antara kata */
  const bungkus = s => { const b = ['']; for (const k of s.split(' ')) { const n = b.at(-1); if ((n + ' ' + k).trim().length <= 15) b[b.length - 1] = (n + ' ' + k).trim(); else b.push(k); } return b.slice(0, 2); };
  const mt = t => [t / 60, t % 60].map(z => String(Math.floor(z)).padStart(2, '0')).join(':');
  let vm = 0, lcdTeks = '', hasilLalu = null;
  function lukis() {
    const m = X.mode, on = M.esp();
    J.lampuPanel({ 1: X.sw && X.p5, 2: m === 'INIT', 3: m === 'MANUAL', 4: m === 'AUTO', 5: m === 'BACKUP', 6: m === 'FAULT', 7: on && (X.tog.some(Boolean) || X.bias) });
    oled(0, !(X.p19 && X.sw) ? [] : X.boot <= 5 ? ['KILANG', 'boot ' + Math.round(X.boot * 20) + '%', '(dipercepat)'] : ['KILANG ' + (X.run ? mt(X.trun) : 'SIAP'), 'T  ' + f(M.y.T_LNG) + ' °C', 'SR ' + f(M.hold, 1) + ' MW', X.tog[5] ? 'VALVE MACET' : X.run && M.Vs[4] > 3.05 ? 'AO1 PUTUS' : M.ff > .5 ? 'FF-1 ' + f(M.ff, 0) + '%' : 'Gas ' + f(X.gas, 1) + '%']);
    let o = []; if (on) {
      o = [m + (m === 'BACKUP' ? ' ' + Math.max(0, 10 - X.tm).toFixed(0) + ' s' : '')];
      if (m === 'INIT') o.push(!M.link() ? 'tunggu kilang' : X.cal < 0 ? 'cek hash' : 'kalibrasi ' + Math.min(X.cal + 1, 11) + '/11', M.cfg.nama.slice(0, 15), 'hash ' + M.cfg.hash);
      else if (m === 'FAULT') o.push(...bungkus(X.why), 'EN atau knob');
      else if (X.page === 0) o.push('T  ' + (M.link() ? f(M.baca[0]) + ' °C' : '--'), 'SP ' + f(M.sp) + ' °C', 'AO1 ' + f(M.perintah(), 1) + ' MW');
      else if (X.page === 1) { const s = M.soc, d = i => 'c' + (i + 1) + ' ' + f(s.c[i] - s.cs[i], 2); o = ['c − c_s', d(0), d(1) , d(2) + ' ' + d(3)]; }
      else if (X.page === 3) o = ['KONFIGURASI', M.cfg.nama.slice(0, 15), 'hash ' + M.cfg.hash, M.cfg.soc ? 'SOC  ' + M.cfg.hash_soc : 'SOC bawaan'];
      else o = [0, 1, 2, 3].map(j => 'AI' + (j + 1) + ' ' + f(M.Vr[j], 3) + ' V');
      o = M.menu.baris(M.now) || o;
    } oled(1, o);
    const u = M.ukur(); vm += (u - vm) * .6; if (Math.abs(u - vm) < .0008) vm = u; const a = Math.abs(vm), s = (vm < -.00005 ? '-' : '') + (a < 2 ? a.toFixed(4) : a.toFixed(3)); if (s !== lcdTeks) { lcdTeks = s; tulisLcd(J.lcd, s, 'V', 'DC'); }
    if (performance.now() - tCek > 1500) { const J1 = M.y.J, T1 = M.y.T_LNG; tenang = Math.abs(J1 - Jl[0]) < 6 && Math.abs(T1 - Jl[1]) < .02; Jl = [J1, T1]; tCek = performance.now(); }
    ponsel(); J.kaca.material.map.needsUpdate = true;
    $('mode').textContent = m; $('mode').style.background = MC[m]; $('ht').textContent = M.jet() ? 'LNG ' + f(M.y.T_LNG) + ' °C' + (X.run ? '' : ', model berhenti') : ''; $('sim').textContent = laju > 1.5 ? `Simulasi, waktu ${Math.round(laju)}×` : 'Simulasi';
    for (const [e, q] of tahan) { const v = String(!!q()); if (e.getAttribute('aria-pressed') !== v) e.setAttribute('aria-pressed', v); }
    if (M.hasil && M.hasil !== hasilLalu) { // ringkasan pembandingan di luar tur
      const h = M.hasil, lewat = i => h.d.filter(z => z[i] < 2).length / 3, a = lewat(1); hasilLalu = h;
      pesan(h.soc.langgar.length ? 'Pada gangguan ini SOC pun berakhir di luar batas.' : (a ? 'Dengan SOC, ΔT sempat di bawah 2 K selama ' + f(a, 0) + ' menit, lalu pulih. ' : 'Dengan SOC, kilang tetap di dalam batas. ') + (h.tetap.langgar.length ? 'Tanpa SOC, kilang tetap di luar batas.' : 'Tanpa SOC, kerugiannya ' + f(h.tetap.rugi, 0) + ' USD/jam.'));
    }
    pandu();
  }

  /* ---------- aksi ---------- */
  function aksi(a) {
    J.ditekan(a);
    if (a.startsWith('tp:')) { X.r = a.slice(3).split(',').map(Number); X.b = X.r[0] === 36 ? [41, 150.5] : [80, 150.5]; if (X.r[1] === 150.5 && X.r[0] === X.b[0]) X.b = X.b[0] === 80 ? [41, 150.5] : [80, 150.5]; vm = M.ukur(); pesan('Probe merah di ' + M.dekat(X.r, .5)[3] + ': ' + f(M.ukur(), 3) + ' V.'); return; }
    M.aksi(a); if (a.startsWith('knob')) lukis();
  }
  const parkir = () => { X.r = PARKIR; X.b = PARKIR; };
  function lihat(z, cepat) { J.lihat(z, cepat); $('semua').hidden = z === 'meja'; $('buat').hidden = z !== 'meja'; }
  $('semua').addEventListener('click', () => lihat('meja'));
  const bebas = () => { J.bebas(); $('semua').hidden = false; };

  /* ---------- kontrol papan ketik dan pembaca layar ---------- */
  const tahan = [], keadaan = { usb: () => X.usb, sw: () => X.sw, p5: () => X.p5, p19: () => X.p19 }; for (let i = 0; i < 7; i++) keadaan['t' + i] = () => X.tog[i];
  const tambah = (l, z, p, lakukan, q) => { const b = document.createElement('button'); b.textContent = l; b.addEventListener('click', lakukan); b.addEventListener('focus', () => { if (!b.matches(':focus-visible')) return; if (J.zona !== z) lihat(z); G.fokus = p; }); b.addEventListener('blur', () => { G.fokus = null; }); $('akses').append(b); if (q) tahan.push([b, q]); };
  for (const h of J.hit) if (h.a) tambah(h.l, h.z, () => J.letak(h.a) || h.p, () => aksi(h.a), keadaan[h.a]); else if (h.d) tambah(h.l + ', cabut atau pasang', h.z, () => J.letak(h.d), () => M.ketukKabel(+h.d[1]), () => M.sambung(+h.d[1]));
  for (const b of tombolHp) tambah(b.l, 'ponsel', () => J.letak('layar', [b.r[0] + 11.7, b.r[1] + 6]), () => aksi(b.a), b.on);

  /* ---------- yang bisa dicoba ---------- */
  const minta = a => () => J.letak(a), N = (key, t, z, p, el) => ({ key, t, z, p, el }), kd = (key, t, p) => N(key, t, 'kendali', p);
  /* memutar knob sampai pilihan ke-i, lalu menekannya */
  const pilihan = (i, t) => { const k = M.menu.pilihan; return k === i ? kd('ok' + M.menu.di + i, 'Tekan knob untuk memilih ' + t + '.', 'knob') : kd('ke' + (k < i) + i + M.menu.di, 'Putar knob ke ' + (k < i ? 'kanan' : 'kiri') + ' sampai ' + t + '.', k < i ? 'knob+' : 'knob-'); };
  function kenalKnob() {
    const m = M.menu; if (!['MANUAL', 'AUTO'].includes(X.mode) || !X.run || X.plug.includes(null)) return M.berikut();
    if (X.mode === 'AUTO') return kd('man', 'Tekan MODE untuk pindah ke MANUAL.', 'mode');
    if (X.nk > G.nk && m.di !== 'ubah') return M.y.T_LNG > M.sp - .08 && M.hold > 41.5 && X.tm < 45 ? N('lihat', 'Kompresor bekerja lebih kuat, suhu LNG turun.', 'ponsel') : kd('auto', 'Tekan MODE untuk kembali ke AUTO.', 'mode');
    if (m.di === 'layar') return kd('buka', 'Tekan knob untuk membuka menu.', 'knob'); if (m.di === 'menu') return pilihan(0, 'AO1 SR1');
    if (m.di === 'file') return pilihan(M.file().length, 'Kembali'); if (m.id !== 'W.SR1') return kd('kirim' + m.id, 'Tekan knob.', 'knob');
    return m.nilai < 42.9 ? kd('naik', 'Putar knob ke kanan sampai 43,0 MW.', 'knob+') : kd('kirim', 'Tekan knob untuk mengirim perintah.', 'knob');
  }
  function pakaiFile() {
    const m = M.menu, b = M.baru; if (!b) return $('form').hidden ? N('form', 'Buat file konfigurasi di formulir.', 'meja', null, 'buat') : N('isi', 'Periksa isian, lalu simpan ke USB.', 'meja');
    if (!X.usb && M.cfg !== b) return N('usb', 'Colokkan USB di sisi kanan enclosure.', 'usb', 'usb');
    if (M.cfg === b || !['MANUAL', 'AUTO'].includes(X.mode)) return X.mode === 'INIT' ? kd('cek', 'INIT: samakan hash di layar dengan catatan, ' + b.hash + '.') : M.berikut();
    if (X.mode === 'AUTO') return kd('man', 'Tekan MODE untuk pindah ke MANUAL.', 'mode'); if (m.di === 'layar') return kd('buka', 'Tekan knob untuk membuka menu.', 'knob');
    if (m.di === 'menu') return pilihan(7, 'Konfigurasi'); if (m.di === 'ubah') return kd('batal', 'Tekan knob.', 'knob'); return pilihan(M.file().indexOf(b), b.nama);
  }
  const D = [
    { t: 'Cabut kabel AI1.', z: 'sinyal', p: minta('w0'), ok: () => X.mode === 'BACKUP', h: () => 'Kabel putus langsung terdeteksi. Perintah terakhir ditahan.', hz: 'kendali', b: 'Pulihkan' },
    { pandu: 1, ok: () => !M.berikut(), h: () => 'Pulih. Suhu LNG dijaga lagi.', hz: 'meja', b: 'Lanjut' },
    { siap: 1, t: 'Putar BIAS sampai +5.', z: 'gangguan', p: minta('bias+'), ok: () => X.bias === 2 && X.ch === 0, h: () => 'Pengendali membaca −155,4 °C, padahal suhu sebenarnya turun.', hz: 'ponsel', b: 'Lanjut' },
    { siap: 1, t: 'Naikkan gas masuk ke 101,5%.', z: 'ponsel', p: () => J.letak('layar', [42.5, 128]), ok: () => M.hasil?.gas === 101.5, tunggu: () => M.W && 'Gangguan yang sama dijalankan dua kali: dengan SOC dan tanpa SOC.', h: () => { const { soc: a, tetap: b } = M.hasil; return !a.langgar.length && b.langgar.includes('minDT') ? 'Dengan SOC, kilang tetap di dalam batas. Tanpa SOC, ΔT turun sampai ' + f(b.minDT, 1) + ' K.' : 'Hasil 40 menit ada di ponsel.'; }, hz: 'ponsel', b: 'Lanjut' },
    { siap: 1, t: 'Ketuk titik emas AI1 di sisi kanan.', z: 'sinyal', p: minta('tp:80,68'), ok: () => X.r[0] === 80 && X.r[1] === 68, h: () => 'Tegangan ini adalah suhu LNG yang dikirim lewat kabel.', hz: 'sinyal', b: 'Lanjut' },
    { siap: 1, langkah: kenalKnob, mulai: () => { G.nk = X.nk; }, ok: () => X.nk > G.nk && X.mode === 'AUTO', h: () => 'Di MANUAL, perintah Anda yang dipakai. Di AUTO, pengendali mengembalikan suhu ke setpoint.', hz: 'ponsel', b: 'Lanjut' },
    { siap: 1, langkah: pakaiFile, mulai: () => { M.baru = null; }, ok: () => M.baru && M.cfg === M.baru && X.mode === 'AUTO', h: () => 'Konfigurasi ' + M.cfg.nama + ' berjalan. Setpoint-nya ' + f(M.sp, 1) + ' °C.', hz: 'ponsel', b: 'Lanjut' },
    { pandu: 1, mati: 1, ok: () => !M.berikut(), h: () => 'Alat rakitan sendiri sudah berjalan.', hz: 'meja', b: 'Ulang dari awal' }];
  const tombol = (t, sepi) => { const b = $('lanjut'); if (b.textContent !== t) b.textContent = t; b.classList.toggle('sepi', !!sepi); };
  function mulai(i) {
    G.i = i; G.f = 'aksi'; G.key = ''; const d = D[i]; parkir(); if (d.siap || i === 0 && (X.mode !== 'AUTO' || X.plug[0] !== 0)) M.siap();
    if (d.mati) { M.siap(); Object.assign(X, { p5: 0, p19: 0, sw: 0, run: 0, mode: 'OFF', uart: 0, plug: Array(6).fill(null), drop: { 6: [96, 46] } }); for (let k = 0; k < 6; k++) X.drop[k] = [56 + (k % 2) * 3, M.yk(k) + 5]; M.H.length = 0; }
    d.mulai?.(); if (d.langkah) { G.tanda = null; G.z = ''; } else if (!d.pandu) { lihat(d.z); G.tanda = d.p; pesan(d.t, 1); } tombol('Lewati', 1);
  }
  function pandu() {
    if (G.f === 'aksi') {
      const d = D[G.i], t = d.tunggu?.();
      if (d.ok()) { G.f = 'hasil'; G.th = performance.now(); G.tanda = null; pesan(d.h(), 1); tombol(d.b); if (J.zona !== d.hz) setTimeout(() => G.f === 'hasil' && lihat(d.hz), 500); }
      else if (d.pandu || d.langkah) arah(d.langkah?.()); else if (d.tunggu) { G.tanda = t ? null : d.p; $('pesan').textContent = t || d.t; }
    } else if (G.f === 'pulih') { if (!M.berikut()) { G.f = 'bebas'; G.tanda = null; pesan('Pulih. Suhu LNG dijaga lagi.', 1); lihat('meja'); } else arah(); }
    else if (G.f === 'bebas') tombol(X.mode === 'MANUAL' && X.good > .3 ? X.run ? 'Kembali ke AUTO' : 'Jalankan' : M.berikut() ? 'Pulihkan' : G.i < 0 ? 'Mulai' : G.i < D.length - 1 ? 'Lanjut' : 'Ulang dari awal');
  }
  function arah(n = M.berikut()) { if (!n || n.key === G.key) return; const lama = G.z; G.key = n.key; G.z = n.z; pesan(n.t, 1); G.tanda = n.el ? () => ({ el: $(n.el) }) : n.p ? minta(n.p) : null; if (n.z !== lama || J.zona !== n.z) lihat(n.z); }
  $('lanjut').addEventListener('click', () => {
    if (G.f === 'aksi') { G.f = 'bebas'; G.tanda = null; pesan('Silakan coba apa saja, atau lanjut.', 1); tombol('Lanjut'); lihat('meja'); return; }
    if (G.f === 'bebas' && M.berikut()) { G.f = 'pulih'; G.key = ''; return; }
    const i = G.i + 1; if (i >= D.length) { M.siap(); parkir(); G.i = -1; G.f = 'bebas'; lihat('meja'); pesan(SALAM, 1); tombol('Mulai'); } else mulai(i);
  });

  /* ---------- formulir konfigurasi: hasilnya masuk ke USB di meja ---------- */
  let formulir = null;
  function bukaForm() {
    $('form').hidden = false; $('buat').hidden = true; if (!formulir) formulir = buatFormulir($('isiform'), { simpan: keUsb, tombol: 'Simpan ke USB', wajibUji: false, pesanSimpan: n => n + ' tersimpan di USB.' });
    $('isiform').style.setProperty('--tinggi-formulir', $('isiform').clientHeight + 'px'); $('tutupform').focus();
  }
  function tutupForm() { $('form').hidden = true; $('buat').hidden = J.zona !== 'meja'; $('buat').focus(); }
  function keUsb(nama, teks) { const tolak = M.simpanUsb(nama, teks); if (tolak) { $('catatform').textContent = 'File ditolak: ' + tolak + '.'; return; } $('catatform').textContent = ''; tutupForm(); pesan(M.baru.nama + ' tersimpan di USB, hash ' + M.baru.hash + '. Colokkan USB di sisi kanan enclosure.'); }
  $('buat').addEventListener('click', bukaForm); $('tutupform').addEventListener('click', tutupForm);
  $('filelain').addEventListener('change', async e => { const z = e.target.files[0]; e.target.value = ''; if (z) keUsb(z.name, z.size > 65536 ? '' : await z.text()); });

  /* ---------- sentuhan dan tetikus: ketuk, tarik kabel, putar kamera, cubit ---------- */
  const jari = new Map(), titik = e => { const r = kv.getBoundingClientRect(); return [e.clientX - r.left, e.clientY - r.top]; }, jauh = () => J.zona === 'meja' || J.zona === 'bebas' && J.skala() < 1.45; let tekan = null;
  const cubit = () => { const [a, b] = [...jari.values()]; Object.assign(tekan, { jarak: Math.hypot(a.clientX - b.clientX, a.clientY - b.clientY), cx: (a.clientX + b.clientX) / 2, cy: (a.clientY + b.clientY) / 2, d: J.kini.d }); };
  const geser = (dx, dy) => { const k = 1 / J.skala(), A = J.kini.az * Math.PI / 180, E = J.kini.el * Math.PI / 180, t = J.kini.t; t.x = jepit(t.x - dx * k * Math.cos(A) - dy * k * Math.sin(A) * Math.sin(E), -320, 320); t.z = jepit(t.z + dx * k * Math.sin(A) - dy * k * Math.cos(A) * Math.sin(E), -260, 380); t.y = jepit(t.y + dy * k * Math.cos(E), 0, 160); };
  kv.addEventListener('pointerdown', e => {
    if (e.pointerType === 'mouse' && e.button === 1) return; kv.setPointerCapture(e.pointerId); jari.set(e.pointerId, e); J.henti();
    const h = J.pilih(e.clientX, e.clientY, e.pointerType === 'mouse' ? 0 : 22); tekan = { e, h, kab: h?.d && !jauh() && !e.button ? +h.d[1] : -1, knob: h?.a?.startsWith('knob') && !jauh() && !e.button, geser: 0, kanan: e.button === 2, dua: jari.size > 1, x: e.clientX, y: e.clientY };
    if (jari.size === 2) cubit(); if (jari.size > 1 && J.seret) J.seret = null;
  });
  kv.addEventListener('contextmenu', e => e.preventDefault());
  kv.addEventListener('pointermove', e => {
    if (!jari.has(e.pointerId) || !tekan) { if (e.pointerType === 'mouse') { const h = J.pilih(e.clientX, e.clientY, 0); kv.classList.toggle('bisa', !!h && (jauh() || !!h.a || !!h.d || !!h.hp && tombolHp.some(b => h.sx >= b.r[0] && h.sx <= b.r[0] + b.r[2] && h.sy >= b.r[1] && h.sy <= b.r[1] + b.r[3]))); } return; }
    jari.set(e.pointerId, e);
    if (jari.size === 2 && tekan.jarak) { const [a, b] = [...jari.values()], cx = (a.clientX + b.clientX) / 2, cy = (a.clientY + b.clientY) / 2; J.kini.d = jepit(tekan.d * tekan.jarak / Math.max(20, Math.hypot(a.clientX - b.clientX, a.clientY - b.clientY)), 130, 2000); geser(cx - tekan.cx, cy - tekan.cy); tekan.cx = cx; tekan.cy = cy; J.pakai(); bebas(); return; }
    if (jari.size > 2) return; if (!tekan.geser && Math.hypot(e.clientX - tekan.e.clientX, e.clientY - tekan.e.clientY) < 7) return; tekan.geser = 1; kv.classList.add('tarik');
    if (tekan.knob) { const d = (e.clientX - tekan.x) - (e.clientY - tekan.y), n = Math.trunc(d / 14); if (n) { for (let i = 0; i < Math.abs(n); i++) M.aksi(n > 0 ? 'knob+' : 'knob-'); tekan.x = e.clientX; tekan.y = e.clientY; lukis(); } return; }
    if (tekan.kab >= 0) { const p = J.diBidang(e.clientX, e.clientY); if (p) { p.x = jepit(p.x, -112, 112); p.z = jepit(p.z, -80, 70); J.seret = { k: tekan.kab, p }; } }
    else if (!tekan.dua) { const dx = e.clientX - tekan.x, dy = e.clientY - tekan.y; if (tekan.kanan) geser(dx, dy); else { J.kini.az -= dx * .32; J.kini.el = jepit(J.kini.el + dy * .25, 6, 86); } J.pakai(); bebas(); }
    tekan.x = e.clientX; tekan.y = e.clientY;
  });
  function batal() { jari.clear(); tekan = null; J.seret = null; kv.classList.remove('tarik'); }
  addEventListener('blur', batal); document.addEventListener('visibilitychange', () => { if (document.hidden) batal(); });
  function lepas(k, p) {
    const s = J.denah(p), js = k === 6 ? [6] : [0, 1, 2, 3, 4, 5], j = js.find(z => { const q = J.denah(J.lubang(z)); return Math.hypot(q[0] - s[0], q[1] - s[1]) < 7; }), dulu = k === 6 ? 6 : X.plug[k];
    if (j !== undefined && (k === 6 || dulu === j || !X.plug.includes(j))) { if (!(M.sambung(k) && dulu === j)) M.pasangKabel(k, j); } else if (j !== undefined) pesan('Soket ' + K[j].n + ' masih terisi. Cabut dulu kabelnya.'); else if (M.sambung(k)) M.lepasKabel(k, s); else X.drop[k] = s;
  }
  function selesai(e) {
    if (!jari.delete(e.pointerId)) return; const t = tekan; if (!t) return; if (jari.size) { t.dua = 1; if (jari.size === 2) cubit(); else { const [a] = jari.values(); t.x = a.clientX; t.y = a.clientY; } return; }
    tekan = null; kv.classList.remove('tarik'); const s = J.seret; J.seret = null; if (t.dua || e.type !== 'pointerup') return;
    if (s) return lepas(s.k, s.p); if (t.geser || t.kanan) return; const h = t.h; if (!h) return;
    if (jauh()) { if (h.z && h.z !== 'meja') lihat(h.z); return; }
    if (h.d) return M.ketukKabel(+h.d[1]); if (h.a) return aksi(h.a);
    if (h.hp && J.zona !== 'meja') { const b = tombolHp.find(b => h.sx >= b.r[0] - 1 && h.sx <= b.r[0] + b.r[2] + 1 && h.sy >= b.r[1] - 4 && h.sy <= b.r[1] + b.r[3] + 4); if (b) aksi(b.a); return; }
    if (J.zona === 'meja') { if (h.z !== 'meja') lihat(h.z); } else if (INFO[h.i]) pesan(INFO[h.i]);
  }
  for (const n of ['pointerup', 'pointercancel', 'lostpointercapture']) kv.addEventListener(n, selesai);
  let roda = 0; kv.addEventListener('wheel', e => { e.preventDefault();
    if (!jauh() && J.pilih(e.clientX, e.clientY, 0)?.a?.startsWith('knob')) { roda += e.deltaY * (e.deltaMode ? 30 : 1); if (Math.abs(roda) >= 40) { M.aksi(roda > 0 ? 'knob+' : 'knob-'); roda = 0; lukis(); } return; }
    J.henti(); J.kini.d = jepit(J.kini.d * jepit(Math.exp(e.deltaY * .0012), .7, 1.4), 130, 2000); J.pakai(); bebas(); }, { passive: false });
  addEventListener('keydown', e => { if (e.key === 'Escape') { if (!$('form').hidden) return tutupForm(); batal(); lihat('meja'); } });
  kv.addEventListener('webglcontextlost', e => { e.preventDefault(); gagal('Gambar 3D terhenti. Muat ulang halaman ini.'); });

  /* ---------- putaran utama ---------- */
  const tempel = (el, p, dx = 0, dy = 0) => { if (!p) { el.hidden = true; return; } const q = p.el?.getBoundingClientRect(), k = kv.getBoundingClientRect(), [x, y, ok] = q ? [q.left + q.width / 2 - k.left, q.top + q.height / 2 - k.top, !p.el.hidden] : J.keLayar(p); el.hidden = !ok; el.style.transform = `translate(${x.toFixed(1)}px,${y.toFixed(1)}px) translate(${dx},${dy})`; };
  let ta = performance.now(), tl = 0, sisa = 0, tr = 0;
  function putar(t) {
    requestAnimationFrame(putar); if (t - tr < 30) return; const nyata = t - tr; tr = t; const dt = Math.min(.5, (t - ta) / 1e3); ta = t;
    sisa = Math.min(sisa + dt * X.laju, Math.max(1, X.laju * .5)); let n = 0; const b0 = performance.now(), jatah = X.laju > 20 ? 20 : 60;
    while (sisa >= .1) { M.tick(); sisa -= .1; n++; if (X.laju === 1 && sisa > 1) sisa = 1; if (n % 10 === 0 && performance.now() - b0 > jatah) { sisa = 0; break; } }
    laju = X.laju === 1 ? 1 : laju < 1.5 ? Math.max(2, n * .1 / Math.max(.01, dt)) : laju + (n * .1 / Math.max(.01, dt) - laju) * .08; if (X.laju === 10) laju = 10;
    J.segar(dt); if (t - tl > (X.laju > 20 ? 250 : 140)) { tl = t; lukis(); }
    tempel($('tanda'), G.tanda?.()); tempel($('fokus'), G.fokus?.()); const uk = X.r !== PARKIR && J.zona !== 'meja' ? J.letak('tp:' + X.r) : null; tempel($('volt'), uk, X.r[0] < 58 ? 'calc(-100% - 14px)' : '14px', '-160%'); if (uk) $('volt').textContent = f(vm, 3) + ' V';
    J.render(X.laju === 1 ? nyata : 0);
  }
  new ResizeObserver(() => J.tata()).observe(kv); J.tata(); J.segar(1); lukis(); J.render(); pesan(SALAM, 1); $('lanjut').disabled = false; $('tunggu').hidden = true;
  requestAnimationFrame(t => { ta = tr = t; requestAnimationFrame(putar); });
  /*UJI*/
}
const huruf = Promise.all(['600 16px Barlow', '700 16px Barlow', '16px VT323'].map(z => document.fonts.load(z))).catch(() => { });
Promise.race([huruf, new Promise(r => setTimeout(r, 2500))]).then(() => setTimeout(() => { try { jalan(); } catch (e) { console.error(e); gagal(document.createElement('canvas').getContext('webgl2') ? 'Halaman gagal dimuat: ' + e.message : 'Browser ini tidak bisa menampilkan 3D (WebGL 2). Coba Chrome atau Edge terbaru.'); } }, 30));
