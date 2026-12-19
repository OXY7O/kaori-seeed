# KAORI Seeed firmware

Minimal ESP32-S3 ESP-IDF project for build verification only. No board-specific driver, pin mapping, custom partition table, display, touch, storage or power management is implemented. Generic SDK defaults are NOT a validated Sticky flash configuration.

Open this directory in native VS Code and select the ESP-IDF v5.4.5 installation. From an ESP-IDF terminal run:

```sh
idf.py --version
idf.py build
```

Expected artifact: build/kaori_seeed.bin. Do not flash it until physical board identification, stock backup and recovery acceptance, and board-specific flash configuration are reviewed. See [Development](../docs/DEVELOPMENT.md) and [Hardware acceptance](../docs/hardware/ACCEPTANCE.md).
