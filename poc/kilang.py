"""Board kilang versi laptop: model kilang real-time, panel gangguan, log, dan layar operator (http://127.0.0.1:8790).

    python kilang.py                 pengendali = proses pengendali.py lewat TCP lokal
    python kilang.py --serial auto   pengendali = ESP32 lewat USB (atau --serial COM5)
"""
import argparse
import csv
import json
import math
import os
import re
import socket
import sys
import threading
import time
from collections import deque
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlparse

import windows_bantu
import protokol as P
from kilang_model import DT, SINYAL, Kilang

SINI = Path(__file__).resolve().parent
BATAS_T = -155.0                       # T_LNG terbesar yang boleh (spesifikasi produk)
KOLOM = ['t_s', 'jam', 'mode', 'T_LNG_proses_C', 'T_LNG_terbaca_C', 'setpoint_C', 'perintah_MW', 'daya_terpakai_MW',
         'T_LNG_perintah_ditahan_C', 'gas_persen', 'bias_K', 'noise_K', 'kabel_putus', 'kompresor_macet',
         'umur_data_ms', 'bolak_balik_ms', 'hitung_model_ms']
FOLDER_KONFIG = SINI / 'konfigurasi'
MAKS_FILE, MAKS_JUMLAH = 64 * 1024, 100


# ---------------------------------------------------------------------------------------- file konfigurasi
def baca_konfig(b):
    """Periksa susunan file konfigurasi. Hash yang tidak cocok tetap lolos: yang menolaknya kendali.c."""
    if len(b) > MAKS_FILE:
        raise ValueError('ukuran file lebih dari 64 kB')
    try:
        m = json.loads(b.decode('utf-8-sig'))
    except (ValueError, RecursionError):
        raise ValueError('isi file bukan JSON yang sah') from None
    if not isinstance(m, dict) or m.get('format') != 'konfigurasi-alat-uji':
        raise ValueError("format file bukan 'konfigurasi-alat-uji'")
    nama, k, h = m.get('nama'), m.get('pengendali'), m.get('hash')
    if not isinstance(nama, str) or not 1 <= len(nama.strip()) <= 40 or not nama.isprintable():
        raise ValueError('nama harus 1 sampai 40 karakter')
    if not isinstance(k, dict):
        raise ValueError("bagian 'pengendali' tidak ada")
    for n in P.KONFIG:
        v = k.get(n)
        try:
            ok = type(v) in (int, float) and math.isfinite(v) and P.floats(v)
        except OverflowError:                      # di luar jangkauan float32
            ok = False
        if not ok:
            raise ValueError('nilai %s tidak ada atau bukan angka yang sah' % n)
    if not isinstance(h, str) or not re.fullmatch('[0-9A-Fa-f]{8}', h):
        raise ValueError('hash harus 8 digit heksadesimal')
    return dict(nama=nama.strip(), nilai={n: float(k[n]) for n in P.KONFIG}, hash=h.upper(), soc='soc' in m)


_ingat = {}


def daftar_konfig():
    """File di konfigurasi/ urut nama file, dibaca ulang bila berubah. File yang tidak terbaca dilewati."""
    out = []
    for p in sorted(FOLDER_KONFIG.glob('*.json'), key=lambda p: p.name):
        try:
            st = p.stat()
            cap = (st.st_mtime_ns, st.st_size)
            if _ingat.get(p.name, (None,))[0] != cap:
                try:
                    if st.st_size > MAKS_FILE:
                        raise ValueError
                    _ingat[p.name] = cap, dict(baca_konfig(p.read_bytes()), file=p.name)
                except ValueError:
                    _ingat[p.name] = cap, None
            if _ingat[p.name][1]:
                out.append(_ingat[p.name][1])
        except OSError:
            pass
    return out


def simpan_konfig(b):
    """Simpan file kiriman halaman. Nama file dibuat di sini; awalan impor- menaruhnya setelah file bawaan."""
    k = baca_konfig(b)
    FOLDER_KONFIG.mkdir(exist_ok=True)
    ada = list(FOLDER_KONFIG.glob('*.json'))
    for p in ada:
        if p.stat().st_size == len(b) and p.read_bytes() == b:
            return k, p.name
    if len(ada) >= MAKS_JUMLAH:
        raise ValueError('folder konfigurasi sudah berisi %d file' % MAKS_JUMLAH)
    slug = re.sub('[^a-z0-9]+', '-', k['nama'].lower()).strip('-') or 'tanpa-nama'
    for i in range(1, MAKS_JUMLAH + 2):
        try:
            with open(FOLDER_KONFIG / ('impor-%s%s.json' % (slug, '-%d' % i if i > 1 else '')), 'xb') as f:
                f.write(b)
            return k, Path(f.name).name
        except FileExistsError:
            pass
    raise ValueError('nama ini sudah dipakai terlalu banyak file')


# ------------------------------------------------------------------------------------------------ link
class LinkTCP:
    nama = 'proses terpisah di laptop ini (TCP lokal)'
    esp32 = False

    def __init__(self, port):
        self.s = socket.socket()
        self.s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR if sys.platform != 'win32' else socket.SO_KEEPALIVE, 1)
        self.s.bind(('127.0.0.1', port))       # gagal bila demo lain masih berjalan
        self.s.listen(1)
        self.c = None

    def baca(self):
        if self.c is None:
            c, _ = self.s.accept()
            c.setsockopt(socket.IPPROTO_TCP, socket.TCP_NODELAY, 1)
            self.c = c
        c = self.c
        if c is None:                              # thread pengirim baru saja menutup sambungan
            return b''
        try:
            b = c.recv(4096)
        except OSError:
            b = b''
        if not b:
            self.tutup()
        return b

    def kirim(self, b):
        c = self.c
        if c is None:
            return
        try:
            c.sendall(b)
        except OSError:
            self.tutup()

    def tutup(self):
        c, self.c = self.c, None
        if c is not None:
            c.close()


class LinkSerial:
    esp32 = True
    VID = {0x10C4: 'CP210x', 0x1A86: 'CH340', 0x0403: 'FTDI', 0x303A: 'Espressif'}

    def __init__(self, port):
        self.port = port
        self.s = None
        self.nama = 'ESP32 lewat USB'

    def baca(self):
        import serial
        from serial.tools import list_ports
        if self.s is None:
            port = self.port
            if port == 'auto':
                ada = [p.device for p in list_ports.comports() if p.vid in self.VID]
                port = ada[0] if ada else None
            if port is None:
                time.sleep(0.5)
                return b''
            try:
                s = serial.Serial()
                s.port, s.baudrate, s.timeout, s.write_timeout = port, 460800, 0.005, 0.05
                s.dtr = s.rts = False              # supaya ESP32 tidak tertahan di reset
                s.open()
            except (OSError, serial.SerialException):
                time.sleep(0.5)
                return b''
            self.s, self.nama = s, 'ESP32 lewat USB (%s)' % port
        s = self.s
        if s is None:                              # thread pengirim baru saja menutup port
            return b''
        try:
            return s.read(max(1, s.in_waiting))
        except Exception:                          # noqa: BLE001  kabel USB dicabut, atau port ditutup thread pengirim
            self.tutup()
            return b''

    def kirim(self, b):
        s = self.s
        if s is None:
            return
        try:
            s.write(b)
        except Exception:                          # noqa: BLE001  kabel USB dicabut
            self.tutup()

    def tutup(self):
        s, self.s = self.s, None
        if s is not None:
            try:
                s.close()
            except Exception:                      # noqa: BLE001
                pass


# ------------------------------------------------------------------------------------------------ demo
class Demo:
    def __init__(self, link, folder):
        self.link = link
        self.kunci = threading.RLock()
        self.kilang = Kilang()
        awal = SINI / 'data' / 'awal.json'
        if awal.exists():
            a = json.loads(awal.read_text())
            self.kilang.pasang(a)
        bawaan = dict(nama='Bawaan program', file='', nilai=P.KONFIG, hash='%08X' % P.hash_konfig(P.KONFIG), soc=False)
        self.kini = (daftar_konfig() or [bawaan])[0]   # file yang dipakai
        self.baik = bawaan                         # file terakhir yang diterima pengendali
        self.nasib = ''                            # '' belum dijawab, 'diterima', atau alasan penolakan
        self.terkirim = False
        self.sp = self.kini['nilai']['sp']
        self.cadangan = Kilang()                   # dimuat di awal: memuat tabel saat demo menahan frame > 200 ms
        self.pembanding = None
        self.bias = self.noise = 0.0
        self.putus = self.macet = False
        self.t_putus = None
        self.d4 = {}
        self.t_d4 = 0.0
        self.mode = None
        self.w_masuk = None
        self.seq = 0
        self.rx = P.Penerima()
        self.t_kirim = {}
        self.t_d1 = 0.0
        self.rtt = deque(maxlen=600)
        self.hitung = deque(maxlen=1200)
        self.telat = 0
        self.peristiwa = []
        self.riwayat = deque(maxlen=9000)          # 15 menit pada 10 Hz
        self.t0 = time.perf_counter()
        self.auto_sejak = None
        self.hasil = dict(auto_terlama_s=0.0, backup_ms=None, fault_s=None, log=False)
        self.t_backup = None
        self.t_konfig = 0.0
        folder.mkdir(parents=True, exist_ok=True)
        cap = time.strftime('%Y%m%d-%H%M%S')
        self.f_log = folder / ('log-%s.csv' % cap)
        self.f_per = folder / ('peristiwa-%s.csv' % cap)
        self.fh = open(self.f_log, 'w', newline='', encoding='utf-8')
        self.csv = csv.writer(self.fh)
        self.csv.writerow(KOLOM)
        self.f_per.write_text('t_s,jam,peristiwa\n', encoding='utf-8')
        self.catat('Model kilang mulai; pengendali: ' + link.nama)

    def t(self):
        return time.perf_counter() - self.t0

    def catat(self, teks):
        teks = re.sub(r'(\d)\.(\d)', r'\1,\2', teks)       # koma desimal
        p = dict(t=round(self.t(), 2), jam=time.strftime('%H:%M:%S'), teks=teks)
        self.peristiwa.append(p)
        with open(self.f_per, 'a', encoding='utf-8') as f:
            f.write('%.2f,%s,"%s"\n' % (p['t'], p['jam'], teks.replace('"', '""')))

    # ---- frame
    def kirim(self, jenis, data):
        with self.kunci:
            b = P.frame(self.seq, jenis, data)
            self.seq = (self.seq + 1) & 0xFF
        self.link.kirim(b)

    def tombol(self, kode, nilai=0.0):
        self.kirim(P.TOMBOL, P.floats(float(kode), float(nilai)))

    def terima(self):
        while True:
            b = self.link.baca()
            if not b:
                continue
            t = time.perf_counter()
            for _, jenis, d in self.rx.masuk(b):
                with self.kunci:
                    if jenis == P.D2 and not self.putus:
                        self.w_masuk = d[0]
                        if self.t_d1:
                            self.rtt.append((t - self.t_d1) * 1e3)
                            self.t_d1 = 0.0
                    elif jenis == P.D4 and len(d) == len(P.D4_NAMA):
                        self.status(dict(zip(P.D4_NAMA, d)), t)

    def status(self, d, t):
        lama, baru = self.mode, P.MODE[int(d['mode'])]
        self.d4, self.t_d4 = d, t
        if baru == 'INIT' and not self.putus and t - self.t_konfig > 0.3:
            self.t_konfig = t
            self.sp, self.terkirim = self.kini['nilai']['sp'], True
            self.kirim(P.D3, P.data_konfig(self.kini['nilai'], int(self.kini['hash'], 16)))
            self.tombol(P.T_MV, self.kilang.w)     # lanjut dari perintah yang sedang ditahan, tanpa lonjakan
        if self.terkirim and baru in ('MANUAL', 'FAULT'):
            self.terkirim, k = False, self.kini
            if baru == 'MANUAL':
                self.baik, self.nasib = k, 'diterima'
            else:
                self.nasib = 'ditolak: ' + ('nilainya tidak wajar' if P.hash_konfig(k['nilai']) == int(k['hash'], 16) else 'hash tidak cocok')
            self.catat('Konfigurasi %s, hash %s, %s' % (k['nama'], k['hash'], self.nasib))
        if baru == lama:
            return
        self.mode = baru
        teks = 'Mode %s → %s' % (lama or '–', baru)
        if baru == 'BACKUP':
            self.t_backup = t
            teks += ', umur data %.0f ms' % d['umur_trip_ms']
            if self.t_putus is not None:
                self.hasil['backup_ms'] = (t - self.t_putus) * 1e3
                teks += ', %.0f ms sejak kabel putus' % self.hasil['backup_ms']
        if baru == 'FAULT' and lama == 'BACKUP' and self.t_backup:
            self.hasil['fault_s'] = t - self.t_backup
            teks += ', %.1f s di BACKUP' % self.hasil['fault_s']
        self.auto_sejak = t if baru == 'AUTO' else None
        self.catat(teks)

    # ---- jadwal real-time
    def jalan(self):
        n = 0
        nxt = time.perf_counter()
        while True:
            t1 = time.perf_counter()
            with self.kunci:
                g = {}
                if self.bias or self.noise:
                    g['T_LNG'] = {'bias': self.bias, 'noise': self.noise}
                if self.macet:
                    g['stuck.W.SR1'] = True
                k = self.kilang
                k.maju(self.w_masuk, g)
                hit = time.perf_counter() - t1
                if self.pembanding is not None:
                    self.pembanding.gas = k.gas
                    self.pembanding.maju()
                self.hitung.append(hit * 1e3)
                y = k.y
                if self.d4 and t1 - self.t_d4 > 1.0 and self.mode is not None:
                    self.mode = None
                    self.auto_sejak = None
                    self.catat('Pengendali tidak menjawab; kilang menahan perintah terakhir')
                if self.auto_sejak is not None:
                    self.hasil['auto_terlama_s'] = max(self.hasil['auto_terlama_s'], t1 - self.auto_sejak)
                if n % 2 == 0:
                    if not self.putus:
                        self.t_d1 = time.perf_counter()
                        self.kirim(P.D1, P.floats(*[y[s] for s in SINYAL]))
                    self.rekam(y, hit)
            n += 1
            nxt += DT
            sisa = nxt - time.perf_counter()
            if sisa > 0:
                time.sleep(sisa)
            else:
                self.telat += 1
                if sisa < -1.0:                    # laptop sempat tidur: jangan mengejar
                    nxt = time.perf_counter()

    def rekam(self, y, hit):
        k = self.kilang
        umur = self.d4.get('umur_ms', -1) if self.d4 else -1
        r = [round(self.t(), 2), self.mode or 'PUTUS', round(k.t_proses, 4), round(y['T_LNG'], 4), self.sp, round(k.w, 3),
             round(k.w_terpakai, 3), None if self.pembanding is None else round(self.pembanding.t_proses, 4), int(self.putus)]
        self.riwayat.append(r)
        self.csv.writerow([r[0], time.strftime('%H:%M:%S'), r[1], r[2], r[3], r[4], r[5], r[6],
                           '' if r[7] is None else r[7], round(k.gas * 100, 2), self.bias, self.noise, int(self.putus),
                           int(self.macet), round(umur, 1), round(self.rtt[-1], 2) if self.rtt else '', round(hit * 1e3, 3)])
        if len(self.riwayat) % 10 == 0:
            self.fh.flush()

    # ---- perintah dari layar
    def reset(self):
        self.nasib, self.terkirim, self.t_konfig = '', False, 0.0
        self.tombol(P.T_RESET)

    def manual(self, v):
        self.tombol(P.T_MV, v)
        self.catat('Perintah manual %.2f MW' % v)

    def aksi(self, nama, nilai):
        """Hasil: '' bila dijalankan, atau alasan penolakan. ValueError bila perintahnya tidak dikenal."""
        batas = self.baik['nilai']
        with self.kunci:
            if nama == 'mode':
                self.tombol(P.T_MODE)
            elif nama == 'konfirmasi':
                self.tombol(P.T_KONFIRMASI)
            elif nama == 'reset':
                if self.nasib.startswith('ditolak'):
                    self.kini = self.baik          # kembali ke file terakhir yang diterima
                self.reset()
                self.catat('Pengendali di-reset')
            elif nama == 'konfig':
                daftar = daftar_konfig()
                if not (nilai == int(nilai) and 0 <= nilai < len(daftar)):
                    return 'File konfigurasi tidak ditemukan.'
                if self.mode not in ('MANUAL', 'FAULT', 'INIT'):
                    return 'File hanya bisa dimuat di MANUAL atau FAULT.'
                if self.putus:
                    return 'Kabel data putus. Sambungkan dulu, lalu muat file.'
                self.kini = k = daftar[int(nilai)]
                self.reset()
                self.catat('Memuat konfigurasi %s, hash %s' % (k['nama'], k['hash']))
                if k['soc']:
                    self.catat('File ini berisi data SOC (H, cs). Demo laptop ini tidak memakainya')
            elif nama in ('mv', 'mv_abs'):
                if self.mode != 'MANUAL':
                    return 'Perintah daya hanya bisa dikirim di MANUAL.'
                if nama == 'mv':
                    self.manual(min(batas['u_maks'], max(batas['u_min'], self.kilang.w + nilai)))
                elif batas['u_min'] <= nilai <= batas['u_maks']:
                    self.manual(nilai)
                else:
                    return 'Daya harus %g sampai %g MW.' % (batas['u_min'], batas['u_maks'])
            elif nama == 'sp':
                if not -158.0 <= nilai <= -155.0:
                    return 'Setpoint harus −158 sampai −155 °C.'
                if self.mode in (None, 'INIT') or self.nasib.startswith('ditolak'):
                    return 'Pengendali belum punya konfigurasi yang sah.'
                self.sp = nilai
                self.tombol(P.T_SETPOINT, nilai)
                self.catat('Setpoint %.1f °C' % nilai)
            elif nama == 'gas' and 1.0 <= nilai <= 1.03:
                if nilai != self.kilang.gas:
                    if self.pembanding is None:
                        self.cadangan.ikuti(self.kilang)
                        self.pembanding = self.cadangan
                    self.kilang.gas = nilai
                    self.catat('Laju gas masuk %.4g%%' % (nilai * 100))
            elif nama == 'pembanding':
                self.pembanding = None
            elif nama == 'bias' and abs(nilai) <= 1.0:
                self.bias = nilai
                self.catat('Bias sensor T_LNG %+.1f K' % nilai)
            elif nama == 'noise' and 0 <= nilai <= 0.5:
                self.noise = nilai
                self.catat('Noise sensor T_LNG %.1f K' % nilai)
            elif nama == 'macet':
                self.macet = bool(nilai)
                self.catat('Kompresor SR ' + ('macet' if nilai else 'normal'))
            elif nama == 'kabel':
                self.putus = bool(nilai)
                self.t_putus = time.perf_counter() if nilai else None
                self.catat('Kabel data ' + ('diputus' if nilai else 'disambung'))
            elif nama == 'berhenti':
                self.fh.flush()
                threading.Timer(0.3, os._exit, [0]).start()
            else:
                raise ValueError('perintah tidak dikenal')
        return ''

    def data(self, sejak):
        daftar = daftar_konfig()                   # baca disk di luar kunci
        with self.kunci:
            k = self.kini
            n = [x['file'] for x in daftar]
            r = [x for x in self.riwayat if x[0] > sejak] if sejak >= 0 else list(self.riwayat)
            h = sorted(self.hitung)
            rtt = sorted(self.rtt)
            q = lambda a, p: a[min(len(a) - 1, int(p * len(a)))] if a else None  # noqa: E731
            return dict(
                t=self.t(), r=r, mode=self.mode, link=self.link.nama, esp32=self.link.esp32, sp=self.sp, batas=BATAS_T,
                gas=self.kilang.gas, bias=self.bias, noise=self.noise, putus=self.putus, macet=self.macet,
                pembanding=self.pembanding is not None, d4=self.d4, peristiwa=self.peristiwa[-60:],
                auto_s=0 if self.auto_sejak is None else time.perf_counter() - self.auto_sejak, hasil=self.hasil,
                rtt=[q(rtt, .5), q(rtt, .99)], hitung=[q(h, .5), q(h, .99)], telat=self.telat, u=self.kilang.w,
                u_min=self.baik['nilai']['u_min'], u_maks=self.baik['nilai']['u_maks'],
                konfig=dict(daftar=[dict(file=x['file'], nama=x['nama']) for x in daftar], kini=n.index(k['file']) if k['file'] in n else -1,
                            file=k['file'], nama=k['nama'], hash=k['hash'], nasib=self.nasib, kc=k['nilai']['kc'], ti=k['nilai']['ti']))


def server(demo, port):
    class H(BaseHTTPRequestHandler):
        protocol_version = 'HTTP/1.1'

        def log_message(self, *a):
            pass

        def balas(self, b, tipe, kode=200, nama=None):
            self.send_response(kode)
            self.send_header('Content-Type', tipe)
            self.send_header('Content-Length', str(len(b)))
            self.send_header('Cache-Control', 'no-store')
            if nama:
                self.send_header('Content-Disposition', 'attachment; filename="%s"' % nama)
            self.end_headers()
            self.wfile.write(b)

        def do_GET(self):
            p = urlparse(self.path)
            if p.path == '/':
                return self.balas((SINI / 'web' / 'index.html').read_bytes(), 'text/html; charset=utf-8')
            if p.path == '/data':
                s = float(parse_qs(p.query).get('sejak', ['-1'])[0])
                return self.balas(json.dumps(demo.data(s)).encode(), 'application/json')
            if p.path == '/log.csv':
                with demo.kunci:
                    demo.fh.flush()
                    demo.hasil['log'] = True
                    demo.catat('Log diunduh')
                return self.balas(demo.f_log.read_bytes(), 'text/csv; charset=utf-8', nama=demo.f_log.name)
            if p.path == '/peristiwa.csv':
                return self.balas(demo.f_per.read_bytes(), 'text/csv; charset=utf-8', nama=demo.f_per.name)
            if p.path == '/menu.js':
                return self.balas((SINI / 'web' / 'menu.js').read_bytes(), 'text/javascript; charset=utf-8')
            self.balas(b'', 'text/plain', 404)

        def do_POST(self):
            # hanya halaman ini sendiri yang boleh memberi perintah
            asal = self.headers.get('Origin')
            if asal and urlparse(asal).netloc != self.headers.get('Host'):
                self.close_connection = True           # isinya tidak dibaca, jangan sampai terbaca sebagai permintaan baru
                return self.balas(b'', 'text/plain', 403)
            kode, r = 200, {}
            try:
                n = int(self.headers.get('Content-Length') or 0)
                if not 0 <= n <= MAKS_FILE:
                    self.close_connection = True       # isinya tidak dibaca
                    raise ValueError('ukuran file lebih dari 64 kB')
                b = self.rfile.read(n)
                if urlparse(self.path).path == '/impor':
                    k, file = simpan_konfig(b)
                    demo.catat('File konfigurasi %s disimpan sebagai %s' % (k['nama'], file))
                    r = dict(nama=k['nama'], file=file)
                else:
                    m = json.loads(b)
                    nilai = float(m.get('nilai', 0))
                    if not math.isfinite(nilai):
                        raise ValueError('nilai bukan angka yang sah')
                    tolak = demo.aksi(m['nama'], nilai)
                    r = dict(tolak=tolak) if tolak else {}
            except OSError:
                kode, r = 400, dict(tolak='File tidak bisa disimpan di folder konfigurasi.')
            except (ValueError, KeyError, TypeError, AttributeError, OverflowError) as e:
                kode, r = 400, dict(tolak='Ditolak: %s.' % e if type(e) is ValueError else 'Permintaan tidak lengkap.')
            self.balas(json.dumps(r).encode(), 'application/json', kode)

    class Server(ThreadingHTTPServer):
        def handle_error(self, request, client_address):
            if not isinstance(sys.exc_info()[1], ConnectionError):   # browser menutup tab: biasa
                super().handle_error(request, client_address)

    s = Server(('127.0.0.1', port), H)
    s.daemon_threads = True
    threading.Thread(target=s.serve_forever, daemon=True).start()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--serial')
    ap.add_argument('--port', type=int, default=8790)
    ap.add_argument('--port-kendali', type=int, default=8791)
    ap.add_argument('--log', default=str(SINI / 'log'))
    a = ap.parse_args()
    windows_bantu.prioritas()
    sys.setswitchinterval(0.001)
    demo = Demo(LinkSerial(a.serial) if a.serial else LinkTCP(a.port_kendali), Path(a.log))
    server(demo, a.port)
    threading.Thread(target=demo.terima, daemon=True).start()
    print('BOARD KILANG (model real-time di laptop)\nLayar operator: http://127.0.0.1:%d\nLog: %s' % (a.port, demo.f_log), flush=True)
    demo.jalan()


if __name__ == '__main__':
    try:
        main()
    except KeyboardInterrupt:
        pass
