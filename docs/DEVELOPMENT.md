# Development guide

Native VS Code + official ESP-IDF extension is the primary environment. A Dev Container is optional; no Docker or WSL is required for native development, USB access or local builds.

## Toolchain

- Git, VS Code and the [official ESP-IDF extension](https://marketplace.visualstudio.com/items?itemName=espressif.esp-idf-extension).
- Select ESP-IDF **v5.4.5**, with ESP32-S3 tools. See [Espressif installation guide](https://docs.espressif.com/projects/vscode-esp-idf-extension/en/latest/installation.html).
- Seeed's [official ESP-IDF demo guide](https://www.seeedstudio.com/sticky/docs/en/device-guide/esp-basics/) uses the v5.4 family. The selected patch is the initial engineering baseline, not a claim of tested Sticky hardware compatibility.
- Review upstream board source, exact revision, driver licensing and SDK compatibility before importing drivers.

## Windows quick start

In PowerShell, clone the repository and open the firmware directory:

```powershell
git clone https://github.com/OXY7O/kaori-seeed.git
cd kaori-seeed
code --install-extension espressif.esp-idf-extension
code --install-extension ms-vscode.cpptools
code firmware
```

In VS Code, use the ESP-IDF extension setup wizard / installation selector to configure v5.4.5. Open an ESP-IDF terminal in the firmware folder:

```sh
idf.py --version
idf.py build
```

The starter sets ESP32-S3 as the target. Expected output: build/kaori_seeed.bin. It does not configure board peripherals. No physical device is needed to compile. Do not run flash, erase or combined build/flash commands yet.

Linux/macOS developers can use the same native extension or the official ESP-IDF installation guide. Host-specific SDK paths and serial ports stay local. Committed VS Code files are limited to portable recommendations and settings.

## Repository validation

From the repository root:

```sh
python3 scripts/check_repository.py
```

This checks documentation and branding, not firmware. CI has a separate build-only job using the official ESP-IDF image. Container use in CI does not require a local Dev Container. CI and candidate builds use the digest lock in [firmware/sdk-image.txt](../firmware/sdk-image.txt). Native development uses ESP-IDF v5.4.5; bit-for-bit reproducibility is not yet demonstrated.

## Hardware arrival

Follow [hardware acceptance](hardware/ACCEPTANCE.md) first: identify revision, test stock functionality, inspect flash/recovery capabilities, back up factory firmware privately, demonstrate recovery under an approved controlled procedure, then review board-specific partition, flash, PSRAM and pin configuration. Generic starter firmware is not approved for flashing. After recovery readiness, implement and validate the board support package and display/input drivers before building applications.

## Delivery

Issue → synchronize main → short-lived work branch → local tests → PR to main → required CI and independent Doni approval → squash merge and auto-delete branch → verify merged main CI → hardware UAT when applicable → explicit release approval. Use `git pull --ff-only` on main before work. Never push directly to main. See [Delivery governance](engineering/DELIVERY.md), [Contributing](../CONTRIBUTING.md), [Testing](TESTING.md) and [Blueprint](KAORI-SEEED-BLUEPRINT.md). Required repository and firmware-build checks are active. The manual build-only candidate workflow does not publish releases.
