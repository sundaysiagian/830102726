/* Inti board pengendali (M3) untuk PoC: satu loop T_LNG, pengelola mode, dan frame UART.
 *
 * File yang sama dikompilasi untuk ESP32 (esp32/) dan untuk laptop (kendali.dll / libkendali.so),
 * jadi logika yang didemokan di laptop identik dengan yang ditanam di board.
 * Tidak memakai malloc, OS, atau pustaka lain. Semua waktu dalam mikrodetik (uint32, boleh berputar).
 *
 * Frame (Lampiran K): AA 55 | nomor urut | jenis | panjang | data float32 LE | CRC-16/CCITT-FALSE.
 * CRC dihitung dari nomor urut sampai akhir data dan dikirim byte rendah dulu.
 */
#ifndef KENDALI_H
#define KENDALI_H
#include <stddef.h>
#include <stdint.h>

#ifdef _WIN32
#define KD_API __declspec(dllexport)
#else
#define KD_API
#endif

#define KD_MAKS_DATA 128

/* jenis frame */
enum { KD_D1 = 1, KD_D2 = 2, KD_D3 = 3, KD_D4 = 4, KD_TOMBOL = 5 };
/* mode (slide 15) */
enum { KD_INIT = 0, KD_MANUAL = 1, KD_AUTO = 2, KD_BACKUP = 3, KD_FAULT = 4 };
/* tombol: float pertama = kode, float kedua = nilai */
enum { KD_T_MODE = 1, KD_T_KONFIRMASI = 2, KD_T_RESET = 3, KD_T_SETPOINT = 4, KD_T_MV = 5 };

/* D3: konfigurasi, 14 float, lalu hash CRC-32 atas 14 float itu (uint32) */
typedef struct {
    float sp;             /* setpoint T_LNG, degC */
    float kc;             /* gain PI, MW/K (positif: T_LNG terlalu hangat -> daya naik) */
    float ti;             /* waktu integral, s */
    float ts;             /* periode scan, s */
    float u_min, u_maks;  /* batas daya kompresor SR, MW */
    float laju;           /* laju perubahan perintah terbesar, MW/s */
    float y_min, y_maks;  /* rentang sah T_LNG, degC */
    float umur_ms;        /* umur frame terbesar */
    float tahan_ms;       /* lama BACKUP sebelum FAULT */
    float pulih_ms;       /* data harus valid selama ini sebelum konfirmasi diterima */
    float u_awal;         /* perintah awal di MANUAL, MW */
    float versi;
} kd_konfig;

typedef struct {
    kd_konfig k;
    int mode, ada_konfig, ada_d1, ada_seq;
    uint8_t seq_rx, seq_tx;
    float y, u, integ, e;
    uint32_t t_valid;     /* waktu frame D1 sah terakhir */
    uint32_t t_pulih;     /* awal rangkaian data sah setelah gangguan */
    uint32_t t_backup;    /* waktu masuk BACKUP */
    uint32_t t_d4;
    float umur_trip_ms;   /* umur data saat pindah ke BACKUP */
    float hitung_us, hitung_maks_us;  /* D1 sah -> D2 siap kirim */
    uint32_t n_sah, n_crc, n_seq, n_rentang, n_hash;
    /* penerima */
    uint8_t rx[KD_MAKS_DATA + 7];
    int nrx;
    /* pengirim */
    uint8_t tx[1024];
    int ntx;
} kd_t;

KD_API size_t kd_ukuran(void);
KD_API void kd_mulai(kd_t *s, uint32_t us);
/* Masukkan byte dari link. jam() dibaca lagi setelah hitungan untuk mengukur waktu hitung; boleh NULL. */
KD_API void kd_terima(kd_t *s, const uint8_t *b, int n, uint32_t us, uint32_t (*jam)(void));
/* Panggil paling lambat tiap 10 ms: umur data, BACKUP -> FAULT, dan status berkala. */
KD_API void kd_periksa(kd_t *s, uint32_t us);
/* Ambil byte yang harus dikirim. */
KD_API int kd_ambil(kd_t *s, uint8_t *b, int maks);
KD_API int kd_mode(const kd_t *s);
/* Susun satu frame; hasil = panjang frame. */
KD_API int kd_frame(uint8_t *b, uint8_t seq, uint8_t jenis, const void *data, int n);
KD_API uint16_t kd_crc16(const uint8_t *b, int n);
KD_API uint32_t kd_crc32(const uint8_t *b, int n);
#endif
