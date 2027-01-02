"""Frame UART sisi kilang (Lampiran K), pasangan kendali.c. Dipakai sama untuk TCP lokal dan USB serial."""
import binascii
import struct

D1, D2, D3, D4, TOMBOL = 1, 2, 3, 4, 5
MODE = ['INIT', 'MANUAL', 'AUTO', 'BACKUP', 'FAULT']
T_MODE, T_KONFIRMASI, T_RESET, T_SETPOINT, T_MV = 1, 2, 3, 4, 5
D4_NAMA = ['mode', 'u', 'sp', 'e', 'integ', 'y', 'umur_ms', 'umur_trip_ms', 'hitung_us', 'hitung_maks_us',
           'n_sah', 'n_crc', 'n_seq', 'n_rentang', 'n_hash', 'lama_backup_ms']
KONFIG = dict(sp=-155.4, kc=4.0, ti=12.0, ts=0.1, u_min=30.0, u_maks=53.0, laju=0.65, y_min=-165.0, y_maks=-145.0,
              umur_ms=200.0, tahan_ms=10000.0, pulih_ms=2000.0, u_awal=0.0, versi=1.0)


def crc16(b):
    return binascii.crc_hqx(b, 0xFFFF)


def frame(seq, jenis, data):
    isi = bytes([seq & 0xFF, jenis, len(data)]) + data
    return b'\xaa\x55' + isi + struct.pack('<H', crc16(isi))


def floats(*v):
    return struct.pack('<%df' % len(v), *v)


def hash_konfig(k):
    return binascii.crc32(floats(*[k[n] for n in KONFIG]))


def data_konfig(k, h=None):
    """Isi D3. h = hash bawaan file; tanpa h, hash dihitung dari nilainya."""
    return floats(*[k[n] for n in KONFIG]) + struct.pack('<I', hash_konfig(k) if h is None else h)


class Penerima:
    """Pengurai aliran byte; mengembalikan daftar (nomor urut, jenis, tuple float)."""
    def __init__(self):
        self.b = bytearray()
        self.n_crc = 0

    def masuk(self, data):
        self.b += data
        out = []
        b = self.b
        while True:
            i = b.find(b'\xaa\x55')
            if i < 0:
                del b[:max(0, len(b) - 1)]
                return out
            del b[:i]
            if len(b) < 5 or len(b) < b[4] + 7:
                return out
            n = b[4]
            if struct.unpack_from('<H', b, 5 + n)[0] != crc16(bytes(b[2:5 + n])) or n % 4:
                self.n_crc += 1
                del b[:1]
                continue
            out.append((b[2], b[3], struct.unpack_from('<%df' % (n // 4), b, 5)))
            del b[:n + 7]
