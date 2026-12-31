/* Keadaan awal halaman: kilang dibiarkan tenang 2 jam dengan SOC menyala, gas 100 %, laut 6 °C.  node uji/buat_awal.mjs */
import fs from 'node:fs'; import { buatKilang } from '../src/kilang.js'; import * as KD from '../src/kendali.wasm.js'; import { buatSoc } from '../src/soc.js';
const K = buatKilang({ awal: 'demo', ikutGas: false }), B = KD.buatKendali(), S = buatSoc(); S.reset(K.terpakai); S.aktif = true; let us = 0, q = 0; const nol = Array(30).fill(0);
const kirim = (j, d) => { B.terima(KD.frame(q++, j, d), us); B.ambil(); };
kirim(KD.D3, KD.dataKonfig({ ...KD.KONFIG, u_awal: K.terpakai('W.SR1') }));
for (let i = 0; i < 72000; i++) { us = i * 1e5; kirim(KD.D1, KD.floats(K.y.T_LNG, ...nol)); if (i === 3) kirim(KD.TOMBOL, KD.floats(KD.T_MODE, 0)); B.periksa(us); B.ambil(); K.maju({ ...S.langkah(K.y, i / 10), 'W.SR1': B.d2.u }, .1); }
const s = K.simpan(); s.dd = Array.from(s.dd); s.socU = { ...S.u };
fs.writeFileSync(new URL('../src/awal.js', import.meta.url), '/* Dibuat oleh uji/buat_awal.mjs */\nexport default ' + JSON.stringify(s, (k, v) => ArrayBuffer.isView(v) ? Array.from(v, z => Number.isNaN(z) ? 'NaN' : z) : v) + ';\n');
console.log(S.rugi(K.yTrue, { gas: 1, Tsea: 6, sp: KD.KONFIG.sp }), K.y.sh4, K.y['pr.Ph'], K.y['motor.lr'], K.terpakai('W.SR1'));
