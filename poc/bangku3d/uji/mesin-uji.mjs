/* Uji: kilang.js terhadap emu.py + kilang_model.py, kendali.wasm.js terhadap libkendali.so, dan loop tertutup singkat.
 *     node poc/bangku3d/uji/mesin-uji.mjs             (perlu python3 + numpy; sekitar setengah menit) */
import { spawnSync } from 'node:child_process';
import { fileURLToPath } from 'node:url';
import { buatKilang, DT } from '../src/kilang.js';
import * as KD from '../src/kendali.wasm.js';

let gagal = 0;
const periksa = (ok, s) => { console.log((ok ? 'LULUS  ' : 'GAGAL  ') + s); if (!ok) gagal++; };
const skenario = [
  { nama: 'awal nominal, tunak 20 s', awal: 'nominal', n: 400, peristiwa: [] },
  { nama: 'awal demo, tunak 20 s', awal: 'demo', n: 400, peristiwa: [] },
  { nama: 'gas +3 %, perintah ditahan 60 s', awal: 'demo', n: 1220, peristiwa: [{ i: 20, gas: 1.03 }] },
  { nama: 'W.SR1 +2 MW lalu -3 MW, 60 s', awal: 'demo', n: 1220, peristiwa: [{ i: 20, dw: 2 }, { i: 620, dw: -3 }] },
  { nama: 'sensor T_LNG +0,5 K dan sh4 -1 K, 20 s', awal: 'demo', n: 400, peristiwa: [], gangguan: { T_LNG: { bias: 0.5 }, sh4: { bias: -1 } } },
  { nama: 'suhu laut 6 -> 9 degC, 60 s', awal: 'demo', n: 1220, peristiwa: [{ i: 20, Tsea: 9 }] },
  { nama: 'katup FF-1 100 % dan N2 gas +0,004, 120 s', awal: 'demo', n: 2400, peristiwa: [{ i: 20, ff1: 100, N2: 0.004 }] },
];
/* rangkaian byte untuk pengendali: D3, D1, tombol, frame rusak, nomor melompat, putus, pemulihan, jam berputar */
const kendali = [], hex = b => Buffer.from(b).toString('hex');
{
  let t = 0xFFFFFFFF - 5e6, seq = 0, acak = 12345; const r = () => (acak = (Math.imul(acak, 1103515245) + 12345) >>> 0) / 4294967296;
  const op = (o, b) => kendali.push({ op: o, t: t >>> 0, ...(b ? { b: hex(b) } : {}) });
  const kirim = (j, d, u = {}) => { const b = KD.frame(seq + (u.lompat || 0), j, d); seq += 1 + (u.lompat || 0); if (u.rusak) b[9] ^= 0x10; const p = 1 + Math.floor(r() * (b.length - 1)); op('terima', b.slice(0, p)); op('terima', b.slice(p)); };
  const tunggu = ms => { for (let i = 0; i < ms / 10; i++) { t = (t + 10000) >>> 0; op('periksa'); } };
  const ukur = (n, f = {}) => { for (let i = 0; i < n; i++) { kirim(KD.D1, KD.floats(-155.4 + 0.6 * (r() - 0.5) + (f.geser || 0), ...Array(30).fill(0)), f); tunggu(100); } };
  op('mulai'); kirim(KD.D3, KD.dataKonfig({ ...KD.KONFIG, u_awal: 41 })); ukur(5); kirim(KD.TOMBOL, KD.floats(KD.T_MODE, 0)); ukur(60); ukur(20, { geser: 2 });
  ukur(1, { rusak: true }); ukur(1, { lompat: 3 }); ukur(4); ukur(2, { geser: 30 }); kirim(KD.TOMBOL, KD.floats(KD.T_SETPOINT, -155)); ukur(20);
  tunggu(800); ukur(25); kirim(KD.TOMBOL, KD.floats(KD.T_KONFIRMASI, 0)); kirim(KD.TOMBOL, KD.floats(KD.T_MV, 44.5)); ukur(5);
  kirim(KD.TOMBOL, KD.floats(KD.T_MODE, 0)); ukur(5); tunggu(10500); kirim(KD.TOMBOL, KD.floats(KD.T_RESET, 0));
  const c = KD.dataKonfig(); c[3] ^= 1; kirim(KD.D3, c); tunggu(200);
}
const p = spawnSync('python3', [fileURLToPath(new URL('acuan.py', import.meta.url))], { input: JSON.stringify({ skenario, kendali }), maxBuffer: 1e9 });
if (p.status) { console.error(String(p.stderr)); process.exit(1); }
const A = JSON.parse(p.stdout);

const total = {}; const K = buatKilang(); let ms = 0, nm = 0;
for (const s of skenario) {
  K.reset(s.awal); K.gangguan = s.gangguan || null; const e = {}; let j = 0;
  for (let i = 0; i < s.n; i++) {
    let w; for (const q of s.peristiwa) if (q.i === i) { if (q.gas) K.gas = q.gas; if (q.Tsea !== undefined) K.Tsea = q.Tsea; if (q.N2) K.N2shift = q.N2; if (q.ff1) w = { 'ff.FF-1': q.ff1 }; if (q.dw) w = K.terpakai('W.SR1') + q.dw; }
    const t0 = performance.now(); K.maju(w); ms += performance.now() - t0; nm++;
    if (i % 10 === 9) { const [m, y] = A.kilang[s.nama][j++]; for (const k in m) for (const d of [Math.abs(K.y[k] - m[k]), Math.abs(K.yTrue[k] - y[k])]) if (!(d <= (e[k] ?? -1))) e[k] = d; }
  }
  for (const k in e) total[k] = Math.max(total[k] ?? 0, e[k]);
  periksa(e.T_LNG < 0.005 && e.sh4 < 0.01 && e['pr.Ph'] < 1e-3 && e.J < 0.01, `${s.nama}: beda terbesar T_LNG ${e.T_LNG.toExponential(1)} K, sh4 ${e.sh4.toExponential(1)} K, pr.Ph ${e['pr.Ph'].toExponential(1)} bar, W_total ${e.W_total.toExponential(1)} MW`);
}
console.log('\nBeda mutlak terbesar per sinyal, semua skenario (satuan sinyal):');
console.log(Object.entries(total).map(([k, v]) => `${k} ${v.toExponential(1)}`).join('  |  '));
console.log(`\nWaktu hitung: ${(ms / nm).toFixed(3)} ms per 0,05 s\n`);
periksa(ms / nm < 2, 'waktu hitung < 2 ms per 0,05 s');

const B = KD.buatKendali(); let beda = 0, byte = 0; const mode = new Set();
kendali.forEach((q, i) => {
  if (q.op === 'mulai') B.mulai(q.t); else if (q.op === 'terima') B.terima(Uint8Array.from(Buffer.from(q.b, 'hex')), q.t); else B.periksa(q.t);
  const b = hex(B.ambil()); byte += b.length / 2; mode.add(B.namaMode); if (b !== A.kendali[i][0] || B.mode !== A.kendali[i][1]) beda++;
});
periksa(beda === 0, `kendali.wasm = libkendali.so: ${kendali.length} panggilan, ${byte} byte keluaran, ${beda} berbeda, mode ${[...mode].join(' ')}`);
periksa(hex(KD.frame(7, 1, KD.floats(1.5, -155.4))) === A.frame[0] && hex(KD.dataKonfig()) === A.frame[1], 'frame dan data konfigurasi = protokol.py');
{
  K.reset('demo'); const r = []; for (let i = 0; i < 200; i++) K.maju(41); const s = K.simpan();
  for (let u = 0; u < 2; u++) { K.muat(s); K.gas = 1.02; for (let i = 0; i < 300; i++) K.maju(); r.push(K.y.T_LNG); }
  periksa(r[0] === r[1], 'simpan() dan muat() mengulang jalan yang sama');
}
process.exit(gagal ? 1 : 0);
