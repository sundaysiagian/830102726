/* Uji keadaan alat tanpa tampilan.  node uji/uji-mesin.mjs */
import { buatMesin } from '../src/mesin.js';
let gagal = 0; const cek = (n, ok, d = '') => { if (!ok) gagal++; console.log((ok ? 'ok    ' : 'GAGAL ') + n + (d === '' ? '' : ' : ' + d)); };
const M = buatMesin(), { X } = M, maju = t => { for (let i = 0; i < t * 10; i++) M.tick(); };
cek('mulai di AUTO', X.mode === 'AUTO'); maju(5); cek('T_LNG terjaga', Math.abs(M.y.T_LNG + 155.4) < .03, M.y.T_LNG);
M.ketukKabel(0); maju(.4); cek('kabel AI1 putus -> BACKUP', X.mode === 'BACKUP', X.why); maju(10); cek('10 s -> FAULT', X.mode === 'FAULT');
const pulih = () => { let n = 0, q; while ((q = M.berikut()) && n++ < 80) { const c = q.key; if (/^[wx]\d/.test(c)) M.ketukKabel(+c[1]); else if (c === 'uart') M.ketukKabel(6); else if (!['boot', 'init', 'tunggu'].includes(c)) M.aksi(c); maju(['boot', 'init', 'tunggu'].includes(c) ? 1 : .3); } return q ? null : n; };
cek('pulih dari FAULT', pulih() !== null); M.siap();
M.aksi('bias+'); M.aksi('bias+'); maju(300); cek('bias +5 %: suhu sebenarnya turun 1 K', Math.abs(M.y.T_LNG + 156.4) < .06 && X.mode === 'AUTO', M.y.T_LNG); M.siap();
const t0 = Date.now(); M.aksi('gas101.5'); while (M.W) M.tick(); const h = M.hasil;
cek('gas 101,5 %: SOC lebih dekat ke optimum dan di dalam batas', h.soc.rugi < h.tetap.rugi && !h.soc.langgar.length, JSON.stringify([h.soc, h.tetap]) + ' ' + (Date.now() - t0) + ' ms'); M.siap();
let s = 7; const r = n => (s = (s * 48271) % 2147483647) % n, A = ['p5', 'p19', 'sw', 'en', 'mulai', 'henti', 'mode', 'pilih', 'bias+', 'bias-', 'kan+', 'kan-', 't0', 't1', 't2', 't3', 't4', 't5', 't6', 'gas103', 'laut9']; let maks = 0; const buntu = [];
for (let k = 0; k < 120; k++) { const j = []; for (let i = 0; i < 12; i++) { if (r(4) === 0) { const w = r(7); M.ketukKabel(w); j.push('w' + w); } else { const a = A[r(A.length)]; M.aksi(a); j.push(a); } maju(r(50) / 10); } const n = pulih(); if (n === null || !Number.isFinite(M.y.T_LNG)) buntu.push(M.berikut()?.key + ' ' + j); else maks = Math.max(maks, n); }
cek('120 rangkaian acak selalu kembali ke AUTO', !buntu.length, buntu.slice(0, 2).join(' | ') || 'paling banyak ' + maks); process.exit(gagal ? 1 : 0);
