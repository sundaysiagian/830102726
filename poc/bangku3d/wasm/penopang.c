/* Penopang untuk wasm: fungsi pustaka C yang dibutuhkan kendali.c, ditambah tempat keadaan dan penyangga byte.
 * kendali.c sendiri dikompilasi tanpa perubahan. */
#include "kendali.h"

void *memset(void *d, int c, size_t n) { volatile uint8_t *p = d; while (n--) *p++ = (uint8_t)c; return d; }
void *memcpy(void *d, const void *s, size_t n) { volatile uint8_t *p = d; const uint8_t *q = s; while (n--) *p++ = *q++; return d; }
void *memmove(void *d, const void *s, size_t n)
{
    volatile uint8_t *p = d; const uint8_t *q = s;
    if (p < q) while (n--) *p++ = *q++;
    else while (n--) p[n] = q[n];
    return d;
}

static kd_t S;
static uint8_t B[4096];
extern uint32_t jam_js(void);                      /* jam mikrodetik dari halaman */

__attribute__((export_name("penyangga"))) uint8_t *penyangga(void) { return B; }
__attribute__((export_name("mulai"))) void mulai(uint32_t us) { kd_mulai(&S, us); }
__attribute__((export_name("terima"))) void terima(int n, uint32_t us) { kd_terima(&S, B, n, us, jam_js); }
__attribute__((export_name("terima_tanpa_jam"))) void terima_tanpa_jam(int n, uint32_t us) { kd_terima(&S, B, n, us, 0); }
__attribute__((export_name("periksa"))) void periksa(uint32_t us) { kd_periksa(&S, us); }
__attribute__((export_name("ambil"))) int ambil(void) { return kd_ambil(&S, B, 1024); }
__attribute__((export_name("mode"))) int mode(void) { return kd_mode(&S); }
