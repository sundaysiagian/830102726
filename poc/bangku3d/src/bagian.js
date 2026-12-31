/* Bagian-bagian bangku: papan elektronik, alat ukur, ponsel, sakelar, probe, dan konektor.
 * Satuan mm, x kanan, y atas, z ke arah pengguna. Geometri diam digabung per material; bagian yang bergerak
 * atau menyala diberi userData.pisah supaya tetap menjadi mesh sendiri. */
import * as T from 'three';
import { mergeGeometries } from 'three/addons/utils/BufferGeometryUtils.js';
import { RoundedBoxGeometry } from 'three/addons/geometries/RoundedBoxGeometry.js';
import { mat, mesh, tabung, persegi, tekstur, label, cad, EMAS, KROM, BAJA } from './alat.js';

const PI = Math.PI, HP = PI / 2;
/* hitam yang tetap pekat di bawah tone mapping AgX */
const HITAM = mat('#050506', .5, 0, { specularIntensity: .7 }), KARET = mat('#070708', .85, 0, { specularIntensity: .5 });
/* ---------- alat bantu ---------- */
const grup = (...o) => { const g = new T.Group(); if (o.length) g.add(...o); return g; };
const taruh = (o, x = 0, y = 0, z = 0, rx = 0, ry = 0, rz = 0) => { o.position.set(x, y, z); o.rotation.set(rx, ry, rz); return o; };
const pisah = o => { o.userData.pisah = true; return o; };
const V = (x, y, z) => new T.Vector3(x, y, z);
const kotak = (w, h, d, m, x, y, z) => balok(w, h, d, m, x, y, z, 0);
/* balok dan pelat hemat segitiga: tepi satu ruas, sudut 6 ruas, lubang bundar tetap halus */
const balok = (w, h, d, m, x = 0, y = 0, z = 0, r = .4) => mesh(r ? new RoundedBoxGeometry(w, h, d, 1, Math.min(r, w / 2.01, h / 2.01, d / 2.01)) : new T.BoxGeometry(w, h, d), m, x, y + h / 2, z);
const lubang = (s, x, y, r, n = 24) => s.holes.push(new T.Path([...Array(n + 1).keys()].map(i => new T.Vector2(x + r * Math.cos(i / n * 2 * PI), y - r * Math.sin(i / n * 2 * PI)))));
function pelat(bentuk, t, m, x = 0, y = 0, z = 0, bevel = 0, ruas = 6) {
  const g = new T.ExtrudeGeometry(bentuk, { depth: t - 2 * bevel, bevelEnabled: bevel > 0, bevelSize: bevel, bevelThickness: bevel, bevelSegments: bevel > .5 ? 2 : 1, curveSegments: ruas });
  g.translate(0, 0, bevel); g.rotateX(-HP); return mesh(g, m, x, y, z);
}
/* benda putar terhadap sumbu y dari daftar [r, y] */
const putar = (p, m, n = 32) => mesh(new T.LatheGeometry(p.map(a => new T.Vector2(...a)), n), m);
/* gabungkan semua mesh diam menjadi satu mesh per material */
export function gabung(akar) {
  akar.updateMatrixWorld(true);
  const kel = new Map(), lepas = [], jalan = o => {
    if (o.userData.pisah) return lepas.push(o);
    if (o.isMesh) {
      const g = o.geometry.clone(), n = g.attributes.position.count;
      for (const a of Object.keys(g.attributes)) if (!['position', 'normal', 'uv'].includes(a)) g.deleteAttribute(a);
      if (!g.attributes.uv) g.setAttribute('uv', new T.BufferAttribute(new Float32Array(n * 2), 2));
      if (!g.index) g.setIndex([...Array(n).keys()]);
      g.morphAttributes = {}; g.clearGroups(); g.applyMatrix4(o.matrixWorld);
      const k = o.material.uuid + o.castShadow; if (!kel.has(k)) kel.set(k, [o.material, o.castShadow, []]); kel.get(k)[2].push(g);
    }
    o.children.forEach(jalan);
  };
  jalan(akar);
  const hasil = grup();
  for (const [m, bayang, gs] of kel.values()) { const o = mesh(mergeGeometries(gs, false), m); o.castShadow = bayang; hasil.add(o); }
  for (const o of lepas) { o.matrixWorld.decompose(o.position, o.quaternion, o.scale); hasil.add(o); }
  Object.assign(hasil.userData, akar.userData); return hasil;
}
/* atlas: banyak cetakan kecil (tulisan IC, tanda tombol) dalam satu tekstur dan satu mesh */
function cetakan(skala, material = {}) {
  const isi = [];
  return {
    /* rx = -90 derajat berarti rebah menghadap ke atas; m = matriks tambahan */
    tambah(w, h, gambar, x, y, z, ry = 0, rebah = true) {
      const M = new T.Matrix4().makeTranslation(x, y, z).multiply(new T.Matrix4().makeRotationY(ry)); if (rebah) M.multiply(new T.Matrix4().makeRotationX(-HP));
      isi.push({ w, h, gambar, M });
    },
    jadi() {
      const W = Math.max(...isi.map(e => e.w), Math.sqrt(isi.reduce((a, e) => a + e.w * e.h, 0)) * 1.25) + .4; let X = .2, Y = .2, t = 0;
      isi.sort((a, b) => b.h - a.h).forEach(e => { if (X + e.w > W) { X = .2; Y += t + .3; t = 0; } e.X = X; e.Y = Y; X += e.w + .3; t = Math.max(t, e.h); });
      const H = Y + t + .2, map = tekstur(W, H, skala, c => isi.forEach(e => { c.save(); c.translate(e.X, e.Y); c.beginPath(); c.rect(0, 0, e.w, e.h); c.clip(); e.gambar(c, e.w, e.h); c.restore(); }));
      const g = mergeGeometries(isi.map(e => {
        const p = new T.PlaneGeometry(e.w, e.h), u = p.attributes.uv;
        for (let i = 0; i < 4; i++) u.setXY(i, (e.X + u.getX(i) * e.w) / W, 1 - (e.Y + (1 - u.getY(i)) * e.h) / H);
        return p.applyMatrix4(e.M);
      }));
      const o = mesh(g, new T.MeshPhysicalMaterial({ map, transparent: true, roughness: .5, polygonOffset: true, polygonOffsetFactor: -3, ...material })); o.castShadow = false; return o;
    }
  };
}
const huruf = (c, s, x, y, u, w = '#fff', tebal = '', rata = 'center') => { c.font = `${tebal} ${u}px Arial, sans-serif`; c.fillStyle = w; c.textAlign = rata; c.textBaseline = 'middle'; c.fillText(s, x, y); };
const garis = (c, p, w, l) => { c.beginPath(); p.forEach(([x, y], i) => i ? c.lineTo(x, y) : c.moveTo(x, y)); c.strokeStyle = w; c.lineWidth = l; c.lineCap = c.lineJoin = 'round'; c.stroke(); };
const bulat = (c, x, y, r, w) => { c.beginPath(); c.arc(x, y, r, 0, 7); c.fillStyle = w; c.fill(); };

/* ---------- komponen kecil ---------- */
const EPOKSI = mat('#040405', .55, 0, { specularIntensity: .7 }), CHIP = mat('#060607', .45, 0, { specularIntensity: .7 }), TIMAH = mat('#c9ccce', .3, 1), FR4 = mat('#a8975a', .7), KAPAS = mat('#7d5128', .6), RESIS = mat('#0c0c0e', .35), KERAMIK = mat('#d9d6cc', .6);
/* limas terpancung: badan IC cetak */
function limas(w, h, d, t, m, x, y, z, atas = 1) {
  const g = new T.BoxGeometry(w, h, d), p = g.attributes.position;
  for (let i = 0; i < p.count; i++) if (p.getY(i) * atas > 0) { p.setX(i, p.getX(i) - Math.sign(p.getX(i)) * t); p.setZ(i, p.getZ(i) - Math.sign(p.getZ(i)) * t); }
  g.computeVertexNormals(); return mesh(g, m, x, y + h / 2, z);
}
const badanIC = (w, h, d, y = .1) => grup(limas(w, h * .45, d, .1, EPOKSI, 0, y, 0, -1), limas(w, h * .55, d, .16, EPOKSI, 0, y + h * .45, 0));
/* resistor/kapasitor cip */
function cip(jenis = 'r', x = 0, y = 0, z = 0, ry = 0, w = 1.6, d = .8) {
  const h = jenis === 'r' ? .45 : d * .95;
  return taruh(grup(kotak(w * .62, h, d * .97, jenis === 'r' ? RESIS : KAPAS), kotak(w * .22, h + .04, d, TIMAH, -w * .39), kotak(w * .22, h + .04, d, TIMAH, w * .39)), x, y, z, 0, ry);
}
/* kaki sayap camar; badan di arah -x, ujung kaki di arah +x */
const kaki = (x, z, l, arah, y0 = .7, p = .95) => grup(kotak(p * .45, .15, l, TIMAH, x + arah * p * .2, y0, z), kotak(.15, y0 + .1, l, TIMAH, x + arah * p * .45, .02, z), kotak(p * .6, .15, l, TIMAH, x + arah * p * .72, 0, z));
function ic(n, w, d, h, jarak, l, x, y, z, ry = 0) {
  const g = badanIC(w, h, d); const m = n / 2;
  for (let i = 0; i < m; i++) { const q = (i - (m - 1) / 2) * jarak; g.add(kaki(-w / 2, q, l, -1, h * .45), kaki(w / 2, q, l, 1, h * .45)); }
  return taruh(g, x, y, z, 0, ry);
}
const soic8 = (x, y, z, ry) => ic(8, 3.9, 4.9, 1.45, 1.27, .42, x, y, z, ry);
const sot235 = (x, y, z, ry) => { const g = badanIC(1.6, 1.05, 2.9, .08); for (const [a, q] of [[-1, -.95], [-1, 0], [-1, .95], [1, -.95], [1, .95]]) g.add(kaki(a * .8, q, .4, a, .45, .6)); return taruh(g, x, y, z, 0, ry); };
/* pin header lurus sepanjang x; bawah = plastik di sisi bawah papan dan pin menembus ke atas */
function pinHeader(n, { bawah = true, tebal = 1.6, panjang = 6, atas = 1.1, solder = true } = {}) {
  const g = grup(), badan = new T.CylinderGeometry(1.37, 1.37, 2.5, 8).rotateY(PI / 8);
  for (let i = 0; i < n; i++) {
    const x = (i - (n - 1) / 2) * 2.54, s = bawah ? -1 : 1, dasar = bawah ? 0 : tebal;
    g.add(mesh(badan, HITAM, x, dasar + s * 1.27, 0));
    const a = bawah ? -2.5 - panjang : -atas, b = bawah ? tebal + atas : tebal + 2.5 + panjang;
    g.add(kotak(.64, b - a - .5, .64, EMAS, x, a + .25, 0), mesh(new T.CylinderGeometry(.18, .45, .3, 4).rotateY(PI / 4), EMAS, x, b - .1, 0), mesh(new T.CylinderGeometry(.45, .18, .3, 4).rotateY(PI / 4), EMAS, x, a + .1, 0));
    if (solder) g.add(mesh(new T.CylinderGeometry(.36, .82, .75, 10), TIMAH, x, bawah ? tebal + .37 : -.37, 0));
    if (solder && !bawah) g.children.at(-1).rotation.x = PI;
  }
  return g;
}
/* papan: laminasi + masker solder dari kanvas; lubang [x, z, r] tembus */
function papan(w, d, r, lub, tepi, masker, skala, bahan = {}, x0 = 0, z0 = 0) {
  const s = persegi(w, d, r, x0, -z0 - d); lub.forEach(([x, z, q]) => lubang(s, x, -z, q));
  const a = label(w, d, skala, c => {
    c.save(); c.beginPath(); c.roundRect(.02, .02, w - .04, d - .04, r); c.clip(); c.translate(-x0, -z0); masker(c);
    c.globalCompositeOperation = 'destination-out'; lub.forEach(([x, z, q]) => bulat(c, x, z, q, '#000')); c.restore();
  }, x0 + w / 2, 1.605, z0 + d / 2, { transparent: false, alphaTest: .5, roughness: .5, specularIntensity: .5, clearcoat: .35, clearcoatRoughness: .22, ...bahan });
  return grup(pelat(s, 1.6, tepi, 0, 0, 0, .06), a);
}
/* cincin tembaga berlapis pada lubang, menembus papan */
const cincin = (x, z, r, R, m = EMAS, n = 24) => { const o = putar([[r, -.02], [R, -.02], [R, 1.64], [r, 1.64], [r, -.02]], m, n); o.position.set(x, 0, z); return o; };

/* ---------- ESP32-DevKitC V4 ---------- */
const PIN_DEPAN = ['3V3', 'EN', 'VP', 'VN', '34', '35', '32', '33', '25', '26', '27', '14', '12', 'GND', '13', 'D2', 'D3', 'CMD', '5V'];
const PIN_BELAKANG = ['GND', '23', '22', 'TX', 'RX', '21', 'GND', '19', '18', '5', '17', '16', '4', '0', '2', '15', 'D1', 'D0', 'CLK'];
export function buatEsp32() {
  const g = grup(), W = 54.4, D = 27.9, y = 1.6, x0 = 4.34, zc = D / 2, px = i => x0 + i * 2.54;
  const TOMBOL = { en: [47.6, 7.6], boot: [47.6, 20.3] };
  g.add(papan(W, D, .8, [], mat('#08090a', .6), c => {
    c.fillStyle = '#020203'; c.fillRect(0, 0, W, D);
    c.fillStyle = '#050607'; c.fillRect(6.4, 3, W - 7, D - 6);
    for (let i = 0; i < 19; i++) for (const [z, a] of [[1.25, 1], [D - 1.25, -1]]) garis(c, [[px(i), z], [px(i), z + a * 2.4], [px(i) + (i < 9 ? -1 : 1) * .8, z + a * 3.4]], '#101418', .3);
    for (const [a, b] of [[27, 31], [32.5, 33.2], [38.5, 41]]) for (let k = 0; k < 7; k++) garis(c, [[a, 9 + k * .9], [(a + b) / 2, 9 + k * .9], [(a + b) / 2 + 1.4, 10.4 + k * .9], [b + 1.5, 10.4 + k * .9]], '#101418', .22);
    for (let k = 0; k < 46; k++) bulat(c, 27 + (k * 7.37) % 26, 6 + (k * 4.91) % 16, .17, '#23272c');
    for (const [n, z, t] of [[PIN_BELAKANG, 1.25, 3.75], [PIN_DEPAN, D - 1.25, D - 3.75]]) n.forEach((s, i) => {
      bulat(c, px(i), z, .95, '#d9ad57'); if (!i) { c.strokeStyle = '#e9e9e6'; c.lineWidth = .15; c.strokeRect(px(i) - 1.15, z - 1.12, 2.3, 2.24); }
      c.save(); c.translate(px(i), t); c.rotate(-HP); huruf(c, s, 0, .05, s.length > 2 ? 1.12 : 1.35, '#f2f2ee', 'bold'); c.restore();
    });
    c.strokeStyle = '#e9e9e6'; c.lineWidth = .14; c.strokeRect(32.7, 11.2, 5.9, 5.9); bulat(c, 32.2, 17.5, .22, '#e9e9e6');
    huruf(c, 'EN', 43.9, 7.6, 1.3, '#f2f2ee', 'bold'); huruf(c, 'BOOT', 43, 20.3, 1.2, '#f2f2ee', 'bold'); huruf(c, 'ESP32-DevKitC V4', 34.4, 22.2, 1.15, '#d8d8d4');
    for (const [s, x, z] of [['U2', 36, 18.2], ['U3', 33.3, 5.7], ['Q1', 28.2, 18.8], ['C5', 28, 6], ['D4', 41.6, 17.6]]) huruf(c, s, x, z, .75, '#b9b9b4');
  }, 26));
  for (const z of [1.25, D - 1.25]) g.add(taruh(pinHeader(19), W / 2, 0, z));
  /* modul WROOM: antena di tepi kiri; ganti warna papan modul agar benar-benar hitam */
  g.add(taruh(cad('wroom', { '#292929': mat('#030304', .5, 0, { specularIntensity: .6 }), '#5f5f5f': mat('#c3c6c8', .36, .95) }), 12.75, y, zc, 0, HP));
  const usb = cad('usbm', { '#262525': CHIP }); g.add(taruh(usb, W - 2.9, y, zc, 0, HP));
  /* penstabil AMS1117: badan, tab, tiga kaki */
  const reg = grup(badanIC(6.5, 1.6, 3.5), kotak(3, .25, 1.6, TIMAH, 0, 0, -2.4), kotak(3, .8, .2, TIMAH, 0, .1, -1.75)); for (const a of [-2.3, 0, 2.3]) reg.add(kotak(.7, .2, 1.2, TIMAH, a, 0, 2.6), kotak(.7, .8, .2, TIMAH, a, .1, 1.8));
  g.add(taruh(reg, 37, y, 8.1));
  /* USB-UART QFN */
  g.add(limas(5, .85, 5, .03, CHIP, 35.6, y + .02, 14.15)); for (let i = 0; i < 7; i++) for (const s of [-1, 1]) { const q = (i - 3) * .62; g.add(kotak(.5, .06, .28, TIMAH, 35.6 + s * 2.5, y, 14.15 + q), kotak(.28, .06, .5, TIMAH, 35.6 + q, y, 14.15 + s * 2.5)); }
  for (const z of [16.4, 20]) { const q = badanIC(1.3, .9, 2.9, .08); for (const [a, b] of [[-1, -.95], [-1, .95], [1, 0]]) q.add(kaki(a * .65, b, .42, a, .4, .55)); g.add(taruh(q, 29.3, y, z)); }
  for (const [t, x, z, r, w, d] of [['c', 28.6, 7.6, HP, 3.2, 1.6], ['c', 31.3, 8, HP, 2, 1.25], ['c', 42.2, 10.6, 0, 2, 1.25], ['r', 28.6, 11.4], ['r', 28.6, 12.9], ['c', 31.2, 11.6, HP], ['c', 31.2, 14.2, HP], ['r', 41.2, 12.9, HP], ['r', 42.7, 12.9, HP], ['r', 41.2, 15.6, HP], ['r', 32.4, 19.6], ['r', 35, 19.6], ['c', 37.6, 19.6], ['r', 28.8, 22.4], ['c', 47.4, 11.3], ['c', 47.4, 16.7], ['r', 51.6, 20, HP], ['r', 51.6, 7.8, HP]])
    g.add(cip(t, x, y, z, r || 0, w, d));
  const dio = badanIC(1.7, 1, 2.7, .05); dio.add(kotak(.8, .15, 3.6, TIMAH)); g.add(taruh(dio, 44.7, y, 14.2));
  /* tombol EN dan BOOT: rangka logam, tutup bergerak sendiri */
  for (const [n, [x, z]] of Object.entries(TOMBOL)) {
    g.add(balok(4.6, 1.5, 3.6, BAJA, x, y + .1, z, .25), kotak(4.7, .5, 3.7, HITAM, x, y, z), tabung(1.35, .12, HITAM, x, y + 1.58, z, 1.35, 20));
    for (const a of [-1, 1]) for (const b of [-1, 1]) g.add(kotak(.9, .2, .7, TIMAH, x + a * 2.6, y, z + b * 1.2));
    const t = pisah(putar([[1.15, 0], [1.15, .75], [1.02, .9], [0, .93]], mat('#060607', .4), 24)); t.position.set(x, y + 1.55, z); g.add(t); g.userData[n] = t; g.userData[n + 'Pos'] = V(x, y + 2.5, z);
  }
  /* LED daya */
  g.add(kotak(1.6, .3, .8, KERAMIK, 41.7, y, 18.9));
  const led = pisah(balok(1, .4, .76, new T.MeshPhysicalMaterial({ color: '#ff3b2a', emissive: '#ff1d0c', emissiveIntensity: 2.2, roughness: .25, transparent: true, opacity: .95 }), 41.7, y + .28, 18.9, .12)); g.add(led);
  const c = cetakan(60); c.tambah(4.6, 4.6, x => { huruf(x, 'USB-UART', 2.3, 1.7, .75, '#a9acb0'); huruf(x, 'QFN28', 2.3, 2.8, .7, '#a9acb0'); bulat(x, .6, 4, .22, '#6d7074'); }, 35.6, y + .88, 14.15);
  c.tambah(5.6, 2.6, x => { huruf(x, 'AMS1117', 2.8, .9, 1.05, '#a9acb0'); huruf(x, '3.3', 2.8, 1.95, .9, '#a9acb0'); }, 37, y + 1.72, 8.1);
  c.tambah(14, 13, x => { huruf(x, 'ESP32-WROOM-32E', 7, 4.2, 1.35, '#3c3f42', 'bold'); huruf(x, 'MODUL WI-FI + BLUETOOTH', 7, 6.4, .8, '#55585b'); huruf(x, '4 MB FLASH    3V3', 7, 7.9, .8, '#55585b'); x.strokeStyle = '#66696c'; x.lineWidth = .08; x.strokeRect(.4, 2.6, 13.2, 6.4); }, 15.7, y + 3.12, zc);
  g.add(c.jadi());
  Object.assign(g.userData, { led, usbPos: V(W + .9, y + 1.23, zc), kakiY: -8.7, alas: 2.5 }); return gabung(g);
}

/* ---------- modul MCP4725 (DAC) ---------- */
export function buatMcp4725() {
  const g = grup(), W = 18, D = 11.2, y = 1.6, pin = ['OUT', 'GND', 'SCL', 'SDA', 'VCC', 'GND'], xp = i => (i - 2.5) * 2.54, lub = [[-7.2, -3.8, 1.05], [7.2, -3.8, 1.05], [-1.27, -4.3, .5], [1.27, -4.3, .5]];
  g.add(papan(W, D, .5, lub, mat('#4d0005', .6), c => {
    c.fillStyle = '#7d0007'; c.fillRect(-9, -5.6, W, D); c.fillStyle = '#8f0009'; c.fillRect(-8.6, -5.2, W - .8, D - .8);
    for (let i = 0; i < 6; i++) { garis(c, [[xp(i), 4.2], [xp(i), 2.6], [xp(i) * .5, .8], [xp(i) * .35, 0]], '#660006', .75); garis(c, [[xp(i), 4.2], [xp(i), 2.6], [xp(i) * .5, .8], [xp(i) * .35, 0]], '#ab0c18', .4); }
    lub.forEach(([x, z, q]) => bulat(c, x, z, q + .45, '#d9d9d6'));
    pin.forEach((s, i) => { bulat(c, xp(i), 4.2, .95, '#d0d2d4'); huruf(c, s, xp(i), 2.65, 1, '#fff', 'bold'); });
    huruf(c, 'OUT', -3.6, -4.4, .95, '#fff', 'bold'); huruf(c, 'GND', 3.7, -4.4, .95, '#fff', 'bold'); huruf(c, 'MCP4725', 6.5, -1.5, .85, '#fff', 'bold'); huruf(c, 'DAC 12-BIT', 6.5, -.4, .7, '#fff');
    c.strokeStyle = '#fff'; c.lineWidth = .13; c.strokeRect(-2.2, -2.9, 4.4, 1.6 + 1.7); bulat(c, -2.7, .7, .18, '#fff'); huruf(c, 'A0', -7.6, .9, .7, '#fff');
  }, 40, {}, -9, -5.6));
  g.add(taruh(cad('sot', { '#262525': EPOKSI, '#d2d1c7': TIMAH }), 0, y, -1.05, 0, HP));
  g.add(taruh(pinHeader(6, { panjang: 3 }), 0, 0, 4.2));
  for (const x of [-1.27, 1.27]) g.add(cincin(x, -4.3, .5, .92, TIMAH, 16));
  for (const [t, x, z, r] of [['c', 3.2, -1.6, HP], ['r', -3.4, -1.7, HP], ['r', -4.8, -1.7, HP], ['c', -6.3, -.6, HP], ['r', -7.8, -.8, HP]]) g.add(cip(t, x, y, z, r, 1.5, .75));
  g.userData.alas = 2.5; return gabung(g);
}

/* ---------- modul ADS1115 (ADC) ---------- */
export function buatAds1115(panjang = 53) {
  const g = grup(), P = panjang, W = 18, y = 1.6, biru = mat('#00104d', .5, 0, { specularIntensity: .5, clearcoat: .35, clearcoatRoughness: .22 }), polos = P < 30, dy = polos ? 0 : 1.6 + 2.5;
  const m = cad('ads', { '#786e46': biru, '#fbd4a9': EMAS, '#404040': EPOKSI, '#cccccc': TIMAH, '#a0a0a0': TIMAH, '#656565': mat('#26282b', .5), '#d1ccc0': KERAMIK, '#e6e6e6': KERAMIK });
  /* papan CAD: x 0..25,4 dan z -17,78..0; diputar sehingga sisi panjangnya sejajar z */
  const a = grup(m), kiri = ['VDD', 'GND', 'SCL', 'SDA', 'ADR', 'ALR'], kanan = ['A0', 'A1', 'A2', 'A3', 'GND', 'VDD'];
  a.add(label(25.4, 17.78, 34, c => {
    kiri.forEach((s, i) => { c.save(); c.translate(6.35 + i * 2.54, 3.95); huruf(c, s, 0, .1, 1.02, '#fff', 'bold'); c.restore(); });
    kanan.forEach((s, i) => { c.save(); c.translate(6.35 + i * 2.54, 13.85); huruf(c, s, 0, .1, 1.05, '#fff', 'bold'); c.restore(); });
    huruf(c, 'ADS1115', 16.9, 12.2, 1.15, '#fff', 'bold');
  }, 12.7, 1.59, -8.89));
  for (const z of [-2.54, -15.24]) a.add(taruh(pinHeader(6, { panjang: 3 }), 12.7, 0, z));
  const k = polos ? P / 25.4 : 1, h = grup(a); a.rotation.y = -HP; a.position.set(-8.89, dy, -12.7); h.scale.setScalar(k);
  if (polos) g.add(h); else {
    const lub = [[-6, P / 2 - 3, 1.1], [6, P / 2 - 3, 1.1], [-6, -P / 2 + 3, 1.1], [6, -P / 2 + 3, 1.1]];
    h.position.z = -5.2; g.add(h);
    g.add(papan(W, P, .8, lub, mat('#000b33', .6), c => {
      c.fillStyle = '#000d3d'; c.fillRect(-9, -P / 2, W, P); c.fillStyle = '#001452'; c.fillRect(-8.5, -P / 2 + .5, W - 1, P - 1);
      for (let i = 0; i < 6; i++) for (const s of [-1, 1]) { const X = s * 6.35, Z = -5.2 - 6.35 + i * 2.54, T_ = [[X, Z], [X - s * (1.4 + i * .55), Z + 1.2], [X - s * (1.4 + i * .55), 12.5], [(i - 2.5) * 2.54 * .3 + s * 3.6, 16], [(i - 2.5) * 2.54, 18.2]]; if (s < 0 || i < 4) { garis(c, T_, '#000a30', .62); garis(c, T_, '#0a2f86', .32); } }
      lub.forEach(([x, z]) => bulat(c, x, z, 1.75, '#d9ad57'));
      ['A0', 'A1', 'A2', 'A3', 'GND', '3V3'].forEach((s, i) => { bulat(c, (i - 2.5) * 2.54, 18.2, .95, '#d9ad57'); huruf(c, s, (i - 2.5) * 2.54, 20.45, 1, '#fff', 'bold'); });
      huruf(c, 'ADC 16-BIT', 0, 24, 1.15, '#fff', 'bold'); huruf(c, 'MASUKAN 0–3,0 V', 0, 15, 1, '#fff', 'bold'); huruf(c, 'I2C 0x48', 0, -23.5, 1.2, '#fff', 'bold');
      c.strokeStyle = '#ffffffcc'; c.lineWidth = .14; c.strokeRect(-7.9, 8.4, 15.8, 5.2);
    }, 26, {}, -9, -P / 2));
    g.add(taruh(pinHeader(6, { bawah: false, panjang: 5.5, atas: .6 }), 0, 0, 18.2));
    for (let i = 0; i < 4; i++) g.add(cip('r', -5.7 + i * 3.8, y, 9.8, HP), cip('c', -5.7 + i * 3.8, y, 12.1, HP));
  }
  return gabung(g);
}

/* ---------- papan utama rantai sinyal ---------- */
/* sutera(ctx) opsional: gambar tambahan dalam mm pada lapisan sutera */
export function buatM4(sutera) {
  const g = grup(), y = 1.6, N = 100, baris = [0, 1, 2, 3, 4, 5].map(k => 12 + 14 * k), lub = [[3, 3, 1.7], [97, 3, 1.7], [3, 97, 1.7], [97, 97, 1.7]], pt = 'bold';
  const DASAR = '#011a0d', TUANG = '#022b16', JALUR = '#08502b', PUTIH = '#eef0ea';
  const via = [], lj = (x0, z0, x1, z1, m = .5) => { const d = Math.abs(z1 - z0) * Math.sign(x1 - x0), a = x0 + (x1 - x0 - d) * m; return [[x0, z0], [a, z0], [a + d, z1], [x1, z1]]; };
  const jl = []; /* [titik, lebar] */
  baris.forEach((z, k) => {
    jl.push([[[22, z], [80, z]], .9]);
    const a = 36 + (k * 7) % 16, b = 48 + (k * 11) % 18;
    jl.push([lj(22, z - 3, a, z - 4.4, .3), .35], [[[a, z - 4.4], [a + 22, z - 4.4], [a + 24, z - 2.4], [78.8, z - 2.4]], .35], [lj(26, z + 4.2, b, z + 5.8, .6), .5], [lj(b, z + 5.8, 77, z + 3.8, .7), .35], [[[b + 3, z], [b + 3, z + 2.4], [b + 5, z + 4.4], [b + 5, z + 5.2]], .3], [[[32, z], [32, z + 1.8], [33.4, z + 3.2], [a + 2, z + 3.2]], .3]);
    via.push([a, z - 4.4], [b, z + 5.8], [77, z + 3.8], [26, z + 4.2], [b + 5, z + 5.2], [a + 2, z + 3.2], [58, z - 6.2]);
    if (k < 5) for (let q = 0; q < 3; q++) jl.push([[[23.2 + q * .9, z + 2.6], [23.2 + q * .9, z + 11.4]], .3]);
  });
  jl.push([[[6, 5], [6, 7.6], [24, 7.6]], 1.2], [[[78.9, 8], [78.9, 90]], .6]);
  for (let q = 0; q < 8; q++) jl.push([[[56 + q * 2.54, 2.9], [56 + q * 2.54, 5 + q * .25], [54 - q + q * 2.54, 7 + q * .25], [31 + q * 5.8, 7 + q * .25]], .28]);
  for (let q = 0; q < 6; q++) jl.push([[[25 + q * 10, 96], [25 + q * 10, 92 - q * .3], [22.5, 89.4 + q * .28]], .32], [[[18, 91 + q], [20.5, 91 + q], [22.5, 89.4 + q * .28]], .32], [lj(76, 97.6 - q * .5, 84, 96 - q * .6), .28]);
  for (let q = 0; q < 6; q++) via.push([25 + q * 10, 96], [18, 91 + q]); for (let q = 0; q < 8; q++) via.push([31 + q * 5.8, 7 + q * .25]);
  /* jahitan ground di sepanjang batas bidang tembaga */
  for (let i = 0; i < 31; i++) via.push([5 + i * 3, 89.4], [1.6, 7 + i * 2.6], [98.4, 7 + i * 2.6]); for (let i = 0; i < 28; i++) via.push([28 + (i * 17.3) % 48, baris[i % 6] + 1.7]);
  g.add(papan(N, N, 2, lub, mat('#54601f', .65), c => {
    c.fillStyle = DASAR; c.fillRect(0, 0, N, N); c.fillStyle = TUANG; c.beginPath(); c.roundRect(.8, .8, N - 1.6, N - 1.6, 1.6); c.fill();
    /* pemisah daya analog dan digital */
    garis(c, [[1, 88.6], [99, 88.6]], DASAR, .5); garis(c, [[79.7, 6], [79.7, 88.6]], DASAR, .4); garis(c, [[1, 6.3], [54, 6.3], [54, .8]], DASAR, .4);
    jl.forEach(([p, w]) => garis(c, p, DASAR, w + .55)); jl.forEach(([p, w]) => garis(c, p, JALUR, w));
    via.forEach(([x, z]) => { bulat(c, x, z, .5, '#02200f'); bulat(c, x, z, .34, '#0d6a3b'); bulat(c, x, z, .15, '#000d06'); });
    lub.forEach(([x, z]) => { bulat(c, x, z, 3.3, DASAR); for (let a = 0; a < 8; a++) bulat(c, x + 2.5 * Math.cos(a * PI / 4), z + 2.5 * Math.sin(a * PI / 4), .2, '#fff'); });
    /* sutera */
    const kotakS = (x, z, w, d) => { c.strokeStyle = PUTIH; c.lineWidth = .16; c.strokeRect(x, z, w, d); };
    baris.forEach((z, k) => { kotakS(3.8, z - 5.8, 18.4, 11.6); huruf(c, (k < 4 ? 'ADC AI' : 'DAC AO') + (k < 4 ? k + 1 : k - 3), 13, z, 2, PUTIH, pt); huruf(c, 'U' + (k + 1), 24.1, z + 2.7, .95, PUTIH, pt); huruf(c, 'R' + (k + 11), 24.1, z - 3.9, .8, PUTIH); });
    kotakS(79.9, 6, 18.2, 80.5); [0, 1, 2, 3].forEach(k => huruf(c, 'DAC AI' + (k + 1), 89, baris[k], 2, PUTIH, pt)); huruf(c, 'ADC AO1/AO2', 89, 75, 1.8, PUTIH, pt);
    huruf(c, 'M4  RANTAI SINYAL', 27.5, 91.2, 2.05, PUTIH, pt, 'left'); huruf(c, '6 KANAL   0–3,0 V   I2C   REV A', 51, 91.2, 1.05, PUTIH, '', 'left');
    ['3V3', '5V', 'GND', 'GND'].forEach((s, i) => huruf(c, s, 9.25 + i * 3.5, 7.1, 1.05, PUTIH, pt));
    ['3V3', 'GND', 'SDA', 'SCL', 'ALR', 'EN', 'TX', 'RX'].forEach((s, i) => huruf(c, s, 56 + i * 2.54, 5.15, 1.05, PUTIH, pt));
    huruf(c, 'U7', 8, 90.4, 1.1, PUTIH, pt); huruf(c, 'U8', 91.9, 90.4, 1.1, PUTIH, pt); huruf(c, 'C21', 18.2, 97.8, .9, PUTIH);
    sutera?.(c);
  }, 18));
  lub.forEach(([x, z]) => g.add(cincin(x, z, 1.55, 3)));
  /* penguat penyangga dan RC tiap kanal di lajur sempit antara modul dan baris sinyal */
  const c = cetakan(36);
  baris.forEach((z, k) => {
    g.add(sot235(24.1, y, z + .3, 0), cip('r', 24.1, y, z - 2.6, 0, 1.5, .75), cip('c', 24.1, y, z + 4, 0, 1.5, .75), cip('r', 78.9, y, z - 2.4, HP, 1.5, .75), cip('c', 78.9, y, z + 1.4, HP, 1.5, .75), cip('c', 78.9, y, z + 3.8, HP, 1.5, .75));
    c.tambah(1.2, 2.2, x => { x.translate(.6, 1.1); x.rotate(HP); huruf(x, 'A33', 0, 0, .8, '#9da0a4'); }, 24.1, y + 1.15, z + .3);
  });
  /* IC penyangga dan acuan di pojok depan */
  for (const [x, z, s] of [[11.6, 94.2, 'OPA2340'], [88.4, 94.2, 'REF3033']]) { g.add(soic8(x, y, z, HP)); c.tambah(4.4, 3.2, q => { huruf(q, s, 2.2, 1.1, .95, '#a4a7ab'); huruf(q, '2640', 2.2, 2.2, .8, '#a4a7ab'); bulat(q, .45, 2.75, .22, '#55585c'); }, x, y + 1.57, z); }
  for (const [t, x, z, r, w, d] of [['c', 16.6, 91.6, HP], ['c', 18.2, 91.6, HP], ['r', 16.6, 94.4, HP], ['r', 18.2, 94.4, HP], ['c', 6.9, 92.3, HP, 2, 1.25], ['c', 82.6, 91.6, HP], ['r', 82.6, 94.3, HP], ['c', 84, 97.8, 0], ['c', 93.8, 92.3, HP, 2, 1.25], ['r', 15, 97.8, 0], ['r', 88, 98.4, 0], ['r', 81, 3.4, HP], ['r', 82.7, 3.4, HP], ['c', 84.6, 3.4, HP, 2, 1.25], ['r', 48.6, .95, 0], ['r', 51.6, .95, 0]]) g.add(cip(t, x, y, z, r, w, d));
  /* LED daya kecil dan kapasitor tantalum */
  g.add(kotak(1.6, .3, .8, KERAMIK, 88, y, 2), balok(1, .45, .74, mat('#8fe08a', .3, 0, { emissive: '#27c43a', emissiveIntensity: .7 }), 88, y + .25, 2, .1));
  g.add(balok(3.3, 1.5, 2.6, mat('#a35f05', .5), 91.4, y + .1, 3.6, .2), kotak(3.8, .5, 1.8, TIMAH, 91.4, y, 3.6)); 
  /* terminal sekrup 4 jalur menghadap ke belakang */
  const HIJAU = mat('#06501c', .5);
  for (let i = 0; i < 4; i++) {
    const x = 9.25 + i * 3.5, s = persegi(3.5, 6.4, .3, -1.75, -6); lubang(s, 0, -2.9, 1.42);
    const t = pelat(s, 6.6, HIJAU, x, y, -.6, .12); g.add(t, tabung(1.36, 5.6, BAJA, x, y, 2.3, 1.36, 16), kotak(2.4, .12, .4, HITAM, x, y + 5.55, 2.3), kotak(2.5, 2.6, .5, HITAM, x, y + .7, -.42), kotak(2, .5, .3, BAJA, x, y + .8, -.62));
  }
  g.add(taruh(pinHeader(8, { bawah: false, panjang: 5.6, atas: .8 }), 56 + 3.5 * 2.54, 0, 2.9));
  g.add(c.jadi()); g.userData.lubang = lub.map(([x, z]) => V(x, y, z)); return gabung(g);
}

/* ---------- multimeter ---------- */
const SEG = { 0: 'abcdef', 1: 'bc', 2: 'abged', 3: 'abgcd', 4: 'fgbc', 5: 'afgcd', 6: 'afgedc', 7: 'abc', 8: 'abcdefg', 9: 'abcdfg', '-': 'g', ' ': '' };
/* tulis angka tujuh ruas pada LCD multimeter; lcd = userData.lcd */
export function tulisLcd(lcd, teks = '1.6500', satuan = 'V', mode = 'DC') {
  const t = lcd.material.map, c = t.userData.ctx, gelap = '#070a07'; c.clearRect(0, 0, 68, 34);
  const l = c.createLinearGradient(0, 0, 0, 34); l.addColorStop(0, '#a9b59b'); l.addColorStop(1, '#93a086'); c.fillStyle = l; c.fillRect(0, 0, 68, 34);
  const ruas = (x, z, s, hidup) => { /* satu angka 7,8 x 17 */
    const p = { a: [0, 0, 1], d: [0, 17, 1], g: [0, 8.5, 1], f: [0, 0, 0], b: [7.8, 0, 0], e: [0, 8.5, 0], c: [7.8, 8.5, 0] }[s], w = .95; c.save(); c.translate(x, z); c.transform(1, 0, -.09, 1, 1.4, 0); c.beginPath();
    if (p[2]) c.moveTo(p[0] + .35, p[1]), c.lineTo(p[0] + w + .35, p[1] - w), c.lineTo(7.8 - w - .35, p[1] - w), c.lineTo(7.8 - .35, p[1]), c.lineTo(7.8 - w - .35, p[1] + w), c.lineTo(w + .35, p[1] + w);
    else c.moveTo(p[0], p[1] + .35), c.lineTo(p[0] + w, p[1] + w + .35), c.lineTo(p[0] + w, p[1] + 8.5 - w - .35), c.lineTo(p[0], p[1] + 8.15), c.lineTo(p[0] - w, p[1] + 8.5 - w - .35), c.lineTo(p[0] - w, p[1] + w + .35);
    c.closePath(); c.fillStyle = hidup ? gelap : 'rgba(30,40,30,.055)'; c.fill(); c.restore();
  };
  const isi = []; for (const k of String(teks)) k === '.' || k === ',' ? isi.length && (isi.at(-1)[1] = 1) : isi.push([k, 0]); while (isi.length < 5) isi.unshift([' ', 0]);
  isi.slice(-5).forEach(([k, titik], i) => { const x = 2.4 + i * 11.4; for (const s of 'abcdefg') ruas(x, 9.6, s, (SEG[k] || '').includes(s)); if (titik) bulat(c, x + 9.7, 27, .8, gelap); });
  if (String(teks).startsWith('-') && isi.length > 5) garis(c, [[.6, 18], [2, 18]], gelap, 1);
  huruf(c, satuan, 63, 23.6, 5.4, gelap, 'bold'); huruf(c, mode, 63, 17.4, 3.2, gelap, 'bold'); huruf(c, 'AUTO', 3, 4, 2.7, gelap, 'bold', 'left'); huruf(c, 'TRUE RMS', 14, 4, 2.3, gelap, '', 'left');
  c.strokeStyle = gelap; c.lineWidth = .35; c.strokeRect(59.6, 2.6, 5, 2.7); c.fillStyle = gelap; c.fillRect(64.7, 3.3, .6, 1.3); c.fillRect(60.2, 3.2, 3, 1.5);
  const n = Math.min(1, Math.abs(parseFloat(String(teks).replace(',', '.')) || 0) / 5); for (let i = 0; i <= 40; i++) { c.fillStyle = gelap; c.globalAlpha = i <= n * 40 ? 1 : .12; c.fillRect(3 + i * 1.32, i % 10 ? 30.5 : 29.8, .7, i % 10 ? 1.5 : 2.2); } c.globalAlpha = 1; t.needsUpdate = true;
}
export function buatMultimeter() {
  const g = grup(), ORANYE = mat('#c44600', .7, 0, { specularIntensity: .5 }), BADAN = mat('#0c0d10', .62, 0, { specularIntensity: .7 }), MUKA = 32;
  /* garis luar dengan pinggang; d = jarak masuk */
  const luar = (d, r) => { const s = new T.Shape(), a = d, b = 88 - d, t = -d, w = -176 + d, p = 3.2; s.moveTo(a + r, t); s.lineTo(b - r, t).quadraticCurveTo(b, t, b, t - r).bezierCurveTo(b, -62, b - p, -62, b - p, -92).bezierCurveTo(b - p, -128, b, -128, b, w + r).quadraticCurveTo(b, w, b - r, w).lineTo(a + r, w).quadraticCurveTo(a, w, a, w + r).bezierCurveTo(a, -128, a + p, -128, a + p, -92).bezierCurveTo(a + p, -62, a, -62, a, t - r).quadraticCurveTo(a, t, a + r, t); return s; };
  /* sarung karet: dinding berongga dan alas */
  const dinding = luar(2.4, 11.6), dalam = luar(7, 8); dinding.holes.push(new T.Path(dalam.getPoints(10).reverse()));
  const ext = (s, t, b, m, y0, seg = 3) => { const e = new T.ExtrudeGeometry(s, { depth: t - 2 * b, bevelEnabled: b > 0, bevelSize: b, bevelThickness: b, bevelSegments: seg, curveSegments: 8 }); e.translate(0, 0, b); e.rotateX(-HP); return mesh(e, m, 0, y0, 0); };
  g.add(ext(dinding, 34, 2.4, ORANYE, 0), ext(luar(6, 8), 4, 0, ORANYE, .6));
  /* alur pegangan */
  for (const s of [0, 1]) for (let i = 0; i < 9; i++) { const z = 74 + i * 4.5, u = Math.abs(z - 92) / 36, x = 3.2 * (1 - u * u * .55); g.add(balok(1.4, 20, 2, mat('#8f2c00', .85), s ? 88 - x + .1 : x - .1, 7, z, .6)); }
  /* badan dan muka dengan jendela LCD dan lubang jack */
  const X = { '10A': 16, COM: 30, V: 58, mA: 72 }, muka = luar(4.9, 8.5), jd = persegi(69.4, 35.4, 2.2, 9.3, -46.7), p = new T.Path(jd.getPoints(6).reverse()); muka.holes.push(p); Object.values(X).forEach(x => lubang(muka, x, -152, 4.6));
  g.add(ext(luar(5.4, 8), 24, 0, BADAN, 4), ext(muka, 4, .5, BADAN, 28, 2));
  const LINGKAR = [['OFF', -120], ['V~', -90], ['V⎓', -60], ['mV⎓', -30], ['Ω', 0], ['▶|', 30], ['⊣⊢', 60], ['Hz', 90], ['mA⎓', 120], ['A⎓', 150]], K = [44, 92];
  const cet = label(88, 176, 11, c => {
    c.beginPath(); c.roundRect(7, 49, 74, 78, 7); c.fillStyle = '#171a1f'; c.fill(); bulat(c, ...K, 22.6, '#08090b');
    c.strokeStyle = '#d9660f'; c.lineWidth = .8; c.beginPath(); c.arc(...K, 34, 0, 0); c.stroke();
    LINGKAR.forEach(([s, a]) => { const q = (a - 90) * PI / 180, C = Math.cos(q), S = Math.sin(q), tr = s.includes('⎓') && S < 0 ? 31 : 28.4, w = s === 'OFF' ? '#ff8a3a' : '#f2f3f0'; garis(c, [[K[0] + 22.9 * C, K[1] + 22.9 * S], [K[0] + 24.3 * C, K[1] + 24.3 * S]], w, .55); huruf(c, s.replace(/[⎓]|▶\||⊣⊢/g, ''), K[0] + 27.6 * C, K[1] + tr * S, 3.3, w, 'bold');
      const x = K[0] + 27.6 * C, z = K[1] + tr * S; if (s.includes('⎓')) { const L = s.length; garis(c, [[x - 1.7, z + 2.6], [x + 1.7, z + 2.6]], w, .32); for (const e of [-1.35, 0, 1.35]) garis(c, [[x + e - .3, z + 3.4], [x + e + .3, z + 3.4]], w, .32); }
      if (s === '▶|') { c.fillStyle = w; c.beginPath(); c.moveTo(x - 1.5, z - 1.6); c.lineTo(x + 1.2, z); c.lineTo(x - 1.5, z + 1.6); c.fill(); garis(c, [[x + 1.4, z - 1.6], [x + 1.4, z + 1.6]], w, .45); garis(c, [[x - 3, z], [x + 3, z]], w, .35); }
      if (s === '⊣⊢') { garis(c, [[x - .6, z - 1.8], [x - .6, z + 1.8]], w, .5); garis(c, [[x + .6, z - 1.8], [x + .6, z + 1.8]], w, .5); garis(c, [[x - 2.8, z], [x - .6, z]], w, .35); garis(c, [[x + .6, z], [x + 2.8, z]], w, .35); } });
    huruf(c, 'MULTIMETER DIGITAL', 11, 9.1, 2.5, '#e8e9e6', 'bold', 'left'); huruf(c, '4½ DIGIT, TRUE RMS', 77, 9.1, 2, '#b9bcc0', '', 'right');
    for (const [s, x] of [['10A', 16], ['COM', 30], ['VΩ⊣⊢', 58], ['mA µA', 72]]) huruf(c, s.replace('⊣⊢', ' Hz'), x, 142.2, 2.6, s === 'COM' ? '#f2f3f0' : '#ff8a3a', 'bold');
    c.beginPath(); c.moveTo(44, 148.6); c.lineTo(48, 155.4); c.lineTo(40, 155.4); c.closePath(); c.strokeStyle = '#f5c23a'; c.lineWidth = .6; c.stroke(); huruf(c, '!', 44, 153, 4.2, '#f5c23a', 'bold'); huruf(c, 'MAKS 600 V', 44, 158, 1.9, '#d5d7d9'); huruf(c, 'CAT III', 44, 160.6, 1.9, '#d5d7d9');
    garis(c, [[30, 161.4], [30, 163.2], [58, 163.2], [58, 161.4]], '#c9ccd0', .3);
    c.globalCompositeOperation = 'destination-out'; c.beginPath(); c.roundRect(9.3, 11.3, 69.4, 35.4, 2.2); c.fill(); Object.values(X).forEach(x => bulat(c, x, 152, 5, '#000'));
  }, 44, MUKA + .02, 88, { alphaTest: .3, roughness: .6, specularIntensity: .5 }); g.add(cet);
  /* LCD: bingkai tipis, layar 68 x 34 pada x 10..78, z 12..46 */
  const bz = persegi(72.4, 38.4, 3.2, 7.8, -48.2); bz.holes.push(new T.Path(persegi(68, 34, 1.4, 10, -46).getPoints(6).reverse())); g.add(ext(bz, 1.5, .35, mat('#0c0d0f', .3, 0, { clearcoat: .6 }), MUKA - .4, 2));
  const lcd = pisah(mesh(new T.PlaneGeometry(68, 34).rotateX(-HP), new T.MeshPhysicalMaterial({ map: tekstur(68, 34, 12, () => { }), roughness: .5, clearcoat: 1, clearcoatRoughness: .05, emissive: '#ffffff', emissiveIntensity: .12 }), 44, MUKA - .3, 29)); lcd.material.emissiveMap = lcd.material.map; lcd.castShadow = false; tulisLcd(lcd); g.add(lcd);
  /* tombol fungsi */
  const at = cetakan(26); ['HOLD', 'RANGE', 'REL', 'MIN/MAX'].forEach((s, i) => { const x = 18.2 + i * 17.2; g.add(balok(12.4, 2.4, 5.4, mat(i ? '#343a43' : '#c47a00', .7), x, MUKA - .4, 53.6, 1)); at.tambah(12, 4.6, c => huruf(c, s, 6, 2.4, 2.25, i ? '#f4f5f2' : '#1b1c1e', 'bold'), x, MUKA + 2.02, 53.6); });
  /* sakelar putar: piringan beralur dengan batang pegangan, penunjuk ke V DC */
  const pt = grup(putar([[0, 0], [21, 0], [21, 1.4], [20.2, 2.2], [18.4, 2.4], [17.6, 5.4], [16.9, 6], [0, 6]], mat('#15181c', .55), 56), balok(35.5, 6, 9.6, mat('#1f242b', .5), 0, 4.6, 0, 2.2)); for (let i = 0; i < 28; i++) { const a = i * PI / 14; pt.add(taruh(kotak(1.1, 2.6, 1.1, mat('#08090a', .7), 0, 0, 0), 18 * Math.cos(a), 2.6, 18 * Math.sin(a), 0, -a)); }
  pt.add(kotak(9.5, .25, 1.5, mat('#ffffff', .5), 12.2, 10.5, 0)); g.add(taruh(pt, K[0], MUKA, K[1], 0, (60 + 90) * PI / 180));
  /* jack: cincin berwarna, selongsong dalam */
  for (const [s, x] of Object.entries(X)) { const w = s === 'COM' ? mat('#0b0c0d', .4) : mat('#a00006', .4); g.add(taruh(putar([[5.6, -.5], [5.6, .6], [5.2, 1], [3.9, 1], [3.6, .6], [3.6, -14]], w, 28), x, MUKA, 152), taruh(putar([[2.7, -14], [2.7, -3], [2, -3], [2, -14]], EMAS, 18), x, MUKA, 152), tabung(3.7, .4, HITAM, x, MUKA - 14, 152, 3.7, 20)); }
  g.userData.lcd = lcd; g.userData.com = V(X.COM, MUKA + 1, 152); g.userData.v = V(X.V, MUKA + 1, 152);
  g.add(at.jadi());
  /* penyangga belakang terbuka: engsel z=74, ujung (y -60, z 150) */
  const sd = Math.atan2(60, 76), pj = Math.hypot(60, 76), ks = persegi(46, pj, 5, -23, -pj); ks.holes.push(new T.Path(persegi(26, 46, 4, -13, -pj + 16).getPoints(6).reverse()));
  const kk = ext(ks, 3.4, .7, mat('#101216', .65), -3.4, 2); g.add(taruh(grup(kk, balok(46, 4, 7, KARET, 0, -4, pj - 3.4, 1.4)), 44, .4, 74, sd), balok(52, 3.4, 7, mat('#101216', .65), 44, -2.6, 74, 1.4));
  /* sudut agar berdiri miring di meja: rotation.x = tegak, tepi bawah belakang (y 0, z 176) dan ujung penyangga menyentuh meja */
  const uj = kk.parent; uj.updateMatrixWorld(true); const e = new T.Box3().setFromObject(uj), f = V(0, e.min.y, 0); f.z = 74 + Math.cos(sd) * pj - Math.sin(sd) * 2; g.userData.tegak = Math.atan2(-f.y, 176 - f.z); g.userData.kakiY = e.min.y;
  return gabung(g);
}

/* ---------- ponsel dan dudukan ---------- */
export function buatPonsel() {
  const g = grup(), W = 92, D = 186, RANGKA = mat('#8f959c', .3, 1), KACA = mat('#050607', .06, 0, { clearcoat: 1, clearcoatRoughness: .03 });
  g.add(pelat(persegi(W - 2.4, D - 2.4, 12.8, 1.2, -D + 1.2), 8.7, RANGKA, 0, .1, 0, 1.2, 18), pelat(persegi(W - 3, D - 3, 12.6, 1.5, -D + 1.5), .5, mat('#23272d', .25, 0, { clearcoat: .6 }), 0, 0, 0, .1, 18), pelat(persegi(W - 3.2, D - 3.2, 12.4, 1.6, -D + 1.6), .7, KACA, 0, 8.28, 0, .25, 18));
  for (const z of [22, D - 22]) for (const x of [.02, W - .02]) g.add(kotak(.1, 6.2, 1.3, mat('#5d6268', .6), x, 1.4, z));
  g.add(balok(1.3, 2.6, 11, RANGKA, W, 3.2, 62, .6), balok(1.3, 2.6, 24, RANGKA, W, 3.2, 38, .6), balok(1.3, 2.6, 7, RANGKA, 0, 3.2, 34, .6));
  /* port USB-C dan lubang pengeras suara */
  g.add(balok(9, 3.2, .5, HITAM, 46, 2.9, D - .17, .24), balok(6.6, .8, .56, BAJA, 46, 4.1, D - .16, .2)); for (let i = 0; i < 6; i++) for (const s of [-1, 1]) g.add(taruh(tabung(.75, .3, HITAM, 0, 0, 0, .75, 10), 46 + s * (14 + i * 2.6), 4.5, D - .1, HP));
  /* layar 85 x 176 bersudut bulat pada x 3,5..88,5, z 5..181 */
  const s = new T.ShapeGeometry(persegi(85, 176, 10.5), 10), u = s.attributes.uv; for (let i = 0; i < u.count; i++) u.setXY(i, u.getX(i) / 85, u.getY(i) / 176);
  const t = tekstur(85, 176, 8, c => {
    const l = c.createLinearGradient(0, 0, 0, 176); l.addColorStop(0, '#0f1a24'); l.addColorStop(1, '#0a1016'); c.fillStyle = l; c.fillRect(0, 0, 85, 176);
    huruf(c, '09:41', 10, 6.2, 3.8, '#fff', 'bold', 'left'); c.strokeStyle = '#fff'; c.lineWidth = .35; c.strokeRect(70, 4.6, 6.4, 3.2); c.fillStyle = '#fff'; c.fillRect(70.6, 5.2, 4.4, 2); c.fillRect(76.7, 5.5, .6, 1.4);
    huruf(c, 'LNG Control', 7, 21, 6.6, '#fff', 'bold', 'left'); huruf(c, 'Data uji belum masuk', 7, 29, 3.7, '#9fb2c2', '', 'left');
    for (let k = 0; k < 3; k++) { c.fillStyle = '#17242f'; c.beginPath(); c.roundRect(6, 38 + k * 36, 73, 32, 3.5); c.fill(); huruf(c, ['FF-1', 'FF-2', 'FF-3'][k], 11, 45 + k * 36, 4, '#dbe6ee', 'bold', 'left'); garis(c, [[11, 60 + k * 36], [74, 60 + k * 36]], '#30475a', .4); }
    c.fillStyle = '#fff'; c.beginPath(); c.roundRect(28, 171.4, 29, 1.3, .65); c.fill();
  });
  const layar = pisah(mesh(s.rotateX(-HP), new T.MeshPhysicalMaterial({ color: '#000', map: t, emissive: '#fff', emissiveMap: t, emissiveIntensity: 1, roughness: .2, specularIntensity: .6, clearcoat: .3, clearcoatRoughness: .04 }), 3.5, 9.0, 181)); layar.castShadow = false; g.add(layar);
  g.add(taruh(putar([[0, 0], [1.9, 0], [1.9, .02]], mat('#000', .3), 24), 46, 9.01, 11), taruh(putar([[0, .03], [.75, .03]], mat('#131c3a', .05, 0, { clearcoat: 1 }), 16), 46, 9.01, 11));
  g.children.slice(-2).forEach(o => { o.material.side = T.DoubleSide; o.castShadow = false; });
  g.userData.layar = layar; return gabung(g);
}
/* Dudukan meja: alas di y=0, menghadap +z. userData.tempat adalah Object3D; tempat.add(ponsel) menaruh ponsel pas di dudukan. */
export function buatDudukan() {
  const g = grup(), A = mat('#b4b8bc', .4, 1), k = 68 * PI / 180, C = Math.cos(k), S = Math.sin(k);
  g.add(pelat(persegi(82, 92, 10, -41, -46), 4.4, A, 0, 1, 0, .8)); for (const x of [-32, 32]) for (const z of [-37, 37]) g.add(tabung(5, 1.1, KARET, x, 0, z, 5, 20)); g.add(pelat(persegi(64, 22, 5, -32, -40), .5, mat('#2a2c2f', .9), 0, 5.4, 0));
  /* kerangka miring: sumbu lokal sama dengan ponsel (y = muka, z = ke bawah sepanjang ponsel) */
  const m = grup(); m.position.set(0, 14, 24); m.rotation.x = k;
  m.add(pelat((() => { const s = persegi(66, 104, 8, -33, 0); s.holes.push(new T.Path(persegi(30, 38, 6, -15, 40).getPoints(6).reverse())); return s; })(), 4, A, 0, -5, 0, .8), pelat(persegi(60, 24, 3, -30, 74), .9, KARET, 0, -1, 0, .2), pelat(persegi(60, 24, 3, -30, 8), .9, KARET, 0, -1, 0, .2));
  for (const x of [-22, 22]) m.add(balok(13, 16.6, 4, A, x, -5, 2, 1.2), balok(13, 3.2, 9, A, x, 10.6, -2.6, 1.2), balok(11, 9.4, .9, KARET, x, -.4, -.2, .3)); 
  g.add(m);
  /* leher dari alas ke punggung sandaran */
  const a = V(0, 3, -22), b = V(0, 14 + 55 * S - 5 * C, 24 - 55 * C - 5 * S), d = b.clone().sub(a), leher = balok(30, d.length(), 5, A, 0, 0, 0, 1.6), w = grup(leher); w.position.copy(a); w.rotation.x = Math.atan2(d.z, d.y); const as = tabung(4, 36, BAJA, 0, 0, 0, 4, 24); taruh(as, 0, b.y, b.z, 0, 0, HP); g.add(w, as);
  const t = pisah(new T.Object3D()); t.rotation.x = k; t.position.set(-46, 14 + 186 * S, 24 - 186 * C); g.add(t); g.userData.tempat = t; g.userData.miring = k; return gabung(g);
}

/* ---------- sakelar dan lampu panel (muka panel z = 0, menonjol ke +z) ---------- */
const keDepan = (...o) => { const g = grup(...o); g.rotation.x = HP; return g; };
const ulir = (r, h, n, m, seg = 24) => { const p = [[r - .3, 0]]; for (let i = 0; i < n; i++) p.push([r, (i + .5) * h / n], [r - .3, (i + 1) * h / n]); p.push([r - .5, h + .15], [r - 1.6, h + .15]); return putar(p, m, seg); };
const mur = (af, h, lub, m, y) => { const s = new T.Shape(), R = af / Math.sqrt(3) - .25; for (let i = 0; i < 6; i++) { const a = i * PI / 3; i ? s.lineTo(R * Math.cos(a), R * Math.sin(a)) : s.moveTo(R, 0); } s.closePath(); lubang(s, 0, 0, lub); const o = pelat(s, h, m, 0, y, 0, .25); return o; };
export function buatToggle() {
  const g = grup(), ring = new T.Shape(); for (let i = 0; i < 48; i++) { const a = i * PI / 24, r = i % 4 < 2 ? 5.6 : 5; i ? ring.lineTo(r * Math.cos(a), r * Math.sin(a)) : ring.moveTo(r, 0); } lubang(ring, 0, 0, 3.1);
  g.add(keDepan(putar([[3.1, 0], [6.1, 0], [6.1, .45], [5.95, .6], [3.1, .6]], KROM, 40), pelat(ring, .5, BAJA, 0, .6, 0), mur(8, 2, 3.05, KROM, 1.1), ulir(3.17, 8, 11, BAJA), putar([[1.7, 8.1], [2.1, 7.2], [2.1, 5]], HITAM, 24), tabung(2.2, 1, HITAM, 0, 5, 0, 2.2, 20)));
  const t = pisah(grup()); t.position.z = 6.6; const L = putar([[1.05, -.8], [1.1, 1], [1.3, 5.5], [1.5, 9.2], [1.5, 10], [1.4, 10.5], [1.15, 10.95], [.75, 11.25], [0, 11.4]], KROM, 28); L.rotation.x = HP; t.add(L, mesh(new T.SphereGeometry(1.65, 20, 12), BAJA)); t.rotation.x = -.22;
  g.add(t); g.userData.tuas = t; g.userData.sudut = .22; return gabung(g);
}
export function buatTombol(warna = '#c62828') {
  const g = grup(keDepan(putar([[7.2, 0], [7.2, 1.4], [6.9, 2.4], [6.1, 3], [5.45, 3], [5.15, 2.7], [5.15, .2]], KROM, 48), putar([[5.15, .6], [0, .6]], HITAM, 24)));
  const m = mat(warna, .34, 0, { clearcoat: .5, clearcoatRoughness: .2 }), t = pisah(putar([[4.95, -2.6], [4.95, 1.2], [4.8, 1.55], [4.4, 1.8], [3, 2.15], [1.5, 2.32], [0, 2.38]], m, 40)); t.geometry.rotateX(HP); t.position.z = 2.6; g.add(t);
  g.userData.tutup = t; g.userData.tekan = 1.6; return gabung(g);
}
export function buatLedPanel(warna = '#2fd24f') {
  const g = grup(keDepan(putar([[4.2, 0], [4.2, .9], [4.05, 1.7], [3.5, 2.2], [3, 2.1], [2.6, 1.6], [2.6, .5]], KROM, 40), putar([[2.6, .7], [0, .7]], HITAM, 20)));
  const m = new T.MeshPhysicalMaterial({ color: warna, emissive: warna, emissiveIntensity: 1.4, roughness: .18, transparent: true, opacity: .92, clearcoat: 1, clearcoatRoughness: .08 });
  const l = pisah(putar([[2.5, 0], [2.5, 3], [2.38, 3.8], [2, 4.6], [1.4, 5.2], [.7, 5.5], [0, 5.58]], m, 32)); l.geometry.rotateX(HP); l.position.z = .8; g.add(l); g.userData.lampu = l; return gabung(g);
}
export function buatKnob() {
  const s = new T.Shape(), n = 20; for (let i = 0; i <= n * 6; i++) { const a = i / (n * 6) * 2 * PI, r = 8.55 + .38 * Math.min(1, 1.5 * Math.abs(Math.sin(a * n / 2))); i ? s.lineTo(r * Math.sin(a), r * Math.cos(a)) : s.moveTo(0, r); }
  const badan = mat('#060607', .5, 0, { specularIntensity: .8 }), p = pisah(grup()), g = grup();
  const isi = gabung(keDepan(putar([[0, .7], [9.6, .7], [10, 1.1], [10, 2.2], [9.6, 2.7], [8.6, 3]], badan, 48), pelat(s, 12.4, badan, 0, 2.4, 0, .55), putar([[7.3, 14.7], [7.3, 14.95], [7, 15.1], [0, 15.1]], mat('#9da1a5', .32, 1), 40), kotak(1.1, .14, 6.6, mat('#fff', .5), 0, 15.06, -3.9), kotak(1.1, 12, .3, mat('#fff', .5), 0, 2.6, -8.95), kotak(1.1, .2, 1.8, mat('#fff', .5), 0, 14.72, -8.1)));
  p.add(...isi.children); g.add(p, keDepan(tabung(3, .8, BAJA, 0, 0, 0, 3, 20))); g.userData.putar = p; return gabung(g);
}
export function buatRocker() {
  const g = grup(), f = persegi(15.4, 11.4, 1.4, -7.7, -5.7); f.holes.push(new T.Path(persegi(12.6, 8.8, .6, -6.3, -4.4).getPoints(4).reverse()));
  g.add(keDepan(pelat(f, 2.2, mat('#050506', .4), 0, 0, 0, .3), kotak(12.8, .3, 9, HITAM, 0, 0, 0)));
  /* tuas berbentuk V dangkal, dua bidang tekan bertemu di sumbu */
  const s = new T.Shape(); s.moveTo(-6.05, -1.5).lineTo(-6.05, 2.5).quadraticCurveTo(-6, 2.95, -5.6, 2.9).quadraticCurveTo(0, 1.35, 5.6, 2.9).quadraticCurveTo(6, 2.95, 6.05, 2.5).lineTo(6.05, -1.5).closePath();
  const e = new T.ExtrudeGeometry(s, { depth: 7.9, bevelEnabled: true, bevelSize: .15, bevelThickness: .2, bevelSegments: 2, curveSegments: 12 }); e.translate(0, 0, -3.95); e.rotateX(HP); /* profil di bidang xz, menonjol ke +z */
  e.scale(1, 1, -1); e.index || e.setIndex([...Array(e.attributes.position.count).keys()].map((_, i, a) => i % 3 === 1 ? i + 1 : i % 3 === 2 ? i - 1 : i)); e.computeVertexNormals();
  const t = pisah(grup(mesh(e, mat('#a80006', .32, 0, { clearcoat: .5, clearcoatRoughness: .15 })))); t.position.z = 2.2;
  const c = cetakan(40, { polygonOffsetFactor: -4 }); for (const [x, h] of [[-3.7, 'I'], [3.7, 'O']]) { c.tambah(3.4, 4.4, q => { if (h === 'I') { q.fillStyle = '#fff'; q.fillRect(1.4, .6, .6, 3.2); } else { q.strokeStyle = '#fff'; q.lineWidth = .55; q.beginPath(); q.ellipse(1.7, 2.2, 1.15, 1.5, 0, 0, 7); q.stroke(); } }, x, 0, 2.27, x > 0 ? -.2 : .2, false); }
  t.add(c.jadi()); t.rotation.y = -.16; g.add(t); g.userData.tuas = t; g.userData.sudut = .16; return gabung(g);
}

/* ---------- kabel ukur dan konektor ---------- */
export function buatProbe(warna = '#c21a1f') {
  const m = mat(warna, .48, 0, { clearcoat: .15 }), g = grup();
  g.add(putar([[0, 0], [.35, .7], [.95, 3.2], [1, 4], [1, 9]], BAJA, 16), putar([[1, 8.5], [1.5, 8.6], [1.65, 9], [1.9, 20], [3.2, 23]], HITAM, 20));
  g.add(putar([[1.9, 20], [3, 21], [3.7, 24.5], [4, 27], [8.2, 27.6], [8.6, 28.3], [8.2, 29], [4.8, 29.8], [4.5, 32], [4.7, 34]], m, 32), putar([[5.1, 60], [5.2, 66], [4.9, 78], [4.2, 84], [3.3, 86]], m, 28));
  const p = [[4.7, 34]]; for (let i = 0; i < 9; i++) { const y = 34.4 + i * 2.8; p.push([4.6, y], [5.15, y + .5], [5.15, y + 1.9], [4.6, y + 2.4]); } p.push([5.1, 60]); g.add(putar(p, KARET, 24));
  const r = [[3.2, 86]]; for (let i = 0; i < 4; i++) r.push([2.9 - i * .25, 86.3 + i * 2.2], [2.9 - i * .25, 87.7 + i * 2.2], [2 - i * .1, 87.9 + i * 2.2], [2 - i * .1, 88.4 + i * 2.2]); r.push([1.6, 95], [0, 95]); g.add(putar(r, KARET, 18));
  g.userData.ujung = V(0, 95, 0); return gabung(g);
}
/* rumah konektor: bidang 8 x 8, tinggi 5,6, muka kawin di y=0, kabel keluar di atas bagian belakang */
export function buatKonektor(warna = '#1f6fd6', teks = 'S1') {
  const g = grup(), m = mat(warna, .5), l = new T.Color(warna).getHSL({}).l, tl = new T.Color(warna), gelap = .3 * tl.r + .6 * tl.g + .1 * tl.b > .3;
  g.add(balok(8, 5.2, 7.6, m, 0, 0, .2, .45), balok(4.2, 4.2, .8, m, 0, 1.2, -3.8, .3), balok(4.2, .7, 1.2, m, 0, 4.5, -4, .25), balok(5.2, .9, 3, m, 0, 4.7, -2, .35));
  for (const x of [-1, 1]) for (const z of [-1, .6, 2.2]) g.add(balok(.3, 3, .7, m, x * 4, 1, z, .12));
  for (const x of [-2.54, 0, 2.54]) g.add(kotak(1, .06, 1, HITAM, x, -.03, .4)); g.add(taruh(putar([[1.25, 0], [1.25, .45], [1.05, .7], [.8, .75], [0, .75]], HITAM, 16), 0, 5.55, -2));
  const s = String(teks); g.add(label(7.2, 4.2, 40, c => { c.fillStyle = gelap ? '#111' : '#fff'; const n = Math.max(1, s.length); huruf(c, s, 3.6, 2.2, Math.min(3.8, 9.6 / n), gelap ? '#111' : '#fff', 'bold'); }, 0, 5.22, 1.75, { roughness: .6 }));
  g.userData.keluar = V(0, 6.2, -2); return gabung(g);
}
export function buatSoket() {
  const g = grup(), P = mat('#e9e5d8', .55); g.add(balok(8.4, 1.6, 7.6, P, 0, 0, .2, .3), balok(5, 6.6, .9, P, 0, 0, -5, .3), balok(5, .7, 1.1, P, 0, 5.9, -4.75, .25), kotak(5, 1.6, 1.8, P, 0, 0, -4.2));
  for (const x of [-2.54, 0, 2.54]) g.add(kotak(.64, 6.6, .64, TIMAH, x, -1.9, .4), mesh(new T.CylinderGeometry(.18, .45, .35, 4).rotateY(PI / 4), TIMAH, x, 4.85, .4)); g.userData.dudukan = 1.6; return gabung(g);
}
/* colokan: ujung di z=0, badan dan kabel ke arah -z */
export function buatColokan(jenis = 'dc') {
  const g = grup(), b = grup(); b.rotation.x = -HP; /* y lokal menuju -z */ g.add(b); let y;
  const ekor = (y0, r) => { const p = [[r, y0]]; for (let i = 0; i < 5; i++) { const q = r - i * .28, h = y0 + .4 + i * 2.1; p.push([q, h], [q, h + 1.2], [q - .75, h + 1.35], [q - .75, h + 1.9]); } y = y0 + 11.2; p.push([r - 2, y], [0, y]); b.add(putar(p, KARET, 20)); };
  if (jenis === 'usbc') {
    const st = (w, h) => persegi(w, h, h / 2.01, -w / 2, -h / 2), s = st(8.3, 2.5); s.holes.push(new T.Path(st(7.6, 1.85).getPoints(8).reverse())); b.add(pelat(s, 7, BAJA), pelat(st(7.6, 1.85), .4, HITAM, 0, 3, 0), balok(6.6, 5, .5, HITAM, 0, .6, 0, 0));
    for (let i = 0; i < 8; i++) for (const q of [-1, 1]) b.add(kotak(.28, 2.6, .08, EMAS, (i - 3.5) * .75, .7, q * .27));
    b.add(pelat(persegi(12.2, 6.6, 2.4, -6.1, -3.3), 21, mat('#08080a', .6), 0, 6.8, 0, .7)); for (const q of [-1, 1]) for (let i = 0; i < 5; i++) b.add(balok(7, .7, .5, KARET, 0, 13 + i * 2, q * 3.3, .2)); ekor(27.8, 2.9);
  } else {
    b.add(putar([[1.25, 9.5], [1.25, .3], [1.45, 0], [2.5, 0], [2.75, .3], [2.75, 7.6], [2.95, 7.8], [2.95, 9.6]], KROM, 32), putar([[1.24, 9], [1.24, 2], [1.05, 1.8], [1.05, 9]], EMAS, 20), putar([[0, 8], [1.3, 8]], HITAM, 16));
    const p = [[0, 9.4], [4, 9.4], [4.8, 9.9], [5, 10.8]]; for (let i = 0; i < 6; i++) { const h = 13 + i * 2; p.push([5, h], [4.6, h + .3], [4.6, h + .9], [5, h + 1.2]); } p.push([5, 28.6], [4.4, 30], [3, 30.6]); b.add(putar(p, mat('#060607', .55), 32)); ekor(30, 2.9);
  }
  g.userData.keluar = V(0, 0, -y); return gabung(g);
}
