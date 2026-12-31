/* Keadaan tunak emulator dengan loop tertutup rapat (Newton), dan optimum tunak emulator terhadap empat gerak bebas.
 * Dipakai untuk menyusun acuan J_opt di src/optimum.js. */
import { Emulator, SUSUN as L, biaya } from '../src/kilang.js';

const NX = L.NX, NV = NX + 5 - 7;                    // tanpa pcO (3), theta (3), Tcool (1); tambah W.SR1 dan 4 katup
const IX = []; for (let i = 0; i < NX; i++) if (!(i >= L.oO && i < L.oPhi) && !(i >= L.oTheta && i < L.oComp)) IX.push(i);
export const BEBAS = ['W.PR1', 'W.PR2', 'W.SR2', 'Ph.lr'], IB = [0, 1, 4, 13];
const em = new Emulator(); em.sisa = new Float64Array(NX); em.lereng = new Float64Array(NX);

function lu(A, n, B, nb) {                            // A dan B diubah di tempat (baris), hasil di B
  for (let k = 0; k < n; k++) {
    let p = k, m = Math.abs(A[k * n + k]);
    for (let i = k + 1; i < n; i++) { const v = Math.abs(A[i * n + k]); if (v > m) { m = v; p = i; } }
    if (!(m > 1e-14)) return false;
    if (p !== k) { for (let j = k; j < n; j++) { const t = A[k * n + j]; A[k * n + j] = A[p * n + j]; A[p * n + j] = t; } for (let j = 0; j < nb; j++) { const t = B[k * nb + j]; B[k * nb + j] = B[p * nb + j]; B[p * nb + j] = t; } }
    for (let i = k + 1; i < n; i++) {
      const f = A[i * n + k] / A[k * n + k]; if (f === 0) continue;
      for (let j = k + 1; j < n; j++) A[i * n + j] -= f * A[k * n + j];
      for (let j = 0; j < nb; j++) B[i * nb + j] -= f * B[k * nb + j];
    }
  }
  for (let k = n - 1; k >= 0; k--) for (let b = 0; b < nb; b++) {
    let s = B[k * nb + b]; for (let j = k + 1; j < n; j++) s -= A[k * n + j] * B[j * nb + b];
    B[k * nb + b] = s / A[k * n + k];
  }
  return true;
}

/* v0: titik awal (atau null). par: { gas, Tsea, sp, u: [PR1, PR2, SR2, Ph.lr], W_LR, sh: [4] } */
export function tunak(par, v0 = null, maks = 60) {
  const { u, d } = em, sh = par.sh || SH0;
  if (!v0) { em.reset(); v0 = new Float64Array(NV); IX.forEach((k, i) => { v0[i] = em.x[k]; }); v0[NV - 5] = em.act[3]; for (let i = 0; i < 4; i++) v0[NV - 4 + i] = 50; }
  const x = em.x, r0 = new Float64Array(NV), sf = new Float64Array(NX).fill(1);
  d[0] = par.Tsea; d[1] = par.gas; d[2] = 12; d[3] = 0;
  const hit = (v, r, ub = par.u) => {
    IX.forEach((k, i) => { x[k] = v[i]; }); x[L.oCool] = par.Tsea + 6 + 273.15; x[L.oTheta] = x[L.oTheta + 1] = x[L.oTheta + 2] = 0;
    IB.forEach((k, i) => { if (k < 12) em.act[k] = ub[i]; else u[k] = ub[i]; }); em.act[2] = par.W_LR ?? 32; em.act[3] = v[NV - 5];
    u[12] = par.Ph_pr ?? 15; u[14] = 60; for (let i = 0; i < 4; i++) em.act[5 + i] = v[NV - 4 + i];
    for (let i = 9; i < 12; i++) em.act[i] = 0;
    em.tabelBaru(x); em.laju(x);
    const D = em.der;
    IX.forEach((k, i) => {
      r[i] = k < L.oTh ? D[k] * 50 : k < L.oN ? em.sisa[k] / sf[k] : k < L.oI ? D[k] * 1e-2 : k < L.oPhi ? D[k] * 1e-2 : k < L.oTheta ? D[k] * 1e3
        : k < L.oDh ? D[k] - x[k] : (D[k] - x[k]) * 1e-3;
    });
    const P = em.P, t = em.tab, C = L.oComp;
    r[NV - 5] = x[L.oTh + 5 * 21 + 20] - 273.15 - par.sp;
    r[NV - 4] = x[C + 1] - t.tdew(4, P[1]) - sh[0]; r[NV - 3] = x[C] - t.tdew(5, P[0]) - sh[1];
    r[NV - 2] = x[C + 3] - t.tdew(6, P[3]) - sh[2]; r[NV - 1] = x[C + 4] - t.tdew(7, P[5]) - sh[3];
  };
  const maksAbs = r => { let m = 0; for (const a of r) { if (!(Math.abs(a) <= m)) m = Math.abs(a); } return m === m ? m : Infinity; };
  let v = v0.slice(); hit(v, r0); for (let k = L.oTh; k < L.oN; k++) sf[k] = Math.max(em.lereng[k], 1e3);
  hit(v, r0); let nr = maksAbs(r0), it = 0, macet = 0; const A = new Float64Array(NV * NV), r1 = new Float64Array(NV);
  const jac = () => { for (let j = 0; j < NV; j++) { const s = v[j], h = 1e-6 * Math.max(1, Math.abs(s)); v[j] = s + h; hit(v, r1); v[j] = s; for (let i = 0; i < NV; i++) A[i * NV + j] = (r1[i] - r0[i]) / h; } };
  for (; it < maks && nr > 1e-6; it++) {
    jac(); const B = r0.map(q => -q);
    if (!lu(A, NV, B, 1)) return { ok: false, v, nr };
    let lam = 1, ok = false; const w = new Float64Array(NV);
    for (let q = 0; q < 14; q++) { for (let i = 0; i < NV; i++) w[i] = v[i] + lam * B[i]; hit(w, r1); const m = maksAbs(r1); if (m < nr * (1 - 1e-4 * lam)) { ok = true; nr = m; v = w.slice(); r0.set(r1); break; } lam /= 2; }
    if (!ok) {                                       // lekukan tabel: terima satu langkah pendek, paling banyak 8 kali
      if (++macet > 8) break;
      for (let i = 0; i < NV; i++) v[i] += (macet % 2 ? 0.3 : 0.05) * B[i]; hit(v, r0); nr = maksAbs(r0); if (!Number.isFinite(nr)) break;
    }
  }
  hit(v, r0); nr = maksAbs(r0);
  const W = em.act[0] + em.act[1] + em.act[2] + em.act[3] + em.act[4]; em.keluaran(x);
  const o = { ok: nr < 1e-4, nr, it, v, J: biaya(W), W, y: { ...em.yTrue }, act: em.act.slice() };
  if (par.grad && o.ok) {                             // dJ/du lewat fungsi implisit
    jac(); const B = new Float64Array(NV * 4);
    for (let q = 0; q < 4; q++) { const ub = par.u.slice(), h = 1e-5; ub[q] += h; hit(v, r1, ub); for (let i = 0; i < NV; i++) B[i * 4 + q] = -(r1[i] - r0[i]) / h; }
    lu(A, NV, B, 4); const k = biaya(1) - biaya(0);
    o.dv = B; o.g = [0, 1, 2, 3].map(q => k * ((q < 3 ? 1 : 0) + B[(NV - 5) * 4 + q]));
  }
  return o;
}
em.reset(); export const SH0 = ['sh1', 'sh2', 'sh3', 'sh4'].map(k => em.yTrue[k]);
export const U0 = [em.u[0], em.u[1], em.u[4], em.u[13]];

/* Batas yang sama dengan v10 (optim/mfc: tekanan >= 2 bar, beda suhu >= 2 K; daya motor plant.py RATED). [nama, sisi, batas, bobot] */
const BATAS = [['minDT', -1, 2, 2e4], ['sr.Pl', -1, 2, 4e6], ['lr.Pl', -1, 2, 4e6], ['pr.Pl', -1, 2, 4e6], ['motor.pr', 1, 65 / 0.97, 2e4], ['motor.sr', 1, 65 / 0.97, 2e4]];
const SK = [1, 2, 1, 0.5];
function nilai(par, v0) {
  const o = tunak({ ...par, grad: 1 }, v0); if (!o.ok) return null;
  o.f = o.J; o.gf = o.g.slice(); o.aktif = [];
  const Y = q => { const h = 1e-4, v = o.v.map((a, i) => a + h * o.dv[i * 4 + q]); IX.forEach((k, i) => { em.x[k] = v[i]; }); em.act[0] = par.u[0] + (q === 0) * h; em.act[1] = par.u[1] + (q === 1) * h; em.act[4] = par.u[2] + (q === 2) * h; em.act[3] = v[NV - 5]; em.keluaran(em.x); return { ...em.yTrue }; };
  let yq = null;
  for (const [n, s, b, w] of BATAS) {
    const p = s * (o.y[n] - b); if (p > -1e-2) o.aktif.push(n); if (p <= 0) continue;
    yq = yq || [0, 1, 2, 3].map(Y);
    o.f += w * p * p; for (let q = 0; q < 4; q++) o.gf[q] += 2 * w * p * s * (yq[q][n] - o.y[n]) / 1e-4;
  }
  return o;
}
/* Optimum tunak emulator: BFGS berskala pada BEBAS. awal: hasil optimum sebelumnya */
export function optimum(par, awal, maks = 60) {
  let u = awal.u.slice(), o = nilai({ ...par, u }, awal.v); if (!o) return null;
  let B = [[], [], [], []].map((_, i) => [0, 1, 2, 3].map(j => i === j ? 0.01 : 0)), n = 1, g = o.gf.map((a, i) => a * SK[i]);
  for (let it = 0; it < maks; it++) {
    let d = B.map(r => -r.reduce((s, b, j) => s + b * g[j], 0)); let sl = d.reduce((s, a, i) => s + a * g[i], 0);
    if (sl >= 0) { d = g.map(a => -0.005 * a); B = B.map((r, i) => r.map((_, j) => i === j ? 0.005 : 0)); sl = d.reduce((s, a, i) => s + a * g[i], 0); }
    const m = Math.max(...d.map(Math.abs)); let lam = Math.min(1, 0.6 / m), p = null;
    for (let q = 0; q < 12; q++, lam /= 2.5) { const w = u.map((a, i) => a + lam * d[i] * SK[i]); p = nilai({ ...par, u: w }, o.v); n++; if (p && p.f < o.f + 1e-4 * lam * sl) { p.u = w; break; } p = null; }
    if (!p) break;
    const g2 = p.gf.map((a, i) => a * SK[i]), s = d.map(a => a * lam), y = g2.map((a, i) => a - g[i]), sy = s.reduce((t, a, i) => t + a * y[i], 0), turun = o.f - p.f;
    if (sy > 1e-9) { const By = B.map(r => r.reduce((t, b, j) => t + b * y[j], 0)), yBy = y.reduce((t, a, i) => t + a * By[i], 0); B = B.map((r, i) => r.map((b, j) => b + (1 + yBy / sy) * s[i] * s[j] / sy - (By[i] * s[j] + s[i] * By[j]) / sy)); }
    o = p; u = p.u; g = g2; if (turun < 2e-3 && it > 3) break;
  }
  return { ...o, u, n };
}
