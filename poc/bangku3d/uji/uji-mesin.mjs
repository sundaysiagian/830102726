/* Uji keadaan alat tanpa tampilan.  node uji/uji-mesin.mjs */
import { buatMesin, bacaFile } from '../src/mesin.js';
import fs from 'fs';
let gagal = 0; const cek = (n, ok, d = '') => { if (!ok) gagal++; console.log((ok ? 'ok    ' : 'GAGAL ') + n + (d === '' ? '' : ' : ' + d)); };
const M = buatMesin(), { X } = M, maju = t => { for (let i = 0; i < t * 10; i++) M.tick(); };
cek('mulai di AUTO', X.mode === 'AUTO'); maju(5); cek('T_LNG terjaga', Math.abs(M.y.T_LNG + 155.4) < .03, M.y.T_LNG);
M.ketukKabel(0); maju(.4); cek('kabel AI1 putus -> BACKUP', X.mode === 'BACKUP', X.why); maju(10); cek('10 s -> FAULT', X.mode === 'FAULT');
const pulih = () => { let n = 0, q; while ((q = M.berikut()) && n++ < 80) { const c = q.key; if (/^[wx]\d/.test(c)) M.ketukKabel(+c[1]); else if (c === 'uart') M.ketukKabel(6); else if (!['boot', 'init', 'tunggu'].includes(c)) M.aksi(c); maju(['boot', 'init', 'tunggu'].includes(c) ? 1 : .3); } return q ? null : n; };
cek('pulih dari FAULT', pulih() !== null); M.siap();
M.aksi('bias+'); M.aksi('bias+'); maju(300); cek('bias +5 %: suhu sebenarnya turun 1 K', Math.abs(M.y.T_LNG + 156.4) < .06 && X.mode === 'AUTO', M.y.T_LNG); M.siap();
const t0 = Date.now(); M.aksi('gas101.5'); while (M.W) M.tick(); const h = M.hasil;
cek('gas 101,5 %: SOC lebih dekat ke optimum dan di dalam batas', h.soc.rugi < h.tetap.rugi && !h.soc.langgar.length, JSON.stringify([h.soc, h.tetap]) + ' ' + (Date.now() - t0) + ' ms'); M.siap();
/* knob, perintah manual, dan file konfigurasi */
const putar = n => { for (let i = 0; i < Math.abs(n); i++) M.aksi(n > 0 ? 'knob+' : 'knob-'); }, tekan = () => M.aksi('knob'), layar = () => M.menu.baris(M.now), ke = i => { for (let n = 0; n < 20 && M.menu.pilihan !== i; n++) putar(Math.sign(i - M.menu.pilihan)); };
tekan(); cek('AUTO: tekan knob tidak membuka menu', M.menu.di === 'layar' && X.nk === 0); M.aksi('mode'); maju(.5); const u0 = M.hold;
tekan(); tekan(); putar(4); cek('sebelum ditekan, perintah belum terkirim', Math.abs(M.hold - u0) < .02, layar().join(' | ')); tekan(); maju(1); cek('AO1 dari knob sampai ke kilang lewat DAC', Math.abs(M.hold - 43) < .03, M.hold); maju(60); cek('kompresor lebih kuat, LNG lebih dingin', M.y.T_LNG < -155.6, M.y.T_LNG);
const u1 = M.hold; M.aksi('mode'); maju(.5); cek('kembali ke AUTO tanpa lonjakan', X.mode === 'AUTO' && Math.abs(M.hold - u1) < .2, M.hold - u1); maju(400); cek('AUTO mengembalikan suhu', Math.abs(M.y.T_LNG + 155.4) < .05, M.y.T_LNG);
M.aksi('mode'); maju(.3); for (const [i, n] of [[1, 2], [2, 2], [3, -2], [4, 2], [5, 2], [6, -3]]) { tekan(); ke(i); tekan(); putar(n); tekan(); maju(20); M.menu.tutup(); } cek('ketujuh perintah terkirim', X.nk === 7 && Math.abs(M.ff - 10) < .1 && Math.abs(M.sp + 155.7) < 1e-6, [X.nk, M.ff, M.sp, JSON.stringify(X.man)]); maju(300); tekan(); ke(6); tekan(); putar(40); cek('setpoint dari knob tidak melewati batas produk', M.menu.nilai <= -155, M.menu.nilai); M.menu.tutup(); M.aksi('mode'); maju(900); cek('dari MANUAL yang diacak, AUTO ke setpoint baru', Math.abs(M.y.T_LNG + 155.7) < .05 && M.ff === 0, M.y.T_LNG); M.siap();
const muat = n => { M.aksi('mode'); maju(.3); tekan(); ke(7); tekan(); ke(M.file().findIndex(z => z.nama === n)); tekan(); maju(5); };
cek('tanpa USB hanya ada file bawaan', M.file().length === 1); M.aksi('usb'); cek('USB menambah tiga file', M.file().length === 4);
muat('Setpoint -156'); cek('file diterima lewat INIT', X.mode === 'MANUAL' && M.cfg.hash === 'F714FB61' && !X.run, X.mode); M.aksi('mulai'); maju(.5); M.aksi('mode'); maju(400); cek('setpoint file dipakai', Math.abs(M.y.T_LNG + 156) < .05, M.y.T_LNG);
muat('Contoh rusak'); cek('file rusak ditolak kendali.c', X.mode === 'FAULT' && X.why === 'hash tidak cocok', X.mode + ' ' + X.why); M.aksi('en'); maju(5); cek('EN memuat file terakhir yang diterima', X.mode === 'MANUAL' && M.cfg.nama === 'Setpoint -156'); M.aksi('usb'); cek('USB dicabut, file aktif tetap ada', M.file().some(z => z.nama === 'Setpoint -156')); M.siap();
const dasar = JSON.parse(fs.readFileSync(new URL('../../konfigurasi/1-bawaan.json', import.meta.url))), ubah = f => { const z = structuredClone(dasar); f(z); return JSON.stringify(z); };
cek('file salah bentuk ditolak sebelum masuk USB', [ubah(z => delete z.hash), ubah(z => z.status = 'draf'), ubah(z => z.pengendali.kc = 'x'), ubah(z => z.pengendali.ti = null), ubah(z => z.format = 'x'), ubah(z => z.nama = ''), ubah(z => z.soc = { H: [], cs: [] }), 'bukan json', 'null'].every(t => bacaFile(t).tolak));
M.siap();
let s = 7; const r = n => (s = (s * 48271) % 2147483647) % n, A = ['p5', 'p19', 'sw', 'en', 'mulai', 'henti', 'mode', 'pilih', 'bias+', 'bias-', 'kan+', 'kan-', 't0', 't1', 't2', 't3', 't4', 't5', 't6', 'usb', 'knob', 'knob', 'knob+', 'knob+', 'knob-', 'gas103', 'laut9']; let maks = 0; const buntu = [];
for (let k = 0; k < 120; k++) { const j = []; for (let i = 0; i < 12; i++) { if (r(4) === 0) { const w = r(7); M.ketukKabel(w); j.push('w' + w); } else { const a = A[r(A.length)]; M.aksi(a); j.push(a); } maju(r(50) / 10); } const n = pulih(); if (n === null || !Number.isFinite(M.y.T_LNG)) buntu.push(M.berikut()?.key + ' ' + j); else maks = Math.max(maks, n); }
cek('120 rangkaian acak selalu kembali ke AUTO', !buntu.length, buntu.slice(0, 2).join(' | ') || 'paling banyak ' + maks); process.exit(gagal ? 1 : 0);
