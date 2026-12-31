"""Uji unit kendali.c lewat waktu buatan (tanpa menunggu). Jalankan: python3 -m pytest poc/uji -q"""
import ctypes
import os
import random
import struct
import sys
from pathlib import Path

import pytest

SINI = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(SINI))
import protokol as P  # noqa: E402

LIB = SINI / 'kendali' / ('kendali.dll' if os.name == 'nt' else 'libkendali.so')


class Board:
    def __init__(self):
        self.lib = ctypes.CDLL(str(LIB))
        self.lib.kd_ukuran.restype = ctypes.c_size_t
        self.s = ctypes.create_string_buffer(self.lib.kd_ukuran())
        self.t, self.seq, self.rx = 0xFFFFFFFF - 5_000_000, 0, P.Penerima()     # jam berputar di tengah uji
        self.u = None
        self.lib.kd_mulai(self.s, self.jam())
        self.d4 = {}

    def jam(self):
        return ctypes.c_uint32(self.t & 0xFFFFFFFF)

    def kirim(self, jenis, data, rusak=False, lompat=0):
        self.seq += lompat
        b = bytearray(P.frame(self.seq, jenis, data))
        self.seq += 1
        if rusak:
            b[9] ^= 0x10
        self.lib.kd_terima(self.s, bytes(b), len(b), self.jam(), None)
        self.ambil()

    def maju(self, ms):
        for _ in range(int(ms / 10)):
            self.t += 10_000
            self.lib.kd_periksa(self.s, self.jam())
            self.ambil()

    def ambil(self):
        buf = ctypes.create_string_buffer(1024)
        n = self.lib.kd_ambil(self.s, buf, 1024)
        for _, j, d in self.rx.masuk(buf.raw[:n]):
            if j == P.D2:
                self.u = d[0]
            elif j == P.D4:
                self.d4 = dict(zip(P.D4_NAMA, d))

    def ukur(self, y=-155.4, n=1, **k):
        for _ in range(n):
            self.kirim(P.D1, P.floats(y, *[0.0] * 30), **k)
            self.maju(100)

    def tombol(self, k, v=0.0):
        self.kirim(P.TOMBOL, P.floats(k, v))

    @property
    def mode(self):
        return P.MODE[self.lib.kd_mode(self.s)]


@pytest.fixture
def b():
    b = Board()
    assert b.mode == 'INIT'
    b.kirim(P.D3, P.data_konfig(dict(P.KONFIG, u_awal=41.0)))
    return b


@pytest.fixture
def auto(b):
    b.ukur(n=3)
    b.tombol(P.T_MODE)
    assert b.mode == 'AUTO'
    b.ukur()
    return b


def test_konfigurasi_sah_ke_manual(b):
    assert b.mode == 'MANUAL'


def test_hash_salah_ke_fault():
    b = Board()
    d = bytearray(P.data_konfig(P.KONFIG))
    d[0] ^= 1
    b.kirim(P.D3, bytes(d))
    assert b.mode == 'FAULT'


def test_auto_perlu_data_segar(b):
    b.tombol(P.T_MODE)
    assert b.mode == 'MANUAL'


def test_arah_dan_batas_laju(auto):
    u0 = auto.u
    auto.ukur(-154.4)                                     # terlalu hangat: daya naik, paling cepat 0,065 MW per scan
    assert 0 < auto.u - u0 <= 0.0651
    for _ in range(600):
        auto.ukur(-154.4)
    assert auto.u == pytest.approx(53.0)
    auto.ukur(-155.9, n=30)                               # anti-windup: segera turun dari batas
    assert auto.u < 52.0


def test_pindah_mode_tanpa_lonjakan(auto):
    auto.ukur(-155.0, n=20)
    auto.tombol(P.T_MODE)
    u = auto.u
    auto.ukur(-155.0, n=50)
    assert auto.mode == 'MANUAL' and auto.u == pytest.approx(u)
    auto.tombol(P.T_MODE)
    auto.ukur(-155.0)
    assert auto.mode == 'AUTO' and abs(auto.u - u) <= 0.23    # S18: 1 % rentang 23 MW


def test_kabel_putus_backup_lalu_fault(auto):
    u = auto.u                                            # 100 ms sudah lewat sejak frame terakhir
    auto.maju(100)
    assert auto.mode == 'AUTO'
    auto.maju(20)
    assert auto.mode == 'BACKUP' and 200 < auto.d4['umur_trip_ms'] <= 220
    auto.maju(9_900)
    assert auto.mode == 'BACKUP' and auto.d4['u'] == pytest.approx(u)
    auto.maju(200)
    assert auto.mode == 'FAULT'
    auto.ukur(n=30)
    auto.tombol(P.T_MODE)
    auto.tombol(P.T_KONFIRMASI)
    assert auto.mode == 'FAULT'                           # hanya reset yang mengeluarkan dari FAULT
    auto.tombol(P.T_RESET)
    assert auto.mode == 'INIT'


def test_pulih_dari_backup_perlu_2_s_dan_konfirmasi(auto):
    auto.maju(300)
    assert auto.mode == 'BACKUP'
    auto.ukur(n=15)
    auto.tombol(P.T_KONFIRMASI)
    assert auto.mode == 'BACKUP'
    auto.ukur(n=10)
    assert auto.mode == 'BACKUP'
    auto.tombol(P.T_KONFIRMASI)
    assert auto.mode == 'MANUAL'


@pytest.mark.parametrize('salah', [dict(lompat=3), dict(y=-120.0), dict(y=float('nan'))])
def test_satu_frame_ditolak_ditoleransi_dua_tidak(auto, salah):
    auto.ukur(**salah)
    auto.ukur()                                           # datang tepat pada umur 200 ms: masih sah
    assert auto.mode == 'AUTO'
    auto.ukur(n=2, **salah)
    auto.maju(10)
    assert auto.mode == 'BACKUP'


def test_satu_frame_rusak_sudah_memicu_backup(auto):
    """Akibat aturan Lampiran K apa adanya: frame rusak ditolak karena CRC, lalu frame berikutnya ditolak karena
    nomor urutnya melompat, sehingga dua frame hilang dari satu kerusakan. Catatan untuk B400."""
    auto.ukur(rusak=True)
    assert auto.mode == 'AUTO'
    auto.ukur()
    assert auto.mode == 'BACKUP'
    assert (auto.d4['n_crc'], auto.d4['n_seq']) == (1, 1)


def test_byte_sampah_dan_frame_terpotong(auto):
    n = auto.d4['n_sah']
    auto.lib.kd_terima(auto.s, b'\x00\xaa\xaa\x55\x07', 5, auto.jam(), None)
    auto.ukur(n=4)
    assert auto.mode == 'AUTO' and auto.d4['n_sah'] >= n + 3


def test_crc_acuan():
    assert P.crc16(b'123456789') == 0x29B1                # CRC-16/CCITT-FALSE
    lib = Board().lib
    lib.kd_crc16.restype = ctypes.c_uint16
    assert lib.kd_crc16(b'123456789', 9) == 0x29B1
    assert struct.calcsize('<14f') + 4 == len(P.data_konfig(P.KONFIG))


@pytest.mark.parametrize('salah', [dict(ti=0.0), dict(ts=float('nan')), dict(kc=float('inf')), dict(u_min=60.0, u_maks=30.0),
                                   dict(laju=-1.0), dict(umur_ms=-5.0), dict(sp=-100.0)])
def test_konfigurasi_tak_masuk_akal_ditolak(salah):
    """Hash yang benar hanya membuktikan data utuh, bukan nilainya wajar."""
    b = Board()
    b.kirim(P.D3, P.data_konfig(dict(P.KONFIG, **salah)))
    assert b.mode == 'FAULT'


def test_data_lama_tidak_segar_lagi_saat_jam_berputar(b):
    """Jam 32 bit berputar tiap 71,6 menit. Data yang berhenti selama itu tidak boleh terbaca baru lagi."""
    b.ukur()
    for _ in range(3):                                    # 71,6 menit dalam potongan 10 menit
        for _ in range(7):
            b.t += 600_000_000
            b.lib.kd_periksa(b.s, b.jam())
            b.ambil()
        b.t += (1 << 32) - 7 * 600_000_000 - 50_000
        b.lib.kd_periksa(b.s, b.jam())
        b.ambil()
        b.tombol(P.T_MODE)
        assert b.mode == 'MANUAL'


@pytest.mark.parametrize('benih', range(20))
def test_byte_acak_tidak_merusak(auto, benih):
    """Sampah, frame terpotong, bit terbalik, dan tombol berisi angka aneh: tidak macet, u tetap di dalam batas."""
    r = random.Random(benih)
    for _ in range(400):
        d = bytes(r.randrange(256) for _ in range(r.choice([4, 8, 60, 124])))
        b = bytearray(P.frame(r.randrange(256), r.choice([1, 2, 3, 4, 5, 9]), d))
        cara = r.randrange(4)
        if cara == 0:
            b = b[:r.randrange(len(b))]
        elif cara == 1:
            b[r.randrange(len(b))] ^= 1 << r.randrange(8)
        elif cara == 2:
            b = bytearray(r.randrange(256) for _ in range(r.randrange(1, 300)))
        auto.lib.kd_terima(auto.s, bytes(b), len(b), auto.jam(), None)
        auto.maju(r.choice([0, 10, 50]))
        assert auto.mode in P.MODE
        if auto.mode != 'INIT':                           # tombol RESET bisa ikut terkirim; di INIT u belum dipakai
            assert P.KONFIG['u_min'] <= auto.d4['u'] <= P.KONFIG['u_maks']
    auto.lib.kd_terima(auto.s, b'\0' * 300, 300, auto.jam(), None)     # habiskan sisa frame terpotong
    auto.tombol(P.T_RESET)
    auto.maju(100)
    auto.kirim(P.D3, P.data_konfig(P.KONFIG))
    auto.ukur(n=3)
    auto.tombol(P.T_MODE)
    assert auto.mode == 'AUTO'
