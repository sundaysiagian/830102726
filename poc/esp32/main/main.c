/* Board pengendali (M3) di ESP32-DevKitC V4 untuk PoC.
 *
 * Link ke model kilang di laptop: UART0 lewat kabel USB, 460800 8N1. Logika ada di kendali.c.
 * Tombol BOOT (GPIO0) ditahan = byte yang datang dibuang, sama dengan jalur terima yang putus.
 * Tombol EN = reset board.
 * LED di pin yang direncanakan (boleh kosong): GPIO25 AUTO, GPIO26 MANUAL, GPIO13 BACKUP/FAULT, dan GPIO2 = AUTO
 * (LED bawaan pada banyak board DevKit). GPIO2 dan GPIO0 adalah strapping pin: jangan pasang rangkaian luar di sana,
 * dan jangan menahan BOOT sambil menekan EN karena ESP32 akan masuk mode unduh.
 *
 * Watchdog: bila kendali_task tidak menyelesaikan satu putaran dalam 1 s, ESP32 reset sendiri dan kembali ke INIT.
 * Tunggu terlama dalam satu putaran: 2 ms menunggu data ditambah sekitar 45 ms bila penyangga kirim 2048 byte penuh.
 */
#include "driver/gpio.h"
#include "driver/uart.h"
#include "esp_rom_sys.h"
#include "esp_task_wdt.h"
#include "esp_timer.h"
#include "freertos/FreeRTOS.h"
#include "freertos/task.h"
#include "hal/uart_ll.h"
#include "kendali.h"

#define LINK UART_NUM_0
#define BOOT GPIO_NUM_0

static kd_t kd;

#ifdef UJI_QEMU                 /* QEMU tidak memodelkan masukan GPIO: tombol selalu terbaca ditekan */
static int kabel_tersambung(void) { return 1; }
#else
static int kabel_tersambung(void) { return gpio_get_level(BOOT); }
#endif
static uint32_t us(void) { return (uint32_t)esp_timer_get_time(); }

static void led(int mode)
{
    gpio_set_level(GPIO_NUM_25, mode == KD_AUTO);
    gpio_set_level(GPIO_NUM_2, mode == KD_AUTO);
    gpio_set_level(GPIO_NUM_26, mode == KD_MANUAL);
    gpio_set_level(GPIO_NUM_13, mode == KD_BACKUP || mode == KD_FAULT);
}

/* Persiapan gagal: LED FAULT menyala dan board diam. Tanpa frame D2, kilang tahu perintah tidak datang. */
static void wajib(int berhasil)
{
    if (berhasil) return;
    gpio_set_direction(GPIO_NUM_13, GPIO_MODE_OUTPUT);
    gpio_set_level(GPIO_NUM_13, 1);
    for (;;) vTaskDelay(pdMS_TO_TICKS(1000));
}

/* Dipanggil watchdog: reset seluruh sistem, sama dengan menekan EN. */
void esp_task_wdt_isr_user_handler(void) { esp_rom_software_reset_system(); }

static void kendali_task(void *arg)
{
    static uint8_t b[512];
    wajib(esp_task_wdt_add(NULL) == ESP_OK);
    kd_mulai(&kd, us());
    for (;;) {
        /* bangun begitu ada data, paling lambat tiap 2 ms */
        size_t ada = 0;
        uart_get_buffered_data_len(LINK, &ada);
        int n = uart_read_bytes(LINK, b, ada ? (ada > sizeof b ? sizeof b : ada) : 1, pdMS_TO_TICKS(2));
        if (n > 0 && kabel_tersambung()) kd_terima(&kd, b, n, us(), us);
        kd_periksa(&kd, us());
        led(kd_mode(&kd));
        n = kd_ambil(&kd, b, sizeof b);
        if (n > 0) uart_write_bytes(LINK, b, n);
#ifdef UJI_MACET                /* hanya untuk menguji watchdog */
        if (esp_timer_get_time() > 8000000) for (;;) { }
#endif
        esp_task_wdt_reset();
    }
}

void app_main(void)
{
    const uart_config_t u = { .baud_rate = 460800, .data_bits = UART_DATA_8_BITS, .parity = UART_PARITY_DISABLE,
                              .stop_bits = UART_STOP_BITS_1, .flow_ctrl = UART_HW_FLOWCTRL_DISABLE,
                              .source_clk = UART_SCLK_DEFAULT };
    /* Buang byte sisa sebelum reset. Tanpa ini, reset saat data mengalir membuat interrupt UART tidak pernah selesai (QEMU). */
    uart_ll_rxfifo_rst(UART_LL_GET_HW(LINK));
    uart_ll_clr_intsts_mask(UART_LL_GET_HW(LINK), UART_LL_INTR_MASK);
    wajib(uart_driver_install(LINK, 2048, 2048, 0, NULL, 0) == ESP_OK);
    wajib(uart_param_config(LINK, &u) == ESP_OK);
    wajib(uart_set_rx_full_threshold(LINK, 32) == ESP_OK);
    wajib(uart_set_rx_timeout(LINK, 2) == ESP_OK);

    const gpio_config_t o = { .pin_bit_mask = BIT64(25) | BIT64(26) | BIT64(13) | BIT64(2), .mode = GPIO_MODE_OUTPUT };
    wajib(gpio_config(&o) == ESP_OK);
    const gpio_config_t i = { .pin_bit_mask = BIT64(BOOT), .mode = GPIO_MODE_INPUT, .pull_up_en = GPIO_PULLUP_ENABLE };
    wajib(gpio_config(&i) == ESP_OK);
    wajib(xTaskCreatePinnedToCore(kendali_task, "kendali", 6144, NULL, 10, NULL, 1) == pdPASS);
}
