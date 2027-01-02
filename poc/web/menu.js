/* Menu knob putar (rotary encoder dengan tombol tekan): putar = gulir atau ubah nilai, tekan = pilih atau kirim.
 * Dipakai bersama oleh alat uji virtual 3D dan layar operator di laptop. Tidak tahu apa-apa tentang tampilan.
 * alat: { mode(), perintah: [{ id, n, t, u, d, min, maks, langkah, baca() }], file() -> [{ nama }], file_kini(),
 *         kirim(id, nilai) -> teks penolakan atau '', muat(i), halaman(arah), pesan(teks) } */
const f = (x, d) => x.toFixed(d).replace('.', ',').replace('-', '−');
const LEBAR = 15, BATAL_S = 30;

export function buatMenu(alat) {
  let di = 'layar', i = 0, j = 0, v = 0, sentuh = 0, modeLalu = '';
  const P = alat.perintah, isi = () => [...P, { n: 'Konfigurasi', aksi: 'file' }, { n: 'Kembali', aksi: 'kembali' }];
  const rata = (a, b, w) => a.slice(0, w - 1 - b.length).padEnd(w - b.length) + b, potong = s => s.length > LEBAR ? s.slice(0, LEBAR) : s;
  const jendela = (a, k) => { const m = Math.min(Math.max(0, k - 1), Math.max(0, a.length - 4)); return a.slice(m, m + 4).map((s, q) => potong((m + q === k ? '>' : ' ') + s)); };
  /* dua nama yang awalnya sama dibedakan dengan empat digit akhir hash */
  const daftarFile = () => { const a = alat.file(), p = a.map(z => z.nama.slice(0, LEBAR - 2)); return [...a.map((z, q) => z.hash && p.indexOf(p[q]) !== p.lastIndexOf(p[q]) ? z.nama.slice(0, LEBAR - 7) + ' ' + z.hash.slice(-4) : z.nama), 'Kembali']; };
  const tutup = () => { di = 'layar'; };
  function jaga(t) { // mode berubah atau lama tidak disentuh: nilai yang belum dikirim dibuang
    const m = alat.mode();
    if (m !== modeLalu) { modeLalu = m; if (di !== 'layar') { tutup(); } }
    if (di !== 'layar' && t - sentuh > BATAL_S) { if (di === 'ubah') alat.pesan('Nilai tidak dikirim, menu ditutup.'); tutup(); }
  }
  return {
    get di() { return di; }, get pilihan() { return di === 'file' ? j : i; }, get nilai() { return v; }, get id() { return P[i]?.id; }, tutup, jaga,
    putar(arah, t) {
      jaga(t); sentuh = t; const a = Math.sign(arah);
      if (di === 'menu') i = Math.min(isi().length - 1, Math.max(0, i + a));
      else if (di === 'file') j = Math.min(daftarFile().length - 1, Math.max(0, j + a));
      else if (di === 'ubah') { const p = P[i]; v = Math.min(p.maks, Math.max(p.min, Math.round((v + a * p.langkah) / p.langkah) * p.langkah)); }
      else alat.halaman(a);
    },
    tekan(t) {
      jaga(t); sentuh = t; const m = alat.mode();
      if (di === 'layar') {
        if (m === 'MANUAL') { di = 'menu'; i = 0; alat.pesan('Putar untuk memilih perintah, lalu tekan.'); }
        else if (m === 'FAULT') { di = 'file'; j = Math.max(0, alat.file_kini()); alat.pesan('Putar untuk memilih file konfigurasi, lalu tekan.'); }
        else alat.pesan(m === 'AUTO' ? 'Di AUTO, knob hanya mengganti tampilan. Pindah ke MANUAL untuk memberi perintah.' : 'Knob belum bisa memberi perintah di mode ' + (m || 'ini') + '.');
      } else if (di === 'menu') {
        const p = isi()[i];
        if (p.aksi === 'kembali') tutup(); else if (p.aksi === 'file') { di = 'file'; j = Math.max(0, alat.file_kini()); alat.pesan('Putar untuk memilih file konfigurasi, lalu tekan.'); }
        else { di = 'ubah'; v = Math.min(p.maks, Math.max(p.min, p.baca())); alat.pesan('Putar untuk mengubah ' + p.t + ', lalu tekan untuk mengirim.'); }
      } else if (di === 'ubah') {
        const p = P[i], tolak = alat.kirim(p.id, v); di = 'menu';
        alat.pesan(tolak || 'Terkirim: ' + p.t + ' ' + f(v, p.d) + ' ' + p.u + '.');
      } else if (j >= alat.file().length) { di = m === 'MANUAL' ? 'menu' : 'layar'; } else { const k = j; tutup(); alat.muat(k); }
    },
    /* empat baris untuk layar kecil, atau null bila layar biasa yang tampil */
    baris(t) {
      jaga(t);
      if (di === 'menu') return jendela(isi().map(p => p.aksi ? p.n : rata(p.n, f(p.baca(), p.d), LEBAR - 1)), i);
      if (di === 'file') return jendela(daftarFile().map((n, q) => (q === alat.file_kini() ? '*' : '') + n), j);
      if (di === 'ubah') { const p = P[i]; return [potong(p.n), 'kini ' + f(p.baca(), p.d) + ' ' + p.u, 'baru ' + f(v, p.d) + ' ' + p.u, 'tekan = kirim']; }
      return null;
    } };
}
