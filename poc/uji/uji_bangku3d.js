/* Uji alat uji virtual 3D di Chromium, tanpa internet.
 * node poc/bangku3d/rakit.mjs --uji && NODE_PATH=$(npm root -g) node poc/uji/uji_bangku3d.js [folder tangkapan layar] [laptop|ponsel|rebah|ganggu] */
const { chromium } = require('playwright'), fs = require('fs'), OUT = process.argv[2], HANYA = process.argv[3];
let gagal = 0; const cek = (n, ok, d = '') => { if (!ok) gagal++; console.log((ok ? 'ok    ' : 'GAGAL ') + n + (d === '' ? '' : ' : ' + d)); };
(async () => {
  const b = await chromium.launch({ args: ['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });
  const buka = async (n, o) => {
    const c = await b.newContext(o), p = await c.newPage(), luar = []; p.setDefaultTimeout(60000);
    p.on('pageerror', e => cek(n + ' tanpa error', false, e.message)); p.on('console', m => m.type() === 'error' && cek(n + ' konsol bersih', false, m.text()));
    await c.route('**/*', r => r.request().url() === 'http://uji.lokal/' ? r.fulfill({ contentType: 'text/html', body: fs.readFileSync('/tmp/uji3d.html', 'utf8') }) : (luar.push(r.request().url()), r.abort()));
    const t0 = Date.now(); await p.goto('http://uji.lokal/'); await p.waitForFunction(() => document.getElementById('tunggu').hidden); console.log('      ' + n + ' siap dalam ' + (Date.now() - t0) + ' ms'); await p.waitForTimeout(500);
    p.luar = luar; p.foto = async i => OUT && p.screenshot({ path: `${OUT}/${n}${i}.png` }); return p;
  };
  const tur = async (n, o) => {
    const p = await buka(n, o), teks = i => p.textContent('#' + i); await p.foto(0);
    for (let i = 0; i < 8; i++) {
      await p.click('#lanjut'); const t0 = Date.now(); let ke = 0;
      while (Date.now() - t0 < 150000 && await teks('lanjut') === 'Lewati') {
        if (await p.evaluate(() => !document.getElementById('form').hidden)) { await p.foto('form'); await p.locator('#isiform').getByLabel(/diuji di simulasi/i).check(); await p.locator('#isiform').getByText('Simpan ke USB', { exact: true }).click(); await p.waitForTimeout(300); cek(n + ' formulir tersimpan di USB', await p.evaluate(() => document.getElementById('form').hidden && !!T.M.baru), await teks('catatform')); if (await p.isVisible('#form')) break; }
        const q = await p.evaluate(() => { const e = document.getElementById('tanda'), k = document.getElementById('k').getBoundingClientRect(), m = e.style.transform.match(/-?[\d.]+/g); return !e.hidden && m && [k.left + +m[0], k.top + +m[1]]; });
        const q2 = await (await p.waitForTimeout(350), p.evaluate(() => { const e = document.getElementById('tanda'), k = document.getElementById('k').getBoundingClientRect(), m = e.style.transform.match(/-?[\d.]+/g); return !e.hidden && m && [k.left + +m[0], k.top + +m[1]]; }));
        if (q && q2 && Math.hypot(q[0] - q2[0], q[1] - q2[1]) < 1.5) { if (ke++ === 0) await p.foto(i + 1 + 'a'); await (o.hasTouch ? p.touchscreen.tap(...q2) : p.mouse.click(...q2)); await p.waitForTimeout(500); }
      }
      cek(`${n} bagian ${i + 1}`, await teks('lanjut') !== 'Lewati', await teks('pesan') + ' (' + ((Date.now() - t0) / 1000).toFixed(0) + ' s)'); await p.waitForTimeout(i === 2 ? 12000 : 2500); await p.foto(i + 1 + 'b');
    }
    cek(n + ' tanpa geser samping', await p.evaluate(() => document.documentElement.scrollWidth <= innerWidth)); cek(n + ' tanpa permintaan ke luar', !p.luar.length, p.luar.join(' ')); await p.close();
  };
  const ganggu = async () => {
    const p = await buka('ganggu', { viewport: { width: 900, height: 600 } }), utuh = () => p.evaluate(() => T.X.plug[0] === 0 && !T.J.seret && T.jari.size === 0);
    await p.evaluate(() => T.J.lihat('sinyal', true)); await p.waitForTimeout(400);
    const tarik = async () => { const q = await p.evaluate(() => { const r = document.getElementById('k').getBoundingClientRect(), g = v => { const [x, y] = T.J.keLayar(v); return [x + r.left, y + r.top]; }, a = T.J.letak('w0'), c = a.clone(); c.x += 14; c.z += 7; return [g(a), g(c)]; }); await p.mouse.move(...q[0]); await p.mouse.down(); await p.mouse.move(...q[1], { steps: 4 }); return p.evaluate(() => !!T.J.seret); };
    const a = await tarik(); await p.evaluate(() => dispatchEvent(new Event('blur'))); cek('tarikan kabel yang terpotong dibatalkan', a && await utuh()); await p.mouse.up(); cek('kabel tetap di tempat', await utuh());
    await tarik(); await p.mouse.up(); cek('tarikan mencabut kabel', await p.evaluate(() => T.X.plug[0] === null)); await p.foto('-cabut');
    await p.evaluate(() => { T.M.siap(); T.J.lihat('meja', true); }); await p.mouse.move(450, 300); await p.mouse.down(); await p.mouse.move(600, 260, { steps: 4 }); await p.mouse.up(); cek('kamera bisa diputar', await p.evaluate(() => Math.abs(T.J.kini.az - 11) > 20 && T.J.zona === 'bebas')); await p.waitForTimeout(300); await p.foto('-putar');
    await p.keyboard.press('Escape'); await p.waitForTimeout(900); cek('Escape kembali ke meja', await p.evaluate(() => T.J.zona === 'meja'));
    for (const z of ['board', 'esp', 'colokan', 'kilang', 'kendali', 'dmm', 'ponsel', 'usb']) { await p.evaluate(z => T.J.lihat(z, true), z); await p.waitForTimeout(400); await p.foto('-' + z); }
    /* knob dengan roda tetikus dan tarikan, tanpa memutar kamera */
    await p.evaluate(() => { T.M.siap(); T.J.lihat('kendali', true); T.M.aksi('mode'); }); await p.waitForTimeout(700); const kn = await p.evaluate(() => { const r = document.getElementById('k').getBoundingClientRect(), [x, y] = T.J.keLayar(T.J.letak('knob')); return [x + r.left, y + r.top]; }), az = await p.evaluate(() => T.J.kini.az);
    await p.mouse.click(...kn); await p.waitForTimeout(250); await p.mouse.wheel(0, 100); await p.waitForTimeout(150); await p.mouse.wheel(0, 100); await p.waitForTimeout(150); cek('roda di atas knob menggulir menu', await p.evaluate(() => T.M.menu.di === 'menu' && T.M.menu.pilihan === 2), await p.evaluate(() => T.M.menu.di + T.M.menu.pilihan)); await p.foto('-knob');
    await p.mouse.move(...kn); await p.mouse.down(); await p.mouse.move(kn[0] + 60, kn[1], { steps: 8 }); await p.mouse.up(); cek('tarikan memutar knob, bukan kamera dan bukan menekan', await p.evaluate(a => T.M.menu.di === 'menu' && T.M.menu.pilihan > 4 && T.J.kini.az === a, az), await p.evaluate(() => T.M.menu.di + T.M.menu.pilihan));
    await p.keyboard.press('Escape'); await p.evaluate(() => T.M.siap()); await p.click('#buat'); await p.waitForTimeout(300); for (const [n, t, ok] of [['salah.json', '{"format":"lain"}', 0], ['asli.json', fs.readFileSync(__dirname + '/../konfigurasi/3-pi-lambat.json', 'utf8'), 1]]) { await p.setInputFiles('#filelain', { name: n, mimeType: 'application/json', buffer: Buffer.from(t) }); await p.waitForTimeout(300); cek('file .json dari komputer: ' + n, await p.isVisible('#form') === !ok, await p.textContent(ok ? '#pesan' : '#catatform')); }
    /* tiap tombol papan ketik bisa dipakai */
    const kosong = await p.evaluate(() => [...document.querySelectorAll('#akses button')].filter(b => !b.textContent.trim()).length); cek('kontrol papan ketik bernama', kosong === 0, await p.evaluate(() => document.querySelectorAll('#akses button').length)); await p.close();
  };
  const U = { laptop: () => tur('laptop', { viewport: { width: 1360, height: 820 } }), ponsel: () => tur('ponsel', { viewport: { width: 390, height: 760 }, hasTouch: true, isMobile: true }), rebah: () => tur('rebah', { viewport: { width: 780, height: 340 }, hasTouch: true, isMobile: true }), ganggu };
  for (const n of HANYA ? HANYA.split(',') : Object.keys(U)) await U[n]();
  await b.close(); console.log(gagal ? gagal + ' gagal' : 'semua lolos'); process.exit(gagal ? 1 : 0);
})();
