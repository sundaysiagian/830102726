"""Rakit formulir konfigurasi tanpa internet.

    python3 poc/formulir/bangun.py

formulir.mjs                 modul buatFormulir(root, {simpan, awal, tombol}) untuk dipasang di alat uji virtual
Formulir-Konfigurasi.html    satu halaman yang berdiri sendiri
"""
import base64
import json
import sys
from pathlib import Path

SINI = Path(__file__).resolve().parent
sys.path[:0] = [str(SINI), str(SINI.parent)]
import protokol as P  # noqa: E402
from ekspor_h_cs import ambil  # noqa: E402


def rakit():
    huruf = ''.join("@font-face{font-family:Barlow;font-weight:%d;src:url(data:font/woff2;base64,%s) format('woff2')}"
                    % (w, base64.b64encode((SINI / 'huruf' / ('Barlow-%d.woff2' % w)).read_bytes()).decode())
                    for w in (500, 600, 700))
    soc = ambil()
    bawaan = dict(pengendali=dict(P.KONFIG, u_awal=40.8), soc=dict(H=soc['H'], cs=soc['cs']), y=soc['y'], sumber='model kilang v10')
    baca = lambda n: (SINI / n).read_text(encoding='utf-8')  # noqa: E731
    js = (baca('formulir.js').replace('/*BAWAAN*/null', json.dumps(bawaan)).replace("/*CSS*/''", json.dumps(baca('formulir.css')))
          .replace("/*ISI*/''", json.dumps(baca('formulir.isi.html'))))
    modul = '// Dibuat oleh bangun.py. Jangan disunting; sunting formulir.js, .css, dan .isi.html.\n' + js
    return modul, baca('formulir.html').replace('/*HURUF*/', huruf).replace('/*JS*/', js.replace('export function', 'function'))


if __name__ == '__main__':
    for nama, teks in zip(('formulir.mjs', 'Formulir-Konfigurasi.html'), rakit()):
        (SINI / nama).write_text(teks, encoding='utf-8')
        print('Tersimpan:', SINI / nama, len(teks) // 1024, 'kB')
