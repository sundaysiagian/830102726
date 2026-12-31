/* Uji bangku virtual di Chromium, tanpa internet.  NODE_PATH=$(npm root -g) node poc/uji/uji_bangku.js [folder tangkapan layar] */
const { chromium } = require('playwright'), fs = require('fs'), path = require('path');
const HAL = path.join(__dirname, '../bangku/index.html'), OUT = process.argv[2];
let gagal = 0;
const cek = (n, ok, d = '') => { if (!ok) gagal++; console.log((ok ? 'ok    ' : 'GAGAL ') + n + (d === '' ? '' : ' : ' + d)); };
(async () => {
  const b = await chromium.launch();
  const buka = async (n, o, kait) => {
    const c = await b.newContext(o), p = await c.newPage(), luar = [];
    p.on('pageerror', e => cek(n + ' tanpa error', false, e.message));
    let html = fs.readFileSync(HAL, 'utf8');
    if (kait) html = html.replace(/\}<\/script><\/body>/, 'window.T={X,TP,aksi,tick,lukis,berikut,ketukKabel,lepasKabel,kabel,seret:()=>seret,jari}}</script></body>');
    await c.route('**/*', r => r.request().url() === 'http://uji.lokal/' ? r.fulfill({ contentType: 'text/html', body: html }) : (luar.push(r.request().url()), r.abort()));
    await p.goto('http://uji.lokal/'); await p.waitForTimeout(600);
    p.luar = luar; p.foto = async i => OUT && p.screenshot({ path: `${OUT}/${n}${i}.png` });
    p.letak = (x, y) => p.evaluate(([x, y]) => { const s = document.getElementById('s'), v = s.viewBox.baseVal, r = s.getBoundingClientRect(); return [r.left + (x - v.x) / v.width * r.width, r.top + (y - v.y) / v.height * r.height]; }, [x, y]);
    return p;
  };
  const tur = async (n, o) => {
    const p = await buka(n, o), teks = i => p.textContent('#' + i); await p.foto(0);
    for (let i = 0; i < 6; i++) {
      await p.click('#lanjut'); const t0 = Date.now();
      while (Date.now() - t0 < 40000 && await teks('lanjut') === 'Lewati') {
        const m = await p.evaluate(() => { const c = document.querySelector('.pulse'); return c && [+c.getAttribute('cx'), +c.getAttribute('cy')]; });
        if (m) { await p.waitForTimeout(450); const q = await p.letak(...m); await (o.hasTouch ? p.touchscreen.tap(...q) : p.mouse.click(...q)); }
        await p.waitForTimeout(300);
      }
      cek(`${n} bagian ${i + 1}`, await teks('lanjut') !== 'Lewati', await teks('pesan')); await p.waitForTimeout(1200); await p.foto(i + 1);
    }
    cek(n + ' tanpa geser samping', await p.evaluate(() => document.documentElement.scrollWidth <= innerWidth));
    cek(n + ' tanpa permintaan ke luar', p.luar.length === 0, p.luar.join(' '));
  };
  const ganggu = async () => {
    const p = await buka('ganggu', { viewport: { width: 1360, height: 820 } }, true);
    const tarik = async () => { const [x, y] = await p.letak(44, 68), [u, v] = await p.letak(60, 100); await p.mouse.move(x, y); await p.mouse.down(); await p.mouse.move(u, v, { steps: 4 }); return p.evaluate(() => !!T.seret()); };
    const utuh = () => p.evaluate(() => T.X.plug[0] === 0 && !T.seret() && T.jari.size === 0);
    await p.keyboard.press('Tab'); for (let i = 0; i < 3; i++) await p.keyboard.press('Tab');
    const a = await tarik(); await p.evaluate(() => dispatchEvent(new Event('blur'))); cek('tarikan kabel yang terpotong dibatalkan', a && await utuh()); await p.mouse.up(); cek('kabel tetap di tempat setelah dilepas', await utuh());
    await tarik(); await p.mouse.up(); cek('tarikan biasa mencabut kabel', await p.evaluate(() => T.X.plug[0] === null));
    /* 300 rangkaian tindakan acak; petunjuk harus selalu membawa alat kembali ke AUTO */
    const h = await p.evaluate(() => {
      const { X, aksi, tick, berikut, ketukKabel, lukis } = T; let s = 7; const r = n => (s = (s * 48271) % 2147483647) % n;
      const A = [...document.querySelectorAll('[data-a]')].map(e => e.dataset.a), maju = t => { for (let i = 0; i < t * 20; i++) tick(.05); };
      let maks = 0; const buntu = [];
      for (let k = 0; k < 300; k++) {
        const jejak = [];
        for (let i = 0; i < 12; i++) { if (r(4) === 0) { const w = r(7); ketukKabel(w); jejak.push('w' + w); } else { const a = A[r(A.length)]; aksi(a); jejak.push(a); } maju(r(60) / 10); lukis(); }
        if (![X.P, X.cmd, X.hold, X.I, ...X.x].every(isFinite)) buntu.push('angka rusak ' + jejak);
        let n = 0, q;
        while ((q = berikut()) && n++ < 60) {
          const c = q.key;
          if (/^w\d|^x\d/.test(c)) ketukKabel(+c[1]); else if (c === 'uart') ketukKabel(6); else if (!['boot', 'init', 'tunggu'].includes(c)) aksi(c);
          maju(['boot', 'init', 'tunggu'].includes(c) ? 1 : .3);
        }
        maks = Math.max(maks, n); if (q) buntu.push(q.key + ' setelah ' + jejak);
      }
      return { maks, buntu };
    });
    cek('300 rangkaian acak selalu kembali ke AUTO', !h.buntu.length, h.buntu.length ? h.buntu.slice(0, 3).join(' | ') : 'paling banyak ' + h.maks + ' tindakan');
  };
  await Promise.all([tur('laptop', { viewport: { width: 1360, height: 820 } }), tur('ponsel', { viewport: { width: 390, height: 760 }, hasTouch: true, isMobile: true }), tur('ponsel-rebah', { viewport: { width: 780, height: 340 }, hasTouch: true, isMobile: true })]);
  await ganggu(); await b.close(); console.log(gagal ? gagal + ' gagal' : 'semua lolos'); process.exit(gagal ? 1 : 0);
})();
