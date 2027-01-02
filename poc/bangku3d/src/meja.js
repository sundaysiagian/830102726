/* Adegan 3D: meja, kotak, semua bagian, kabel, cahaya, dan kamera. Satuan mm.
 * Denah kotak (X ke kanan 0-250, Y ke arah pengguna 0-190) dipetakan ke x = X - 125, z = Y - 95. */
import * as T from 'three';
import { RoomEnvironment } from 'three/addons/environments/RoomEnvironment.js';
import { mat, mesh, balok, tabung, kabel, label, tekstur, EMAS, BAJA } from './alat.js';
import { buatJetson } from './jetson.js';
import * as B from './bagian.js';
import { K, f, jepit } from './mesin.js';

const PI = Math.PI, V = (x, y, z) => new T.Vector3(x, y, z), px = X => X - 125, pz = Y => Y - 95;
export const MEJA = -6, ALAS = 9, ATAS = ALAS + 1.6, MUKA = 95, yk = k => 68 + k * 14, XL = 44, XR = 72;
export const TOGEL = [70, 86, 102, 118, 142, 158, 174];
const huruf = (c, s, x, y, u, w = '#1a1d20', rata = 'center', tebal = 600) => { c.font = `${tebal} ${u}px Barlow, Arial, sans-serif`; c.fillStyle = w; c.textAlign = rata; c.textBaseline = 'middle'; c.fillText(s, x, y); };

export function buatMeja(kanvas, M) {
  const { X } = M, tenang = matchMedia('(prefers-reduced-motion: reduce)'), kecil = Math.min(screen.width, screen.height) < 700;
  const R = new T.WebGLRenderer({ canvas: kanvas, antialias: true, powerPreference: 'high-performance' });
  R.shadowMap.enabled = true; R.shadowMap.type = T.PCFShadowMap; R.shadowMap.autoUpdate = false; R.toneMapping = T.NeutralToneMapping; R.toneMappingExposure = .95;
  const S = new T.Scene(), LATAR = new T.Color('#20272d'); S.background = LATAR; S.fog = new T.Fog(LATAR, 1100, 2300);
  const pm = new T.PMREMGenerator(R); S.environment = pm.fromScene(new RoomEnvironment(), .03).texture; S.environmentIntensity = .42;
  const lampu = new T.DirectionalLight('#fff1df', 3.4); lampu.position.set(-330, 620, 260); lampu.castShadow = true; lampu.shadow.mapSize.setScalar(kecil ? 2048 : 4096); lampu.shadow.radius = 3; lampu.shadow.normalBias = .35; lampu.shadow.bias = -.0002;
  S.add(lampu, lampu.target); const isi = new T.DirectionalLight('#9fc4ff', .5); isi.position.set(400, 300, -200); S.add(isi);
  const diam = new T.Group(), hit = [];
  const taruh = (o, x, y, z, ry = 0, induk = diam) => { o.position.set(x, y, z); o.rotation.y = ry; induk.add(o); return o; };

  /* ---------- meja dan alas ESD ---------- */
  const acak = (() => { let s = 9; return () => (s = (s * 16807) % 2147483647) / 2147483647; })();
  const kayu = tekstur(600, 600, 1.7, c => { c.fillStyle = '#4a3b30'; c.fillRect(0, 0, 600, 600); for (let i = 0; i < 900; i++) { const y = acak() * 600, a = acak(); c.strokeStyle = a > .5 ? `rgba(40,28,20,${a * .16})` : `rgba(190,165,140,${a * .16})`; c.lineWidth = .3 + acak() * 1.4; c.beginPath(); c.moveTo(0, y); c.bezierCurveTo(200, y + 6 * acak() - 3, 400, y + 6 * acak() - 3, 600, y); c.stroke(); } });
  kayu.wrapS = kayu.wrapT = T.RepeatWrapping; kayu.repeat.set(8, 8);
  const papan = mesh(new T.PlaneGeometry(4800, 4800).rotateX(-PI / 2), new T.MeshStandardMaterial({ map: kayu, roughness: .62 }), 0, MEJA - 2, 0); papan.castShadow = false; S.add(papan);
  const alasT = tekstur(200, 200, 5, c => { c.fillStyle = '#21506b'; c.fillRect(0, 0, 200, 200); for (let i = 0; i < 9000; i++) { c.fillStyle = acak() > .5 ? 'rgba(255,255,255,.05)' : 'rgba(0,0,0,.08)'; c.fillRect(acak() * 200, acak() * 200, .5, .5); } c.strokeStyle = 'rgba(214,232,240,.16)'; for (let i = 0; i < 200; i += 10) { c.lineWidth = i % 50 ? .16 : .4; c.beginPath(); c.moveTo(i, 0); c.lineTo(i, 200); c.moveTo(0, i); c.lineTo(200, i); c.stroke(); } });
  alasT.wrapS = alasT.wrapT = T.RepeatWrapping; alasT.repeat.set(1 / 200, 1 / 200);
  const bentuk = (w, d, r) => { const s = new T.Shape(), a = -w / 2, b = -d / 2; s.moveTo(a + r, b).lineTo(-a - r, b).absarc(-a - r, b + r, r, -PI / 2, 0).lineTo(-a, -b - r).absarc(-a - r, -b - r, r, 0, PI / 2).lineTo(a + r, -b).absarc(a + r, -b - r, r, PI / 2, PI).lineTo(a, b + r).absarc(a + r, b + r, r, PI, PI * 1.5); return s; };
  const alas = new T.Mesh(new T.ExtrudeGeometry(bentuk(760, 620, 14), { depth: 2, bevelEnabled: false }).rotateX(-PI / 2), new T.MeshStandardMaterial({ map: alasT, roughness: .82 })); alas.position.set(0, MEJA - 2, 70); alas.receiveShadow = true; S.add(alas);

  /* ---------- kotak terbuka ---------- */
  const ABS = mat('#c4c2bb', .5), GELAP = mat('#0b0c0d', .6), kotak = (w, h, d, x, y, z, m = ABS, r = .8) => diam.add(balok(w, h, d, m, x, y, z, r));
  kotak(250, 3, 190, 0, 0, 0); kotak(3, 80, 190, -123.5, 0, 0); kotak(3, 80, 190, 123.5, 0, 0); kotak(250, 80, 3, 0, 0, -93.5); kotak(250, 80, 3, 0, 0, 93.5);
  for (const x of [-117, 117]) for (const z of [-87, 87]) { kotak(9, 76, 9, x, 3, z, ABS, 2); diam.add(tabung(1.5, .2, GELAP, x, 79, z)); diam.add(tabung(6, 6, GELAP, x, -6, z)); }
  /* ventilasi di dinding kanan dan nama soket di dinding belakang */
  for (let i = 0; i < 11; i++) for (const s of [-1, 1]) kotak(.3, 34, 2.6, s * 125, 26, -50 + i * 7, GELAP, 0);
  const cetakBelakang = label(250, 80, 8, c => { huruf(c, '5 V', 190, 24, 7); huruf(c, 'PENGENDALI', 190, 31, 3.6); huruf(c, '19 V', 40, 24, 7); huruf(c, 'JETSON', 40, 31, 3.6); huruf(c, 'TA2627.01.038', 125, 62, 4.4); }, 0, 0, 0); // dilihat dari belakang, x terbalik
  const bk = new T.Group(); bk.add(cetakBelakang); cetakBelakang.rotation.x = PI / 2; bk.rotation.y = PI; bk.position.set(0, 40, -95.05);

  /* USB untuk file konfigurasi: soket panel di dinding kanan, kabel sambungan di dalam ke port USB Jetson */
  const UY = 56, UZ = 46, gusb = new T.Group(); gusb.add(label(46, 40, 10, c => { huruf(c, 'USB', 23, 12, 6.4); huruf(c, 'FILE KONFIGURASI', 23, 18.6, 3.5); }, 0, 0, 0)); gusb.children[0].rotation.x = PI / 2; gusb.rotation.y = PI / 2; gusb.position.set(125.08, UY + 10, UZ); S.add(gusb);
  kotak(1.6, 15, 30, 125.4, UY - 7.5, UZ, mat('#26292c', .5), .5); for (const s of [-1, 1]) { const q = tabung(1.9, .7, BAJA, 0, 0, 0); q.rotation.z = -PI / 2; q.position.set(126.5, UY, UZ + s * 11.6); diam.add(q); }
  kotak(.5, 6.4, 14, 126.1, UY - 3.2, UZ, BAJA, 0); kotak(.6, 4.9, 12.4, 126.2, UY - 2.45, UZ, mat('#000', .9), 0); kotak(.8, 1.8, 11.2, 126.1, UY + .2, UZ, mat('#1c6fd0', .5), 0);
  kotak(20, 12, 19, 112, UY - 6, UZ, GELAP, 1);

  /* ---------- board ---------- */
  const jet = buatJetson(); jet.position.set(px(137), ALAS, pz(26)); S.add(jet);
  for (const [x, z] of [[4, 4], [96, 4], [4, 75], [96, 75]]) diam.add(tabung(2.6, 2.5, EMAS, px(137) + x, 3, pz(26) + z, 2.6, 6));
  const esp = taruh(B.buatEsp32(), px(15), 12.6, pz(12)); for (const z of [1.4, 26.5]) kotak(50, 8.5, 2.5, px(15) + 27, 4.1, pz(12) + z, GELAP, .2); kotak(58, 1.6, 34, px(15) + 27, 3, pz(12) + 14, mat('#8a6a2c', .7), .2);
  taruh(B.buatM4(), px(8), ALAS, pz(56));
  for (const [x, z] of [[3, 3], [97, 3], [3, 97], [97, 97]]) { diam.add(tabung(2.6, 6, EMAS, px(8) + x, 3, pz(56) + z, 2.6, 6), tabung(2.7, 1.7, BAJA, px(8) + x, ATAS, pz(56) + z, 2.4, 20)); }
  const modul = (o, Xc, Yc) => taruh(o, px(Xc), ATAS + (o.userData.alas ?? 2.5), pz(Yc));
  modul(B.buatAds1115(53), 21, 89); modul(B.buatMcp4725(), 21, yk(4)); modul(B.buatMcp4725(), 21, yk(5)); for (let k = 0; k < 4; k++) modul(B.buatMcp4725(), 97, yk(k)); modul(B.buatAds1115(25), 97, 131);
  /* board daya kecil: sekering, terminal, dan dua titik ukur */
  const PCB = mat('#04361c', .45, 0, { clearcoat: .4 }), HIJAU = mat('#06501c', .5);
  kotak(38, 1.6, 27, px(108), 7, pz(25), PCB, .3); for (const x of [92, 124]) for (const y of [14, 36]) diam.add(tabung(2.2, 4, EMAS, px(x), 3, pz(y), 2.2, 6));
  for (const x of [98, 118]) { kotak(10, 9, 7.5, px(x), 8.6, pz(17), HIJAU, .4); for (const s of [-2.5, 2.5]) diam.add(tabung(1.5, .15, BAJA, px(x) + s, 17.55, pz(17))); kotak(6, 3, 3, px(x), 8.6, pz(25), mat('#101112', .5), .3); }
  diam.add(label(38, 27, 14, c => { huruf(c, 'DAYA', 19, 13.6, 2.6, '#eef0ea'); huruf(c, '5 V', 8, 24.6, 2.6, '#eef0ea'); huruf(c, '19 V', 30, 24.6, 2.6, '#eef0ea'); }, px(108), 8.62, pz(25)));
  /* M5, board panel gangguan, berdiri di belakang panel depan */
  kotak(136, 40, 1.6, 0, 12, 76, PCB, .3); for (let i = 0; i < 7; i++) kotak(6, 8, 3, px(TOGEL[i]), 40, 74, mat('#0c3b78', .5), .3); for (let i = 0; i < 5; i++) { kotak(4, 1.4, 5, -52 + i * 26, 22, 74.6, GELAP, .2); }
  const m5l = label(136, 40, 10, c => huruf(c, 'M5  PANEL GANGGUAN', 68, 32, 4, '#eef0ea'), 0, 0, 0); m5l.rotation.x = PI / 2; const m5 = new T.Group(); m5.add(m5l); m5.rotation.y = PI; m5.position.set(0, 32, 75.1); S.add(bk, m5);

  /* ---------- titik ukur ---------- */
  M.TP.forEach(([x, y, , n]) => { const h = n.startsWith('catu 5') || n.startsWith('catu 19') ? 8.6 : ATAS; diam.add(tabung(1.7, .25, EMAS, px(x), h, pz(y), 1.7, 20), tabung(.95, 2.6, EMAS, px(x), h, pz(y), .8, 14)); hit.push({ a: `tp:${x},${y}`, l: 'Titik ukur ' + n, z: h > 9 ? 'sinyal' : 'esp', p: V(px(x), h + 1.5, pz(y)), s: [7, 5, 7] }); });
  diam.add(label(100, 100, 12, c => { for (let k = 0; k < 6; k++) { huruf(c, K[k].n, 28, yk(k) - 61, 2.7, '#fff'); huruf(c, K[k].n, 72, yk(k) - 61, 2.7, '#fff'); } huruf(c, 'GND', 38.6, 94.5, 2.5, '#fff'); huruf(c, '3,3 V', 62, 94.5, 2.5, '#fff'); huruf(c, 'GND', 66.8, 97.4, 2, '#fff'); }, px(58), ATAS + .06, pz(106)));

  /* ---------- panel depan ---------- */
  const cetak = label(250, 80, kecil ? 10 : 14, c => {
    const y = z => 80 - z, m = (s, x, z, u = 3.6) => huruf(c, s, x, y(z), u);
    c.strokeStyle = '#6d6a62'; c.lineWidth = .4; for (const x of [52.8, 197]) { c.beginPath(); c.moveTo(x, 5); c.lineTo(x, 75); c.stroke(); }
    m('PANEL GANGGUAN', 125, 73.5, 3.8); m('DAYA', 14, 30.6, 3.3); m('MULAI', 15, 4.6); m('BERHENTI', 40, 4.6); m('MODE', 206, 4.6); m('KNOB', 223, 4.6); m('PILIH', 240, 4.6);
    TOGEL.forEach((x, i) => { m(['PUTUS', 'PUTUS', 'PUTUS', 'PUTUS', 'NOISE', 'VALVE', 'PUTUS'][i], x, 47, 3.3); m(['AI1', 'AI2', 'AI3', 'AI4', '', 'MACET', 'UART'][i], x, 43, 3.3); });
    for (const [x, t, p] of [[88, 'BIAS (% rentang)', ['−5', '−2,5', '0', '+2,5', '+5']], [145, 'SALURAN BIAS', ['AI1', 'AI2', 'AI3', 'AI4']]]) { m(t, x, 4.6, 3.3); p.forEach((s, i) => { const w = (-60 + 120 * i / (p.length - 1)) * PI / 180; m(s, x + 15.4 * Math.sin(w), 22 + 14.6 * Math.cos(w), 3.2); c.strokeStyle = '#1a1d20'; c.lineWidth = .35; c.beginPath(); c.moveTo(x + 10.6 * Math.sin(w), y(22 + 10.6 * Math.cos(w))); c.lineTo(x + 12 * Math.sin(w), y(22 + 12 * Math.cos(w))); c.stroke(); }); }
    [[205, 43, 'INIT'], [222, 43, 'MANUAL'], [239, 43, 'AUTO'], [205, 31, 'BACKUP'], [222, 31, 'FAULT'], [239, 31, 'GANGGUAN']].forEach(([x, z, t]) => m(t, x, z - 6.2, 2.9));
  }, 0, 0, 0); cetak.rotation.x = PI / 2; cetak.position.set(0, 40, MUKA + .06); S.add(cetak);
  const gerak = { tog: [], led: {}, tekan: {} }, kn = {};
  const pasang = (o, X_, z) => { o.position.set(px(X_), z, MUKA); S.add(o); return o; };
  TOGEL.forEach((x, i) => { gerak.tog.push(pasang(B.buatToggle(), x, 60)); hit.push({ a: 't' + i, l: ['Putus kabel AI1', 'Putus kabel AI2', 'Putus kabel AI3', 'Putus kabel AI4', 'Noise', 'Valve macet', 'Putus kabel UART'][i], z: 'gangguan', p: V(px(x), 56, MUKA + 7), s: [15, 28, 14] }); });
  const WL = { 1: ['#37d863', 14, 38], 2: ['#ffb814', 205, 43], 3: ['#f3f6ff', 222, 43], 4: ['#37d863', 239, 43], 5: ['#ff8a1e', 205, 31], 6: ['#ff2f20', 222, 31], 7: ['#3f8dff', 239, 31] };
  for (const i in WL) { const o = pasang(B.buatLedPanel(WL[i][0]), WL[i][1], WL[i][2]); o.scale.setScalar(i > 1 ? .92 : 1); const l = o.userData.lampu; l.material = l.material.clone(); gerak.led[i] = l; }
  const halo = tekstur(64, 64, 1, c => { const g = c.createRadialGradient(32, 32, 2, 32, 32, 32); g.addColorStop(0, 'rgba(255,255,255,.75)'); g.addColorStop(.3, 'rgba(255,255,255,.22)'); g.addColorStop(1, 'rgba(255,255,255,0)'); c.fillStyle = g; c.fillRect(0, 0, 64, 64); });
  const kilau = (w, u, p) => { const s = new T.Sprite(new T.SpriteMaterial({ map: halo, color: w, transparent: true, depthWrite: false, blending: T.AdditiveBlending, toneMapped: false })); s.scale.setScalar(u); s.position.copy(p); S.add(s); return s; };
  for (const i in WL) gerak.led[i].userData.kilau = kilau(WL[i][0], 19, V(px(WL[i][1]), WL[i][2], MUKA + 6));
  for (const [a, x, w, t] of [['mulai', 15, '#1f8a45', 'MULAI'], ['henti', 40, '#c02a1c', 'BERHENTI'], ['mode', 206, '#59626a', 'MODE'], ['pilih', 240, '#59626a', 'PILIH']]) { gerak.tekan[a] = [pasang(B.buatTombol(w), x, 15).userData.tutup, 2.6, 1.6, 'z']; hit.push({ a, l: 'Tombol ' + t, z: x < 60 ? 'kilang' : 'kendali', p: V(px(x), 14, MUKA + 5), s: [x < 60 ? 22 : 15, 22, 10] }); }
  /* knob putar dengan tombol tekan (rotary encoder) di panel kendali */
  { const g = pasang(B.buatKnob(), 223, 16); g.scale.set(.76, .76, .5); kn.knob = g.userData.putar; gerak.tekan.knob = [kn.knob, 0, 2, 'z']; for (const [a, d, w, l] of [['knob-', -6.6, 5.8, 'Knob, putar ke kiri'], ['knob', 0, 7.4, 'Knob, tekan'], ['knob+', 6.6, 5.8, 'Knob, putar ke kanan']]) hit.push({ a, l, z: 'kendali', p: V(px(223) + d, 15, MUKA + 8), s: [w, 20, 14] }); }
  const rk = pasang(B.buatRocker(), 38, 38); hit.push({ a: 'sw', l: 'Sakelar DAYA', z: 'kilang', p: V(px(38), 38, MUKA + 4), s: [24, 17, 9] });
  for (const [a, x, t] of [['bias', 88, 'Bias'], ['kan', 145, 'Saluran bias']]) { kn[a] = pasang(B.buatKnob(), x, 22).userData.putar; for (const s of [-1, 1]) hit.push({ a: a + (s < 0 ? '-' : '+'), l: t + (s < 0 ? ' ke kiri' : ' ke kanan'), z: 'gangguan', p: V(px(x) + s * 10, 23, MUKA + 8), s: [20, 32, 16] }); }
  /* layar kecil panel */
  const layar = X_ => { const g = new T.Group(); g.add(balok(40, 26, 2.2, mat('#0a0b0c', .35, 0, { clearcoat: .6 }), 0, -13, 1.1, .8)); const t = tekstur(36, 22, 14, () => { }), l = mesh(new T.PlaneGeometry(36, 22), new T.MeshPhysicalMaterial({ color: '#000', emissive: '#fff', emissiveMap: t, emissiveIntensity: 1.5, roughness: .12, clearcoat: 1 }), 0, 0, 2.25); l.castShadow = false; g.add(l); pasang(g, X_, 61); return t; };
  const oled = [layar(27.5), layar(222.5)];

  /* ---------- kabel tetap ---------- */
  const W = { m: mat('#a81510', .5), h: mat('#0a0a0b', .55), b: mat('#14509c', .5), k: mat('#c79a08', .5), g: mat('#1c7a3a', .5), p: mat('#d6d6d0', .5), a: mat('#5c6166', .5), o: mat('#c65a0a', .5) };
  const kw = (t, m, r = .62, n = 26) => diam.add(kabel(t.map(([a, y, b]) => [px(a), y, pz(b)]), r, W[m], n));
  ['m', 'h', 'b', 'k'].forEach((w, i) => { kw([[24 + i * 2.6, 13, 38.4], [24 + i * 2.6, 24 + i, 43], [46 + i * 4, 23 + i, 52], [65.3 + i * 2.54, 26, 59], [65.3 + i * 2.54, 15.5, 58.9]], w); kw([[142.3 + (i % 2) * 2.5, 21, 36 + (i >> 1) * 2.54 + 20], [134, 28 + i, 55 + i], [104, 24 + i, 55 + i], [75.4 + i * 2.54, 27, 58], [75.4 + i * 2.54, 15.5, 58.9]], w); });
  for (let i = 0; i < 8; i++) kw([[88 + i * 1.3, 40, 169], [88 + i * 1.3, 38, 164], [88 + i * 1.3, 22, 161], [92 + i * 1.3, 14, 157], [92 + i * 1.3, ATAS + .5, 153]], ['a', 'a', 'a', 'a', 'a', 'a', 'a', 'm'][i], .6, 18);
  for (const [x0, x1, z] of [[27.5, 32, 34], [222.5, 212, 100]]) ['m', 'h', 'b', 'k'].forEach((w, i) => kw([[x0 + i * 2.5 - 4, 52, 186], [x0 + i * 2.5 - 4, 44, 176], [x0 < 100 ? 6 + i * 1.2 : 243 - i * 1.2, 22, 150], [x0 < 100 ? 6 + i * 1.2 : 243 - i * 1.2, 20, x0 < 100 ? 66 : 116], [x1 + i * 2.5, x0 < 100 ? 20 : 14, x0 < 100 ? 44 : 112], [x1 + i * 2.5, 13, x0 < 100 ? 38.6 : 104]], w, .55, 40));
  /* daya: soket belakang ke board daya, lalu ke pengendali dan Jetson */
  const soketDc = x => { kotak(12, 12, 3, px(x), 24, -90.5, GELAP, .6); const s = tabung(5.2, 2.2, GELAP, px(x), 0, 0); s.rotation.x = PI / 2; s.position.set(px(x), 30, -95.4); const l = tabung(2.9, 2.3, mat('#000', .9), 0, 0, 0); l.rotation.x = PI / 2; l.position.set(px(x), 30, -95.5); diam.add(s, l); }; soketDc(60); soketDc(210);
  for (const x of [60, 210]) { const s = tabung(9.5, 1, mat('#26292c', .5), 0, 0, 0), b = tabung(6.6, .5, BAJA, 0, 0, 0); for (const [o, z] of [[s, -95.5], [b, -96.1]]) { o.rotation.x = PI / 2; o.position.set(px(x), 30, z); diam.add(o); } }   // cincin lubang daya di dinding belakang
  kw([[60, 30, 6], [62, 34, 10], [80, 30, 8], [95.5, 22, 10], [95.5, 14, 13]], 'm', 1); kw([[60, 28, 6], [64, 31, 11], [84, 27, 8], [100.5, 21, 9], [100.5, 14, 13]], 'h', 1); kw([[210, 30, 6], [200, 36, 12], [140, 38, 13], [120.5, 26, 10], [120.5, 14, 13]], 'm', 1); kw([[210, 28, 6], [198, 34, 15], [140, 35, 15], [115.5, 25, 9], [115.5, 14, 13]], 'h', 1);
  kw([[100, 14, 21], [98, 20, 30], [88, 22, 44], [30, 24, 47], [20.8, 26, 53], [20.8, 14, 55]], 'm', .8); kw([[96, 14, 21], [94, 18, 30], [86, 20, 46], [34, 22, 49], [24.3, 25, 53], [24.3, 14, 55]], 'h', .8);
  const dcj = B.buatColokan('dc'), jd = jet.userData.titik.dc; dcj.rotation.y = PI; dcj.position.set(px(137) + jd[0], ALAS + jd[1], pz(26) + jd[2] - 5); diam.add(dcj);
  { const x = 137 + jd[0], y = ALAS + jd[1], z = 26 + jd[2] + 34; kw([[x, y, z], [x, y + 2, z + 10], [x + 14, y + 8, z + 14], [242, 22, 118], [244, 30, 70], [243, 34, 22], [214, 34, 9], [210, 30, 6]], 'h', 1.7, 60); }

  { const [ux, uy, uz] = jet.userData.titik.usb[1], x = px(137) + ux, y = ALAS + uy, z = pz(26) + uz; kotak(13, 6, 20, x, y - 3, z + 8, GELAP, .8); diam.add(kabel([[x, y, z + 18], [x, y + 1, z + 24], [x + 12, y + 14, z + 20], [94, UY - 2, UZ + 2], [102, UY, UZ]], 1.9, W.h, 50)); }

  /* ---------- colokan belakang ---------- */
  const colokan = [['p5', 60, '5 V'], ['p19', 210, '19 V']].map(([a, x, t], i) => { const g = new T.Group(), c = B.buatColokan('dc'); g.add(c, kabel([[0, 0, -41], [0, -1, -60], [i ? 10 : -10, -26, -110], [i ? 60 : -60, -33.5, -230], [i ? 90 : -90, -33.5, -800]], 2, W.h, 60)); g.position.set(px(x), 30, -90); S.add(g); hit.push({ a, l: 'Colokan ' + t, z: 'colokan', p: V(px(x), 28, -116), s: [24, 26, 50] }); return g; });

  /* ---------- USB flash drive ---------- */
  const usb = new T.Group(); usb.add(balok(12, 4.5, 12.4, BAJA, 6, -2.25, 0, .3), balok(34, 7.6, 17.6, mat('#1d4f8a', .4, 0, { clearcoat: .5 }), 29, -3.8, 0, 1.6), label(26, 13, 12, c => { c.fillStyle = '#f2f3ef'; c.beginPath(); c.roundRect(0, 0, 26, 13, 1); c.fill(); huruf(c, 'KONFIG', 13, 6.8, 5.4); }, 30, 3.86, 0)); B.gabung(usb); S.add(usb);
  const usbIn = V(127.5, UY, UZ), usbLuar = V(150, MEJA + 3.9, -18), hitU = { a: 'usb', l: 'USB flash drive', z: 'usb', p: V(150, 2, 6), s: [24, 16, 54] }; hit.push(hitU);
  const uk = { p: 0 };

  /* ---------- multimeter, probe, ponsel ---------- */
  const dmm = new T.Group(), dm = B.buatMultimeter(); dmm.add(dm); dm.rotation.x = dm.userData.tegak; { const b = new T.Box3().setFromObject(dmm); dm.position.set(-44, MEJA - b.min.y, -88 * Math.cos(dm.userData.tegak)); } S.add(dmm);
  const hp = B.buatDudukan(), ponsel = B.buatPonsel(); hp.userData.tempat.add(ponsel); hp.position.y = MEJA; S.add(hp); const kaca = ponsel.userData.layar; Object.assign(kaca.material, { emissiveIntensity: .95, envMapIntensity: .25, clearcoat: 0, roughness: .45, specularIntensity: .25 });
  const probe = {}; for (const [w, c] of [['r', '#b01512'], ['b', '#0c0d0e']]) { const g = B.buatProbe(c); S.add(g); probe[w] = { g, kab: null, m: mat(c, .45) }; }
  const arahProbe = { r: V(.5, .82, .3).normalize(), b: V(.28, .8, .55).normalize() }, ATASV = V(0, 1, 0);

  /* ---------- kabel sinyal yang bisa dicabut ---------- */
  const kabelS = []; const manik = new T.InstancedMesh(new T.SphereGeometry(1, 12, 8), new T.MeshBasicMaterial({ toneMapped: false }), 7 * 5); manik.frustumCulled = false; S.add(manik);
  const lubangK = k => k === 6 ? V(px(80.5), ATAS, pz(29)) : V(px(XL), ATAS, pz(yk(k))), pangkal = k => k === 6 ? V(px(142.5), 20, pz(38)) : V(px(XR), ATAS, pz(yk(k)));
  for (let k = 0; k < 7; k++) {
    const w = k === 6 ? '#3a444c' : K[k].c, p = pangkal(k), l = lubangK(k), g = B.buatKonektor(w, k === 6 ? 'UART' : K[k].n); S.add(g);
    if (k === 6) kotak(14, ATAS - 3, 14, l.x, 3, l.z, mat('#1a1c1e', .6), .6);
    for (const q of k === 6 ? [l] : [l, p]) { const s = B.buatSoket(); taruh(s, q.x, q.y, q.z); }
    if (k < 6) { const c = B.buatKonektor(w, K[k].n); taruh(c, p.x, p.y + 1.6, p.z); } else kotak(7.6, 9, 5.2, p.x + 1.2, p.y - 1, p.z, GELAP, .4);
    kabelS.push({ k, g, m: mat(w, .42, 0, { clearcoat: .3 }), garis: null, kurva: null, pos: null });
    hit.push({ d: 'w' + k, l: 'Konektor kabel ' + (k === 6 ? 'UART' : K[k].n), z: k === 6 ? 'esp' : 'sinyal', p: l.clone().setY(ATAS + 5), s: [13, 13, 11], kab: kabelS[k] });
  }
  function letakKabel(k, bebas) { return bebas || (M.sambung(k) ? lubangK(k === 6 ? 6 : X.plug[k]).setY(ATAS + 1.6) : V(px(X.drop[k][0]), ATAS + (k === 6 ? -1 : 2), pz(X.drop[k][1]))); }
  function gambarKabel(c, bebas) {
    const a = letakKabel(c.k, bebas); if (c.pos && c.pos.distanceTo(a) < .01) return; c.pos = a.clone(); const lepas = bebas || !M.sambung(c.k);
    c.g.position.copy(a); c.g.rotation.y = lepas ? .5 : c.k === 6 ? -PI / 2 : 0;
    const e = V(0, 6.2, -2).applyAxisAngle(ATASV, c.g.rotation.y).add(a), p = pangkal(c.k), s = c.k === 6 ? p.clone().add(V(0, 8, 0)) : p.clone().add(V(0, 7.8, -2)), t = c.k === 6 ? 24 : 11 + (c.k % 2) * 3, j = e.clone().lerp(s, .5);
    c.kurva = new T.CatmullRomCurve3([e, e.clone().add(V(1.2, t * .62, -.4)), V(j.x, Math.max(e.y, s.y) + t, j.z - 1.5), s.clone().add(V(-1.2, t * .62, -.4)), s], false, 'centripetal');
    const geo = new T.TubeGeometry(c.kurva, 40, c.k === 6 ? 1.7 : 1.25, 10); if (c.garis) { c.garis.geometry.dispose(); c.garis.geometry = geo; } else { c.garis = mesh(geo, c.m); S.add(c.garis); }
    R.shadowMap.needsUpdate = true;
  }

  /* tombol EN di ESP32 */
  esp.updateMatrixWorld(true); const enP = esp.userData.enPos.clone().add(esp.position); const enT = esp.userData.en, enY0 = enT.position.y + esp.position.y;
  hit.push({ a: 'en', l: 'Tombol EN, reset ESP32', z: 'esp', p: enP, s: [11, 7, 9] });
  S.add(...[B.gabung(diam)]); gerak.tekan.en = [enT, enY0, .5, 'y'];
  hit.push({ i: 'esp', z: 'esp', p: V(px(42), 14, pz(26)), s: [60, 12, 34] }, { i: 'jetson', z: 'board', p: V(px(187), 20, pz(66)), s: [104, 34, 84] }, { i: 'daya', z: 'esp', p: V(px(108), 12, pz(25)), s: [38, 12, 27] }, { i: 'm4', z: 'sinyal', p: V(px(58), 9, pz(106)), s: [100, 4, 100] }, { i: 'adc', z: 'sinyal', p: V(px(21), 15, pz(89)), s: [18, 6, 53] }, { i: 'dac', z: 'sinyal', p: V(px(97), 15, pz(89)), s: [18, 6, 53] }, { i: 'dac', z: 'sinyal', p: V(px(21), 15, pz(131)), s: [18, 6, 26] }, { i: 'adc', z: 'sinyal', p: V(px(97), 15, pz(131)), s: [18, 6, 25] },
    { i: 'm5', z: 'gangguan', p: V(0, 32, 76), s: [136, 40, 3] }, { i: 'o1', z: 'kilang', p: V(px(27.5), 61, MUKA + 1), s: [40, 26, 4] }, { i: 'o2', z: 'kendali', p: V(px(222.5), 61, MUKA + 1), s: [40, 26, 4] }, { i: 'panel', z: 'kilang', p: V(px(26), 40, MUKA - 1.5), s: [52, 80, 3], b: 1 }, { i: 'panel', z: 'gangguan', p: V(0, 40, MUKA - 1.5), s: [144, 80, 3], b: 1 }, { i: 'panel', z: 'kendali', p: V(px(223), 40, MUKA - 1.5), s: [54, 80, 3], b: 1 }, { i: 'kotak', z: 'meja', p: V(0, 1, 0), s: [250, 3, 190], b: 1 }, { i: 'usb', z: 'usb', p: V(125.5, UY, UZ), s: [4, 22, 34] }, { i: 'kotak', z: 'usb', p: V(123.5, 40, 0), s: [3, 80, 190], b: 1 }, { i: 'kotak', z: 'colokan', p: V(0, 40, -93.5), s: [250, 80, 3], b: 1 });
  const TAK = new T.MeshBasicMaterial({ visible: false }), hitG = new T.Group(); S.add(hitG);
  for (const h of hit) { h.o = new T.Mesh(new T.BoxGeometry(...h.s), TAK); h.o.position.copy(h.p); h.o.userData = h; hitG.add(h.o); }
  const hitP = { i: 'ponsel', z: 'ponsel', hp: 1 }, hitD = { i: 'dmm', z: 'dmm' };
  { const o = new T.Mesh(new T.BoxGeometry(92, 4, 186), TAK); o.position.set(46, 7, 93); o.userData = hitP; ponsel.add(o); hitP.o = o; const d = new T.Mesh(new T.BoxGeometry(88, 34, 176), TAK); d.position.set(44, 17, 88); d.userData = hitD; dm.add(d); hitD.o = d; }

  /* ---------- kamera ---------- */
  const cam = new T.PerspectiveCamera(28, 1, 20, 5200), kini = { t: V(0, 20, 20), az: 0, el: 50, d: 900 }; let L = '', zona = 'meja', anim = null;
  const kotakTitik = (x0, x1, y0, y1, z0, z1) => { const p = []; for (const x of [x0, x1]) for (const y of [y0, y1]) for (const z of [z0, z1]) p.push(V(x, y, z)); return p; }, titikObj = o => { const b = new T.Box3().setFromObject(o); return kotakTitik(b.min.x, b.max.x, b.min.y, b.max.y, b.min.z, b.max.z); };
  const D = (X0, X1, Y0, Y1, y0 = 9, y1 = 18) => kotakTitik(px(X0), px(X1), y0, y1, pz(Y0), pz(Y1)), P = (X0, X1) => kotakTitik(px(X0), px(X1), 0, 79, MUKA, MUKA);
  const datar = () => L === 'L' && kanvas.clientHeight < 340;
  const Z = { meja: [() => L === 'L' ? 11 : 9, () => L === 'L' ? 42 : 57, () => [...D(0, 250, 0, 190, 0, 80), ...titikObj(hp), ...titikObj(dmm), V(160, 0, 20)]], sinyal: [4, 66, () => D(9, 107, 61, 153, 9, 26)], usb: [62, 24, () => kotakTitik(104, 176, -4, 78, -22, 84)], colokan: [170, 34, () => D(20, 235, -44, 0, 0, 56)], esp: [6, 58, () => D(12, 128, 8, 44, 9, 24)], board: [14, 58, () => D(4, 246, 6, 156, 5, 34)], gangguan: [0, 14, () => P(54, 196)], kendali: [0, 5, () => P(196, 250)], kilang: [0, 12, () => P(0, 54)], dmm: [() => dmm.rotation.y * 180 / PI, 22, () => titikObj(dmm)], ponsel: [() => hp.rotation.y * 180 / PI, 14, () => { ponsel.updateWorldMatrix(true, false); const [a, b] = datar() ? [6, 148] : [-3, 189]; return [[-3, a], [95, a], [-3, b], [95, b]].map(([x, z]) => V(x, 9, z).applyMatrix4(ponsel.matrixWorld)); }] };
  const n = v => typeof v === 'function' ? v() : v;
  function bingkai(z) { // jarak dan pusat supaya semua titik zona masuk gambar
    const [a, e, t] = Z[z], az = n(a), el = n(e), A = az * PI / 180, E = el * PI / 180, ke = V(Math.cos(E) * Math.sin(A), Math.sin(E), Math.cos(E) * Math.cos(A)), r = V(Math.cos(A), 0, -Math.sin(A)), u = V().crossVectors(ke, r), ty = Math.tan(cam.fov * PI / 360), tx = ty * cam.aspect, pt = t(), c = V(0, 0, 0);
    pt.forEach(p => c.add(p)); c.divideScalar(pt.length); let d = 0;
    for (let i = 0; i < 14; i++) { d = 0; for (const p of pt) { const q = p.clone().sub(c), z0 = q.dot(ke); d = Math.max(d, z0 + Math.abs(q.dot(r)) / tx, z0 + Math.abs(q.dot(u)) / ty); } let a0 = 9e9, a1 = -9e9, b0 = 9e9, b1 = -9e9; for (const p of pt) { const q = p.clone().sub(c), k = d - q.dot(ke), x = q.dot(r) / k, y = q.dot(u) / k; a0 = Math.min(a0, x); a1 = Math.max(a1, x); b0 = Math.min(b0, y); b1 = Math.max(b1, y); } c.addScaledVector(r, (a0 + a1) / 2 * d).addScaledVector(u, (b0 + b1) / 2 * d); }
    return { t: c, az, el, d: d * 1.045 };
  }
  function pakai() { const A = kini.az * PI / 180, E = kini.el * PI / 180; cam.position.set(Math.cos(E) * Math.sin(A), Math.sin(E), Math.cos(E) * Math.cos(A)).multiplyScalar(kini.d).add(kini.t); cam.lookAt(kini.t); cam.updateMatrixWorld();
    /* ponsel dan multimeter tidak digambar bila berdiri di antara kamera dan panel yang sedang dilihat */
    for (const [o, z, r] of [[hp, 'ponsel', 62], [dmm, 'dmm', 62]]) { const a = cam.position, b = kini.t, u = jepit(((o.position.x - a.x) * (b.x - a.x) + (o.position.z - a.z) * (b.z - a.z)) / ((b.x - a.x) ** 2 + (b.z - a.z) ** 2 || 1), 0, 1), x = a.x + (b.x - a.x) * u, y = a.y + (b.y - a.y) * u, w = a.z + (b.z - a.z) * u; o.visible = zona === z || zona === 'meja' || Math.hypot(x - o.position.x, w - o.position.z) > r + (L === 'P' ? 40 : 0) || y > 210; }
    for (const w of ['r', 'b']) { probe[w].g.visible = dmm.visible || X[w][0] > 0; if (probe[w].kab) probe[w].kab.visible = probe[w].g.visible; } }
  function lihat(z, cepat) {
    zona = z; const b = bingkai(z); let da = ((b.az - kini.az) % 360 + 540) % 360 - 180;
    if (cepat || tenang.matches) { Object.assign(kini, b, { t: b.t.clone() }); anim = null; pakai(); } else anim = { a: { ...kini, t: kini.t.clone() }, b, da, t0: performance.now(), T: 550 + Math.min(500, Math.abs(da) * 4) };
  }
  function tata() {
    const w = kanvas.clientWidth, h = kanvas.clientHeight; if (!w || !h) return; const l = w / h > 1.05 ? 'L' : 'P';
    if (l !== L) { L = l; if (l === 'L') { hp.position.set(-196, MEJA, 45); hp.rotation.y = .3; dmm.position.set(236, 0, 52); dmm.rotation.y = -.3; } else { hp.position.set(-66, MEJA, 262); hp.rotation.y = .06; dmm.position.set(66, 0, 272); dmm.rotation.y = -.06; }
      const s = lampu.shadow.camera; Object.assign(s, l === 'L' ? { left: -330, right: 330, top: 260, bottom: -230 } : { left: -260, right: 260, top: 230, bottom: -400 }, { near: 100, far: 1400 }); s.updateProjectionMatrix(); R.shadowMap.needsUpdate = true; S.updateMatrixWorld(true); for (const w of ['r', 'b']) probe[w].kunci = ''; }
    R.setPixelRatio(Math.min(devicePixelRatio || 1, rasio)); R.setSize(w, h, false); cam.aspect = w / h; cam.updateProjectionMatrix(); lihat(Z[zona] ? zona : 'meja', true);
  }
  let rasio = 2;

  /* ---------- pilih objek di bawah jari ---------- */
  const sinar = new T.Raycaster(), tit = new T.Vector2();
  const keSinar = (x, y) => { const r = kanvas.getBoundingClientRect(); tit.set((x - r.left) / r.width * 2 - 1, 1 - (y - r.top) / r.height * 2); sinar.setFromCamera(tit, cam); return sinar; };
  const semua = [...hit.map(h => h.o), hitP.o, hitD.o];
  function kena(x, y) { let latar = null; for (const q of keSinar(x, y).intersectObjects(semua, false)) { const h = q.object.userData; if (h === hitP && !hp.visible || h === hitD && !dmm.visible) continue; if (h.a || h.d) return h; if (h.hp) { const p = ponsel.worldToLocal(q.point.clone()); return { ...h, sx: p.x - 3.5, sy: p.z - 5 }; } latar ??= h; if (h.b || h === hitD) return latar; } return latar; }
  const pilih = (x, y, r = 0) => { const h = kena(x, y); if (!r || h && (h.a || h.d || h.hp)) return h; for (const q of [r * .55, r]) for (let i = 0; i < 8; i++) { const g = kena(x + q * Math.cos(i * PI / 4), y + q * Math.sin(i * PI / 4)); if (g && (g.a || g.d)) return g; } return h; };
  const bidang = new T.Plane(V(0, 1, 0), -(ATAS + 8)), diBidang = (x, y) => keSinar(x, y).ray.intersectPlane(bidang, V());
  const keLayar = p => { const q = p.clone().project(cam), r = kanvas; return [(q.x + 1) / 2 * r.clientWidth, (1 - q.y) / 2 * r.clientHeight, q.z < 1]; };
  const skala = () => kanvas.clientHeight / (2 * Math.tan(cam.fov * PI / 360) * kini.d);
  /* letak penanda untuk sebuah aksi */
  function letak(a, sub) { if (a === 'usb') return hitU.o.position.clone(); if (a[0] === 'w') return kabelS[+a[1]].pos.clone().add(V(0, 5, 0)); if (a === 'layar') { ponsel.updateWorldMatrix(true, false); return V(3.5 + sub[0], 9, 5 + sub[1]).applyMatrix4(ponsel.matrixWorld); } const h = hit.find(z => z.a === a); return h ? h.a.startsWith('p') && a !== 'pilih' ? V(colokan[a === 'p5' ? 0 : 1].position.x, colokan[a === 'p5' ? 0 : 1].position.y, colokan[a === 'p5' ? 0 : 1].position.z - 22) : h.p.clone() : null; }

  /* ---------- keadaan ke tampilan ---------- */
  const lerp = (o, k, b, l = .3) => { const d = b - o[k]; if (Math.abs(d) < .002) { if (d) { o[k] = b; return true; } return false; } o[k] += d * l; return true; };
  let kipas = 0; const lama = {}, ubahLampu = (o, on, w, kuat = 2.4) => { if (o.material.emissive) { o.material.emissive.set(on ? w : '#000'); o.material.emissiveIntensity = on ? kuat : 0; } if (o.userData.kilau) o.userData.kilau.visible = !!on; };
  jet.userData.led.material = jet.userData.led.material.clone(); esp.userData.led.material = esp.userData.led.material.clone(); const jl = V(), el = V(); jet.updateMatrixWorld(true); jet.userData.led.getWorldPosition(jl); jet.userData.led.userData.kilau = kilau('#37ff6a', 9, jl); { const b = new T.Box3().setFromObject(esp.userData.led); b.getCenter(el); el.y += .6; esp.userData.led.userData.kilau = kilau('#ff3a22', 9, el); }
  const tekan = {}, hitC = ['p5', 'p19'].map(a => hit.find(h => h.a === a)); let seretK = null;
  function segar(dt) { // tiap frame: gerakan kecil
    let b = false; const s = tenang.matches ? 1 : 1 - Math.exp(-dt * 16);
    gerak.tog.forEach((g, i) => b = lerp(g.userData.tuas.rotation, 'x', (X.tog[i] ? -1 : 1) * g.userData.sudut, s) || b);
    b = lerp(rk.userData.tuas.rotation, 'y', X.sw ? -.16 : .16, s) || b; b = lerp(kn.bias.rotation, 'z', -X.bias * PI / 6, s) || b; b = lerp(kn.kan.rotation, 'z', PI / 3 - X.ch * PI / 4.5, s) || b;
    colokan.forEach((g, i) => { const on = i ? X.p19 : X.p5; b = lerp(g.position, 'z', on ? -90 : -124, s) || b; b = lerp(g.position, 'y', on ? 30 : 8, s) || b; b = lerp(g.rotation, 'x', on ? 0 : .12, s) || b; hitC[i].o.position.set(g.position.x, g.position.y - 2, g.position.z - 24); });
    b = lerp(kn.knob.rotation, 'z', -X.kn * PI / 10, s) || b;
    if (lerp(uk, 'p', X.usb ? 1 : 0, s * .5) || !uk.ada) { const p = uk.p, e = jepit((p - .55) / .45, 0, 1), q = jepit(p / .55, 0, 1); usb.position.set(150 + (172 - 150) * q - (172 - usbIn.x) * e, usbLuar.y + (UY - usbLuar.y) * q, usbLuar.z + (UZ - usbLuar.z) * q); usb.rotation.y = -PI / 2 * (1 - q); usb.visible = true; uk.ada = 1; b = true;
      hitU.o.position.copy(V(26, 0, 0).applyAxisAngle(ATASV, usb.rotation.y)).add(usb.position); hitU.o.rotation.y = usb.rotation.y + PI / 2; }
    for (const k in gerak.tekan) { const [o, r, t, a] = gerak.tekan[k], on = tekan[k] && performance.now() - tekan[k] < 140; b = lerp(o.position, a, r - (on ? t : 0), tenang.matches ? 1 : .6) || b; }
    for (const c of kabelS) { const h = hit.find(z => z.kab === c); gambarKabel(c, seretK && seretK.k === c.k ? seretK.p : null); h.o.position.copy(c.pos).add(V(0, 3.4, 0)); }
    /* titik cahaya = sinyal yang sedang berjalan; berhenti di kabel yang putus */
    const m4 = new T.Matrix4(), w = new T.Color(), jalan = performance.now() / 1600;
    for (const c of kabelS) for (let i = 0; i < 5; i++) {
      const k = c.k, on = !(seretK && seretK.k === k) && M.sambung(k) && (k === 6 ? M.link() : k < 4 ? M.jet() && !X.tog[X.plug[k]] : M.esp() && !['FAULT', 'OFF'].includes(X.mode));
      let u = ((on && !tenang.matches ? jalan * (k === 6 ? 1.6 : 1) : .1) + i / 5) % 1; if (k < 4 || k === 6 && i % 2) u = 1 - u;
      const p = c.kurva.getPoint(u), r = on ? (k === 6 ? 2.05 : 1.62) * Math.min(1, u * 8, (1 - u) * 8) : 0; m4.makeScale(r, r, r).setPosition(p); manik.setMatrixAt(c.k * 5 + i, m4); manik.setColorAt(c.k * 5 + i, w.set(k === 6 ? '#9fe8ff' : K[k].c).lerp(new T.Color('#fff'), .5).multiplyScalar(1.25));
    }
    manik.instanceMatrix.needsUpdate = true; manik.instanceColor.needsUpdate = true;
    /* probe: di titik ukur, atau terbaring di depan multimeter */
    for (const [wn, q] of Object.entries(probe)) {
      const t = X[wn], di = t && t[0] > -900, tuju = di ? V(px(t[0]), (t[1] < 40 && t[0] > 90 ? 8.6 : ATAS) + 2.6, pz(t[1])) : V(wn === 'r' ? 26 : -14, 0, 92).applyAxisAngle(ATASV, dmm.rotation.y).add(dmm.position).setY(MEJA + 6), ar = di ? arahProbe[wn] : V(1, .015, .12).applyAxisAngle(ATASV, dmm.rotation.y + .25).normalize();
      if (!di) tuju.addScaledVector(ar, -48);
      const kc = tuju.toArray().join() + di; q.v ??= tuju.clone(); q.n ??= ar.clone(); q.v.lerp(tuju, s * .7); q.n.lerp(ar, s * .7).normalize(); if (q.kunci === kc && q.v.distanceTo(tuju) < .05) continue; if (q.v.distanceTo(tuju) < .05) { q.v.copy(tuju); q.n.copy(ar); q.kunci = kc; }
      q.g.position.copy(q.v); q.g.quaternion.setFromUnitVectors(ATASV, q.n); q.g.updateMatrixWorld(true); dm.updateWorldMatrix(true, false);
      const e = q.v.clone().addScaledVector(q.n, 95), J = dm.userData[wn === 'r' ? 'v' : 'com'].clone().applyMatrix4(dm.matrixWorld), nj = V(0, 1, 0).transformDirection(dm.matrixWorld), j2 = J.clone().addScaledVector(nj, 34), dasar = MEJA + 2.4, tg = e.clone().addScaledVector(q.n, 26), x = V((j2.x + e.x) / 2 + (di ? 25 : 60) * (L === 'L' ? 1 : -.4), dasar, Math.max(j2.z, e.z) + 34);
      const ge = new T.TubeGeometry(new T.CatmullRomCurve3([J, j2, V(j2.x + 4, dasar + 14, j2.z + 16), x, V(tg.x, Math.max(dasar, tg.y), tg.z), e].map(z => z.setY(Math.max(dasar, z.y))), false, 'centripetal'), 70, 1.9, 8); if (q.kab) { q.kab.geometry.dispose(); q.kab.geometry = ge; } else { q.kab = mesh(ge, q.m); S.add(q.kab); } b = true;
    }
    if (M.jet() && !tenang.matches) jet.userData.kipas.rotation.y = kipas -= dt * 24;
    if (b) R.shadowMap.needsUpdate = true;
    if (anim) { const p = jepit((performance.now() - anim.t0) / anim.T, 0, 1), e = p * p * p * (p * (p * 6 - 15) + 10), { a, b: z } = anim; kini.t.copy(a.t).lerp(z.t, e); kini.az = a.az + anim.da * e; kini.el = a.el + (z.el - a.el) * e; kini.d = a.d + (z.d - a.d) * e + Math.sin(p * PI) * Math.abs(anim.da) * 2.2; pakai(); if (p >= 1) anim = null; }
  }
  function lampuPanel(on) { for (const i in on) { const v = !!on[i]; if (lama[i] === v) continue; lama[i] = v; const l = gerak.led[i]; ubahLampu(l, v, WL[i][0], i === '3' ? 1.2 : 2); } const a = !!(X.p19 && X.sw), b = !!M.esp(); if (lama.j !== a) { lama.j = a; ubahLampu(jet.userData.led, a, '#37ff6a'); } if (lama.e !== b) { lama.e = b; ubahLampu(esp.userData.led, b, '#ff3a22'); } }
  let lambat = 0;
  function render(ms) { R.render(S, cam); if (ms) { lambat += (ms > 60 ? 1 : -1); lambat = Math.max(0, lambat); if (lambat > 25 && rasio > 1) { lambat = 0; rasio = Math.max(1, rasio - .5); R.setPixelRatio(Math.min(devicePixelRatio || 1, rasio)); R.setSize(kanvas.clientWidth, kanvas.clientHeight, false); } } }
  return { R, S, cam, kini, pakai, lihat, tata, kena, pilih, diBidang, keLayar, skala, letak, segar, lampuPanel, render, oled, kaca, lcd: dm.userData.lcd, hit, Z,
    lubang: lubangK, ditekan: a => tekan[a] = performance.now(), set seret(v) { seretK = v; }, get seret() { return seretK; }, get zona() { return zona; }, bebas() { zona = 'bebas'; anim = null; }, henti() { anim = null; }, denah: p => [p.x + 125, p.z + 95], get L() { return L; }, datar };
}
