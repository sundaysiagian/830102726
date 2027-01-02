const { chromium } = require('playwright'), fs = require('fs'), path = require('path');
const [, , sini, keluar] = process.argv, url = 'file://' + path.join(sini, 'Formulir-Konfigurasi.html');
const cek = (a, b) => { if (!a) throw Error('GAGAL: ' + b); };
(async () => {
  const br = await chromium.launch(), cx = await br.newContext({ offline: true, acceptDownloads: true, viewport: { width: 1280, height: 860 } });
  const p = await cx.newPage(), galat = [];
  p.on('pageerror', e => galat.push(String(e))); p.on('console', m => m.type() === 'error' && galat.push(m.text())); p.on('dialog', d => d.accept());
  const foto = n => process.env.FOTO && p.screenshot({ path: path.join(process.env.FOTO, n + '.png') });
  const ekspor = async n => { const t = p.waitForEvent('download', { timeout: 5000 }); await p.click('#export'); const d = await t; const f = path.join(keluar, n + '.json'); await d.saveAs(f); return [f, d.suggestedFilename()]; };
  const ditolak = async (isi, kunci, pola) => {
    const lama = await p.inputValue('#' + kunci); await p.fill('#' + kunci, isi);
    const t = await p.textContent('#k-' + kunci), salah = await p.getAttribute('#' + kunci, 'aria-invalid');
    cek(salah === 'true' && pola.test(t), kunci + '=' + isi + ' -> ' + t); await p.fill('#' + kunci, lama);
  };
  await p.goto(url); await foto('1-awal');
  await p.click('#export'); cek(/belum dibuat/.test(await p.textContent('#hasil')), 'export tertahan sebelum diuji');
  await p.check('#diuji'); const [, nama] = await ekspor('contoh'); cek(/^contoh-setpoint-155-6-c-v2-[0-9A-F]{8}\.json$/.test(nama), nama); await foto('2-export');
  await ditolak('-154', 'sp', /−155/); await ditolak('0', 'kc', /lebih dari 0/); await ditolak('-1', 'ti', /lebih dari 0/);
  await ditolak('', 'laju', /Wajib/); await ditolak('abc', 'laju', /angka/); await ditolak('10.000', 'tahan_ms', /Titik/); await ditolak('20', 'u_maks', /terendah/);
  await ditolak('60', 'u_awal', /antara/); await ditolak('-170', 'y_min', /sensor/); await ditolak('1,5', 'versi', /bulat/); await ditolak('1', 'versi', /lebih tinggi/);
  await ditolak('operator dummy', 'pemeriksa', /orang lain/); await ditolak('1e99', 'kc', /angka/); await ditolak('0', 'umur_ms', /lebih dari 0/); await ditolak('1000001', 'pulih_ms', /besar/);
  cek(!await p.isChecked('#diuji'), 'centang uji gugur setelah nilai berubah');
  // impor
  await p.setInputFiles('#fimpor', path.join(sini, 'contoh/H-cs-instrumen.csv')); await p.waitForFunction(() => /instrumen/.test(document.querySelector('#formulir').shadowRoot.getElementById('asal').textContent));
  cek(/68 angka|dari 68/.test(await p.textContent('#ubah')), 'perubahan H tampil'); await p.check('#diuji'); const [fi, ni] = await ekspor('impor'); await foto('3-impor');
  const j = JSON.parse(fs.readFileSync(path.join(sini, 'contoh/H-cs-acuan.json')));
  const tolakImpor = async (o, pola) => { await p.setInputFiles('#fimpor', { name: 'uji.json', mimeType: 'application/json', buffer: Buffer.from(typeof o === 'string' ? o : JSON.stringify(o)) }); await p.waitForFunction(s => new RegExp(s).test(document.querySelector('#formulir').shadowRoot.getElementById('gsoc').textContent), pola.source, { timeout: 3000 }).catch(() => cek(0, 'impor ' + pola)); };
  await tolakImpor({ ...j, H: j.H.slice(0, 3) }, /3 baris/); await tolakImpor({ ...j, H: j.H.map(r => r.slice(1)) }, /berisi 16/); await tolakImpor({ ...j, cs: undefined }, /sekaligus/);
  await tolakImpor({ ...j, cs: [1, 2, null, 4] }, /kosong/); await tolakImpor({ ...j, y: ['X', ...j.y.slice(1)] }, /tidak cocok/); await tolakImpor('{"H":', /rusak/);
  // urutan pengukuran dibalik tetap menghasilkan H yang sama
  const h0 = await p.textContent('#h2'); const sp = JSON.parse(fs.readFileSync(fi)).soc;
  await p.setInputFiles('#fimpor', { name: 'balik.json', mimeType: 'application/json', buffer: Buffer.from(JSON.stringify({ y: [...j.y].reverse(), H: sp.H.map(r => [...r].reverse()), cs: sp.cs })) });
  await p.waitForFunction(() => /balik/.test(document.querySelector('#formulir').shadowRoot.getElementById('asal').textContent)); cek(await p.textContent('#h2') === h0, 'urutan pengukuran');
  // buka file yang utuh, lalu yang diubah
  await p.setInputFiles('#fbuka', fi); await p.waitForFunction(() => /cocok/.test(document.querySelector('#formulir').shadowRoot.getElementById('kabar').textContent));
  const r = JSON.parse(fs.readFileSync(fi)); r.pengendali.kc = 9; await p.setInputFiles('#fbuka', { name: 'ubah.json', mimeType: 'application/json', buffer: Buffer.from(JSON.stringify(r)) });
  await p.waitForFunction(() => /Hash tidak cocok/.test(document.querySelector('#formulir').shadowRoot.getElementById('kabar').textContent));
  // draf
  await p.fill('#kc', 'x'); const td = p.waitForEvent('download'); await p.click('#draf'); const dr = path.join(keluar, 'draf.json'); await (await td).saveAs(dr);
  await p.click('#kosong').catch(() => {}); await p.reload(); await p.setInputFiles('#fbuka', dr); await p.waitForFunction(() => /Draf/.test(document.querySelector('#formulir').shadowRoot.getElementById('kabar').textContent));
  cek(await p.inputValue('#kc') === 'x' && !JSON.parse(fs.readFileSync(dr)).hash, 'draf');
  // bawaan dan pecahan
  await p.reload(); await p.click('#kosong'); await foto('4-bawaan');
  for (const [k, v] of Object.entries({ nama: 'Bawaan', pembuat: 'A', pemeriksa: 'B', alasan: 'Uji' })) await p.fill('#' + k, v);
  await p.check('#diuji'); await ekspor('bawaan'); cek(await p.isVisible('#sama'), 'bawaan tanpa perbedaan');
  for (const [k, v] of Object.entries({ versi: '3', sp: '−155,37', kc: '3,1415926', ti: '12.7', laju: ',65' })) await p.fill('#' + k, v);
  await p.check('#diuji'); await ekspor('pecahan');
  for (const [n, w, h] of [['5-ponsel', 360, 780]]) { await p.setViewportSize({ width: w, height: h }); await p.fill('#kc', '0'); await foto(n); cek(await p.evaluate(() => document.documentElement.scrollWidth <= innerWidth), 'lebar ' + w); }
  cek(!galat.length, galat.join('; ')); await br.close();
})().catch(e => { console.error(e); process.exit(1); });
