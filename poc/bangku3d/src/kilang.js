/* Model kilang System 25 untuk browser: salinan JavaScript dari model/emulator/emu.py (persamaan, urutan hitung, dan
 * angka yang sama) beserta pembungkus poc/kilang_model.py (loop superheat di sisi kilang, perintah lain mengikuti
 * optimum v10 menurut laju gas). Konfigurasi yang disalin hanya yang dipakai PoC: valve_mode 'flow', pc_cv 'Ph',
 * split_tic, tanpa lag aktuator dan sensor. Model cadangan (fallback.py) tidak disalin; lihat `status.gagal`.
 */
import TABEL from './tabel.js';

export const DT = 0.05;
const N = 20, N1 = N + 1, R3 = 1.000001;
const DPSW = 0.5, DPHOT = 0.5, DPCOLD = 0.2, ETA = 0.82, MOTOR = 0.97, NOL = 273.15;
const KTOP = [0, 0, 1, 1, 2, 3];
const EX = ['NGPC-MP', 'RPC-MP', 'NGPC-LP', 'RPC-LP', 'LCHX', 'SCHX'];
const WIN0 = [210, 210, 185, 185, 150, 100];
const FLUIDA = ['pr', 'lr', 'sr'];
const KUNCI = ['hot.ng', 'hot.pr', 'hot.lr', 'hot.sr', 'cold.prMP', 'cold.prLP', 'cold.lr', 'cold.sr'];
const FL_KUNCI = [-1, 0, 1, 2, 0, 0, 1, 2];
/* aliran panas: penukar, tabel, sumber tekanan (0 ng, 1 pr, 2 lr, 3 sr) */
const PANAS = [[0, 0, 0], [1, 1, 1], [1, 2, 2], [1, 3, 3], [2, 0, 0], [3, 1, 1], [3, 2, 2], [3, 3, 3],
  [4, 0, 0], [4, 2, 2], [4, 3, 3], [5, 0, 0], [5, 3, 3]];
const DINGIN = [4, 4, 5, 5, 6, 7];
/* tata letak keadaan dalam satu larik */
export const SUSUN = { oTw: 0, oTh: 120, oTc: 246, oN: 372, oI: 380, oO: 383, oPhi: 386, oTheta: 388, oCool: 391, oComp: 392, oDh: 407, NX: 412 };   // untuk uji
const oTw = 0, oTh = 6 * N, oTc = oTh + 6 * N1, oN = oTc + 6 * N1, oI = oN + 8, oO = oI + 3, oPhi = oO + 3, oTheta = oPhi + 2,
  oCool = oTheta + 3, oComp = oCool + 1, oDh = oComp + 15, NX = oDh + 5;
export const PERINTAH = ['W.PR1', 'W.PR2', 'W.LR', 'W.SR1', 'W.SR2', 'v.pr1', 'v.pr2', 'v.lr', 'v.sr', 'ff.FF-1', 'ff.FF-2', 'ff.FF-3',
  'Ph.pr', 'Ph.lr', 'Ph.sr'];
const NAMA_D = ['Tsea', 'feed', 'Tfeed', 'N2shift'];
const iSR1 = 3;

export function biaya(wMW) {
  const q = wMW / MOTOR / 0.42 * 3.6 / 1.05505585262 * 1.109;
  return q * 9.0 + q * 0.05306 * 86.69 * 1.10;
}

/* ---------------------------------------------------------------- tabel sifat fluida */
function byte64(s) {
  const b = atob(s), a = new Uint8Array(b.length);
  for (let i = 0; i < b.length; i++) a[i] = b.charCodeAt(i);
  return a;
}
const f64 = s => new Float64Array(byte64(s).buffer);
let ASAL = null;                                    // tabel terurai, dipakai bersama semua kilang

function uraiTabel() {
  if (ASAL) return ASAL;
  const B = byte64(TABEL.data), Z = {}, nT = TABEL.nT;
  let pos = 0;
  const bit = () => { const v = (B[pos >> 3] >> (7 - (pos & 7))) & 1; pos++; return v; };
  const baca = n => { let v = 0; for (let i = 0; i < n; i++) v = v * 2 + bit(); return v; };
  for (const { nama, bentuk, j0, j1, q } of TABEL.isi) {
    const [nc, np, nt] = bentuk, a = new Float64Array(nc * np * nt);
    for (let r = 0; r < nc * np; r++) {
      let v = baca(32) | 0, d = baca(32) | 0, A = 16, M = 1;
      const o = r * nt;
      a[o + j0] = v * q; v += d; a[o + j0 + 1] = v * q;
      for (let j = j0 + 2; j < j1; j++) {
        let k = 0, u = 0;
        while ((M << k) < A && k < 24) k++;
        while (u < 24 && bit()) u++;
        const z = u === 24 ? baca(32) : u * (1 << k) + (k ? baca(k) : 0);
        d += z % 2 ? -(z + 1) / 2 : z / 2; v += d; a[o + j] = v * q;
        A += Math.min(z, 1 << 24); if (++M === 8) { A >>= 1; M >>= 1; }
      }
      for (let j = 0; j < j0; j++) a[o + j] = a[o + j0];          // di luar jendela, tidak pernah dibaca
      for (let j = j1; j < nt; j++) a[o + j] = a[o + j1 - 1];
    }
    Z[nama] = a;
  }
  /* hot.pr: cabang cairan diteruskan lurus di atas titik gelembung (emu.py Tables.__init__) */
  const bub = f64(TABEL.bubpr), np = TABEL.P['hot.pr'][2];
  Z['hot.pr.h2p'] = Z['hot.pr.h'].slice();
  const H = Z['hot.pr.h'];
  for (let r = 0; r < bub.length; r++) {
    let j = 0; while (j < nT && TABEL.T0 + TABEL.dT * j < bub[r]) j++;
    const jb = j - 1, o = r * nT;
    if (jb >= 2 && jb < nT - 1) {
      const sl = (H[o + jb] - H[o + jb - 1]) / TABEL.dT;
      for (let i = jb + 1; i < nT; i++) H[o + i] = H[o + jb] + sl * ((i - jb) * TABEL.dT);
    }
  }
  const dew = {}; for (const k in TABEL.dew) dew[k] = f64(TABEL.dew[k]);
  return (ASAL = { Z, bub, npPr: np, dew });
}

class Tabel {
  constructor() {
    const { Z, bub, dew } = uraiTabel();
    this.Z = Z; this.bubA = bub; this.dewA = dew;
    this.T0 = TABEL.T0; this.dT = TABEL.dT; this.nT = TABEL.nT;
    this.P0 = KUNCI.map(k => TABEL.P[k][0]); this.dP = KUNCI.map(k => TABEL.P[k][1]); this.nP = KUNCI.map(k => TABEL.P[k][2]);
    this.off = []; let o = 0;
    for (const n of this.nP) { this.off.push(o); o += n * this.nT; }
    this.t = new Float64Array(o);
    [this.vT0, this.vdT, this.vnT] = TABEL.vapT; [this.vl0, this.vdl, this.vnP] = TABEL.vapLnP;
    this.nv = this.vnP * this.vnT; this.v = new Float64Array(6 * this.nv);
    this.dew = KUNCI.map((k, i) => i < 4 ? null : new Float64Array(this.nP[i]));
    this.bub = new Float64Array(this.nP[1]); this.h2p = new Float64Array(this.nP[1] * this.nT);
    this.w = [NaN, NaN, NaN, NaN];                   // ng, pr, lr, sr
    this.h = 0; this.d = 0; this.l = 0;              // hasil ev/vev terakhir
  }
  campur(a, na, w, b, o) {
    const n = a.length / na, m = na - 1; w = Math.min(Math.max(w, 0), m);
    const i = Math.min(Math.floor(w), m - 1), f = w - i, p = i * n, q = p + n;
    for (let j = 0; j < n; j++) b[o + j] = (1 - f) * a[p + j] + f * a[q + j];
  }
  komposisi(f, w) {                                  // f: 0 ng, 1 pr, 2 lr, 3 sr
    if (Math.abs(this.w[f] - w) < 2e-3) return;
    this.w[f] = w;
    const nc = f ? 5 : 3;
    for (let k = 0; k < 8; k++) if (FL_KUNCI[k] + 1 === f) {
      this.campur(this.Z[KUNCI[k] + '.h'], nc, w, this.t, this.off[k]);
      if (k > 3) this.campur(this.dewA[KUNCI[k]], nc, w, this.dew[k], 0);
      if (k === 1) { this.campur(this.bubA, nc, w, this.bub, 0); this.campur(this.Z['hot.pr.h2p'], nc, w, this.h2p, 0); }
    }
    if (f) {
      this.campur(this.Z[`vap.${FLUIDA[f - 1]}.h`], nc, w, this.v, (f - 1) * this.nv);
      this.campur(this.Z[`vap.${FLUIDA[f - 1]}.s`], nc, w, this.v, (f + 2) * this.nv);
    }
  }
  baris(k, P) {                                      // baris tekanan: this.b (indeks dasar) dan this.a (bobot)
    let f = (P - this.P0[k]) / this.dP[k]; const m = this.nP[k] - R3;
    f = f > 0 ? (f < m ? f : m) : 0; const i = Math.floor(f);
    this.b = this.off[k] + i * this.nT; this.a = f - i;
  }
  ev(T, kiri) {
    let f = (T - this.T0) / this.dT; const m = this.nT - R3, t = this.t, a = this.a, nT = this.nT;
    f = f > 0 ? (f < m ? f : m) : 0;
    const j = Math.floor(f), b = f - j, x = this.b + j, v00 = t[x], v01 = t[x + 1], v10 = t[x + nT], v11 = t[x + nT + 1];
    const lo = v00 + b * (v01 - v00), hi = v10 + b * (v11 - v10);
    this.h = lo + a * (hi - lo);
    this.d = ((v01 - v00) + a * ((v11 - v10) - (v01 - v00))) / this.dT;
    if (kiri) this.l = j > 0 ? ((v00 - t[x - 1]) + a * ((v10 - t[x - 1 + nT]) - (v00 - t[x - 1]))) / this.dT : this.d;
  }
  vev(j, lnP, T, s) {
    let f = (lnP - this.vl0) / this.vdl, g = (T - this.vT0) / this.vdT; const t = this.v, nT = this.vnT;
    f = f > 0 ? (f < this.vnP - R3 ? f : this.vnP - R3) : 0; g = g > 0 ? (g < nT - R3 ? g : nT - R3) : 0;
    const i = Math.floor(f), a = f - i, q = Math.floor(g), b = g - q, x = (j + 3 * s) * this.nv + i * nT + q;
    const v00 = t[x], v01 = t[x + 1], v10 = t[x + nT], v11 = t[x + nT + 1], lo = v00 + b * (v01 - v00), hi = v10 + b * (v11 - v10);
    this.h = lo + a * (hi - lo); this.d = ((v01 - v00) + a * ((v11 - v10) - (v01 - v00))) / this.vdT;
  }
  garis(d, k, P) {
    const f = Math.min(Math.max((P - this.P0[k]) / this.dP[k], 0), this.nP[k] - R3), i = Math.floor(f), a = f - i;
    return (1 - a) * d[i] + a * d[i + 1];
  }
  tdew(k, P) { return this.garis(this.dew[k], k, P); }
  tbub(P) { return this.garis(this.bub, 1, P); }
  pbub(T) {
    const b = this.bub, n = b.length, P0 = this.P0[1], dP = this.dP[1];
    if (T <= b[0]) return P0; if (T >= b[n - 1]) return P0 + dP * (n - 1);
    let i = 0; while (b[i + 1] < T) i++;
    return P0 + dP * (i + (T - b[i]) / (b[i + 1] - b[i]));
  }
  hbaris(r, T) {
    const f = Math.min(Math.max((T - this.T0) / this.dT, 0), this.nT - 1), j = Math.min(Math.floor(f), this.nT - 2), o = r * this.nT + j;
    return this.h2p[o] + (f - j) * (this.h2p[o + 1] - this.h2p[o]);
  }
  lebihPr(Tc, P) {
    const f = Math.min(Math.max((P - this.P0[1]) / this.dP[1], 0), this.nP[1] - R3), i = Math.floor(f), a = f - i, b = this.bub;
    const x = Tc - ((1 - a) * b[i] + a * b[i + 1]);
    if (x <= 0) return 0;
    return (1 - a) * (this.hbaris(i, b[i] + x) - this.hbaris(i, b[i])) + a * (this.hbaris(i + 1, b[i + 1] + x) - this.hbaris(i + 1, b[i + 1]));
  }
}

/* ---------------------------------------------------------------- emulator (emu.py Emulator) */
const c = TABEL.kal;
const UAc = new Float64Array(6), Cw = new Float64Array(6);
{
  const U = EX.map(e => c.UA[e]), mp = U[0] + U[1], lp = U[2] + U[3];
  const cap = [81e6 * U[0] / mp, 81e6 * U[1] / mp, 63e6 * U[2] / lp, 63e6 * U[3] / lp, 144e6, 450 * 27 / 55 * 0.65 * 1e6];
  for (let e = 0; e < 6; e++) { UAc[e] = 2 * U[e] * 1e6 / N; Cw[e] = cap[e] / N; }
}
const kV = Float64Array.from(Object.values(c.volumes), v => v.k);
const PC = FLUIDA.map(l => c.pc_tuning[l]);
const FFMAX = [0.01 * c.Fnom.lr, 0.01 * c.Fnom.sr, 0.01 * (c.Fnom.pr1 + c.Fnom.pr2)];
const SUMBER = FLUIDA.map(l => c.theta_src[l]), MOL = FLUIDA.map(l => c.inventory_mol[l]);
const FN = [c.Fnom.pr1, c.Fnom.pr2, c.Fnom.lr, c.Fnom.sr];
const LO = new Float64Array(6), HI = new Float64Array(6);
for (let e = 0; e < 6; e++) { LO[e] = WIN0[e] + 1; HI[e] = Math.min(WIN0[e] + 100, TABEL.T0 + TABEL.dT * (TABEL.nT - 1)) - 1; }
const RU = PERINTAH.map(k => c.ranges.u[k]), RD = NAMA_D.map(k => c.ranges.d[k]);
const TUNDA = Object.keys(c.delays_s);
const jepit = (v, a, b) => v < a ? a : v > b ? b : v;

function satukan(x) {                               // keadaan emu.py (dict) -> larik
  const a = new Float64Array(NX), isi = (o, v) => { v.flat(2).forEach((q, i) => { a[o + i] = q; }); };
  isi(oTw, x.Tw); isi(oTh, x.Th); isi(oTc, x.Tc); isi(oN, x.n); isi(oI, x.pcI);
  isi(oO, x.pcO || PERINTAH.slice(12).map(k => c.u0[k])); isi(oPhi, x.phi || [c.split.MP, c.split.LP]);
  isi(oTheta, x.theta); a[oCool] = x.Tcool; isi(oComp, x.comp); isi(oDh, x.dh);
  return a;
}

export class Emulator {
  constructor() {
    this.tab = new Tabel();
    this.x = new Float64Array(NX); this.baik = new Float64Array(NX);
    this.kolam = Array.from({ length: 5 }, () => new Float64Array(NX));      // keadaan sementara per tingkat pembagian
    this.act = new Float64Array(12); this.actBaik = new Float64Array(12);
    this.u = new Float64Array(15); this.d = new Float64Array(4);
    this.Hh = new Float64Array(41); this.Ch = new Float64Array(41); this.Cl = new Float64Array(41);
    this.HH = new Float64Array(6 * N1); this.HC = new Float64Array(6 * N1); this.Hc = new Float64Array(41); this.Cc = new Float64Array(41);
    this.Ccl = new Float64Array(41); this.der = new Float64Array(NX); this.F = new Float64Array(13); this.Fd = new Float64Array(6);
    this.hval = new Float64Array(4); this.Fc = new Float64Array(5); this.Fv = new Float64Array(4); this.mi = new Float64Array(3);
    this.mff = new Float64Array(3); this.Phsp = new Float64Array(3); this.h2 = new Float64Array(5); this.hin = new Float64Array(5);
    this.P = new Float64Array(8); this.Psrc = new Float64Array(8); this.TinH = new Float64Array(13); this.HinH = new Float64Array(6);
    this.Fng = 0; this.t1 = new Float64Array(5); this.s1 = new Float64Array(5); this.h1 = new Float64Array(5);
    this.y = {}; this.yTrue = {};
    this.buf = TUNDA.map(k => new Float64Array(Math.ceil(c.delays_s[k] / DT) + 2)); this.bufi = new Int32Array(TUNDA.length);
    this.tahan = {}; this.acak = 1; this.sisa = null; this.lereng = null;   // diisi hanya untuk pencari keadaan tunak (uji/)
    this.status = { nan: 0, bagi: 0, jepitMasuk: 0, jepitKeadaan: 0, gagal: false };
    this.nGagal = 0;
    this.reset();
  }
  reset(x) {
    this.x.set(satukan(x || c.x0)); this.baik.set(this.x);
    PERINTAH.forEach((k, i) => { this.u[i] = c.u0[k]; }); NAMA_D.forEach((k, i) => { this.d[i] = c.d0[k]; });
    const a = (x || c.x0).act;
    for (let i = 0; i < 12; i++) this.act[i] = a ? a[PERINTAH[i]] : this.u[i];
    this.actBaik.set(this.act); this.t = 0; this.nGagal = 0; this.tahan = {};
    Object.assign(this.status, { nan: 0, bagi: 0, jepitMasuk: 0, jepitKeadaan: 0, gagal: false });
    this.tabelBaru(this.x); this.laju(this.x);
    this.keluaran(this.x); this.isiTunda(); Object.assign(this.y, this.yTrue);
  }
  isiTunda() { TUNDA.forEach((k, i) => this.buf[i].fill(this.yTrue[k])); }
  tabelBaru(x) {
    this.tab.komposisi(0, (this.d[3] + 0.01) / 0.01);
    for (let i = 0; i < 3; i++) this.tab.komposisi(i + 1, x[oTheta + i] / TABEL.dtheta);
  }

  /* emu.py rates(): turunan keadaan di this.der; suhu node, kompresor baru ikut disimpan di sana (nilai, bukan laju) */
  laju(x) {
    const t = this.tab, a = this.act, u = this.u, d = this.d, der = this.der, P = this.P, Psrc = this.Psrc;
    for (let i = 0; i < 8; i++) P[i] = x[oN + i] * kV[i] / 1e5;
    const prH = P[2], lrH = P[4], srH = P[7], Tcool = x[oCool], Fng = this.Fng = c.Fng0 * d[1], Tfeed = d[2] + NOL;
    const m1 = this.mff[0] = a[9] * 0.01 * FFMAX[0], m2 = this.mff[1] = a[10] * 0.01 * FFMAX[1], m3 = this.mff[2] = a[11] * 0.01 * FFMAX[2];
    const Fv = this.Fv;
    for (let i = 0; i < 4; i++) Fv[i] = a[5 + i] * 0.02 * FN[i];
    const F1 = Fv[0], F2 = Fv[1], F3 = Fv[2], F4 = Fv[3], F = this.F, Fd = this.Fd;
    F[0] = F[4] = Fng; F[1] = F1 + F2; F[2] = F[6] = F[9] = F3; F[3] = F[7] = F[10] = F[12] = F4; F[5] = F2; F[8] = Fng - m1; F[11] = Fng - m1 - m2;
    const phM = x[oPhi], phL = x[oPhi + 1];
    Fd[0] = phM * F1; Fd[1] = (1 - phM) * F1; Fd[2] = phL * F2; Fd[3] = (1 - phL) * F2; Fd[4] = F3; Fd[5] = F4;
    const Tpr = Math.min(Tcool, t.tbub(prH - DPSW));
    Psrc[0] = 62; Psrc[1] = prH - DPSW; Psrc[2] = lrH - DPSW; Psrc[3] = srH - DPSW; Psrc[4] = P[1]; Psrc[5] = P[0]; Psrc[6] = P[3]; Psrc[7] = P[5];
    const node = (e) => x[oTh + e * N1 + N], TI = this.TinH;
    TI[0] = Tfeed; TI[1] = Tpr; TI[2] = TI[3] = Tcool; TI[4] = node(0); TI[5] = TI[6] = TI[7] = node(1); TI[8] = node(2); TI[9] = TI[10] = node(3); TI[11] = TI[12] = node(4);
    const { Hh, Ch, Cl, Hc, Cc, Ccl, HH, HC, HinH } = this;
    /* keluaran cairan ke katup */
    t.baris(1, Psrc[1] - DPHOT * (KTOP[1] + 1)); t.ev(node(1), false); const h0 = this.hval[0] = t.h;
    t.baris(1, Psrc[1] - DPHOT * (KTOP[3] + 1)); t.ev(node(3), false); const hh1 = this.hval[1] = t.h;
    t.baris(2, Psrc[2] - DPHOT * (KTOP[4] + 1)); t.ev(node(4), false); const hh2 = this.hval[2] = t.h;
    t.baris(3, Psrc[3] - DPHOT * (KTOP[5] + 1)); t.ev(node(5), false); const hh3 = this.hval[3] = t.h;
    let s = 0;
    for (let e = 0; e < 6; e++) {
      Hh.fill(0); Ch.fill(0); Cl.fill(0); HinH[e] = 0;
      for (; s < 13 && PANAS[s][0] === e; s++) {
        const key = PANAS[s][1], P0 = Psrc[PANAS[s][2]], w = F[s];
        for (let i = 0; i < N; i++) {
          t.baris(key, P0 - DPHOT * (KTOP[e] + (i + 0.5) / N));
          if (i === 0) { t.ev(TI[s], false); HinH[e] += w * t.h; }
          t.ev(x[oTw + e * N + i], false); Hh[i] += w * t.h; Ch[i] += w * t.d;
          t.ev(x[oTh + e * N1 + i], true); Hh[N + i] += w * t.h; Ch[N + i] += w * t.d; Cl[N + i] += w * t.l;
          if (i === N - 1) { t.ev(x[oTh + e * N1 + N], true); Hh[2 * N] += w * t.h; Ch[2 * N] += w * t.d; Cl[2 * N] += w * t.l; }
        }
      }
      if (e === 1 && Tcool > Tpr + 1e-6) HinH[1] += (F1 + F2) * t.lebihPr(Tcool, prH - DPSW);
      /* sisi panas, hangat ke dingin */
      let H = HinH[e], o = e * N1; HH[o] = H;
      for (let i = 0; i < N; i++) {
        const dT = x[oTh + o + i] - x[oTw + e * N + i];
        let C = Math.abs(dT) > 0.02 ? (Hh[N + i] - Hh[i]) / dT : Ch[i];
        C = Math.max(C, 1e-3 * Math.max(Ch[i], 1));
        const g = Math.max(1 + Math.expm1(-UAc[e] / C), 1e-8);
        H = g * H + (1 - g) * Hh[i]; HH[o + i + 1] = H;
      }
      /* sisi dingin, dingin ke hangat; kolom 0 = ujung hangat */
      const fd = Fd[e], kd = DINGIN[e], Pd = Psrc[e < 2 ? 4 : e < 4 ? 5 : e + 2];
      for (let i = 0; i < N; i++) {
        t.baris(kd, Pd + DPCOLD * ((i + 0.5) / N));
        t.ev(x[oTw + e * N + i], false); Hc[i] = t.h * fd; Cc[i] = t.d * fd;
        t.ev(x[oTc + o + i + 1], true); Hc[N + i] = t.h * fd; Cc[N + i] = t.d * fd; Ccl[N + i] = t.l * fd;
        if (i === 0) { t.ev(x[oTc + o], true); Hc[2 * N] = t.h * fd; Cc[2 * N] = t.d * fd; Ccl[2 * N] = t.l * fd; }
      }
      H = fd * (e < 2 ? h0 : e < 4 ? hh1 : e === 4 ? hh2 : hh3); HC[o + N] = H;
      for (let i = N - 1; i >= 0; i--) {
        const dT = x[oTc + o + i + 1] - x[oTw + e * N + i];
        let C = Math.abs(dT) > 0.02 ? (Hc[N + i] - Hc[i]) / dT : Cc[i];
        C = Math.max(C, 1e-3 * Math.max(Cc[i], 1));
        const g = Math.max(1 + Math.expm1(-UAc[e] / C), 1e-8);
        H = g * H + (1 - g) * Hc[i]; HC[o + i] = H;
      }
      for (let i = 0; i < N; i++) der[oTw + e * N + i] = ((HH[o + i] - HH[o + i + 1]) - (HC[o + i] - HC[o + i + 1])) / Cw[e];
      for (let i = 0; i <= N; i++) {
        der[oTh + o + i] = this.newton(x[oTh + o + i], HH[o + i], Hh[N + i], Ch[N + i], Cl[N + i]);
        const q = i ? N + i - 1 : 2 * N;
        der[oTc + o + i] = this.newton(x[oTc + o + i], HC[o + i], Hc[q], Cc[q], Ccl[q]);
        if (this.sisa) {
          this.sisa[oTh + o + i] = HH[o + i] - Hh[N + i]; this.sisa[oTc + o + i] = HC[o + i] - Hc[q];
          this.lereng[oTh + o + i] = Ch[N + i]; this.lereng[oTc + o + i] = Cc[q];
        }
      }
    }
    this.kompresor(x, (HC[0] + HC[N1]) / Math.max(F1, 1e-6), (HC[2 * N1] + HC[3 * N1]) / Math.max(F2, 1e-6),
      HC[4 * N1] / Math.max(F3, 1e-6), HC[5 * N1] / Math.max(F4, 1e-6), F1, Tcool);
    const Fc = this.Fc, mi = this.mi;
    for (let i = 0; i < 3; i++) {                      // loop tekanan buang di lapangan
      const p = PC[i]; let sp = u[12 + i];
      if (i === 0) sp = Math.max(sp, t.pbub(Tcool) + DPSW);
      this.Phsp[i] = sp;
      const e = sp - (i === 0 ? prH : i === 1 ? lrH : srH), raw = p.Kc * e + x[oI + i];
      mi[i] = jepit(raw, -p.max, p.max);
      der[oI + i] = Math.abs(raw) < p.max || raw * e < 0 ? p.Kc / p.Ti * e : 0;
      der[oO + i] = 0;
    }
    const n = oN;
    der[n] = F2 - Fc[0] + m3; der[n + 1] = F1 + Fc[0] - Fc[1]; der[n + 2] = Fc[1] - F1 - F2 + mi[0]; der[n + 3] = F3 - Fc[2] + m1;
    der[n + 4] = Fc[2] - F3 + mi[1]; der[n + 5] = F4 - Fc[3] + m2; der[n + 6] = Fc[3] - Fc[4]; der[n + 7] = Fc[4] - F4 + mi[2];
    der[oTheta] = m3 * (SUMBER[0] - x[oTheta]) / MOL[0]; der[oTheta + 1] = m1 * (SUMBER[1] - x[oTheta + 1]) / MOL[1]; der[oTheta + 2] = m2 * (SUMBER[2] - x[oTheta + 2]) / MOL[2];
    der[oCool] = (d[0] + 6 + NOL - Tcool) / 20;
    der[oPhi] = 2e-4 * (node(0) - node(1)); der[oPhi + 1] = 2e-4 * (node(2) - node(3));
  }
  newton(T, Ht, H, sR, sL) {
    const t = this.tab; let f = (T - t.T0) / t.dT; f = f > 0 ? Math.min(f, t.nT - R3) : 0;
    let j = Math.floor(f); const r = Ht - H, kiri = r < 0 && f - j < 1e-9;
    if (kiri) j--;
    const lo = t.T0 + t.dT * j;
    return Math.min(Math.max(T + r / Math.max(kiri ? sL : sR, 1), lo), lo + t.dT);
  }
  kompresor(x, hMP, hLP, hLR, hSR, F1, Tcool) {
    const t = this.tab, P = this.P, a = this.act, der = this.der, { h1, s1, hin, h2, Fc } = this, lo = t.vT0 + 1, hi = t.vT0 + t.vdT * (t.vnT - 2);
    const F0 = a[0] * 1e6 / Math.max(x[oDh], 500);
    h1[0] = hLP; h1[1] = hMP; h1[2] = (F1 * hMP + F0 * (hLP + x[oDh])) / Math.max(F1 + F0, 1e-6); h1[3] = hLR; h1[4] = hSR;
    for (let i = 0; i < 5; i++) {
      const j = i < 3 ? 0 : i - 2, l = Math.log((i === 0 ? P[0] : i < 3 ? P[1] : i === 3 ? P[3] : P[5]) * 1e5), T = x[oComp + i];
      t.vev(j, l, T, 0); let T1 = T + (h1[i] - t.h) / Math.max(t.d, 1); T1 = T1 > lo ? Math.min(T1, hi) : lo;
      t.vev(j, l, T, 1); const s = t.h + t.d * (T1 - T);
      der[oComp + i] = T1;
      if (i !== 1) { const q = i ? i - 1 : 0; s1[q] = s; hin[q] = h1[i]; }
    }
    const l2 = Math.log((P[6] - DPSW) * 1e5);
    t.vev(2, l2, Tcool, 0); hin[4] = t.h; t.vev(2, l2, Tcool, 1); s1[4] = t.h;
    for (let i = 0; i < 5; i++) {
      const j = i < 2 ? 0 : i === 2 ? 1 : 2, l = Math.log((i === 0 ? P[1] : i === 1 ? P[2] : i === 2 ? P[4] : i === 3 ? P[6] : P[7]) * 1e5);
      const Ts = x[oComp + 5 + i], T2 = x[oComp + 10 + i];
      t.vev(j, l, Ts, 1); let Tn = Ts + (s1[i] - t.h) / Math.max(t.d, 1e-4); Tn = Tn > lo ? Math.min(Tn, hi) : lo;
      t.vev(j, l, Ts, 0); const h2s = t.h + t.d * (Tn - Ts), dh = Math.max((h2s - hin[i]) / ETA, 500);
      h2[i] = hin[i] + dh;
      t.vev(j, l, T2, 0); let Tq = T2 + (h2[i] - t.h) / Math.max(t.d, 1); Tq = Tq > lo ? Math.min(Tq, hi) : lo;
      der[oComp + 5 + i] = Tn; der[oComp + 10 + i] = Tq; der[oDh + i] = dh; Fc[i] = a[i] * 1e6 / dh;
    }
  }

  hingga(x) { let s = 0; for (let i = 0; i < NX; i++) s += x[i]; return Number.isFinite(s); }
  /* satu langkah Euler dengan pembagian adaptif (emu.py _integrate); hasil ditulis ke y */
  integral(x, y, h, dalam) {
    this.laju(x);
    const der = this.der; let besar = false;
    for (let i = 0; i < oTh; i++) { const v = h * der[i]; y[i] = x[i] + v; if (Math.abs(v) > 2) besar = true; }
    for (let i = oTh; i < oN; i++) y[i] = der[i];
    for (let i = oN; i < oComp; i++) y[i] = x[i] + h * der[i];
    for (let i = oComp; i < NX; i++) y[i] = der[i];
    for (let i = 0; i < 8; i++) if (Math.abs(h * der[oN + i]) / Math.max(x[oN + i], 1) > 0.05) besar = true;
    if ((besar || !this.hingga(y)) && dalam < 3) {
      this.status.bagi++;
      const z = this.kolam[dalam + 1];
      this.integral(x, z, h / 2, dalam + 1); this.integral(z, y, h / 2, dalam + 1); return;
    }
    let j = 0;
    for (let e = 0; e < 6; e++) {
      const lo = LO[e], hi = HI[e];
      for (let i = 0; i < N; i++) { const q = oTw + e * N + i, v = y[q]; if (v < lo || v > hi) { y[q] = jepit(v, lo, hi); j = 1; } }
      for (let i = 0; i <= N; i++) for (const b of [oTh, oTc]) { const q = b + e * N1 + i, v = y[q]; if (v < lo || v > hi) { y[q] = jepit(v, lo, hi); j = 1; } }
    }
    for (let i = 0; i < 8; i++) { const q = oN + i, v = y[q], w = jepit(v, 0.5e5 / kV[i], 80e5 / kV[i]); if (w !== v) { y[q] = w; j = 1; } }
    for (let i = 0; i < 2; i++) { const q = oPhi + i, w = jepit(y[q], 0.02, 0.6); if (w !== y[q]) { y[q] = w; j = 1; } }
    for (let i = 0; i < 3; i++) { const q = oTheta + i, w = jepit(y[q], 0, 0.1); if (w !== y[q]) { y[q] = w; j = 1; } }
    this.status.jepitKeadaan += j;
  }

  /* satu DT; ub: perintah (15), db: gangguan proses (4), ggn: gangguan sensor dan aktuator menurut interface.md */
  maju(ub, db, ggn) {
    let j = 0; const u = this.u, d = this.d;
    for (let i = 0; i < 15; i++) if (Number.isFinite(ub[i])) { u[i] = jepit(ub[i], RU[i][0], RU[i][1]); if (Math.abs(u[i] - ub[i]) > 1e-9 * Math.max(1, Math.abs(ub[i]))) j = 1; } else j = 1;
    for (let i = 0; i < 4; i++) if (Number.isFinite(db[i])) { d[i] = jepit(db[i], RD[i][0], RD[i][1]); if (d[i] !== db[i]) j = 1; } else j = 1;
    let s = u[0] + u[1]; if (s > 65 * (1 + 1e-9)) { u[0] *= 65 / s; u[1] *= 65 / s; j = 1; }
    s = u[3] + u[4]; if (s > 65 * (1 + 1e-9)) { u[3] *= 65 / s; u[4] *= 65 / s; j = 1; }
    if (u[2] > 32 * (1 + 1e-9)) { u[2] = 32; j = 1; }
    this.status.jepitMasuk += j;
    for (let i = 0; i < 12; i++) if (!ggn || !ggn['stuck.' + PERINTAH[i]]) this.act[i] = u[i];
    this.tabelBaru(this.x);
    const y = this.kolam[0];
    this.integral(this.x, y, DT, 0);
    this.t += DT;
    if (this.hingga(y)) {
      this.x.set(y); this.baik.set(y); this.actBaik.set(this.act); this.nGagal = 0;
      this.keluaran(this.x);
    } else {                                          // kembali ke keadaan sah terakhir; keluaran ditahan
      this.status.nan++; this.x.set(this.baik); this.act.set(this.actBaik);
      if (++this.nGagal >= 5) this.status.gagal = true;
    }
    this.ukur(ggn);
  }

  keluaran(x) {
    const t = this.tab, y = this.yTrue, P = this.P, { Fv, Fc, h2, hin, mi } = this, th = oTheta, a = this.act;
    for (let i = 0; i < 8; i++) P[i] = x[oN + i] * kV[i] / 1e5;
    const uj = e => x[oTh + e * N1 + N] - NOL, dg = e => x[oTc + e * N1 + N] - NOL;
    y.T_LNG = uj(5); y.Tng1 = uj(0); y.Tng2 = uj(2); y.Tng3 = uj(4);
    y.sh1 = x[oComp + 1] - t.tdew(4, P[1]); y.sh2 = x[oComp] - t.tdew(5, P[0]); y.sh3 = x[oComp + 3] - t.tdew(6, P[3]); y.sh4 = x[oComp + 4] - t.tdew(7, P[5]);
    y['pr.Pl'] = P[0]; y['pr.Pm'] = P[1]; y['pr.Ph'] = P[2]; y['lr.Pl'] = P[3]; y['lr.Ph'] = P[4]; y['sr.Pl'] = P[5]; y['sr.Pm'] = P[6]; y['sr.Ph'] = P[7];
    y['F.pr1'] = Fv[0]; y['F.pr2'] = Fv[1]; y['F.lr'] = Fv[2]; y['F.sr'] = Fv[3];
    y['F.PR1'] = Fc[0]; y['F.PR2'] = Fc[1]; y['F.LR'] = Fc[2]; y['F.SR1'] = Fc[3]; y['F.SR2'] = Fc[4];
    y['PR.Tmix'] = x[oComp + 2]; y['LR.T2'] = x[oComp + 12]; y['SR1.T2'] = x[oComp + 13];
    y['PR1.T2'] = x[oComp + 10]; y['PR2.T2'] = x[oComp + 11]; y['SR2.T2'] = x[oComp + 14];
    y['motor.pr'] = (a[0] + a[1]) / MOTOR; y['motor.lr'] = a[2] / MOTOR; y['motor.sr'] = (a[3] + a[4]) / MOTOR;
    y.W_total = a[0] + a[1] + a[2] + a[3] + a[4]; y.J = biaya(y.W_total);
    y['pr.cond_margin'] = t.tbub(P[2] - DPSW) - x[oCool]; y['SCHX.dTN'] = x[oTh + 5 * N1] - x[oTc + 5 * N1];
    let m = Infinity; for (let i = 0; i < 6 * N1; i++) m = Math.min(m, x[oTh + i] - x[oTc + i]); y.minDT = m;
    y['F.ng'] = this.Fng; y['T.sea'] = this.d[0]; y['T.feed'] = this.d[2]; y.Tsw = x[oCool] - NOL;
    y['F.FF-1'] = this.mff[0]; y['F.FF-2'] = this.mff[1]; y['F.FF-3'] = this.mff[2];
    y['x.pr.C1'] = c.x0comp.pr[1] + x[th] * c.dir.pr[1]; y['x.lr.C1'] = c.x0comp.lr[1] + x[th + 1] * c.dir.lr[1];
    y['x.sr.C1'] = c.x0comp.sr[1] + x[th + 2] * c.dir.sr[1]; y['x.sr.N2'] = c.x0comp.sr[0] + x[th + 2] * c.dir.sr[0];
    t.baris(1, P[2] - DPSW); t.ev(x[oCool], false); y['Q.pr.cond'] = Fc[1] * (h2[1] - t.h) / 1e6;
    t.baris(2, P[4] - DPSW); t.ev(x[oCool], false); y['Q.lr.cool'] = Fc[2] * (h2[2] - t.h) / 1e6;
    y['Q.sr.ic'] = Fc[3] * (h2[3] - hin[4]) / 1e6;
    t.baris(3, P[7] - DPSW); t.ev(x[oCool], false); y['Q.sr.ac'] = Fc[4] * (h2[4] - t.h) / 1e6;
    y['Tv.pr1'] = dg(0); y['Tv.pr2'] = dg(2); y['Tv.lr'] = dg(4); y['Tv.sr'] = dg(5);
    y['m_inv.pr'] = mi[0]; y['m_inv.lr'] = mi[1]; y['m_inv.sr'] = mi[2];
    y['pc1.out'] = this.Phsp[0]; y['pc2.out'] = this.Phsp[1]; y['pc3.out'] = this.Phsp[2];
  }
  normal() {                                          // acak normal dengan benih tetap (urutannya tidak sama dengan numpy)
    const r = () => { this.acak = (this.acak + 0x6D2B79F5) | 0; let t = Math.imul(this.acak ^ this.acak >>> 15, 1 | this.acak); t ^= t + Math.imul(t ^ t >>> 7, 61 | t); return ((t ^ t >>> 14) >>> 0) / 4294967296; };
    return Math.sqrt(-2 * Math.log(1 - r())) * Math.cos(2 * Math.PI * r());
  }
  ukur(ggn) {                                         // tunda ukur, lalu gangguan sensor
    const y = this.y, z = this.yTrue;
    for (const k in z) y[k] = z[k];
    for (let q = 0; q < TUNDA.length; q++) {
      const b = this.buf[q], n = b.length, i = this.bufi[q], th = c.delays_s[TUNDA[q]] / DT, m = Math.floor(th), f = th - m;
      b[i] = z[TUNDA[q]]; this.bufi[q] = (i + 1) % n;
      y[TUNDA[q]] = (1 - f) * b[(i - m + n) % n] + f * b[(i - m - 1 + n) % n];
    }
    for (const k in this.tahan) if (!ggn || !ggn[k] || !ggn[k].freeze) delete this.tahan[k];
    if (ggn) for (const k in ggn) {
      const g = ggn[k]; if (!(k in y) || !g) continue;
      let v = y[k];
      if (g.noise > 0) v += g.noise * this.normal();
      v += g.bias || 0;
      if (g.freeze) { if (!(k in this.tahan)) this.tahan[k] = v; v = this.tahan[k]; }
      if (g.cut) v = g.cut === true ? (c.ranges.y[k] || [v])[0] : g.cut;
      y[k] = v;
    }
  }
}

/* ---------------------------------------------------------------- pembungkus (poc/kilang_model.py Kilang) */
const SUPERHEAT = [['sh1', -0.12, 12], ['sh2', -0.10, 12], ['sh3', -0.15, 12], ['sh4', -0.30, 15]];
const U5 = PERINTAH.map((k, i) => {
  const g = TABEL.gas5, [a, b] = k.split('.');
  if (a === 'W') return i === iSR1 ? NaN : g.W[b];
  if (a === 'v') return 50 * g.F[b] / c.Fnom[b];
  if (a === 'Ph') return g.P[b].Ph;
  return NaN;
});

/* opts.awal: 'demo' (tenang di -155,4 degC, poc/data/awal.json) atau 'nominal' (mode I, -155,0 degC).
 * opts.ikutGas: true = perintah selain W.SR1 mengikuti optimum v10 menurut laju gas, seperti PoC;
 *               false = perintah itu tetap di nilai mode I kecuali diberi lewat maju().
 * opts.batasTrim: rentang gerak loop superheat dalam % bukaan. Bawaan 6 seperti kilang_model.py. */
export function buatKilang(opts = {}) {
  const em = new Emulator(), u = new Float64Array(15), u0 = PERINTAH.map(k => c.u0[k]), dd = new Float64Array(4);
  const spSh = new Float64Array(4), trim = new Float64Array(4), paksa = new Float64Array(15);
  let f = 0, w = 0, k = 0, bt = opts.batasTrim || 6, ikut = opts.ikutGas !== false, ggn = null;
  function satu() {
    if (Number.isFinite(paksa[iSR1])) w = paksa[iSR1];
    f += ((dd[1] - 1) / 0.05 - f) * DT / 15;
    for (let i = 0; i < 15; i++) {
      u[i] = u0[i];
      if (ikut && Number.isFinite(U5[i])) u[i] += f * (U5[i] - u0[i]);
      if (Number.isFinite(paksa[i])) u[i] = paksa[i];
    }
    const y = k ? em.yTrue : em.y;
    for (let i = 0; i < 4; i++) {
      const [s, kc, ti] = SUPERHEAT[i], e = spSh[i] - y[s];
      trim[i] = Math.min(bt, Math.max(-bt, trim[i] + kc * e * DT / ti));
      u[5 + i] += Math.min(bt, Math.max(-bt, trim[i] + kc * e));
    }
    u[iSR1] = w;
    em.maju(u, dd, ggn); k++;
  }
  const K = {
    y: em.y, yTrue: em.yTrue, status: em.status, dt: DT,
    /* perintah: angka (W.SR1, MW) atau objek { 'W.SR1': .., 'ff.FF-1': .., 'W.PR1': .. }; yang tidak disebut ditahan.
     * Nilai null melepas perintah itu kembali ke jalur bawaan. dt dibulatkan ke kelipatan 0,05 s. */
    maju(perintah, dt = DT) {
      if (typeof perintah === 'number') { if (Number.isFinite(perintah)) paksa[iSR1] = perintah; }
      else if (perintah) for (const n in perintah) {
        const i = PERINTAH.indexOf(n), v = perintah[n];
        if (i < 0) throw new Error('perintah tidak dikenal: ' + n);
        if (v === null) paksa[i] = NaN; else if (Number.isFinite(v)) paksa[i] = v;
      }
      for (let m = Math.max(1, Math.round(dt / DT)); m > 0; m--) satu();
      return em.y;
    },
    set gas(v) { dd[1] = v; }, get gas() { return dd[1]; },
    set Tsea(v) { dd[0] = v; }, get Tsea() { return dd[0]; },
    set Tfeed(v) { dd[2] = v; }, get Tfeed() { return dd[2]; },
    set N2shift(v) { dd[3] = v; }, get N2shift() { return dd[3]; },
    set ikutGas(v) { ikut = !!v; }, get ikutGas() { return ikut; },
    set batasTrim(v) { bt = v; }, get batasTrim() { return bt; },
    /* gangguan menurut interface.md, mis. { T_LNG: { bias: 0.5 }, 'stuck.W.SR1': true }; null = tidak ada */
    set gangguan(g) { ggn = g; }, get gangguan() { return ggn; },
    get t() { return em.t; },
    /* perintah yang sedang dipakai aktuator, setelah pembatasan daya motor */
    terpakai(n) { const i = PERINTAH.indexOf(n); return i < 12 ? em.act[i] : em.u[i]; },
    /* profil suhu (K) sepanjang penukar e: Th panas, Tc dingin, Tw logam; indeks 0 = ujung hangat */
    profil(e) { return { nama: EX[e], Th: em.x.slice(oTh + e * N1, oTh + (e + 1) * N1), Tc: em.x.slice(oTc + e * N1, oTc + (e + 1) * N1), Tw: em.x.slice(oTw + e * N, oTw + (e + 1) * N) }; },
    reset(awal = opts.awal || 'demo') {
      em.reset(); NAMA_D.forEach((n, i) => { dd[i] = c.d0[n]; }); paksa.fill(NaN); trim.fill(0); f = 0; k = 0; ggn = null; w = c.u0['W.SR1'];
      SUPERHEAT.forEach(([s], i) => { spSh[i] = em.y[s]; });
      if (awal === 'demo') {                          // kilang_model.py pasang()
        const a = TABEL.awal;
        em.x.set(satukan(a.x)); em.baik.set(em.x); PERINTAH.slice(0, 12).forEach((n, i) => { em.act[i] = a.x.act[n]; }); em.actBaik.set(em.act);
        ['pr1', 'pr2', 'lr', 'sr'].forEach((v, i) => { trim[i] = a.trim[v]; }); w = a.w; k = 1; Object.assign(em.yTrue, a.y);
        satu(); em.isiTunda(); satu();
      }
      return em.y;
    },
    simpan() {
      return { x: em.x.slice(), act: em.act.slice(), u: em.u.slice(), t: em.t, buf: em.buf.map(b => b.slice()), bufi: em.bufi.slice(), y: { ...em.y }, yTrue: { ...em.yTrue },
        dd: dd.slice(), trim: trim.slice(), paksa: paksa.slice(), f, w, k, ikut, bt, tahan: { ...em.tahan }, acak: em.acak };
    },
    muat(s) {
      em.x.set(s.x); em.baik.set(s.x); em.act.set(s.act); em.actBaik.set(s.act); em.u.set(s.u); em.t = s.t; s.buf.forEach((b, i) => em.buf[i].set(b)); em.bufi.set(s.bufi);
      Object.assign(em.y, s.y); Object.assign(em.yTrue, s.yTrue); dd.set(s.dd); trim.set(s.trim); paksa.set(s.paksa); f = s.f; w = s.w; k = s.k; ikut = s.ikut; bt = s.bt;
      em.tahan = { ...s.tahan }; em.acak = s.acak; em.nGagal = 0; em.status.gagal = false;
    },
  };
  K.reset();
  return K;
}
