// SPDX-License-Identifier: Apache-2.0
#include "esp_idf_version.h"
#include "esp_log.h"

extern "C" void app_main(void)
{
    ESP_LOGI("kaori-seeed", "Engineering starter (build-only baseline)");
    ESP_LOGI("kaori-seeed", "ESP-IDF: %s", esp_get_idf_version());
    // No board-specific GPIO, display, power, storage or network initialization.
}
