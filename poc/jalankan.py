"""Buka demo: proses pengendali, proses model kilang, lalu layar operator di browser.

    python jalankan.py            pengendali di laptop
    python jalankan.py --esp32    pengendali di ESP32 lewat USB (port dicari otomatis)
"""
import os
import subprocess
import sys
import time
import urllib.request
import webbrowser
from pathlib import Path

SINI = Path(__file__).resolve().parent
URL = 'http://127.0.0.1:8790/'


def hidup():
    try:
        return urllib.request.urlopen(URL + 'data?sejak=1e9', timeout=1).status == 200
    except OSError:
        return False


def buka(*arg):
    baru = {'creationflags': subprocess.CREATE_NEW_CONSOLE} if os.name == 'nt' else {}
    return subprocess.Popen([sys.executable, *arg], cwd=str(SINI), **baru)


def main():
    if hidup():
        print('Demo sudah berjalan. Membuka layar operator.')
        webbrowser.open(URL)
        return
    esp = '--esp32' in sys.argv
    print('Memuat model kilang ...')
    k = buka('kilang.py', *(['--serial', 'auto'] if esp else []))
    if not esp:
        buka('pengendali.py')
    for _ in range(60):
        time.sleep(0.5)
        if hidup():
            break
        if k.poll() is not None:
            break
    if not hidup():
        input('Demo tidak bisa mulai. Tutup jendela demo yang lama, lalu coba lagi. Tekan Enter.')
        return
    webbrowser.open(URL)
    print('Demo berjalan di', URL)
    print('Untuk berhenti: tutup jendela BOARD KILANG' + ('.' if esp else ' dan BOARD PENGENDALI.'))
    time.sleep(3)


if __name__ == '__main__':
    main()
