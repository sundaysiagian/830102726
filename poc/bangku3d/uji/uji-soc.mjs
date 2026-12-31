/* Uji SOC di loop tertutup lewat jalur yang sama dengan halaman: kilang.js -> D1 -> kendali.wasm.js -> D2, soc.js tiap 1 s.
 *     node poc/bangku3d/uji/uji-soc.mjs [lama detik, bawaan 7200]        (beberapa menit) */
import { execFile } from 'node:child_process';
import { fileURLToPath } from 'node:url';
import { buatKilang } from '../src/kilang.js';
import * as KD from '../src/kendali.wasm.js';
import { buatSoc } from '../src/soc.js';

const SP = KD.KONFIG.sp, LAMA = Number(process.argv[2] || 7200);
/* mode: 'soc', 'tetap' (perintah lain ditahan di nilai mode I), 'gas' (perintah lain mengikuti optimum v10 menurut gas, cara PoC) */
export function jalan({ gas = 1, Tsea = 6, mode = 'soc', ff1 = 0, lama = LAMA, tenang = 7200 }) {
  const K = buatKilang({ awal: 'demo', ikutGas: mode === 'gas' }), B = KD.buatKendali(), S = buatSoc();
  S.reset(K.terpakai); S.aktif = mode === 'soc'; let us = 0, seq = 0;
  const kirim = (j, d) => { B.terima(KD.frame(seq++, j, d), us); B.ambil(); };
  kirim(KD.D3, KD.dataKonfig({ ...KD.KONFIG, u_awal: K.terpakai('W.SR1') }));
  const nol = Array(30).fill(0), rek = []; let maksT = 0;
  const mulai = mode === 'soc' ? tenang : 0;           // SOC dibiarkan tenang dulu di titik nominal, lalu gangguan masuk
  for (let i = 0; i < (mulai + lama) * 10; i++) {
    const t = i / 10; us = i * 1e5;
    if (t >= mulai) { K.gas = gas; K.Tsea = Tsea; }
    kirim(KD.D1, KD.floats(K.y.T_LNG, ...nol)); if (i === 3) kirim(KD.TOMBOL, KD.floats(KD.T_MODE, 0));
    B.periksa(us); B.ambil();
    const p = mode === 'gas' ? {} : { ...S.langkah(K.y, t) }; p['W.SR1'] = B.d2.u; if (ff1) p['ff.FF-1'] = t >= mulai ? ff1 : 0;
    K.maju(p, 0.1);
    if (t >= mulai) { rek.push([t - mulai, K.yTrue.J, K.yTrue.T_LNG]); maksT = Math.max(maksT, Math.abs(K.yTrue.T_LNG - SP)); }
  }
  const ak = rek.slice(-6000), J = ak.reduce((s, r) => s + r[1], 0) / ak.length, ayun = Math.max(...ak.map(r => r[1])) - Math.min(...ak.map(r => r[1]));
  let ts = 0; for (const r of rek) if (Math.abs(r[1] - J) > 0.002 * J || Math.abs(r[2] - SP) > 0.05) ts = r[0];
  const r = S.rugi(K.yTrue, { gas, Tsea, sp: SP });
  return { J, Jopt: r.Jopt, rugi: r.Jopt === null ? null : J - r.Jopt, ayun, ts, maksT, langgar: r.langgar, mode: B.namaMode, SR1: K.terpakai('W.SR1'), u: S.u, xlr: K.yTrue['x.lr.C1'], minDT: K.yTrue.minDT, status: K.status };
}
const KASUS = [[1, 6], [1.015, 6], [1.03, 6], [1, 4.5], [1, 3], [1, 7.5], [1, 9], [1.03, 9], [0.97, 6]], MODE = ['tetap', 'gas', 'soc'];
if (process.argv[3] !== undefined) {
  const [g, T, m, f] = JSON.parse(process.argv[3]); process.stdout.write(JSON.stringify(jalan({ gas: g, Tsea: T, mode: m, ff1: f || 0 })));
} else if (process.argv[1] === fileURLToPath(import.meta.url)) {
  const kerja = KASUS.flatMap(k => MODE.map(m => [...k, m])).concat([[1, 6, 'soc', 100]]), hasil = [];
  await Promise.all([0, 1, 2, 3].map(async () => { for (let q; (q = kerja.shift());) hasil.push([q, await new Promise((ya, tidak) => execFile(process.execPath, [fileURLToPath(import.meta.url), String(LAMA), JSON.stringify(q)], (e, k) => e ? tidak(e) : ya(JSON.parse(k))))]); }));
  hasil.sort((a, b) => a[0][1] - b[0][1] || a[0][0] - b[0][0]);
  console.log('gas  | laut | mode  | J USD/jam | J_opt | rugi | ayun 600 s akhir | tenang s | dev T maks K | W.SR1 | minDT | dilanggar');
  for (const [[g, T, m, f], r] of hasil) console.log([g, T, m + (f ? ' FF-1 100 %' : ''), r.J.toFixed(1), r.Jopt?.toFixed(1), r.rugi?.toFixed(1), r.ayun.toFixed(1), r.ts.toFixed(0), r.maksT.toFixed(2), r.SR1.toFixed(1), r.minDT.toFixed(2), r.langgar.join() || '-', f ? 'x.lr.C1 ' + r.xlr.toFixed(4) : ''].join(' | '));
  const s = hasil.filter(h => h[0][2] === 'soc' && !h[0][3]),       // FF-1: komposisi masih bergerak, hanya informasi
    buruk = s.filter(h => h[1].ayun > 5 || h[1].langgar.length || h[1].mode !== 'AUTO');
  console.log(buruk.length ? 'GAGAL  ' + buruk.length + ' kasus SOC tidak tenang atau melewati batas' : 'LULUS  semua kasus SOC tenang dan di dalam batas');
  process.exit(buruk.length ? 1 : 0);
}
