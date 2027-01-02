/* Lapisan SOC proyek: c = H y, setpoint c_s = H y0, empat loop PI lambat (1 s) di atas loop cepat.
 * H, y0, dan daftar 17 ukuran: model/v10/results/soc.json (daerah R1, titik nominal), rumus di model/v10/control.py designH.
 * Pasangan: defense/current/measurements-and-pairing.md bagian 3 (c1 -> W.SR2, c2 -> W.PR1, c3 -> W.PR2, c4 -> Ph.lr).
 * Batas aktif ditahan seperti rancangan: W.LR 32 MW, Ph.sr 60 bar, Ph.pr di batas kondensasi total. T_LNG dan sh1-sh4
 * tetap dikerjakan loop cepat (kendali.c dan sisi kilang). */
import DATA from './soc_data.js';
import OPT from './optimum.js';

const U0 = { 'W.PR1': 14.632362710393968, 'W.PR2': 40.855944735799596, 'W.LR': 32, 'W.SR2': 11.486784928178219,
  'Ph.pr': 23.978678185934665, 'Ph.lr': 20.439438091910134, 'Ph.sr': 60 };
/* k: gain tunak emulator (satuan c per satuan MV) dan tau dari respons langkah; tauc dipilih lewat uji loop tertutup:
 * 60/150/250/150 s berayun terus (periode sekitar 1000 s), 120/300/1000/300 s tenang di semua kasus uji */
export const LOOP = [
  { c: 0, mv: 'W.SR2', satuan: 'MW', k: -4.06, tau: 15, tauc: 120, min: 4, maks: 24, laju: 0.05 },
  { c: 1, mv: 'W.PR1', satuan: 'MW', k: 100, tau: 10, tauc: 300, min: 6, maks: 24, laju: 0.05 },
  { c: 2, mv: 'W.PR2', satuan: 'MW', k: -300, tau: 250, tauc: 1000, min: 25, maks: 50, laju: 0.05 },
  { c: 3, mv: 'Ph.lr', satuan: 'bar', k: 4.6, tau: 60, tauc: 300, min: 14, maks: 26, laju: 0.02 },
];
const TS = 1;                                        // s, S04 (hardware/spesifikasi.md)
const TAU_PH = 30, LERENG_PH = 0.5;                  // s; bar/K, kira-kira kemiringan garis gelembung PR
const jepit = (v, a, b) => Math.min(b, Math.max(a, v));

/* J optimum emulator pada (gas, Tsea, sp): interpolasi linear tabel optimum.js; null di luar kisi */
export function jOptimum(gas, Tsea, sp) {
  const cari = (a, v) => { if (!(v >= a[0] - 1e-9 && v <= a[a.length - 1] + 1e-9)) return null; let i = 0; while (i < a.length - 2 && v > a[i + 1]) i++; return [i, (v - a[i]) / (a[i + 1] - a[i])]; };
  const g = cari(OPT.GAS, gas), t = cari(OPT.LAUT, Tsea), s = cari(OPT.SP, sp);
  if (!g || !t || !s) return null;
  let J = 0;
  for (let a = 0; a < 2; a++) for (let b = 0; b < 2; b++) for (let c = 0; c < 2; c++) {
    const w = (a ? s[1] : 1 - s[1]) * (b ? t[1] : 1 - t[1]) * (c ? g[1] : 1 - g[1]);
    if (w < 1e-9) continue; const v = OPT.J[s[0] + a][t[0] + b][g[0] + c]; if (v === null) return null; J += w * v;
  }
  return J;
}

/* opts.H: 'benchmark' (bawaan) atau 'spec_screen'; opts.loop: indeks c yang ditutup, bawaan [0,1,2,3];
 * opts.batas: true = Ph.pr mengikuti batas kondensasi total ketika SOC aktif */
export function buatSoc(opts = {}) {
  const H0 = DATA.H[opts.H || 'benchmark'], H = H0.map(r => r.slice()), pakai = opts.loop || [0, 1, 2, 3], batas = opts.batas !== false, L = opts.LOOP || LOOP;
  const hitung = y => H.map(r => { let s = 0; for (let i = 0; i < r.length; i++) s += r[i] * (y[DATA.nama[i]] + (DATA.nama[i].startsWith('Tng') ? 273.15 : 0)); return s; });
  const cs0 = H0.map(r => r.reduce((s, a, i) => s + a * DATA.y0[i], 0)), cs = cs0.slice();
  const S = {
    nama: ['c1', 'c2', 'c3', 'c4'], ukuran: DATA.nama, pasangan: L.map(l => l.mv), H, cs, c: cs.slice(), aktif: false, u: { ...U0 }, Ts: TS,
    /* H dan cs dari file konfigurasi; tanpa soc kembali ke bawaan */
    pasang(z) { for (let i = 0; i < 4; i++) { H[i].splice(0, 17, ...(z ? z.H[i] : H0[i])); cs[i] = z ? z.cs[i] : cs0[i]; } },
    /* terpakai: fungsi nama -> nilai perintah yang sedang berlaku (kilang.terpakai), supaya pindah tanpa lonjakan */
    reset(terpakai) { for (const k in U0) S.u[k] = terpakai ? terpakai(k) : U0[k]; I.fill(NaN); t0 = -Infinity; },
    /* Dipanggil sesering apa pun; menghitung tiap 1 s. t dalam s. Hasil: objek perintah untuk kilang.maju().
     * aktif = false: semua perintah ditahan di nilai terakhir (atau nilai mode I setelah reset()). */
    langkah(y, t) {
      if (t - t0 < TS - 1e-6) return S.u;
      t0 = t0 === -Infinity ? t : Math.max(t0 + TS, t - TS + 1e-6);
      for (const n of DATA.nama) if (!Number.isFinite(y[n])) return S.u;      // data tidak sah: tahan
      const c = hitung(y); for (let i = 0; i < 4; i++) S.c[i] = c[i];
      if (!S.aktif) { I.fill(NaN); return S.u; }
      for (const q of pakai) {
        const l = L[q], e = cs[l.c] - c[l.c], Kc = l.tau / (l.k * l.tauc), Ti = l.tau, u = S.u[l.mv];
        if (!Number.isFinite(I[q])) I[q] = u - Kc * e;                         // pindah tanpa lonjakan
        I[q] += Kc * e * TS / Ti;
        const v = I[q] + Kc * e, w = jepit(jepit(v, l.min, l.maks), u - l.laju * TS, u + l.laju * TS);
        I[q] += w - v; S.u[l.mv] = w;                                           // anti-windup
      }
      if (batas && Number.isFinite(y['pr.cond_margin'])) S.u['Ph.pr'] = jepit(Math.min(S.u['Ph.pr'], y['pr.Ph'] + 1) - LERENG_PH * y['pr.cond_margin'] * TS / TAU_PH, 15, 30);
      return S.u;
    },
    /* Rugi J - J_opt (USD/jam). info: { gas, Tsea, sp, Tfeed, N2shift }. rugi = null bila acuan optimum tidak berlaku.
     * langgar: batas operasi yang dilewati; rugi hanya boleh dibaca sebagai rugi SOC bila daftar ini kosong dan kilang tenang. */
    rugi(y, info) {
      const Jopt = (info.Tfeed ?? 12) === 12 && !info.N2shift && !(Math.max(y['F.FF-1'] || 0, y['F.FF-2'] || 0, y['F.FF-3'] || 0) > 0) && Math.abs(y['x.lr.C1'] - 0.0911792) < 1e-5
        ? jOptimum(info.gas, info.Tsea, info.sp) : null;
      const langgar = [];
      if (Math.abs(y.T_LNG - info.sp) > 0.1) langgar.push('T_LNG');
      if (y.minDT < 1.99) langgar.push('minDT');
      for (const k of ['pr.Pl', 'lr.Pl', 'sr.Pl']) if (y[k] < 1.999) langgar.push(k);
      if (y['motor.pr'] > 65 / 0.97 + 0.01) langgar.push('motor.pr'); if (y['motor.sr'] > 65 / 0.97 + 0.01) langgar.push('motor.sr');
      return { J: y.J, Jopt, rugi: Jopt === null ? null : y.J - Jopt, langgar };
    },
  };
  const I = new Float64Array(4).fill(NaN); let t0 = -Infinity;
  return S;
}
