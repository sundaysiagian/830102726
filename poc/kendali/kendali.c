#include "kendali.h"
#include <math.h>
#include <string.h>

#define N_KONFIG ((int)(sizeof(kd_konfig)))

size_t kd_ukuran(void) { return sizeof(kd_t); }
int kd_mode(const kd_t *s) { return s->mode; }

uint16_t kd_crc16(const uint8_t *b, int n)
{
    uint16_t c = 0xFFFF;
    while (n-- > 0) {
        c ^= (uint16_t)(*b++) << 8;
        for (int i = 0; i < 8; i++) c = (c & 0x8000) ? (uint16_t)((c << 1) ^ 0x1021) : (uint16_t)(c << 1);
    }
    return c;
}

uint32_t kd_crc32(const uint8_t *b, int n)
{
    uint32_t c = 0xFFFFFFFFu;
    while (n-- > 0) {
        c ^= *b++;
        for (int i = 0; i < 8; i++) c = (c & 1) ? (c >> 1) ^ 0xEDB88320u : c >> 1;
    }
    return ~c;
}

int kd_frame(uint8_t *b, uint8_t seq, uint8_t jenis, const void *data, int n)
{
    b[0] = 0xAA; b[1] = 0x55; b[2] = seq; b[3] = jenis; b[4] = (uint8_t)n;
    memcpy(b + 5, data, (size_t)n);
    uint16_t c = kd_crc16(b + 2, n + 3);
    b[5 + n] = (uint8_t)(c & 0xFF); b[6 + n] = (uint8_t)(c >> 8);
    return n + 7;
}

static void kirim(kd_t *s, uint8_t jenis, const float *d, int nf)
{
    if (s->ntx + nf * 4 + 7 > (int)sizeof s->tx) return;
    s->ntx += kd_frame(s->tx + s->ntx, s->seq_tx++, jenis, d, nf * 4);
}

static float jepit(float v, float a, float b) { return v < a ? a : (v > b ? b : v); }
static float ms(uint32_t a, uint32_t b) { return (float)(uint32_t)(a - b) * 1e-3f; }

/* Selisih waktu dibandingkan dalam bilangan bulat supaya umur tepat 200 ms tidak terbaca lebih dari 200 ms. */
static int lewat(uint32_t a, uint32_t b, float batas_ms) { return (uint32_t)(a - b) > (uint32_t)(batas_ms * 1000.0f + 0.5f); }

static void kirim_d4(kd_t *s, uint32_t us)
{
    float d[16] = {
        (float)s->mode, s->u, s->k.sp, s->e, s->integ, s->y,
        s->ada_d1 ? ms(us, s->t_valid) : -1.0f, s->umur_trip_ms, s->hitung_us, s->hitung_maks_us,
        (float)s->n_sah, (float)s->n_crc, (float)s->n_seq, (float)s->n_rentang, (float)s->n_hash,
        s->mode == KD_BACKUP ? ms(us, s->t_backup) : 0.0f };
    kirim(s, KD_D4, d, 16);
    s->t_d4 = us;
}

static void pindah(kd_t *s, int mode, uint32_t us)
{
    if (s->mode == mode) return;
    s->mode = mode;
    kirim_d4(s, us);                       /* perpindahan mode langsung dilaporkan */
}

void kd_mulai(kd_t *s, uint32_t us)
{
    memset(s, 0, sizeof *s);
    s->mode = KD_INIT;
    s->t_d4 = s->t_valid = s->t_pulih = us;
}

static int data_segar(const kd_t *s, uint32_t us)
{
    return s->ada_d1 && !lewat(us, s->t_valid, s->k.umur_ms);
}

/* Integral dipasang supaya keluaran PI sama dengan u yang sedang dipakai (pindah tanpa lonjakan, S18). */
static void ikuti(kd_t *s) { s->integ = s->u - s->k.kc * (s->y - s->k.sp); }

static void hitung(kd_t *s)
{
    const kd_konfig *k = &s->k;
    s->e = s->y - k->sp;
    if (s->mode != KD_AUTO) { ikuti(s); return; }
    s->integ += k->kc * s->e * k->ts / k->ti;
    float v = s->integ + k->kc * s->e;
    float u = jepit(v, k->u_min, k->u_maks);
    float du = k->laju * k->ts;
    u = jepit(u, s->u - du, s->u + du);
    s->integ += (u - v) * k->ts / k->ti;   /* anti-windup (back-calculation, Tt = Ti) */
    s->u = u;
}

static void d1(kd_t *s, int urut, const uint8_t *b, int n, uint32_t us, uint32_t (*jam)(void))
{
    if (!urut) { s->n_seq++; return; }     /* nomor melompat atau terulang: frame ini tidak dipakai */
    if (n < 4 || !s->ada_konfig) return;
    float y;
    memcpy(&y, b, 4);                      /* float pertama D1 = T_LNG */
    if (!(y >= s->k.y_min && y <= s->k.y_maks)) { s->n_rentang++; return; }
    if (!data_segar(s, us)) s->t_pulih = us;
    s->y = y; s->t_valid = us; s->ada_d1 = 1; s->n_sah++;
    if (s->mode == KD_INIT || s->mode == KD_FAULT) return;
    hitung(s);
    float d[2] = { s->u, (float)s->mode };
    kirim(s, KD_D2, d, 2);
    if (jam) {
        s->hitung_us = (float)(uint32_t)(jam() - us);
        if (s->hitung_us > s->hitung_maks_us) s->hitung_maks_us = s->hitung_us;
    }
}

/* CRC dan hash hanya membuktikan data utuh. Nilainya diperiksa di sini sebelum dipakai menghitung. */
static int wajar(const kd_konfig *k)
{
    float v[sizeof *k / sizeof(float)];
    memcpy(v, k, sizeof v);
    for (size_t i = 0; i < sizeof v / sizeof *v; i++) if (!isfinite(v[i])) return 0;
    return k->kc > 0 && k->ti > 0 && k->ts > 0 && k->laju >= 0 && k->u_min < k->u_maks && k->y_min < k->y_maks
        && k->sp >= k->y_min && k->sp <= k->y_maks && k->umur_ms > 0 && k->umur_ms <= 1e6f
        && k->tahan_ms >= 0 && k->tahan_ms <= 1e6f && k->pulih_ms >= 0 && k->pulih_ms <= 1e6f;
}

static void d3(kd_t *s, const uint8_t *b, int n, uint32_t us)
{
    if (s->mode != KD_INIT) return;        /* konfigurasi hanya dimuat saat INIT */
    uint32_t h;
    if (n != N_KONFIG + 4) { s->n_hash++; pindah(s, KD_FAULT, us); return; }
    memcpy(&h, b + N_KONFIG, 4);
    if (h != kd_crc32(b, N_KONFIG)) { s->n_hash++; pindah(s, KD_FAULT, us); return; }
    kd_konfig k;
    memcpy(&k, b, sizeof k);
    if (!wajar(&k)) { s->n_hash++; pindah(s, KD_FAULT, us); return; }
    s->k = k;
    s->ada_konfig = 1;
    s->u = jepit(s->k.u_awal, s->k.u_min, s->k.u_maks);
    s->integ = s->u;
    pindah(s, KD_MANUAL, us);
}

static void tombol(kd_t *s, const uint8_t *b, int n, uint32_t us)
{
    float d[2] = { 0, 0 };
    if (n != 8) return;
    memcpy(d, b, 8);
    if (!(d[0] >= KD_T_MODE && d[0] <= KD_T_MV) || d[0] != (float)(int)d[0]) return;
    switch ((int)d[0]) {
    case KD_T_MODE:
        if (s->mode == KD_MANUAL && data_segar(s, us)) { ikuti(s); pindah(s, KD_AUTO, us); }
        else if (s->mode == KD_AUTO) pindah(s, KD_MANUAL, us);
        break;
    case KD_T_KONFIRMASI:
        if (s->mode == KD_BACKUP && data_segar(s, us) && lewat(us, s->t_pulih, s->k.pulih_ms)) pindah(s, KD_MANUAL, us);
        break;
    case KD_T_RESET:
        kd_mulai(s, us);
        kirim_d4(s, us);
        break;
    case KD_T_SETPOINT:
        if (s->ada_konfig && d[1] >= s->k.y_min && d[1] <= s->k.y_maks) s->k.sp = d[1];
        break;
    case KD_T_MV:
        if (s->mode == KD_MANUAL && isfinite(d[1])) s->u = jepit(d[1], s->k.u_min, s->k.u_maks);
        break;
    }
}

void kd_terima(kd_t *s, const uint8_t *b, int n, uint32_t us, uint32_t (*jam)(void))
{
    for (int i = 0; i < n; i++) {
        s->rx[s->nrx++] = b[i];
        for (;;) {                         /* cari frame dari awal buffer; buang satu byte bila gagal */
            int m = s->nrx, buang = 0, L = 0;
            if (m >= 1 && s->rx[0] != 0xAA) buang = 1;
            else if (m >= 2 && s->rx[1] != 0x55) buang = 1;
            else if (m >= 5) {
                L = s->rx[4];
                if (L > KD_MAKS_DATA) buang = 1;
                else if (m >= L + 7) {
                    uint16_t c = (uint16_t)(s->rx[5 + L] | (s->rx[6 + L] << 8));
                    if (c != kd_crc16(s->rx + 2, L + 3)) { s->n_crc++; buang = 1; }
                    else {
                        uint8_t f[KD_MAKS_DATA + 7];
                        memcpy(f, s->rx, (size_t)L + 7);
                        s->nrx = m - (L + 7);
                        memmove(s->rx, s->rx + L + 7, (size_t)s->nrx);
                        /* satu nomor urut untuk semua jenis frame pada arah ini */
                        int urut = !s->ada_seq || f[2] == (uint8_t)(s->seq_rx + 1);
                        s->seq_rx = f[2]; s->ada_seq = 1;
                        if (f[3] == KD_D1) d1(s, urut, f + 5, L, us, jam);
                        else if (f[3] == KD_D3) d3(s, f + 5, L, us);
                        else if (f[3] == KD_TOMBOL) tombol(s, f + 5, L, us);
                        continue;
                    }
                }
            }
            if (!buang) break;
            memmove(s->rx, s->rx + 1, (size_t)--s->nrx);
        }
    }
}

/* Jam 32 bit berputar tiap 71,6 menit. Umur dibatasi pada setengah putaran supaya data lama tidak terbaca baru lagi. */
static void batasi_umur(uint32_t *t, uint32_t us)
{
    if ((uint32_t)(us - *t) > 0x80000000u) *t = us - 0x80000000u;
}

void kd_periksa(kd_t *s, uint32_t us)
{
    batasi_umur(&s->t_valid, us);
    batasi_umur(&s->t_pulih, us);
    if (s->mode == KD_AUTO && !data_segar(s, us)) {
        s->umur_trip_ms = ms(us, s->t_valid);
        s->t_backup = us;
        pindah(s, KD_BACKUP, us);          /* u tidak diubah: perintah sah terakhir ditahan */
    } else if (s->mode == KD_BACKUP && lewat(us, s->t_backup, s->k.tahan_ms)) {
        pindah(s, KD_FAULT, us);
    }
    if (ms(us, s->t_d4) >= 100.0f) kirim_d4(s, us);
}

int kd_ambil(kd_t *s, uint8_t *b, int maks)
{
    int n = s->ntx < maks ? s->ntx : maks;
    memcpy(b, s->tx, (size_t)n);
    s->ntx -= n;
    memmove(s->tx, s->tx + n, (size_t)s->ntx);
    return n;
}
