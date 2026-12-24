/* Board pengendali (M3) di ESP32-DevKitC V4 untuk PoC.
 *
 * Link ke model kilang di laptop: UART0 lewat kabel USB, 460800 8N1. Logika ada di kendali.c.
 * Tombol BOOT (GPIO0) ditahan = byte yang datang dibuang, sama dengan jalur terima yang putus.
 * Tombol EN = reset board.
 * LED di pin yang direncanakan (boleh kosong): GPIO25 AUTO, GPIO26 MANUAL, GPIO13 BACKUP/FAULT, dan GPIO2 = AUTO
 * (LED bawaan pada banyak papan tiruan DevKit).
 */
#include "driver/gpio.h"
#include "driver/uart.h"
#include "esp_timer.h"
#include "freertos/FreeRTOS.h"
#include "freertos/task.h"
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

static void kendali_task(void *arg)
{
    static uint8_t b[512];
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
    }
}

void app_main(void)
{
    const uart_config_t u = { .baud_rate = 460800, .data_bits = UART_DATA_8_BITS, .parity = UART_PARITY_DISABLE,
                              .stop_bits = UART_STOP_BITS_1, .flow_ctrl = UART_HW_FLOWCTRL_DISABLE,
                              .source_clk = UART_SCLK_DEFAULT };
    uart_driver_install(LINK, 2048, 2048, 0, NULL, 0);
    uart_param_config(LINK, &u);
    uart_set_rx_full_threshold(LINK, 32);
    uart_set_rx_timeout(LINK, 2);

    const gpio_config_t o = { .pin_bit_mask = BIT64(25) | BIT64(26) | BIT64(13) | BIT64(2), .mode = GPIO_MODE_OUTPUT };
    gpio_config(&o);
    const gpio_config_t i = { .pin_bit_mask = BIT64(BOOT), .mode = GPIO_MODE_INPUT, .pull_up_en = GPIO_PULLUP_ENABLE };
    gpio_config(&i);
    xTaskCreatePinnedToCore(kendali_task, "kendali", 6144, NULL, 10, NULL, 1);
}
