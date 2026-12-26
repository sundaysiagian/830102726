"""Pengendali versi laptop: proses terpisah yang menjalankan kendali.c dan berbicara lewat TCP lokal.

Menggantikan ESP32 bila board tidak dipakai. Isi frame dan kode pengendalinya sama dengan versi ESP32.
"""
import ctypes
import os
import select
import socket
import sys
import time
from pathlib import Path

import windows_bantu
from protokol import MODE

SINI = Path(__file__).resolve().parent


def muat():
    nama = 'kendali.dll' if os.name == 'nt' else 'libkendali.so'
    lib = ctypes.CDLL(str(SINI / 'kendali' / nama))
    lib.kd_ukuran.restype = ctypes.c_size_t
    return lib


JAM = ctypes.CFUNCTYPE(ctypes.c_uint32)


def us():
    return (time.perf_counter_ns() // 1000) & 0xFFFFFFFF


def main(port=8791):
    windows_bantu.prioritas()
    lib = muat()
    s = ctypes.create_string_buffer(lib.kd_ukuran())
    jam = JAM(us)
    buf = ctypes.create_string_buffer(1024)
    print('BOARD PENGENDALI (versi laptop)\nProses ini terpisah dari model kilang.\n')
    terakhir = time.monotonic()
    while True:
        lib.kd_mulai(s, ctypes.c_uint32(us()))
        try:
            c = socket.create_connection(('127.0.0.1', port), timeout=1.0)
        except OSError:
            if time.monotonic() - terakhir > 30:           # model kilang dihentikan
                return
            time.sleep(0.3)
            continue
        c.setsockopt(socket.IPPROTO_TCP, socket.TCP_NODELAY, 1)
        c.setblocking(False)
        print('tersambung ke model kilang')
        mode = -1
        try:
            while True:
                siap, _, _ = select.select([c], [], [], 0.005)
                if siap:
                    b = c.recv(4096)
                    if not b:
                        break
                    lib.kd_terima(s, b, len(b), ctypes.c_uint32(us()), jam)
                lib.kd_periksa(s, ctypes.c_uint32(us()))
                n = lib.kd_ambil(s, buf, 1024)
                if n:
                    c.sendall(buf.raw[:n])
                m = lib.kd_mode(s)
                if m != mode:
                    mode = m
                    print(time.strftime('%H:%M:%S'), 'mode', MODE[m], flush=True)
        except OSError:
            pass
        finally:
            c.close()
            terakhir = time.monotonic()
        print('sambungan ke model kilang putus, mencoba lagi')


if __name__ == '__main__':
    try:
        main(int(sys.argv[1]) if len(sys.argv) > 1 else 8791)
    except KeyboardInterrupt:
        pass
