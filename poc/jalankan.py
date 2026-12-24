"""Buka demo: proses pengendali, proses model kilang, lalu layar operator di browser. Proses yang mati dijalankan lagi.

    python jalankan.py            pengendali di laptop
    python jalankan.py --esp32    pengendali di ESP32 lewat USB (port dicari otomatis)
    python jalankan.py --berhenti
"""
import os
import subprocess
import sys
import time
import urllib.request
import webbrowser
from pathlib import Path

SINI = Path(__file__).resolve().parent
LOG = SINI / 'log'
URL = 'http://127.0.0.1:8790/'


def hidup():
    try:
        return urllib.request.urlopen(URL + 'data?sejak=1e9', timeout=1).status == 200
    except OSError:
        return False


class Proses:
    """Proses anak tanpa jendela. Cetakannya masuk ke log/, jadi klik di jendela hitam tidak bisa membekukannya."""
    def __init__(self, nama, *arg):
        self.nama, self.arg, self.p = nama, arg, None

    def mulai(self):
        LOG.mkdir(exist_ok=True)
        with open(LOG / (self.nama + '.txt'), 'a', encoding='utf-8') as f:
            f.write(time.strftime('\n== %Y-%m-%d %H:%M:%S\n'))
            f.flush()
            tanpa = {'creationflags': subprocess.CREATE_NO_WINDOW} if os.name == 'nt' else {}
            self.p = subprocess.Popen([sys.executable, '-u', *self.arg], cwd=str(SINI), stdin=subprocess.DEVNULL,
                                      stdout=f, stderr=subprocess.STDOUT, env=dict(os.environ, PYTHONIOENCODING='utf-8'), **tanpa)


def tulis(teks):
    print(time.strftime('%H:%M:%S'), teks, flush=True)


def main():
    if '--berhenti' in sys.argv:
        if hidup():
            urllib.request.urlopen(urllib.request.Request(URL + 'aksi', b'{"nama":"berhenti"}'), timeout=3).read()
            print('Demo dihentikan.')
        else:
            print('Demo tidak sedang berjalan.')
        time.sleep(2)
        return
    if hidup():
        print('Demo sudah berjalan. Membuka layar operator.')
        webbrowser.open(URL)
        time.sleep(2)
        return
    esp = '--esp32' in sys.argv
    kilang = Proses('kilang', 'kilang.py', *(['--serial', 'auto'] if esp else []))
    semua = [kilang] if esp else [kilang, Proses('pengendali', 'pengendali.py')]
    tulis('Memuat model kilang ...')
    for x in semua:
        x.mulai()
    terbuka, ulang = False, 0
    while True:
        if not terbuka and hidup():
            terbuka = True
            webbrowser.open(URL)
            tulis('Demo berjalan di ' + URL)
            print('\n  Jendela ini menjaga demo dan boleh diperkecil.'
                  '\n  Demo tetap berjalan walaupun jendela ini tertutup.'
                  '\n  Untuk berhenti: 4 HENTIKAN DEMO.\n', flush=True)
        for x in semua:
            k = x.p.poll()
            if k is None:
                continue
            if k == 0 and terbuka:                          # diminta berhenti
                for y in semua:                             # jangan sisakan pengendali lama untuk demo berikutnya
                    if y.p.poll() is None:
                        y.p.terminate()
                tulis('Demo berhenti.')
                time.sleep(2)
                return
            ulang += 1
            tulis('Proses %s berhenti (kode %s), dijalankan lagi.' % (x.nama, k))
            if ulang > 5:
                input('Demo tidak bisa bertahan. Lihat aplikasi\\log\\%s.txt. Tekan Enter.' % x.nama)
                return
            time.sleep(1)
            x.mulai()
        time.sleep(0.5)


if __name__ == '__main__':
    main()
