"""Rakit paket Windows siap pakai (tanpa instalasi, tanpa internet).

    python3 bangun.py --python <folder Python 3.12 Windows> --wheel <folder wheel win_amd64> --esp32 <firmware .bin> --keluar <folder>

Perlu gcc dan x86_64-w64-mingw32-gcc. Python Windows: paket nuget `python` 3.12.10 (folder tools).
Wheel: numpy 2.2.6, pyserial 3.5, esptool 4.8.1 beserta dependensinya.
"""
import argparse
import shutil
import subprocess
import tarfile
import zipfile
from pathlib import Path

SINI = Path(__file__).resolve().parent
EMU = SINI.parent / 'model' / 'emulator'
V10 = SINI.parent / 'model' / 'v10' / 'results'
BAT = '@echo off\r\ncd /d "%~dp0aplikasi"\r\n..\\python\\python.exe {}\r\n'


def kompilasi():
    c = str(SINI / 'kendali' / 'kendali.c')
    f = ['-O2', '-Wall', '-Wextra', '-shared']
    subprocess.run(['gcc', *f, '-fPIC', '-o', str(SINI / 'kendali' / 'libkendali.so'), c, '-lm'], check=True)
    subprocess.run(['x86_64-w64-mingw32-gcc', *f, '-static', '-o', str(SINI / 'kendali' / 'kendali.dll'), c, '-lm'], check=True)


def main():
    ap = argparse.ArgumentParser()
    for n in ('python', 'wheel', 'esp32', 'keluar'):
        ap.add_argument('--' + n, type=Path)
    a = ap.parse_args()
    kompilasi()
    if a.keluar is None:
        return
    out = a.keluar
    if out.exists():
        shutil.rmtree(out)
    py, ap_ = out / 'python', out / 'aplikasi'
    shutil.copytree(a.python, py, ignore=shutil.ignore_patterns(
        'test', 'tests', 'idlelib', 'tkinter', 'turtledemo', 'ensurepip', 'include', 'libs', '__pycache__', 'site-packages',
        '_tkinter*', 'tcl*', 'tk8*', '_test*', 'lib2to3'))
    sp = py / 'Lib' / 'site-packages'
    sp.mkdir(parents=True)
    for w in sorted(a.wheel.iterdir()):
        if w.suffix == '.whl':
            zipfile.ZipFile(w).extractall(sp)
        elif w.name.endswith('.tar.gz'):                  # paket murni Python tanpa wheel
            with tarfile.open(w) as t:
                akar = t.getnames()[0].split('/')[0]
                nama = akar.rsplit('-', 1)[0]
                for m in t.getmembers():
                    if m.isfile() and m.name.startswith('%s/%s/' % (akar, nama)):
                        f = sp / m.name[len(akar) + 1:]
                        f.parent.mkdir(parents=True, exist_ok=True)
                        f.write_bytes(t.extractfile(m).read())
    for t in list(sp.rglob('tests')):
        shutil.rmtree(t, ignore_errors=True)
    for f in ('jalankan.py', 'kilang.py', 'kilang_model.py', 'pengendali.py', 'protokol.py', 'periksa.py',
              'windows_bantu.py', 'web/index.html', 'web/menu.js', 'data/awal.json', 'kendali/kendali.dll', 'kendali/kendali.c',
              'kendali/kendali.h', 'esp32/main/main.c'):
        (ap_ / f).parent.mkdir(parents=True, exist_ok=True)
        shutil.copy(SINI / f, ap_ / f)
    shutil.copytree(SINI / 'konfigurasi', ap_ / 'konfigurasi', ignore=shutil.ignore_patterns('impor-*', '__pycache__'))
    (ap_ / 'model' / 'emulator' / 'data').mkdir(parents=True)
    (ap_ / 'model' / 'v10' / 'results').mkdir(parents=True)
    for f in ('emu.py', 'fallback.py', 'data/calibration.json', 'data/tables.npz', 'data/v10_opt.json'):
        shutil.copy(EMU / f, ap_ / 'model' / 'emulator' / f)
    for f in ('rga.json', 'dynamics.json'):
        shutil.copy(V10 / f, ap_ / 'model' / 'v10' / 'results' / f)
    shutil.copy(SINI / 'bangku' / 'index.html', out / 'ALAT UJI VIRTUAL.html')
    shutil.copy(SINI / 'bangku3d' / 'index.html', out / 'ALAT UJI VIRTUAL 3D.html')
    shutil.copy(SINI / 'formulir' / 'Formulir-Konfigurasi.html', out / 'FORMULIR KONFIGURASI.html')
    shutil.copy(a.esp32, ap_ / 'esp32' / 'poc_kendali_esp32.bin')
    for nama, isi in (('1 MULAI DEMO.bat', 'jalankan.py'), ('2 PERIKSA DEMO.bat', 'periksa.py'),
                      ('3 MULAI DEMO ESP32.bat', 'jalankan.py --esp32'),
                      ('4 HENTIKAN DEMO.bat', 'jalankan.py --berhenti'),
                      ('PASANG KE ESP32 (sekali saja).bat', '-m esptool --chip esp32 --baud 460800 write_flash 0x0 '
                       'esp32\\poc_kendali_esp32.bin\r\npause')):
        (out / nama).write_bytes(BAT.format(isi).encode())
    n = sum(f.stat().st_size for f in out.rglob('*') if f.is_file())
    print(out, '%.0f MB, %d file' % (n / 1e6, sum(f.is_file() for f in out.rglob('*'))))


if __name__ == '__main__':
    main()
