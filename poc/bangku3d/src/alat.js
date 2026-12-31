/* Alat bantu bersama: material, bentuk dasar, model CAD, dan tekstur kanvas. Satuan mm. x kanan, y atas, z ke arah pengguna. */
import * as T from 'three';
import { RoundedBoxGeometry } from 'three/addons/geometries/RoundedBoxGeometry.js';
import MODEL from './model.json';

const simpan = new Map();
/* mat('#222', kekasaran, logam, tambahan) memakai material yang sama untuk nilai yang sama */
export function mat(c, r = .6, m = 0, x = {}) {
  const k = c + r + m + JSON.stringify(x);
  if (!simpan.has(k)) simpan.set(k, new T.MeshPhysicalMaterial({ color: c, roughness: r, metalness: m, ...x }));
  return simpan.get(k);
}
export const EMAS = mat('#e2b45a', .28, 1), KROM = mat('#d9dcde', .18, 1), BAJA = mat('#b9bdc0', .34, 1), ALU = mat('#c6cacd', .42, 1), HITAM = mat('#17181a', .55), KARET = mat('#1b1c1e', .8);
export function mesh(g, m, x = 0, y = 0, z = 0) { const o = new T.Mesh(g, m); o.position.set(x, y, z); o.castShadow = o.receiveShadow = true; return o; }
/* balok dengan tepi membulat; titik acuan di pusat alas */
export const balok = (w, h, d, m, x = 0, y = 0, z = 0, r = .4) => mesh(r ? new RoundedBoxGeometry(w, h, d, 2, Math.min(r, w / 2.01, h / 2.01, d / 2.01)) : new T.BoxGeometry(w, h, d), m, x, y + h / 2, z);
export const tabung = (r, h, m, x = 0, y = 0, z = 0, r2 = r, n = 32) => mesh(new T.CylinderGeometry(r2, r, h, n), m, x, y + h / 2, z);
/* pelat datar dari garis luar (bidang xz) dengan lubang */
export function pelat(bentuk, t, m, x = 0, y = 0, z = 0, bevel = 0) {
  const g = new T.ExtrudeGeometry(bentuk, { depth: t - 2 * bevel, bevelEnabled: bevel > 0, bevelSize: bevel, bevelThickness: bevel, bevelSegments: 2, curveSegments: 24 });
  g.translate(0, 0, bevel); g.rotateX(-Math.PI / 2); return mesh(g, m, x, y, z);
}
export function persegi(w, d, r = 1, x0 = 0, y0 = 0) {
  const s = new T.Shape(), a = x0, b = y0, c = x0 + w, e = y0 + d;
  s.moveTo(a + r, b).lineTo(c - r, b).absarc(c - r, b + r, r, -Math.PI / 2, 0).lineTo(c, e - r).absarc(c - r, e - r, r, 0, Math.PI / 2).lineTo(a + r, e).absarc(a + r, e - r, r, Math.PI / 2, Math.PI).lineTo(a, b + r).absarc(a + r, b + r, r, Math.PI, Math.PI * 1.5);
  return s;
}
export const lubang = (s, x, y, r) => { const p = new T.Path(); p.absarc(x, y, r, 0, Math.PI * 2, true); s.holes.push(p); };
/* kabel: tabung lewat titik-titik [x,y,z] */
export function kabel(titik, r, m, n = 40) { return mesh(new T.TubeGeometry(new T.CatmullRomCurve3(titik.map(p => new T.Vector3(...p)), false, 'centripetal'), n, r, 10), m); }
/* tekstur kanvas: gambar(ctx) memakai satuan mm */
export function tekstur(w, h, skala, gambar) {
  const c = document.createElement('canvas'); c.width = Math.round(w * skala); c.height = Math.round(h * skala);
  const x = c.getContext('2d'); x.scale(skala, skala); gambar(x);
  const t = new T.CanvasTexture(c); t.colorSpace = T.SRGBColorSpace; t.anisotropy = 8; t.userData = { ctx: x, w, h }; return t;
}
/* label datar menghadap ke atas (sutera PCB, stiker) */
export function label(w, d, skala, gambar, x, y, z, m = {}) {
  const g = new T.PlaneGeometry(w, d); g.rotateX(-Math.PI / 2);
  const o = mesh(g, new T.MeshPhysicalMaterial({ map: tekstur(w, d, skala, gambar), transparent: true, roughness: .5, polygonOffset: true, polygonOffsetFactor: -2, ...m }), x, y, z); o.castShadow = false; return o;
}
/* Model CAD asli: ads (Adafruit ADS1115), wroom, usbm, usba, usbc, rj45, dc, sw6, sot, ph19, ph40, ph6.
 * Asli: z ke atas; di sini sudah diputar sehingga y ke atas: (x, y, z) CAD -> (x, z, -y). */
const LOGAM = { '#dbbc7e': EMAS, '#d2d1c7': BAJA, '#818181': BAJA, '#4c4c4c': BAJA, '#5f5f5f': BAJA, '#a0a0a0': BAJA, '#e4b40c': EMAS, '#c0c0c0': BAJA, '#cccccc': BAJA, '#b0a998': BAJA };
const geo = new Map();
export function cad(nama, ganti = {}) {
  const grup = new T.Group();
  MODEL[nama].forEach(([c, p, i], k) => {
    const kunci = nama + k;
    if (!geo.has(kunci)) {
      const b = s => Uint8Array.from(atob(s), z => z.charCodeAt(0)).buffer, P = new Int16Array(b(p)), F = new Float32Array(P.length), g = new T.BufferGeometry();
      for (let q = 0; q < P.length; q += 3) { F[q] = P[q] * .005; F[q + 1] = P[q + 2] * .005; F[q + 2] = -P[q + 1] * .005; }
      g.setAttribute('position', new T.BufferAttribute(F, 3)); g.setIndex(new T.BufferAttribute(new Uint16Array(b(i)), 1)); g.computeVertexNormals(); geo.set(kunci, g);
    }
    grup.add(mesh(geo.get(kunci), ganti[c] || LOGAM[c] || mat(c, .55)));
  });
  return grup;
}
