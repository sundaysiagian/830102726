"""Uji cepat sebelum demo (sekitar satu menit): jalankan setelah demo dibuka. Mengembalikan demo ke keadaan awal."""
import json
import sys
import time
import urllib.request

U = 'http://127.0.0.1:8790'
BAWAAN = '1-bawaan.json'
gagal = 0


def aksi(nama, nilai=0):
    urllib.request.urlopen(urllib.request.Request(U + '/aksi', json.dumps(dict(nama=nama, nilai=nilai)).encode()), timeout=3).read()


def file_ke(nama):
    return [x['file'] for x in data()['konfig']['daftar']].index(nama)


def muat(nama, mode='MANUAL'):
    """Muat satu file lewat jalur yang sama dengan knob; tunggu jawaban pengendali."""
    aksi('konfig', file_ke(nama))
    t = time.time()
    while time.time() - t < 5:
        d = data()
        if d['konfig']['nasib'] and d['mode'] == mode and d['konfig']['file'] == nama:
            return d
        time.sleep(0.05)
    return None


def data():
    return json.load(urllib.request.urlopen(U + '/data?sejak=1e9', timeout=3))


def tunggu(mode, detik):
    t = time.time()
    while time.time() - t < detik:
        if data()['mode'] == mode:
            return True
        time.sleep(0.05)
    return False


def cek(nama, ok, isi=''):
    global gagal
    gagal += not ok
    print(('LULUS  ' if ok else 'GAGAL  ') + nama + ('  ' + isi if isi else ''), flush=True)


def ke_auto():
    if data()['mode'] == 'AUTO':
        return True
    if data()['mode'] != 'MANUAL':
        aksi('reset')
    if not tunggu('MANUAL', 5):
        return False
    time.sleep(0.5)                 # AUTO baru diterima bila data yang masuk masih segar
    aksi('mode')
    return tunggu('AUTO', 2)


def cek_knob():
    """Dimulai dari AUTO, berakhir di AUTO dengan file bawaan."""
    aksi('mode')
    ok = tunggu('MANUAL', 2)
    u0 = data()['u']
    u = round(u0) + 1.0
    aksi('mv_abs', u)
    time.sleep(1.5)
    d = data()
    cek('knob: perintah MANUAL terkirim dan bertahan', ok and d['mode'] == 'MANUAL' and abs(d['u'] - u) < 0.01, '%.2f -> %.2f MW' % (u0, d['u']))
    d = muat('2-setpoint-156.json')
    time.sleep(0.5)
    d = d and data()
    cek('file 2 dimuat tanpa lonjakan perintah', bool(d) and d['sp'] == -156 and d['konfig']['hash'] == 'F714FB61' and abs(d['u'] - u) < 0.01)
    d = muat(BAWAAN)
    cek('kembali ke file 1', bool(d) and d['sp'] == -155.4)
    d = muat('4-contoh-rusak.json', 'FAULT')
    cek('file rusak ditolak -> FAULT', bool(d) and 'hash' in d['konfig']['nasib'])
    aksi('reset')
    ok = tunggu('MANUAL', 5)
    cek('Reset memuat file terakhir yang diterima', ok and data()['konfig']['file'] == BAWAAN)
    cek('AUTO lagi', ke_auto())


def main():
    try:
        d = data()
    except OSError:
        print('Demo belum dibuka. Jalankan 1 MULAI DEMO dulu.')
        return 1
    for n, v in (('kabel', 0), ('bias', 0), ('noise', 0), ('macet', 0), ('gas', 1.0), ('sp', -155.4)):
        aksi(n, v)
    if d['konfig']['file'] != BAWAAN:
        if d['mode'] == 'AUTO':
            aksi('mode')
        elif d['mode'] == 'BACKUP':
            aksi('reset')
        tunggu('MANUAL', 2)
        muat(BAWAAN)
    cek('masuk AUTO', ke_auto())
    time.sleep(20)
    d = data()
    cek('AUTO bertahan 20 s', d['mode'] == 'AUTO' and d['auto_s'] >= 19)
    cek('model mengejar waktu nyata (hitungan <= 25 ms dari 50 ms)', d['hitung'][1] <= 25 and d['telat'] <= 5, 'persentil 99 = %.1f ms, terlambat %d kali' % (d['hitung'][1], d['telat']))
    cek('perintah kembali <= 100 ms', d['rtt'][1] <= 100, 'persentil 99 = %.1f ms' % d['rtt'][1])
    aksi('kabel', 1)
    ok = tunggu('BACKUP', 1)
    time.sleep(0.2)
    b = data()['hasil']['backup_ms']
    cek('kabel putus -> BACKUP <= 300 ms', ok and b is not None and b <= 300, '%.0f ms' % (b or -1))
    ok = tunggu('FAULT', 12)
    cek('BACKUP -> FAULT setelah 10 s', ok, '%.1f s' % (data()['hasil']['fault_s'] or -1))
    aksi('kabel', 0)
    cek('reset lalu AUTO lagi', ke_auto())
    cek_knob()
    n = len(urllib.request.urlopen(U + '/log.csv').read().splitlines())
    cek('log bisa diunduh', n > 200, '%d baris' % n)
    print('\nSIAP DEMO' if not gagal else '\n%d PEMERIKSAAN GAGAL' % gagal)
    return gagal


if __name__ == '__main__':
    k = main()
    if '--diam' not in sys.argv:
        input('Tekan Enter untuk menutup.')
    sys.exit(k)
