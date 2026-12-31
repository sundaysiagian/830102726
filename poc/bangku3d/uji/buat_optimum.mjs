/* Susun src/optimum.js: optimum tunak EMULATOR (bukan v10) pada kisi laju gas x suhu laut x setpoint T_LNG.
 *     node poc/bangku3d/uji/buat_optimum.mjs          (beberapa menit, tiga proses)
 * Gerak bebas: W.PR1, W.PR2, W.SR2, Ph.lr. Ditahan di batasnya seperti di v10: T_LNG = setpoint, sh1-sh4 di nilai mode I,
 * W.LR 32 MW, Ph.sr 60 bar, Ph.pr di batas kondensasi total. Batas: tekanan >= 2 bar, beda suhu >= 2 K, motor <= rating. */
import { fileURLToPath } from 'node:url';
import { execFile } from 'node:child_process';
import fs from 'node:fs';
import { tunak, optimum, U0 } from './tunak.mjs';

const GAS = [0.97, 1, 1.015, 1.03, 1.05], LAUT = [3, 4.5, 6, 7.5, 9], SP = [-155.6, -155, -154.4];
const lerp = (a, b, f) => a.map((x, i) => x + (b[i] - x) * f);
/* pindah dari optimum a (pada par pa) ke pb lewat titik antara yang makin rapat bila gagal; arah u diteruskan lurus */
function jalur(a, pa, pb) {
  let f = 0, df = 0.5, cur = a, lama = null;
  while (f < 1 - 1e-9) {
    const g = Math.min(1, f + df), par = { gas: pa.gas + (pb.gas - pa.gas) * g, Tsea: pa.Tsea + (pb.Tsea - pa.Tsea) * g, sp: pa.sp + (pb.sp - pa.sp) * g };
    let r = null;
    if (lama) { const k = 1 + (g - f) / (f - lama.f), u = lerp(lama.u, cur.u, k); const s = tunak({ ...par, u }, lerp(lama.v, cur.v, k)); if (s.ok) r = optimum(par, { u, v: s.v }); }
    if (!r) { const s = tunak({ ...par, u: cur.u }, cur.v); if (s.ok) r = optimum(par, { u: cur.u, v: s.v }); }
    if (!r) { df /= 2; if (df < 0.03) return null; continue; }
    lama = { f, u: cur.u, v: Array.from(cur.v) }; cur = { ...r, v: r.v }; cur.v = Float64Array.from(cur.v); f = g;
  }
  return optimum(pb, cur) || cur;
}
if (process.argv[2]) {
  const sp = Number(process.argv[2]), p0 = { gas: 1, Tsea: 6, sp: -155 }, out = [];
  let o = optimum(p0, { u: U0, v: tunak({ ...p0, u: U0 }).v }); o = optimum(p0, o);
  const p1 = { ...p0, sp }; if (sp !== -155) o = jalur(o, p0, p1);
  const baris = { 6: o };
  for (const [a, b] of [[6, 4.5], [4.5, 3], [6, 7.5], [7.5, 9]]) baris[b] = baris[a] && jalur(baris[a], { ...p1, Tsea: a }, { ...p1, Tsea: b });
  for (const T of LAUT) {
    const h = { 1: baris[T] };
    for (const [a, b] of [[1, 0.97], [1, 1.015], [1.015, 1.03], [1.03, 1.05]]) h[b] = h[a] && jalur(h[a], { gas: a, Tsea: T, sp }, { gas: b, Tsea: T, sp });
    for (const g of GAS) { const r = h[g]; out.push({ gas: g, Tsea: T, sp, J: r ? r.J : null, u: r && r.u, aktif: r && r.aktif, minDT: r && r.y.minDT, lrPl: r && r.y['lr.Pl'] }); }
  }
  process.stdout.write(JSON.stringify(out));
} else {
  const ini = fileURLToPath(import.meta.url);
  const semua = (await Promise.all(SP.map(s => new Promise((ya, tidak) => execFile(process.execPath, [ini, String(s)], { maxBuffer: 1e8 }, (e, k) => e ? tidak(e) : ya(JSON.parse(k))))))).flat();
  for (const r of semua) console.log(r.sp, r.Tsea, r.gas, r.J && r.J.toFixed(2), r.u && r.u.map(x => x.toFixed(2)).join(' '), r.aktif && r.aktif.join());
  fs.writeFileSync(new URL('../src/optimum.js', import.meta.url), '// Dibuat oleh uji/buat_optimum.mjs: optimum tunak emulator, USD/jam. J[sp][Tsea][gas]; null = tidak ditemukan.\nexport default '
    + JSON.stringify({ GAS, LAUT, SP, J: SP.map(s => LAUT.map(T => GAS.map(g => { const v = semua.find(r => r.sp === s && r.Tsea === T && r.gas === g).J; return v && +v.toFixed(2); }))),
      u: SP.map(s => LAUT.map(T => GAS.map(g => { const v = semua.find(r => r.sp === s && r.Tsea === T && r.gas === g).u; return v && v.map(x => +x.toFixed(3)); }))) }) + ';\n');
}
