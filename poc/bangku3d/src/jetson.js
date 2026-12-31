/* Jetson Orin Nano Super Developer Kit, satuan mm. x 0..100 (kanan), z 0..79 (ke pengguna), y = 0 sisi bawah PCB papan induk.
 * Puncak pendingin y = 16,7 dan kaki y = -4,3, jadi tinggi total 21 mm.
 * userData: kipas (putar pada sumbu Y lokal), led (LED daya, material sendiri), titik (muka colokan untuk kabel). */
import * as T from 'three';
import { mergeGeometries } from 'three/addons/utils/BufferGeometryUtils.js';
import { mat, mesh, tabung, pelat, persegi, lubang, kabel, tekstur, cad, EMAS, KROM } from './alat.js';

const PCB = 1.57, ATAS = 16.7, KAKI = 4.3;
const BAJA = mat('#a4a8ab', .27, 1), HITAM = mat('#0b0c0d', .5);
const M = {
  papan: mat('#051a12', .5), tepi: mat('#3a4a35', .75), modul: mat('#04140e', .5),
  anod: mat('#0c0d0e', .4, .5), anodHalus: mat('#101113', .34, .5), plastik: mat('#090a0b', .6), kipas: mat('#0b0c0d', .4),
  krem: mat('#d8d3c4', .6), kapas: mat('#a98a63', .55), abu: mat('#3b3e41', .55), ic: mat('#0e0f10', .6), putih: mat('#d9d9d4', .55),
  biru: mat('#174c92', .55), timah: BAJA, merah: mat('#8c1713', .55), kuning: mat('#b08312', .55), biruKabel: mat('#1b3a6e', .55), hitamKabel: mat('#0b0c0d', .55),
};
/* balok dengan tepi serong 45 derajat (44 segitiga), titik acuan di pusat alas; r = 0 berarti balok biasa */
function balok(w, h, d, m, x = 0, y = 0, z = 0, r = .3) {
  if (!r) {
    const g = new T.BoxGeometry(w, h, d); if (y >= 0) g.setIndex([...g.index.array].filter((_, i) => i < 18 || i > 23));   // alas tak terlihat dibuang
    return mesh(g, m, x, y + h / 2, z);
  }
  const H = [w / 2, h / 2, d / 2], c = Math.min(r, H[0] * .8, H[1] * .8, H[2] * .8), P = [], N = [];
  const isi = v => {   // v: titik cembung searah keliling
    const n = new T.Vector3(...v[1]).sub(new T.Vector3(...v[0])).cross(new T.Vector3(...v[2]).sub(new T.Vector3(...v[0]))).normalize(), q = v.reduce((a, b) => a.add(new T.Vector3(...b)), new T.Vector3());
    if (n.dot(q) < 0) { v.reverse(); n.negate(); }
    for (let i = 2; i < v.length; i++) for (const k of [0, i - 1, i]) { P.push(...v[k]); N.push(n.x, n.y, n.z); }
  };
  const ttk = (s, a) => s.map((q, i) => q * (H[i] - (i === a ? 0 : c)));    // titik pada muka sumbu a
  for (let a = 0; a < 3; a++) {
    const b = (a + 1) % 3, e = (a + 2) % 3, S = (i, j, k) => { const v = []; v[a] = i; v[b] = j; v[e] = k; return v; };
    for (const i of [-1, 1]) {
      isi([S(i, -1, -1), S(i, 1, -1), S(i, 1, 1), S(i, -1, 1)].map(q => ttk(q, a)));
      for (const j of [-1, 1]) isi([ttk(S(i, j, -1), a), ttk(S(i, j, 1), a), ttk(S(i, j, 1), b), ttk(S(i, j, -1), b)]);
    }
  }
  for (const i of [-1, 1]) for (const j of [-1, 1]) for (const k of [-1, 1]) isi([0, 1, 2].map(a => ttk([i, j, k], a)));
  const g = new T.BufferGeometry(); g.setAttribute('position', new T.Float32BufferAttribute(P, 3)); g.setAttribute('normal', new T.Float32BufferAttribute(N, 3));
  return mesh(g, m, x, y + h / 2, z);
}
/* bilangan acak tetap agar gambar selalu sama */
let benih = 4711;
const acak = () => (benih = (benih * 16807) % 2147483647) / 2147483647;

/* muka atas PCB bertekstur, lubang ikut terpotong */
function muka(bentuk, w, d, skala, gambar, y, kasar = .42) {
  const g = new T.ShapeGeometry(bentuk, 16), p = g.attributes.position, u = g.attributes.uv;
  for (let i = 0; i < p.count; i++) u.setXY(i, p.getX(i) / w, p.getY(i) / d);
  g.rotateX(-Math.PI / 2);
  const o = mesh(g, new T.MeshPhysicalMaterial({ map: tekstur(w, d, skala, gambar), roughness: kasar, clearcoat: .12, clearcoatRoughness: .35 }), 0, y, d);
  o.castShadow = false; return o;
}
/* jalur tembaga di bawah topeng solder: berkas garis dengan belokan 45 derajat, ditambah via */
function jalur(x, w, d, n, warna) {
  x.lineCap = 'round'; x.strokeStyle = warna;
  for (let i = 0; i < n; i++) {
    let a = acak() * w, b = acak() * d; const jml = 1 + Math.floor(acak() * 6), l1 = 4 + acak() * 16, l2 = 2 + acak() * 5, l3 = 3 + acak() * 14, h = acak() < .5, s = acak() < .5 ? 1 : -1;
    x.lineWidth = .13 + (acak() < .12 ? .35 : 0);
    for (let k = 0; k < jml; k++) {
      const o = k * .36; x.beginPath();
      x.moveTo(h ? a : a + o, h ? b + o : b);
      x.lineTo(h ? a + l1 : a + o, h ? b + o : b + l1);
      x.lineTo(h ? a + l1 + l2 : a + o + s * l2, h ? b + o + s * l2 : b + l1 + l2);
      x.lineTo(h ? a + l1 + l2 + l3 : a + o + s * l2, h ? b + o + s * l2 : b + l1 + l2 + l3); x.stroke();
    }
  }
  for (let i = 0; i < n * 5; i++) { const a = acak() * w, b = acak() * d; x.fillStyle = '#39452f'; x.beginPath(); x.arc(a, b, .22, 0, 7); x.fill(); x.fillStyle = '#0a120f'; x.beginPath(); x.arc(a, b, .1, 0, 7); x.fill(); }
}
const tulis = (x, s, a, b, t = 1.5, put = 0, rata = 'center') => { x.save(); x.translate(a, b); x.rotate(put); x.font = `600 ${t}px Arial, sans-serif`; x.textAlign = rata; x.textBaseline = 'middle'; x.fillStyle = '#d4d8d2'; x.fillText(s, 0, 0); x.restore(); };
const bingkai = (x, a, b, w, d) => { x.strokeStyle = '#c3c8c1'; x.lineWidth = .16; x.strokeRect(a, b, w, d); };

/* gabungkan geometri statis: warna jadi warna titik, satu mesh per kekasaran dan kelogaman */
function gabung(akar) {
  akar.updateMatrixWorld(true);
  const inv = akar.matrixWorld.clone().invert(), wadah = new Map(), hasil = new T.Group();
  const jalan = o => {
    if (o.isMesh) {
      const m = o.material, kunci = m.map ? m.uuid : [m.roughness.toFixed(2), m.metalness.toFixed(2)].join();
      let g = o.geometry.clone(); g.applyMatrix4(new T.Matrix4().multiplyMatrices(inv, o.matrixWorld));
      if (!g.index) g.setIndex([...Array(g.attributes.position.count).keys()]);
      for (const a of Object.keys(g.attributes)) if (!['position', 'normal', ...(m.map ? ['uv'] : [])].includes(a)) g.deleteAttribute(a);
      if (!m.map) { const n = g.attributes.position.count, w = new Float32Array(n * 3); for (let i = 0; i < n; i++) m.color.toArray(w, i * 3); g.setAttribute('color', new T.BufferAttribute(w, 3)); }
      if (!wadah.has(kunci)) wadah.set(kunci, { m: m.map ? m : mat('#ffffff', m.roughness, m.metalness, { vertexColors: true }), g: [], bayang: false });
      const e = wadah.get(kunci); e.g.push(g); e.bayang ||= o.castShadow;
    }
    [...o.children].forEach(jalan);
  };
  [...akar.children].forEach(jalan);
  for (const { m, g, bayang } of wadah.values()) { const o = mesh(mergeGeometries(g), m); o.castShadow = bayang; hasil.add(o); }
  return hasil;
}

/* sirip: penampang bertepi miring, ditarik sepanjang z */
function sirip(x, y0, y1, z0, z1, t) {
  const c = .22, s = new T.Shape(); s.moveTo(-t / 2 - .1, 0).lineTo(t / 2 + .1, 0).lineTo(t / 2, y1 - y0 - c).lineTo(t / 2 - c, y1 - y0).lineTo(-t / 2 + c, y1 - y0).lineTo(-t / 2, y1 - y0 - c);
  return mesh(new T.ExtrudeGeometry(s, { depth: z1 - z0, bevelEnabled: false }), M.anod, x, y0, z0);
}
/* cincin padat dengan profil [r, y] */
const putar = (p, m, x, y, z, n = 48) => mesh(new T.LatheGeometry(p.map(q => new T.Vector2(...q)), n), m, x, y, z);

function baling(n, r0, r1, tinggi) {
  const g = [];
  for (let k = 0; k < n; k++) {
    const b = new T.BoxGeometry(1, 1, 1, 6, 1, 5), p = b.attributes.position;
    for (let i = 0; i < p.count; i++) {
      const u = p.getX(i) + .5, v = p.getZ(i) + .5, r = r0 + (r1 - r0) * u, buka = .62 - .1 * u;
      const a = k * Math.PI * 2 / n + .5 * u * u + (v - .5) * buka, lengkung = Math.sin(v * Math.PI) * .45;
      p.setXYZ(i, r * Math.cos(a), (v - .5) * -tinggi * (1 - .15 * u) + lengkung + p.getY(i) * .42, r * Math.sin(a));
    }
    b.deleteAttribute('uv'); b.computeVertexNormals(); g.push(b);
  }
  return mergeGeometries(g);
}

/* komponen SMD kecil */
function chip(G, x, z, l, w, h, warna, y = PCB, tegak = false) {
  const a = tegak ? w : l, b = tegak ? l : w, u = l * .27;
  G.add(balok(a, h * .97, b, M.timah, x, y, z, 0), balok(tegak ? a * 1.03 : a - 2 * u, h, tegak ? b - 2 * u : b * 1.03, warna, x, y, z, 0));
}
function ic(G, x, z, w, d, h, kaki = 0, y = PCB) {
  G.add(balok(w, h - .1, d, M.ic, x, y + .1, z, .15));
  for (let i = 0; i < kaki; i++) { const q = (i - (kaki - 1) / 2) * (w * .86 / kaki); G.add(balok(w * .4 / kaki, .25, d + 1.4, M.timah, x + q, y, z, 0)); }
}
function induktor(G, x, z, s, h) { G.add(balok(s + .5, .5, s * .55, M.timah, x, PCB, z, 0), balok(s, h, s, M.abu, x, PCB + .1, z, .5)); }

/* USB-A ganda bertumpuk: satu cangkang logam dengan dua mulut */
function usbGanda(G, x) {
  const w = 13.6, h = 15, d = 17.4, z1 = 78.95, s = persegi(w, h, .5, -w / 2, 0);
  for (const y of [1.15, 8.65]) { const p = persegi(12.3, 5.2, .3, -6.15, y); s.holes.push(new T.Path(p.getPoints(4).reverse())); }
  const g = new T.ExtrudeGeometry(s, { depth: 11, bevelEnabled: true, bevelSize: .12, bevelThickness: .15, bevelSegments: 1, curveSegments: 4 });
  G.add(mesh(g, BAJA, x, PCB + .1, z1 - 11.15));
  G.add(balok(w, h, d - 11, BAJA, x, PCB + .1, z1 - 11 - (d - 11) / 2, .3), balok(12.6, 13.4, .3, M.plastik, x, PCB + .8, z1 - 10.8, 0));
  for (const y of [1.15, 8.65]) {
    G.add(balok(11.1, 1.7, 9, M.biru, x, PCB + y + 3.1, z1 - 6, .2));
    for (let i = 0; i < 4; i++) G.add(balok(1, .12, 6.6, EMAS, x - 3.5 + i * 2.33, PCB + y + 3, z1 - 5, 0));
    for (const q of [-3.4, 3.4]) { G.add(balok(1.9, .25, 5, KROM, x + q, PCB + y + .28, z1 - 4, .1)); }   // pegas penahan
  }
  for (const q of [-1, 1]) for (const y of [3.4, 10.9]) G.add(balok(.16, 2, 4.6, KROM, x + q * (w / 2 + .1), PCB + y - .6, z1 - 5, .05));
  G.add(balok(w + 1, .7, .35, BAJA, x, PCB + h - .5, z1 - .35, .1));
}
/* DisplayPort ukuran penuh: mulut dengan satu sudut miring */
function displayPort(G, x) {
  const w = 16.9, h = 6.9, m = new T.Path(), s = persegi(w, h, .5, -w / 2, 0), a = 8.05, y0 = 1.05, y1 = 5.85;
  m.moveTo(-a, y0 + 1.9).lineTo(-a, y1).lineTo(a, y1).lineTo(a, y0).lineTo(-a + 1.9, y0).closePath(); s.holes.push(m);
  G.add(mesh(new T.ExtrudeGeometry(s, { depth: 10, bevelEnabled: true, bevelSize: .1, bevelThickness: .15, bevelSegments: 1, curveSegments: 4 }), BAJA, x, PCB + .1, 68.8));
  G.add(balok(w, h, 7.5, BAJA, x, PCB + .1, 65.1, .3), balok(16.2, 5, .3, M.plastik, x, PCB + 1, 69.1, 0), balok(12.6, 1.6, 8, M.plastik, x + .4, PCB + 2.75, 73.5, .2));
  for (let i = 0; i < 10; i++) for (const y of [2.68, 4.3]) G.add(balok(.5, .1, 6.4, EMAS, x + .4 + (i - 4.5) * 1.16, PCB + y, 74, 0));
  for (const q of [-4.6, 4.6]) G.add(balok(2, .2, 5, KROM, x + q, PCB + h + .08, 74.5, .08));
}
/* konektor kamera FPC 22 pin 0,5 mm, mulut ke arah +x */
function kamera(G, z) {
  const x = 93.2;
  G.add(balok(4.2, 2.1, 15.4, M.krem, x - .5, PCB, z, .2), balok(1.7, 1.5, 14.2, M.plastik, x + 2.2, PCB + .95, z, .25), balok(1.3, .7, 17, M.plastik, x + 2.2, PCB + 1.2, z, .2));
  for (const q of [-1, 1]) G.add(balok(2.6, 1.5, 1.2, M.timah, x, PCB, z + q * 8.1, .1));
  for (let i = 0; i < 22; i++) G.add(balok(1.1, .22, .22, EMAS, x - 3, PCB, z + (i - 10.5) * .5 * 1.25, 0));
}

export function buatJetson() {
  benih = 4711; const grup = new T.Group(), G = new T.Group(); grup.name = 'jetson';
  const LUB = [[3.5, 3.5], [96.5, 3.5], [3.5, 75.5], [96.5, 75.5]];

  /* ---------- papan induk ---------- */
  const garis = () => { const s = persegi(99.76, 78.76, 2.1, .12, .12); LUB.forEach(([a, b]) => lubang(s, a, 79 - b, 1.6)); return s; };
  G.add(pelat(garis(), PCB, M.papan, 0, 0, 79, .12));
  G.add(muka(garis(), 100, 79, 20, x => {
    x.fillStyle = '#041a11'; x.fillRect(0, 0, 100, 79); jalur(x, 100, 79, 210, '#0a2c1e');
    x.fillStyle = '#072317'; [[10, 57, 24, 5], [84, 44, 14, 14], [0, 60, 7, 12]].forEach(q => x.fillRect(...q));
    /* bantalan SMD kosong dan garis komponen */
    for (let i = 0; i < 90; i++) { const a = acak() * 98, b = acak() * 77; x.fillStyle = '#a9ada8'; x.fillRect(a, b, .4, .5); x.fillRect(a + .75, b, .4, .5); }
    bingkai(x, 3.7, 7.2, 5.6, 51.4); x.fillStyle = '#d4d8d2'; x.beginPath(); x.moveTo(2.4, 8.2); x.lineTo(3.4, 8.8); x.lineTo(2.4, 9.4); x.fill();
    tulis(x, 'J12', 11.6, 10, 1.6, -Math.PI / 2); tulis(x, '1', 2.7, 11, 1.3); tulis(x, '2', 10.3, 7.4, 1.1); tulis(x, '39', 2.4, 57.2, 1.1); tulis(x, '40', 10.6, 57.6, 1.1);
    tulis(x, 'GPIO', 11.6, 32, 1.6, -Math.PI / 2);
    tulis(x, 'JETSON ORIN NANO', 66, 2, 1.8); tulis(x, 'DEVELOPER KIT', 66, 4, 1.2); tulis(x, 'J14', 17, 4, 1.4);
    ['DC IN', 'DP', 'USB', 'USB', 'LAN', 'USB-C'].forEach((s, i) => tulis(x, s, [12.6, 26.9, 43.3, 58.1, 74.4, 88.4][i], [62.9, 60.2, 60.2, 60.2, 60.2, 67.9][i], 1.35));
    tulis(x, 'CAM0', 87.6, 20, 1.3, -Math.PI / 2); tulis(x, 'J20', 93.3, 9.6, 1.2); tulis(x, 'CAM1', 87.6, 40, 1.3, -Math.PI / 2); tulis(x, 'J21', 93.3, 30.2, 1.2);
    tulis(x, 'J13 FAN', 94.4, 58.2, 1.1); tulis(x, 'PWR', 95.4, 70, 1.15); tulis(x, 'J17', 88, 4.2, 1.1);
    for (let i = 0; i < 4; i++) { x.fillStyle = '#c9a24e'; x.beginPath(); x.arc(82 + i * 2.54 - 1, 6.6, .85, 0, 7); x.fill(); x.fillStyle = '#080c0a'; x.beginPath(); x.arc(82 + i * 2.54 - 1, 6.6, .5, 0, 7); x.fill(); }
    bingkai(x, 79.6, 5.3, 10.4, 2.6);
    x.fillStyle = '#d6d6d0'; x.fillRect(1.2, 64, 5.2, 5.2); x.fillStyle = '#111'; for (let i = 0; i < 14; i++) for (let k = 0; k < 14; k++) if (!i || k === 13 || acak() < .45) x.fillRect(1.55 + i * .32, 64.35 + k * .32, .32, .32);
  }, PCB + .012));
  LUB.forEach(([a, b]) => {
    G.add(putar([[1.6, 0], [3, 0], [3, .05], [1.6, .05], [1.6, 0]], EMAS, a, PCB, b, 32));
    G.add(putar([[0, 0], [2.7, 0], [2.95, .3], [2.95, KAKI - .1], [0, KAKI - .1]], M.plastik, a, -KAKI, b, 24));           // kaki
    G.add(putar([[0, .5], [.75, .5], [.95, 1.25], [1.7, 1.2], [2.5, .55], [2.55, .06], [0, .06]].reverse(), KROM, a, PCB, b, 24)); // kepala sekrup
  });

  /* ---------- header GPIO 2 x 20 ---------- */
  const h40 = cad('ph40', { '#262525': HITAM }); h40.position.set(5.23, PCB, 8.77); G.add(h40);
  h40.children.forEach(o => { o.geometry = o.geometry.clone(); const p = o.geometry.attributes.position; for (let i = 0; i < p.count; i++) if (p.getY(i) < -1) p.setY(i, -2.6); });

  /* ---------- colokan pada sisi z = 79 ---------- */
  const X = { dc: 12.6, dp: 26.9, usb1: 43.3, usb2: 58.1, lan: 74.4, usbc: 88.4 };
  const dc = cad('dc', { '#262525': HITAM }); G.add(dc); dc.rotation.y = Math.PI / 2; dc.position.set(X.dc, PCB, 65.2);
  const rj = cad('rj45', { '#262525': HITAM, '#d2d1c7': BAJA }); rj.scale.set(.96, .955, 1); rj.rotation.y = Math.PI; rj.position.set(X.lan + 3.4, PCB, 70.7); G.add(rj);
  const uc = cad('usbc', { '#262525': HITAM, '#4c4c4c': BAJA }); uc.position.set(X.usbc - 2.97, PCB, 70.9); G.add(uc);
  displayPort(G, X.dp); usbGanda(G, X.usb1); usbGanda(G, X.usb2);

  /* ---------- soket SO-DIMM 260 pin dan modul ---------- */
  const MX = 15.2, MZ = 8.6, MW = 69.6, MD = 45, MY = 5.7, cx = MX + MW / 2;
  G.add(balok(73.5, 3.4, 6.4, M.plastik, cx, PCB, 55, .3), balok(73.5, 1.5, 3.2, M.plastik, cx, MY + 1.15, 56.6, .3), balok(73.5, 2.1, 1.4, M.plastik, cx, PCB + 3.2, 57.5, .2));
  for (let i = 0; i < 88; i++) if (i < 30 || i > 33) G.add(balok(.34, .22, 1.2, EMAS, MX + 1 + i * .775, PCB, 58.6, 0));
  for (const q of [-1, 1]) G.add(balok(1.1, 4.6, 5.4, M.plastik, cx + q * 37.2, PCB, 51.5, .3), balok(.4, 3.8, 6.5, KROM, cx + q * 36.1, PCB + 1.6, 50.6, .12), balok(1.7, .4, 2.2, KROM, cx + q * 35.4, MY + 1.25, 48.6, .12));
  const LM = [[3, 4], [MW - 3, 4]];
  const gm = () => { const s = persegi(MW, MD, .8); LM.forEach(([a, b]) => lubang(s, a, MD - b, 1.3)); return s; };
  G.add(pelat(gm(), 1.15, M.modul, MX, MY, MZ + MD, .08));
  const mm = muka(gm(), MW, MD, 16, x => {
    x.fillStyle = '#04150e'; x.fillRect(0, 0, MW, MD); jalur(x, MW, MD, 90, '#09281b');
    x.fillStyle = '#caa14c'; for (let i = 0; i < 130; i++) if (i < 60 || i > 65) x.fillRect(1 + i * .52, MD - 2.6, .34, 2.6);
    tulis(x, 'ORIN NANO 8GB', 12, 41.7, .9); tulis(x, 'P3767', 60, 41.7, .9);
  }, MY + 1.162); mm.position.x = MX; mm.position.z = MZ + MD; G.add(mm);
  LM.forEach(([a, b]) => G.add(tabung(2.2, MY - PCB, KROM, MX + a, PCB, MZ + b, 2.2, 6), tabung(2.3, 1.2, KROM, MX + a, MY + 1.15, MZ + b, 2.1, 20)));
  for (let i = 0; i < 26; i++) chip(G, MX + 4 + i * 2.45, MZ + 39.4 + (i % 3) * .4, 1, .5, .5, i % 4 ? M.kapas : M.ic, MY + 1.15, i % 2 > 0);
  /* microSD di bawah modul, mulut ke belakang */
  G.add(balok(14, 1.5, 14.5, BAJA, cx + 10, MY - 1.5, MZ + 7.6, .15), balok(10.9, .75, 4, M.ic, cx + 10, MY - 1.15, MZ - .4, .15));

  /* ---------- pendingin aluminium anodis hitam ---------- */
  const HX = MX + .9, HW = MW - 1.8, HZ = MZ + 1, HD = 37.6, HY = 8.1, FX = cx, FZ = HZ + HD / 2, RC = 18.3;
  G.add(balok(26, 1.4, 24, M.abu, cx, MY + 1.1, FZ, .2));                      // die dan pelat termal
  const alas = persegi(HW, HD, 1.2), SK = [[3.4, 3.4], [HW - 3.4, 3.4], [3.4, HD - 3.4], [HW - 3.4, HD - 3.4]];
  G.add(pelat(alas, 1.9, M.anodHalus, HX, HY, HZ + HD, .25));
  const y0 = HY + 1.8, N = 31, pt = (HW - 2) / (N - 1);
  for (let i = 0; i < N; i++) {
    const x = HX + 1 + i * pt, dx = Math.abs(x - FX), pojok = i < 3 || i > N - 4, a = HZ + (pojok ? 6.8 : .5), b = HZ + HD - (pojok ? 6.8 : .5);
    if (dx < RC + .4) {
      const q = Math.sqrt((RC + .4) ** 2 - dx * dx); if (FZ - q - a > .6) G.add(sirip(x, y0, ATAS - .1, a, FZ - q, .85));
      if (b - FZ - q > .6 && !(x > FX + 9 && x < FX + 14.6)) G.add(sirip(x, y0, ATAS - .1, FZ + q, b, .85));
    } else G.add(sirip(x, y0, ATAS - .1, a, b, .85));
  }
  SK.forEach(([a, b]) => {   // sekrup pegas
    const x = HX + a, z = HZ + b, t = []; for (let i = 0; i <= 32; i++) t.push(new T.Vector3(1.75 * Math.cos(i * .785), i * .094, 1.75 * Math.sin(i * .785)));
    G.add(mesh(new T.TubeGeometry(new T.CatmullRomCurve3(t), 46, .24, 4), KROM, x, y0 + .2, z), tabung(1.1, 3.6, KROM, x, y0, z, 1.1, 12));
    G.add(putar([[0, .5], [1, .5], [1, 1.1], [2.1, 1.05], [2.4, .7], [2.4, 0], [0, 0]].reverse(), KROM, x, y0 + 3.3, z, 20));
  });

  /* ---------- kipas: rangka diam ---------- */
  G.add(putar([[16.95, 0], [18.1, 0], [18.1, 6.6], [17.9, 6.85], [17.35, 6.85], [16.95, 6.3], [16.95, 0]].reverse(), M.kipas, FX, y0, FZ, 48));
  G.add(tabung(17, .5, M.kipas, FX, y0, FZ, 17, 32));
  for (const s of [.62, .62 + Math.PI * 2 / 3, .62 + Math.PI * 4 / 3]) {
    const x = FX + Math.cos(s) * 19.6, z = FZ + Math.sin(s) * 19.6;
    G.add(tabung(2.3, 1.1, M.kipas, x, ATAS - 1.5, z, 2.2, 20), tabung(1.45, .5, KROM, x, ATAS - .5, z, 1.2, 16), balok(1.7, .1, .35, M.ic, x, ATAS - .08, z, 0), balok(.35, .1, 1.7, M.ic, x, ATAS - .08, z, 0));
  }
  /* rotor: berputar pada sumbu Y lokal */
  const kipas = new T.Group(); kipas.name = 'kipas'; kipas.position.set(FX, y0 + 3.4, FZ);
  const hub = new T.LatheGeometry([[8.4, -2.5], [8.4, 2.5], [8.15, 2.95], [7.6, 3.1], [0, 3.1]].map(q => new T.Vector2(...q)), 40); hub.deleteAttribute('uv');
  const bg = baling(11, 8.1, 16.6, 4.4); kipas.add(mesh(mergeGeometries([hub, bg]), M.kipas));
  const st = new T.CircleGeometry(6.6, 40); st.rotateX(-Math.PI / 2);
  const stiker = mesh(st, new T.MeshPhysicalMaterial({ roughness: .38, clearcoat: .4, map: tekstur(13.2, 13.2, 36, x => {
    x.fillStyle = '#c9ccca'; x.fillRect(0, 0, 13.2, 13.2); x.strokeStyle = '#333'; x.lineWidth = .18; x.beginPath(); x.arc(6.6, 6.6, 6.05, 0, 7); x.stroke();
    x.fillStyle = '#1c1d1f'; x.fillRect(1.6, 4.9, 10, .16); x.textAlign = 'center';
    x.font = '700 1.7px Arial'; x.fillText('DC FAN', 6.6, 4.1); x.font = '600 1.35px Arial'; x.fillText('DC 5V  PWM', 6.6, 6.9); x.font = '500 1.05px Arial'; x.fillText('4-WIRE', 6.6, 8.5);
    x.beginPath(); x.arc(6.6, 10.3, .75, -.4, 4.6); x.stroke();
  }) }), 0, 3.12, 0); stiker.castShadow = false; kipas.add(stiker);

  /* kabel kipas 4 inti lewat celah sirip ke J13 */
  const JX = 93, JZ = 53.4;
  [M.hitamKabel, M.merah, M.kuning, M.biruKabel].forEach((m, i) => {
    const o = (i - 1.5) * .95;
    G.add(kabel([[FX + 11.8 + o, y0 + 4.4, FZ + 12.6], [FX + 11.8 + o, y0 + 4.7, FZ + 16], [FX + 12 + o, y0 + 3.6 + i * .15, HZ + HD - 1], [FX + 15.5 + o, MY + 4.6 + i * .3, HZ + HD + 3.6 - o * .6], [FX + 26, MY + 4 + i * .2, HZ + HD + 4.6 - o], [82, MY + 4.3 + i * .12, 52.4 + o], [87, MY + 2.6, 53 + o], [89.6, PCB + 2.6, JZ + o * 1.2], [JX - 1.8, PCB + 1.8, JZ + o * 1.3]], .42, m, 24));
  });
  G.add(balok(3.4, 3, 6.6, M.krem, JX + .3, PCB, JZ, .2), balok(2.6, 2.3, 5.4, M.krem, JX - 1.6, PCB + .7, JZ, .2), balok(.5, .5, 5, M.timah, JX + 2.2, PCB, JZ, 0));

  /* ---------- konektor kamera, header tombol, LED ---------- */
  kamera(G, 20); kamera(G, 40.6);
  G.add(balok(30.5, 2.5, 2.5, M.plastik, 34, PCB, 4.6, .25));
  for (let i = 0; i < 12; i++) { const x = 34 + (i - 5.5) * 2.54; G.add(balok(.62, .62, 4.4, EMAS, x, PCB + .95, 2.4, .12), balok(.62, .62, 1.7, EMAS, x, PCB + .95, 6.4, .12), balok(.62, 1.4, .62, EMAS, x, PCB, 7, .12)); }
  G.add(balok(1.9, .35, 1.3, M.krem, 95.4, PCB, 67.6, .08), balok(.4, .5, 1.32, M.timah, 94.6, PCB, 67.6, 0), balok(.4, .5, 1.32, M.timah, 96.2, PCB, 67.6, 0));
  const led = balok(1.1, .55, 1.1, new T.MeshStandardMaterial({ color: '#0c6b2a', emissive: '#08e03c', emissiveIntensity: 1.5, roughness: .35 }), 95.4, PCB + .3, 67.6, .2); led.name = 'led'; led.castShadow = false;

  /* ---------- komponen daya, IC, dan SMD ---------- */
  induktor(G, 88.6, 57.8, 4.6, 2.8); induktor(G, 88.4, 63.6, 4.2, 2.6);
  for (const [x, z] of [[4, 62], [5.6, 71.6]]) G.add(balok(3.5, .5, 2.6, M.timah, x, PCB, z, 0), balok(3.2, 1.9, 2.7, M.kuning, x, PCB + .1, z, .2), balok(.5, 1.92, 2.72, M.plastik, x - 1, PCB + .1, z, 0));
  ic(G, 95, 61.6, 4, 4, .9); ic(G, 88.6, 9.9, 3, 3, .8); ic(G, 12.8, 20, 2.2, 3, .9); ic(G, 12.8, 44, 2.2, 4.2, .9); ic(G, 75.6, 5.4, 3.6, 3, 1.3, 6); ic(G, 54, 6, 3, 3, .85);
  ic(G, 20.5, 60.6, 5.4, 2.4, .9); ic(G, 34.6, 60.6, 2.6, 2.2, .9);
  const wil = [[12.9, 12, 1.3, 44, 24], [57, 5.8, 15, 1.8, 12], [85.2, 12, 1.4, 38, 22], [90.5, 57.4, 8, 3, 8], [90.4, 63.6, 3.4, 5, 6], [10, 59.2, 72, 1.4, 34], [87, 3, 7, 5, 6], [91, 10.6, 7, 1, 5], [91, 30.2, 7, 1.4, 6], [1.4, 59.6, 5, 1.4, 4]], isi = [];
  for (const [a, b, w, d, n] of wil) for (let i = 0; i < n; i++) {
    for (let c = 0; c < 12; c++) {
      const x = a + acak() * w, z = b + acak() * d; if (isi.some(q => Math.hypot(q[0] - x, q[1] - z) < 1.35)) continue;
      if ([[12.8, 20, 3], [12.8, 44, 3.4], [75.6, 5.4, 3.6], [54, 6, 2.8], [20.5, 60.6, 3.6], [34.6, 60.6, 2.4], [95, 61.6, 3], [88.6, 57.8, 3.6], [88.4, 63.6, 3.4], [88.6, 9.9, 2.6], [81, 6.6, 1.6], [83.5, 6.6, 1.6], [86, 6.6, 1.6], [88.6, 6.6, 1.6], ...[12.6, 26.9, 43.3, 58.1, 74.4].map(q => [q, 60.2, 2.6]), [88.4, 67.9, 3], [93, 58.2, 1.9], [96, 58.2, 1.9], [93.3, 30.2, 1.8], [93.3, 9.6, 1.6], [87.6, 19, 1.4], [87.6, 21, 1.4], [87.6, 39, 1.4], [87.6, 41, 1.4], [82, 4, 2.4]].some(q => Math.hypot(q[0] - x, q[1] - z) < q[2])) continue;
      isi.push([x, z]); const k = acak(), besar = acak() < .2; chip(G, x, z, besar ? 1.6 : 1, besar ? .8 : .5, besar ? .8 : k < .6 ? .5 : .35, k < .6 ? M.kapas : M.ic, PCB, acak() < .5); break;
    }
  }

  /* ---------- sisi bawah: M.2 Key-M 2280, Key-M 2230, Key-E dengan modul nirkabel ---------- */
  const m2 = (x, z, arah) => { G.add(balok(21.9, 3.6, 5.2, M.plastik, x, -3.6, z, .25)); for (let i = 0; i < 15; i++) G.add(balok(.5, .2, 1, EMAS, x - 9.1 + i * 1.3, -.2, z - arah * 3, 0)); };
  m2(20, 8, 1); m2(50, 8, 1); m2(79, 8, 1);
  for (const [x, z] of [[50, 40], [79, 40], [20, 72]]) G.add(tabung(2.3, 2.2, EMAS, x, -2.2, z, 2.3, 16), tabung(1.6, .7, KROM, x, -3.3, z, 1.8, 16));
  G.add(balok(22, .8, 29.5, M.modul, 79, -2.9, 25, .1), balok(17, 1.1, 19, BAJA, 79, -4, 24, .25), balok(3, .5, 3, M.ic, 71, -3.3, 37, .1));
  for (let i = 0; i < 24; i++) chip(G, 34 + acak() * 28, 46 + acak() * 12, 1, .5, .5, M.kapas, -.5, i % 2 > 0);

  const statis = gabung(G); grup.add(...statis.children, kipas, led);
  Object.assign(grup.userData, { kipas, led, titik: { dc: [X.dc, PCB + 6.5, 79], dp: [X.dp, PCB + 3.5, 79], usb: [[X.usb1, 5.4, 79], [X.usb1, 12.9, 79], [X.usb2, 5.4, 79], [X.usb2, 12.9, 79]], lan: [X.lan, 8.5, 79], usbc: [X.usbc, 3.3, 79], pin1: [5.23, PCB + 8.54, 8.77], jarakPin: 2.54 } });
  return grup;
}
