/* Keadaan alat uji: catu, kabel, rantai sinyal, pengendali, kilang, dan SOC. Tidak bergantung pada tampilan, jadi bisa diuji di node.
 * Kilang (kilang.js) = port model/emulator. Pengendali (kendali.wasm.js) = poc/kendali/kendali.c. SOC (soc.js) = c = Hy proyek. */
import { buatKilang } from './kilang.js';
import * as KD from './kendali.wasm.js';
import { buatSoc } from './soc.js';
import AWAL from './awal.js';
import { buatMenu } from '../../web/menu.js';
import F1 from '../../konfigurasi/1-bawaan.json' with { type: 'json' };
import F2 from '../../konfigurasi/2-setpoint-156.json' with { type: 'json' };
import F3 from '../../konfigurasi/3-pi-lambat.json' with { type: 'json' };
import F4 from '../../konfigurasi/4-contoh-rusak.json' with { type: 'json' };

export const BATAS_T = -155;
/* ---------- file konfigurasi ---------- */
const URUT = Object.keys(KD.KONFIG), hex8 = n => n.toString(16).toUpperCase().padStart(8, '0');
const hashP = p => hex8(KD.crc32(KD.floats(...URUT.map(n => p[n])))), hashS = s => hex8(KD.crc32(KD.floats(...s.H.flat(), ...s.cs)));
/* teks JSON -> file, atau { tolak: alasan }. Hash yang salah tetap diterima di sini; yang menolaknya pengendali */
export function bacaFile(teks) {
  let z; try { z = JSON.parse(teks); } catch { return { tolak: 'isinya bukan JSON' }; }
  const angka = v => typeof v === 'number' && Number.isFinite(v), hash = h => typeof h === 'string' && /^[0-9a-f]{8}$/i.test(h);
  if (z?.format !== 'konfigurasi-alat-uji') return { tolak: 'formatnya bukan konfigurasi alat uji' };
  if (z.status === 'draf' || !hash(z.hash)) return { tolak: 'belum punya hash' };
  if (typeof z.nama !== 'string' || !z.nama.trim()) return { tolak: 'namanya kosong' };
  if (!z.pengendali || !URUT.every(n => angka(z.pengendali[n]))) return { tolak: 'nilai pengendali tidak lengkap' };
  if (z.soc && !(z.soc.H?.length === 4 && z.soc.H.every(b => b?.length === 17 && b.every(angka)) && z.soc.cs?.length === 4 && z.soc.cs.every(angka) && hash(z.hash_soc))) return { tolak: 'H atau cs tidak lengkap' };
  return { nama: z.nama.trim().slice(0, 40), pengendali: z.pengendali, hash: z.hash.toUpperCase(), soc: z.soc || null, hash_soc: z.soc ? z.hash_soc.toUpperCase() : '' };
}
const [BAWAAN, ...CONTOH] = [F1, F2, F3, F4].map(z => bacaFile(JSON.stringify(z)));
const dataD3 = c => { const b = KD.dataKonfig(c.pengendali); new DataView(b.buffer).setUint32(b.length - 4, parseInt(c.hash, 16), true); return b; };
/* alasan penolakan oleh kendali.c sendiri, dicoba di salinan terpisah; '' = diterima */
function tolakan(c) { const B = KD.buatKendali(); B.terima(KD.frame(0, KD.D3, dataD3(c)), 1000); return B.namaMode === 'FAULT' ? hashP(c.pengendali) === c.hash ? 'nilai konfigurasi tidak wajar' : 'hash tidak cocok' : c.soc && hashS(c.soc) !== c.hash_soc ? 'hash SOC tidak cocok' : ''; }
export const f = (x, n = 2) => x.toFixed(n).replace('.', ',').replace('-', '−');
export const jepit = (x, a, b) => Math.min(b, Math.max(a, x));
/* kanal analog: rentang menurut B300 Tabel C1, 0-3,0 V */
export const K = [
  { n: 'AI1', y: 'T_LNG', t: 'suhu LNG', lo: -165, hi: -145, u: '°C', c: '#d63a22' },
  { n: 'AI2', y: 'sh4', t: 'superheat isap SR', lo: 0, hi: 30, u: 'K', c: '#e8a412' },
  { n: 'AI3', y: 'pr.Ph', t: 'tekanan keluaran kompresor PR', lo: 15, hi: 30, u: 'bar', c: '#e9e9e2' },
  { n: 'AI4', y: 'motor.lr', t: 'daya motor LR', lo: 0, hi: 40, u: 'MW', c: '#2f8fd0' },
  { n: 'AO1', t: 'perintah daya kompresor SR', lo: 0, hi: 65, u: 'MW', c: '#8d4cc0' },
  { n: 'AO2', t: 'perintah valve rasio FF-1', lo: 0, hi: 100, u: '%', c: '#e07aa2' }];
export const volt = (k, x) => (x - K[k].lo) / (K[k].hi - K[k].lo) * 3, nilai = (k, v) => K[k].lo + v / 3 * (K[k].hi - K[k].lo);
const hidupkan = () => { const s = JSON.parse(JSON.stringify(AWAL), (k, v) => v === 'NaN' ? NaN : v); return s; };
const q = (v, l) => Math.round(v / l) * l, gauss = () => Math.sqrt(-2 * Math.log(1 - Math.random())) * Math.cos(6.2832 * Math.random());

/* satu rangkaian kilang + pengendali + SOC. dipakai dua kali: alat utama dan pembanding tanpa SOC */
function rakit(s, soc, cfg = BAWAAN) {
  const P = buatKilang({ awal: 'demo', ikutGas: false }), B = KD.buatKendali(), S = buatSoc();
  P.muat(s); S.pasang(cfg.soc); S.reset(P.terpakai); S.aktif = soc;
  return { P, B, S, seq: 0, cfg, sp: cfg.pengendali.sp };
}
export const LAMA_BANDING = 2400;            // s waktu kilang untuk satu pembandingan
export function buatMesin(pesan = () => { }) {
  const X = { p19: 1, p5: 1, sw: 1, boot: 9, run: 1, plug: [0, 1, 2, 3, 4, 5], drop: {}, uart: 1, tog: [0, 0, 0, 0, 0, 0, 0], bias: 0, ch: 0, gas: 100, laut: 6,
    mode: 'AUTO', tm: 0, bad: 0, good: 9, cal: 11, why: '', page: 0, r: [36, 68], b: [80, 150.5], lost: 0, trun: 0, laju: 1, gagalKal: '', usb: 0, kn: 0, ff: 0, man: {}, nk: 0 };
  const Vs = [0, 0, 0, 0, 0, 0], Vr = [0, 0, 0, 0, 0, 0], baca = [0, 0, 0, 0], LOG = [], H = [];
  let A = rakit(hidupkan(), true), W = null, us = 0, now = 0, n = 0, holdMW = A.P.terpakai('W.SR1'), holdFF = 0, sah0 = BAWAAN;
  const stik = CONTOH.slice();
  const nol = Array(27).fill(0), ySoc = {};
  const ev = t => { const d = new Date(); LOG.unshift([[d.getHours(), d.getMinutes(), d.getSeconds()].map(z => String(z).padStart(2, '0')).join(':'), t]); LOG.length = Math.min(LOG.length, 5); };
  const jet = () => !!(X.p19 && X.sw && X.boot > 5), esp = () => !!(X.p5 && X.sw), link = () => !!(jet() && esp() && X.uart && !X.tog[6]);
  const kirim = (R, j, d) => { R.B.terima(KD.frame(R.seq++, j, d), us); R.B.ambil(); };
  const tombol = (R, k, v = 0) => kirim(R, KD.TOMBOL, KD.floats(k, v));
  /* D3 apa adanya dengan hash dari file, lalu perintah yang sedang berlaku supaya tidak ada lonjakan */
  const konfig = R => { kirim(R, KD.D3, dataD3(R.cfg)); R.sp = R.cfg.pengendali.sp; R.S.pasang(R.cfg.soc); tombol(R, KD.T_MV, R.P.terpakai('W.SR1')); };
  const frameD1 = (R, v) => kirim(R, KD.D1, KD.floats(...v, ...nol));
  /* masuk AUTO tanpa menunggu: dipakai saat halaman dibuka dan untuk pembanding */
  function langsungAuto(R) { R.B.mulai(us); R.seq = 0; const sp = R.sp; konfig(R); if (sp !== R.sp) tombol(R, KD.T_SETPOINT, R.sp = sp); frameD1(R, [R.P.y.T_LNG, 0, 0, 0]); tombol(R, KD.T_MODE); frameD1(R, [R.P.y.T_LNG, 0, 0, 0]); }
  langsungAuto(A);
  function rantai() {
    const y = A.P.y, kal = X.mode === 'INIT' && X.cal >= 0 && X.cal < 11, up = esp() ? 3.3 : 0;
    const pk = [0, 1, 2, 3].map(k => !jet() ? 0 : jepit(q(kal ? X.cal * .3 : volt(k, y[K[k].y]), .000806) + (k === X.ch ? X.bias * .075 : 0) + (X.tog[4] ? .015 * gauss() : 0), 0, 3.275));
    const u = A.B.d2 ? A.B.d2.u : holdMW;
    const ao = [0, 1].map(k => !esp() || X.mode === 'FAULT' || X.mode === 'OFF' ? 0 : q(kal ? X.cal * .3 : volt(4 + k, k ? (X.mode === 'INIT' ? holdFF : X.ff) : X.mode === 'INIT' ? holdMW : u), .000806));
    for (let j = 0; j < 4; j++) { const w = X.plug.indexOf(j); Vr[j] = w >= 0 && w < 4 && !X.tog[j] ? pk[w] : up; }
    Vr[4] = ao[0]; Vr[5] = ao[1];
    for (let k = 0; k < 4; k++) Vs[k] = pk[k];
    for (let k = 4; k < 6; k++) { const j = X.plug[k]; Vs[k] = j >= 4 ? ao[j - 4] : jet() ? 3.3 : 0; }
  }
  function pindah(m, why) {
    if (X.mode === m) return; ev(X.mode + ' → ' + m + (why ? ': ' + why : '')); X.mode = m; X.tm = 0; X.why = why || '';
    if (m === 'AUTO') { X.man = {}; X.ff = 0; A.S.reset(A.P.terpakai); }        // SOC mulai dari perintah yang sedang berlaku
    if (m !== 'AUTO') batalBanding();
    if (m === 'BACKUP') pesan('Sinyal hilang. Pengendali menahan perintah terakhir selama 10 s.');
    if (m === 'FAULT') { X.run = 0; pesan(X.tolak ? 'File ' + A.cfg.nama + ' ditolak: ' + why + '. Tekan EN untuk kembali ke ' + sah0.nama + ', atau pilih file lain dengan knob.' : 'Alat berhenti: ' + why + '.'); }
    if (m === 'MANUAL' && !X.run) pesan('Konfigurasi ' + A.cfg.nama + ' diterima, hash ' + A.cfg.hash + '. Tekan MULAI, lalu MODE.');
  }
  const putus = () => [0, 1, 2, 3].filter(j => Vr[j] > 3.05 || Vr[j] < 0);
  function sebab() { const p = putus(); return !link() ? (jet() ? 'frame UART tidak datang' : 'board kilang mati') : p.length ? p.map(j => K[j].n).join(', ') + ' di atas 3,05 V, kabel putus' : 'data tidak sah'; }
  function hidupKendali() { A.B.mulai(us); A.seq = 0; X.cal = -1; X.gagalKal = ''; X.tolak = ''; X.man = {}; X.ff = 0; }
  /* satu periode scan pengendali, 100 ms */
  function tick(dt = .1) {
    now += dt; us += dt * 1e6; X.tm += dt; n++; menu.jaga(now);
    if (X.p19 && X.sw) { const a = X.boot; X.boot += dt; if (a <= 5 && X.boot > 5) ev('Board kilang siap'); } else { X.boot = 0; X.run = 0; }
    if (!esp()) { if (X.mode !== 'OFF') { X.mode = 'OFF'; batalBanding(); } } else if (X.mode === 'OFF') { A.cfg = sah0; hidupKendali(); X.mode = 'INIT'; X.tm = 0; ev('ESP32 menyala'); }
    rantai();
    const sah = link() && !putus().length; X.bad = sah ? 0 : X.bad + dt; X.good = sah ? X.good + dt : 0;
    if (sah && X.mode !== 'INIT') for (let k = 0; k < 4; k++) baca[k] = nilai(k, q(Vr[k], .000125));
    if (esp()) {
      if (X.mode === 'INIT' && link()) {
        if (X.cal < 0) { if (X.tm > 1.2) { if (X.tolak = tolakan(A.cfg)) { ev('Konfigurasi ' + A.cfg.nama + ' ditolak: ' + X.tolak); X.gagalKal = X.tolak; kirim(A, KD.D3, dataD3(A.cfg)); } X.cal = 0; X.tc = 0; X.salah = new Set; } }
        else if (X.cal < 11 && !X.gagalKal) {
          const v = X.cal * .3;
          for (let j = 0; j < 4; j++) if (Math.abs(Vr[j] - v) > .05 && !(j === X.ch && X.bias)) X.salah.add(K[j].n);
          for (let k = 4; k < 6; k++) if (Math.abs(Vs[k] - v) > .05) X.salah.add(K[k].n);
          if ((X.tc += dt) >= .2) { X.tc = 0; if (++X.cal > 10) { if (X.salah.size) X.gagalKal = 'kalibrasi ' + [...X.salah].join(', ') + ' gagal'; else { konfig(A); sah0 = A.cfg; ev('Konfigurasi ' + A.cfg.nama + ', hash ' + A.cfg.hash + ', diterima'); } } }
        }
      } else if (sah && !X.gagalKal && X.mode !== 'INIT') frameD1(A, baca);      // AI1 yang terbaca ADC menjadi float pertama D1
      A.B.periksa(us); A.B.ambil();
      const m = X.gagalKal ? 'FAULT' : A.B.namaMode;
      if (m !== X.mode) pindah(m, m === 'BACKUP' ? sebab() : m === 'FAULT' ? X.gagalKal || '10 s tanpa pemulihan' : m === 'MANUAL' && X.mode === 'INIT' ? 'kalibrasi 11 titik lulus' : m === 'MANUAL' && X.mode === 'BACKUP' ? 'dikonfirmasi' : '');
    }
    if (X.run) {
      X.trun += dt; const ok = esp() && link(); X.lost = ok ? 0 : X.lost + dt;
      if (X.lost > 10) { X.run = 0; ev('Model berhenti: perintah hilang 10 s'); }
      if (Vs[4] <= 3.05 && esp() && X.mode !== 'FAULT' && X.mode !== 'INIT') holdMW = nilai(4, q(Vs[4], .000125));
      if (Vs[5] <= 3.05 && esp() && X.mode !== 'FAULT' && X.mode !== 'INIT') holdFF = nilai(5, q(Vs[5], .000125));
      const p = {};
      if (sah && X.mode === 'AUTO') { Object.assign(ySoc, A.P.y); for (let k = 0; k < 4; k++) ySoc[K[k].y] = baca[k]; Object.assign(p, A.S.langkah(ySoc, now)); }
      if (X.mode === 'MANUAL' && link()) Object.assign(p, X.man);
      if (!X.tog[5]) { p['W.SR1'] = holdMW; p['ff.FF-1'] = holdFF; }
      A.P.maju(p, dt);
      if (W) tickBanding(dt);
    }
    if (n % (X.laju > 20 ? 50 : 2) === 0 && X.laju <= 20) { H.push([now, A.P.yTrue.T_LNG, baca[0], holdMW]); while (H.length && H[0][0] < now - 60 * Math.max(1, X.laju / 2)) H.shift(); }
  }
  /* ---------- pembanding: gangguan yang sama, dengan dan tanpa SOC ---------- */
  function tickBanding(dt) {
    const R = W.R; frameD1(R, [R.P.y.T_LNG, 0, 0, 0]); R.B.periksa(us); R.B.ambil(); R.P.maju({ 'W.SR1': R.B.d2.u }, dt); W.t += dt;
    const i = Math.floor(W.t / 20); if (i >= W.d.length) W.d.push([W.t, A.P.yTrue.minDT, R.P.yTrue.minDT]);
    if (W.t > LAMA_BANDING - 600) { W.J[0] += A.P.yTrue.J * dt; W.J[1] += R.P.yTrue.J * dt; W.n += dt; for (const [k, r] of [[0, A], [1, R]]) W.min[k] = Math.min(W.min[k], r.P.yTrue.minDT); }
    if (W.t >= LAMA_BANDING) {
      const info = { gas: X.gas / 100, Tsea: X.laut, sp: A.sp }, r = [A, R].map(z => z.S.rugi(z.P.yTrue, info));
      M.hasil = { gas: X.gas, laut: X.laut, d: W.d, t: W.t, soc: ringkas(r[0], W.J[0] / W.n, W.min[0]), tetap: ringkas(r[1], W.J[1] / W.n, W.min[1]) };
      W = null; X.laju = 1; H.length = 0; ev('Pembandingan 40 menit selesai');
    }
  }
  /* rugi = rata-rata J 10 menit terakhir dikurangi J optimum emulator pada gangguan itu */
  const ringkas = (r, J, minDT) => ({ rugi: r.Jopt === null ? null : J - r.Jopt, minDT, langgar: r.langgar });
  function batalBanding() { if (W) { W = null; X.laju = 1; H.length = 0; } M.hasil = null; }
  function ganggu(gas, laut) {
    X.gas = gas; X.laut = laut; M.hasil = null;
    const R = rakit(A.P.simpan(), false, A.cfg); R.sp = A.sp; langsungAuto(R);
    for (const P of [A.P, R.P]) { P.gas = gas / 100; P.Tsea = laut; }
    W = { R, t: 0, d: [], J: [0, 0], n: 0, min: [99, 99] }; X.laju = 240; ev('Gas ' + f(gas, 1) + '%, laut ' + f(laut, 1) + ' °C');
  }
  /* ---------- aksi panel ---------- */
  const TGI = ['Kontak AI1', 'Kontak AI2', 'Kontak AI3', 'Kontak AI4', 'Noise', 'Valve macet', 'Kontak UART'];
  const AK = {
    p5() { X.p5 ^= 1; pesan(X.p5 ? 'Adaptor 5 V terpasang untuk sisi pengendali.' : 'Adaptor 5 V dicabut, ESP32 mati.'); },
    p19() { X.p19 ^= 1; pesan(X.p19 ? 'Adaptor 19 V terpasang.' : 'Adaptor 19 V dicabut, board kilang mati.'); },
    sw() { X.sw ^= 1; pesan(X.sw ? 'Daya menyala. Tunggu boot dan kalibrasi 11 titik.' : 'Daya dimatikan.'); },
    en() { if (!esp()) return pesan('ESP32 belum mendapat daya.'); ev('ESP32 di-reset'); ulang(sah0); },
    usb() { X.usb ^= 1; menu.tutup(); pesan(X.usb ? 'USB terpasang ke Jetson. Di MANUAL, tekan knob dan pilih Konfigurasi.' : 'USB dicabut. File yang sedang dipakai tetap tersimpan di Jetson.'); },
    'knob+'() { knob(1); }, 'knob-'() { knob(-1); }, knob() { if (!esp()) return pesan('Pengendali belum mendapat daya.'); menu.tekan(now); },
    mulai() {
      if (!jet()) return pesan('Board kilang belum siap.');
      if (!esp() || X.mode === 'INIT' || X.mode === 'FAULT') return pesan(X.mode === 'FAULT' ? 'Alat masih FAULT. Tekan EN di ESP32 dulu.' : 'Pengendali belum siap.');
      if (X.run) return pesan('Model sudah berjalan.');
      A.P.muat(hidupkan()); A.S.reset(A.P.terpakai); holdMW = A.P.terpakai('W.SR1'); holdFF = 0; Object.assign(X, { run: 1, ff: 0, man: {}, gas: 100, laut: 6, trun: 0, lost: 0 }); H.length = 0;
      A.B.mulai(us); A.seq = 0; konfig(A); ev('Uji dimulai'); pesan('Model kilang berjalan dari titik awal, setpoint ' + f(A.sp, 1) + ' °C. Tekan MODE untuk masuk AUTO.');
    },
    henti() { batalBanding(); if (X.run) { X.run = 0; if (X.mode === 'AUTO') tombol(A, KD.T_MODE); ev('Uji dihentikan'); } pesan('Model berhenti. Tekan MULAI untuk menjalankannya lagi dari titik awal.'); },
    mode() {
      if (X.mode === 'AUTO') { tombol(A, KD.T_MODE); pesan('MANUAL: perintah tetap di nilai terakhir, tanpa lonjakan.'); }
      else if (X.mode === 'MANUAL') {
        if (!X.run) return pesan('AUTO ditolak: tekan MULAI dulu.');
        if (X.good < .3) return pesan('AUTO ditolak: ada data yang tidak valid. Periksa kabel dan sakelar PUTUS.');
        tombol(A, KD.T_MODE); pesan('AUTO: pengendali menjaga suhu LNG di ' + f(A.sp, 1) + ' °C.' + (X.ff ? ' FF-1 kembali ke 0%.' : ''));
      } else pesan('Tombol MODE hanya berlaku di MANUAL dan AUTO. Alat sekarang ' + X.mode + '.');
    },
    pilih() {
      if (X.mode === 'BACKUP') { if (X.good >= 2.1) { tombol(A, KD.T_KONFIRMASI); pesan('Data valid lagi, alat masuk MANUAL. Tekan MODE untuk kembali ke AUTO.'); } else pesan('Belum bisa dikonfirmasi: data harus valid selama 2 s.'); }
      else { halaman(1); }
    } };
  function halaman(d) { if (X.mode === 'INIT' || X.mode === 'FAULT') return pesan(X.mode === 'INIT' ? 'Tunggu sampai INIT selesai.' : 'Alat masih FAULT. Tekan EN, atau tekan knob untuk memilih file lain.'); menu.tutup(); X.page = (X.page + d + 4) % 4; pesan(['Layar pengendali: loop suhu LNG.', 'Layar pengendali: c = Hy, gabungan pengukuran yang dijaga tetap oleh SOC. Angkanya selisih terhadap setpoint.', 'Layar pengendali: tegangan yang terbaca di AI1–AI4.', 'Layar pengendali: file konfigurasi yang dipakai dan hash-nya.'][X.page]); }
  /* mulai dari INIT dengan file c: cek hash, kalibrasi 11 titik, lalu MANUAL */
  function ulang(c) { batalBanding(); A.cfg = c; X.mode = 'INIT'; X.tm = 0; X.run = 0; hidupKendali(); pesan('INIT: memeriksa hash ' + c.nama + ', lalu mengalibrasi enam sinyal.'); }
  /* ---------- knob: menu perintah dan file ---------- */
  const file = () => [BAWAAN, ...(X.usb ? stik : A.cfg !== BAWAAN ? [A.cfg] : [])];   // file terakhir tersimpan di Jetson
  const mv = (id, n, t, u, d, min, maks, langkah) => ({ id, n, t, u, d, min, maks, langkah, baca: () => X.man[id] ?? A.P.terpakai(id) });
  const PERINTAH = [
    { ...mv('W.SR1', 'AO1 SR1', 'daya kompresor SR tingkat 1', 'MW', 1, 30, 53, .5), baca: () => M.perintah() },
    { ...mv('ff.FF-1', 'AO2 FF-1', 'bukaan valve rasio FF-1', '%', 0, 0, 100, 5), baca: () => X.ff },
    mv('W.SR2', 'W SR2', 'daya kompresor SR tingkat 2', 'MW', 1, 4, 24, .5), mv('W.PR1', 'W PR1', 'daya kompresor PR tingkat 1', 'MW', 1, 6, 24, .5), mv('W.PR2', 'W PR2', 'daya kompresor PR tingkat 2', 'MW', 1, 25, 50, .5),
    mv('Ph.lr', 'P LR', 'tekanan keluaran kompresor LR', 'bar', 1, 14, 26, .2),
    { ...mv('sp', 'SP TLNG', 'setpoint suhu LNG', '°C', 1, -158, -155, .1), baca: () => A.sp }];
  const menu = buatMenu({ mode: () => X.mode, perintah: PERINTAH, file, file_kini: () => file().indexOf(A.cfg), halaman, pesan: t => pesan(t),
    kirim(id, v) {
      if (!X.run) return 'Model belum berjalan. Tekan MULAI dulu.';
      if (id === 'sp') { tombol(A, KD.T_SETPOINT, A.sp = v); ev('Setpoint ' + f(v, 1) + ' °C'); X.nk++; return ''; }
      if (id === 'W.SR1') tombol(A, KD.T_MV, v); else if (id === 'ff.FF-1') X.ff = v; else if (!link()) return 'Kabel UART putus, perintah tidak terkirim.'; else X.man[id] = v;
      const p = PERINTAH.find(z => z.id === id); ev('Manual ' + p.n + ' ' + f(v, p.d) + ' ' + p.u); X.nk++; return '';
    },
    muat(i) { const c = file()[i]; if (!link()) return pesan('File tidak bisa dimuat: Jetson atau kabel UART terputus.'); ev('Memuat ' + c.nama); ulang(c); } });
  function knob(d) { X.kn += d; if (esp()) menu.putar(d, now); }
  /* formulir atau file dari komputer -> USB. Mengembalikan alasan penolakan atau '' */
  function simpanUsb(namaFile, teks) { const c = bacaFile(teks); if (c.tolak) return c.tolak; const i = stik.findIndex(z => z.nama === c.nama); if (i >= 0) stik.splice(i, 1); stik.unshift(c); X.usb = 0; M.baru = c; return ''; }
  function aksi(a) {
    if (/^t\d$/.test(a)) {
      const i = +a[1]; batalBanding(); X.tog[i] ^= 1; const w = X.tog[i]; ev(TGI[i] + (i === 4 || i === 5 ? (w ? ' aktif' : ' mati') : w ? ' dibuka' : ' ditutup'));
      if (X.mode !== 'BACKUP') pesan(i === 4 ? 'Noise 15 mV ' + (w ? 'ditambahkan ke' : 'dilepas dari') + ' keempat sinyal ukur.' : i === 5 ? (w ? 'Valve macet: kilang tidak lagi mengikuti perintah.' : 'Valve kembali mengikuti perintah.') : TGI[i] + (w ? ' dibuka.' : ' ditutup.')); return;
    }
    if (/^(gas|laut)/.test(a)) {
      if (!X.run || X.mode !== 'AUTO') return pesan('Gangguan proses butuh mode AUTO. Tekan Pulihkan dulu.');
      const g = a[0] === 'g' ? +a.slice(3) : X.gas, l = a[0] === 'l' ? +a.slice(4) : X.laut; ganggu(g, l);
      pesan('Gas ' + f(g, 1) + '%, air laut ' + f(l, 1) + ' °C. Waktu dipercepat 40 menit.'); return;
    }
    if (/^(bias|kan)[+-]$/.test(a)) {
      const d = a.endsWith('+') ? 1 : -1; batalBanding(); if (a[0] === 'b') X.bias = jepit(X.bias + d, -2, 2); else X.ch = jepit(X.ch + d, 0, 3);
      const k = K[X.ch], b = X.bias * 2.5; if (a[0] === 'b' || X.bias) ev('Bias ' + k.n + ' ' + (b > 0 ? '+' : '') + f(b, 1) + '%'); pesan(`Bacaan ${k.n} digeser ${f(b / 100 * (k.hi - k.lo), 2)} ${k.u === '°C' ? 'K' : k.u}.`); return;
    }
    AK[a]?.();
  }
  const yk = k => 68 + k * 14;
  function lepasKabel(k, p) { batalBanding(); if (k === 6) X.uart = 0; else X.plug[k] = null; X.drop[k] = p; const t = k === 6 ? 'UART' : K[k].n; ev('Kabel ' + t + ' dicabut'); pesan('Kabel ' + t + ' dicabut.'); }
  function pasangKabel(k, j) { if (k === 6) X.uart = 1; else X.plug[k] = j; const t = k === 6 ? 'UART' : K[k].n, s = k < 6 && j !== k; ev('Kabel ' + t + (s ? ' masuk soket ' + K[j].n : ' dipasang')); pesan(s ? 'Kabel ' + t + ' masuk ke soket ' + K[j].n + '. Pengendali membaca sinyal yang salah.' : 'Kabel ' + t + ' terpasang.'); }
  const sambung = k => k === 6 ? !!X.uart : X.plug[k] !== null;
  function ketukKabel(k) {
    if (sambung(k)) lepasKabel(k, k === 6 ? [94, 46] : [44 + 13, yk(X.plug[k]) + 4]);
    else pasangKabel(k, k === 6 ? 6 : X.plug.includes(k) ? [0, 1, 2, 3, 4, 5].find(z => !X.plug.includes(z)) : k);
  }
  function siap() {
    W = null; A.P.muat(hidupkan()); A.S.reset(A.P.terpakai); A.S.aktif = true; holdMW = A.P.terpakai('W.SR1'); holdFF = 0; A.cfg = sah0 = BAWAAN; A.sp = BAWAAN.pengendali.sp; menu.tutup();
    Object.assign(X, { usb: 0, ff: 0, man: {}, tolak: '', p19: 1, p5: 1, sw: 1, boot: 9, run: 1, plug: [0, 1, 2, 3, 4, 5], uart: 1, tog: [0, 0, 0, 0, 0, 0, 0], bias: 0, ch: 0, gas: 100, laut: 6, mode: 'AUTO', tm: 0, bad: 0, good: 9, cal: 11, why: '', lost: 0, laju: 1, gagalKal: '' }); M.hasil = null;
    langsungAuto(A); H.length = 0; const T0 = A.P.yTrue.T_LNG; for (let i = 300; i > 0; i--) H.push([now - i * .2, T0, T0, holdMW]); for (let i = 0; i < 5; i++) tick();
  }
  const TP = []; for (let k = 0; k < 6; k++) TP.push([36, yk(k), () => Vr[k], K[k].n + ' di sisi pengendali'], [80, yk(k), () => Vs[k], K[k].n + ' di sisi kilang']);
  TP.push([41, 150.5, () => 0, 'GND'], [80, 150.5, () => 0, 'GND'], [64, 150.5, () => esp() ? 3.3 : 0, 'catu 3,3 V'], [97, 31, () => X.p5 ? 5.02 : 0, 'catu 5 V'], [119, 31, () => X.p19 ? 19.05 : 0, 'catu 19 V']);
  const dekat = (p, r) => TP.map(t => [Math.hypot(t[0] - p[0], t[1] - p[1]), t]).filter(z => z[0] < r).sort((a, b) => a[0] - b[0])[0]?.[1];
  const ukur = () => { const r = dekat(X.r, .5), b = dekat(X.b, .5); return r && b ? r[2]() - b[2]() : 0; };
  /* satu tindakan berikutnya supaya alat kembali ke AUTO. z = kamera, p = letak penanda [x, y] pada denah */
  function berikut() {
    const N = (key, t, z, p) => ({ key, t, z, p });
    if (!X.p5) return N('p5', 'Pasang colokan 5 V.', 'colokan', 'p5'); if (!X.p19) return N('p19', 'Pasang colokan 19 V.', 'colokan', 'p19');
    if (!X.uart) return N('uart', 'Sambungkan kabel UART.', 'esp', 'w6');
    const c = [0, 1, 2, 3, 4, 5].find(k => X.plug[k] === null); if (c !== undefined) return N('w' + c, 'Sambungkan kabel ' + K[c].n + '.', 'sinyal', 'w' + c);
    const x = [0, 1, 2, 3, 4, 5].find(k => X.plug[k] !== k); if (x !== undefined) return N('x' + x, 'Kabel ' + K[x].n + ' tertukar. Cabut dulu.', 'sinyal', 'w' + x);
    const t = X.tog.findIndex((v, i) => v && i !== 4); if (t >= 0) return N('t' + t, 'Kembalikan sakelar yang menyala.', 'gangguan', 't' + t);
    if (!X.sw) return N('sw', 'Nyalakan DAYA.', 'kilang', 'sw'); if (X.boot <= 5) return N('boot', 'Tunggu sebentar, board kilang menyala.', 'kilang');
    if (X.mode === 'FAULT') return N('en', 'Tekan EN untuk mengulang ESP32.', 'esp', 'en'); if (X.mode === 'INIT') return N('init', 'Tunggu sebentar, sinyal sedang dikalibrasi.', 'kendali');
    if (X.mode === 'BACKUP') return X.good < 2.1 ? N('tunggu', 'Tunggu 2 detik sampai sinyal stabil.', 'kendali') : N('pilih', 'Tekan PILIH.', 'kendali', 'pilih');
    if (!X.run) return N('mulai', 'Tekan MULAI.', 'kilang', 'mulai'); if (X.mode === 'MANUAL') return N('mode', 'Tekan MODE.', 'kendali', 'mode');
  }
  const M = { menu, file, simpanUsb, get cfg() { return A.cfg; }, get sp() { return A.sp; }, get ff() { return holdFF; }, baru: null, X, Vs, Vr, baca, LOG, H, TP, ev, tick, aksi, berikut, siap, ukur, dekat, sambung, lepasKabel, pasangKabel, ketukKabel, jet, esp, link, yk, hasil: null, batalBanding,
    get now() { return now; }, get y() { return A.P.yTrue; }, get hold() { return holdMW; }, get soc() { return A.S; }, get W() { return W; },
    perintah: () => A.B.d2 ? A.B.d2.u : holdMW, rugi: () => A.S.rugi(A.P.yTrue, { gas: X.gas / 100, Tsea: X.laut, sp: A.sp }) };
  siap(); LOG.length = 0; ev('Uji berjalan, mode AUTO');
  return M;
}
