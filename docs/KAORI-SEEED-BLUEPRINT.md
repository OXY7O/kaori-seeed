# KAORI Seeed — Product & Engineering Blueprint v1.0

**Recorded:** 2026-12-19  
**Status:** Product concept accepted for documentation; engineering proposals pending validation.  
**Target:** Seeed reTerminal Sticky, ESP32-S3.  
**Repository:** OXY7O/kaori-seeed

> Your world, at a glance. Less distraction. More awareness.

## 1. Product charter

KAORI Seeed is an independent, programmable personal E-Ink companion within the KAORI ecosystem. It is an embedded application platform, not a general-purpose Linux/Android OS, and not merely a single-purpose reader or dashboard.

Four product pillars:
- Infrastructure companion: operational health, alert and security awareness.
- Personal productivity: agenda, tasks, reminders and notes.
- Digital reading: local documents, books and technical references.
- Ambient dashboard: glanceable information, including indoor conditions and desk mode.

Design principles: calm technology, offline-first, low-power by design, privacy-first, modular architecture, reproducible builds and open-source development. Local functionality must not depend on a KAORI server. The first device is Sticky; additional boards are exploratory, not commitments.

## 2. Hardware baseline and acceptance

Working assumptions from Seeed documentation: ESP32-S3R8 dual core up to 240 MHz, 8 MB PSRAM, 32 MB flash, 3.97-inch 480 × 800 E-Ink panel, four grayscale levels, 750 mAh battery, Wi-Fi 2.4 GHz, BLE, touch, MicroSD, USB-C, RTC, buttons, microphone, buzzer, temperature/humidity sensor, IMU and battery gauge. Exact chip variants, pin assignments, power domains, refresh modes and wake capabilities must be checked against the received board revision and upstream source.

Before flashing:
- Record board revision, factory firmware version, device functionality, display, touch, buttons, sensors, storage, USB and connectivity.
- Inspect actual flash size, partition table and boot/recovery capabilities; make a full backup where supported and record a SHA-256 checksum.
- Keep original firmware images, logs and device identifiers privately, not in the public repository. Verify a documented restoration path before replacing factory firmware.
- Validate charging, battery readings, deep sleep, wake sources, touch mapping and orientation on physical hardware.
- Never program irreversible eFuses, enable production secure boot or change permanent flash-encryption settings during exploratory development.

Hardware acceptance and recovery are not yet performed. All hardware assumptions remain subject to verification.

## 3. Design system and interaction

Native 480 × 800 portrait baseline with a separate 800 × 480 landscape layout. Monochrome first; four-level grayscale only where supported. Black, dark gray, light gray and white; large legible typography, sufficient whitespace, strong contrast and simple icons. Candidate fonts: Inter (UI), JetBrains Mono (technical data), Noto Serif (reader), with bitmap subsets and license review. Candidate icons: Lucide. Avoid continuous animations and excessive full-screen refresh.

Home: status bar, time/date, next event, daily focus, tasks, infrastructure status, room conditions. Launcher: simple application grid or list. Operations: health summary, clusters/nodes/workloads, warnings, critical alerts, resource bars and last successful sync. Desk mode: landscape clock, room temperature/humidity, agenda and operational summary. Settings: device/network/display/power/security/update information. Provide clear back/home actions, readable touch targets, explicit offline and stale indicators, empty/loading/error states and consistent navigation.

Illustrative screen map (mock data only):

```text
HOME                  LAUNCHER              OPERATIONS
KAORI       WiFi 92%  Applications          Production
       08:45          Ops       Alerts      HEALTHY
Saturday, 19 Dec      Tasks     Calendar    Clusters      3/3
Next: 09:00 Review    Notes     Reader      Nodes        24/24
Tasks: 4 remaining    Sensors   Voice       Warnings         2
Infra: Operational    Files     Settings    Critical         0
Room: 27.4C / 64%                           Last sync 08:44
```

Refresh policy: dirty regions/partial updates when supported, scheduled full refresh to control ghosting, measured refresh latency, manual refresh and clear status for long operations. Orientation changes must be debounced. No claim of real-time monitoring while asleep.

## 4. Application catalog

| Application | Purpose |
|---|---|
| Home | Clock, agenda, daily focus, status, configurable widgets |
| KAORI Operations | Infrastructure health, workloads, storage, security, capacity |
| Alert Center | Active alerts, severity, summaries, history |
| Tasks | Local checklist, priorities, optional TickTick integration |
| Calendar | Daily/weekly agenda, upcoming events |
| Notes | Local quick notes, checklists, simple Markdown |
| Reader | TXT/Markdown first; EPUB later, subject to resource budget |
| Voice Capture | Explicit push-to-record, local audio, optional transcription |
| Environment | Temperature, humidity, sensor history |
| Weather | Cached forecast via optional provider |
| Files | MicroSD browser, documents, cache/storage management |
| Settings | Network, display, power, provisioning, security and firmware updates |

Applications have lifecycle, event handling, cache and refresh policy; not all run concurrently. Phase delivery rather than ship all apps in the first release.

AI button concept: short press context action/refresh, double press Home, long press voice capture, sleep press wake, subject to actual button/power wiring. Voice processing uses optional local or cloud backend, not an on-device LLM. Microphone is off by default; user initiates recording and confirms any task/note creation. No voice-triggered infrastructure mutations.

## 5. Architecture

```mermaid
flowchart TD
  A[Applications: Home, Operations, Productivity, Reader, Settings] --> B[Application framework: registry, lifecycle, navigation, event bus, widgets]
  B --> C[Core services: sync, networking, scheduler, storage, security, OTA, telemetry, power]
  B --> U[E-Ink UI engine]
  U --> H[Hardware abstraction layer]
  C --> H
  H --> R[ESP-IDF and FreeRTOS]
  R --> D[Seeed reTerminal Sticky BSP and hardware]
```

Application logic must depend on interfaces, not board pin numbers. Board support implements display, touch, buttons, RTC, audio, sensors, storage and power contracts. Host simulator implements compatible mock interfaces. Use bounded queues, explicit resource ownership, timeouts and cancellation; avoid unmanaged background polling. Define memory, storage and flash budgets after baseline measurements. Additional boards require independently validated BSP, display, input, power and recovery profiles.

Proposed technology baseline (not dependency lock):
- C/C++17, ESP-IDF v5.4.5 (initial pinned development baseline; Sticky BSP compatibility pending physical validation), FreeRTOS, CMake/Ninja.
- Lightweight E-Ink canvas; evaluate reuse of official display/UI components before committing to custom rendering. Pre-generated bitmap font subsets.
- ESP HTTPS client, cJSON, optional MQTT; local/BLE provisioning; NVS configuration, LittleFS candidate for internal files, FATFS for MicroSD.
- Unity tests, SDL2 candidate host simulator, native VS Code + official ESP-IDF extension, optional Dev Container, GitHub Actions, Markdown/ADRs, semantic versioning.
- Apache-2.0 adopted for KAORI-authored software source; see [LICENSE](../LICENSE) and [NOTICE](../NOTICE). Brand artwork is excluded. Upstream driver, dependency, font and icon licensing remains subject to review.

## 6. KAORI integration and trust boundaries

KAORI Application remains the source of aggregated evidence, analytics and intelligence; firmware consumes minimal read-only summaries via a versioned HTTPS companion API or optional gateway. Avoid direct infrastructure provider credentials on the device. Standalone local functionality remains available.

Proposed API contract (not existing KAORI endpoints):

| Endpoint | Purpose |
|---|---|
| GET /api/companion/v1/overview | Operational overview |
| GET /api/companion/v1/clusters | Cluster health |
| GET /api/companion/v1/alerts | Alert summary |
| GET /api/companion/v1/security | Security posture |
| GET /api/companion/v1/capacity | Utilization |
| GET /api/companion/v1/device | Device configuration |

Example synthetic payload:
```json
{
  "schema_version": 1,
  "environment": "example",
  "status": "operational",
  "freshness": "fresh",
  "observed_at": "2026-12-19T01:44:00Z",
  "clusters": {"total": 3, "healthy": 3},
  "nodes": {"total": 24, "ready": 24},
  "alerts": {"critical": 0, "warning": 2},
  "utilization": {"cpu": 42, "memory": 68, "storage": 54}
}
```

Enforce TLS certificate validation, least-privilege device scope, expiring/revocable credentials, cache minimization, explicit last successful sync, stale/unknown semantics, and bounded payloads. A failed request must not overwrite a known-good snapshot with a false healthy state. No kubeconfig, SSH private keys, Vault root tokens, administrator secrets or production data in the repo. No infrastructure writes, approval actions or execution controls in initial scope. Separate optional personal integrations from infrastructure access. Device reset must clear local sensitive data; define lost-device revocation and storage encryption threat model.

Integration priorities:
- P0: KAORI companion contract.
- P1: local storage, TickTick and Google Calendar (via supported APIs; optional gateway for OAuth).
- P2: weather, standalone Prometheus/Alertmanager, Home Assistant, MQTT.
- P3: optional speech-to-text and LLM gateway.
- External integrations require API availability, permissions, rate limits, privacy and authentication review; none are implemented.

## 7. Power and offline lifecycle

Wake → restore state → enable only required peripherals → bounded sync → render changed areas → persist cache/state → sleep. Use RTC or supported button wake, Wi-Fi backoff, manual sync and conditional requests. USB-powered live mode is distinct from battery modes.

| Profile | Proposed sync interval |
|---|---|
| Live (USB) | 1 minute |
| Active | 5 minutes |
| Balanced | 15 minutes |
| Eco | 60 minutes |
| Ultra Eco | 6 hours |
| Offline | Manual |

Intervals are configurable proposals, not measured guarantees. Display last update and freshness even when offline. Estimate runtime using effective capacity divided by time-weighted average current; e.g. at 750 mAh, 85% usable capacity, 8 s active every 15 min, 150 mA active and 0.2 mA sleep, theoretical runtime is about 17 days. These are hypothetical inputs, not hardware results. Measure current at the device/battery, Wi-Fi connection cost, refresh cost, wake latency, deep-sleep leakage and real-world duty cycle before publishing battery claims.

## 8. Repository target layout

```text
kaori-seeed/
  .devcontainer/ (optional, only if needed)
  .github/workflows/
  firmware/
    main/
    components/{board,hal,kernel,framework,ui,services,integrations,apps}/
    partitions.csv
    sdkconfig.defaults
    CMakeLists.txt
  boards/reterminal-sticky/
  simulator/{desktop,fixtures}/
  assets/{fonts,icons,themes}/
  companion/{api-contract,gateway}/
  tests/{unit,integration,visual,hardware,fixtures}/
  scripts/{build,flash,recovery,release}/
  docs/{architecture,development,hardware,design-system,security,testing,user-guide,adr,roadmap}/
  README.md
  CHANGELOG.md
  CONTRIBUTING.md
  SECURITY.md
  LICENSE
  VERSION
  .gitignore
```

This is a target layout, not a requirement to create empty directories. Introduce components only with meaningful content. Public repository must use synthetic fixtures, no device dumps or credentials. Keep dependencies pinned and documented. The monorepo uses trunk-based development: main is the only permanent branch, with temporary issue-linked work branches, mandatory PR, required CI, independent Doni approval and squash merge. See [Delivery governance](engineering/DELIVERY.md).

## 9. Simulator and quality engineering

Desktop simulator shares application/UI logic with firmware and models portrait/landscape, touch/buttons, sensor data, power states, network and API fixtures. It should export native-resolution framebuffer screenshots for reproducible visual review. Include stale data, network timeout, low battery, malformed payload and unavailable storage cases. Simulator cannot validate real E-Ink ghosting, physical refresh latency, battery drain or electrical peripherals.

Quality gates: clang-format; clang-tidy/cppcheck; Unity unit tests; mocked integration and JSON schema contract tests; framebuffer snapshots; reproducible target cross-build; heap/PSRAM/stack and firmware-size regressions; secret/dependency scanning; license review; hardware-in-the-loop, measured power and recovery tests; SHA-256, SBOM and provenance for release artifacts.

Lifecycle: issue with acceptance criteria → implementation and local tests → simulator/UI review when applicable → mandatory PR → required CI and independent Doni approval → squash merge to main → merged-head CI → artifact verification → physical hardware UAT → release approval. No permanent development, staging or release branches; delete temporary work branches after merge. Fix forward or revert through a reviewed PR on CI failure. Do not substitute simulated PASS for hardware PASS. Track blocked/deferred tests and evidence.

## 10. Firmware lifecycle and recovery

Candidate partition design: bootloader, partition table, NVS, OTA metadata, recovery/factory app, dual OTA application slots, persistent storage. Actual sizes/offsets depend on board flash and firmware build; do not assume compatibility with factory layout. Define migration, rollback and recovery procedure before OTA delivery.

OTA should validate board compatibility, version, integrity and authenticity, preserve recoverability and only mark a new slot valid after startup diagnostics. Failed validation must allow rollback. Test interrupted updates, low battery, invalid binaries and configuration migration on hardware. Decide signing, secure boot, encryption, key management and anti-rollback policy separately before production; avoid irreversible changes on engineering units.

## 11. Release roadmap

| Version | Proposed outcome |
|---|---|
| v0.0.1 | Engineering foundation: charter, tooling, reproducible build, simulator and recovery plan |
| v0.1.0 | Core firmware: boot, display, input, sensors, storage, settings, power |
| v0.2.0 | Personal companion: Home, launcher, local calendar/notes/tasks, desk mode |
| v0.3.0 | KAORI integration: companion API, operations, alerts, freshness |
| v0.4.0 | Productivity: TickTick/calendar providers, weather, reading |
| v0.5.0 | Voice and intelligence: explicit capture, optional gateway, contextual info |
| v0.6.0 | Platform expansion: widgets, adapters, experimental multi-board support |
| v0.9.0 | Release candidate: physical UAT, reliability, security, power optimization |
| v1.0.0 | Stable firmware, recovery/user docs, verified artifacts |

No dates promised. Release qualification requires evidence and scope review; roadmap items may change.

## 12. Initial engineering backlog

- [ ] Review product charter and architecture; record ADRs and repository governance.
- [ ] Validate native VS Code + ESP-IDF v5.4.5 setup and minimal build; review upstream drivers/licenses. Dev Container is optional.
- [ ] Implement reproducible minimal target firmware build.
- [ ] Implement host simulator foundation and synthetic fixtures.
- [ ] Define E-Ink design system and portrait/landscape screen specifications.
- [ ] Define software quality engineering framework and implement CI gates.
- [ ] On device arrival: hardware inspection, stock firmware backup, validated recovery.
- [ ] Implement board support/HAL and Hello KAORI screen after safe recovery readiness.
- [ ] Validate onboard peripherals and measure baseline refresh, memory and power.
- [ ] Define versioned companion contract and offline/stale semantics before backend integration.

Initial work can proceed without hardware on documentation, build tooling, mock interfaces and simulator. Flashing, actual peripheral and power acceptance remain blocked until the physical device and recovery path are verified.

## 13. Upstream references

- [Seeed hardware source](https://github.com/Seeed-Projects/OSHW-reTerminal-Sticky)
- [Hardware overview](https://www.seeedstudio.com/sticky/docs/en/device-guide/hardware-overview/)
- [ESP-IDF development basics](https://www.seeedstudio.com/sticky/docs/en/device-guide/esp-basics/)
- [Pages and peripherals](https://www.seeedstudio.com/sticky/docs/en/device-guide/esp-pages/)
- [Refresh and low power](https://www.seeedstudio.com/sticky/docs/en/device-guide/esp-refresh/)
- [ESP-IDF](https://github.com/espressif/esp-idf)

References are starting points from the planning discussion; pin and verify upstream revisions, licensing and board compatibility during engineering foundation.

## 14. Decision register

Accepted for recording: KAORI Seeed concept, Sticky as the initial target, the product/engineering direction, and PR-gated trunk-based monorepo governance with independent Doni approval (2026-12-19). Apache-2.0 is adopted for KAORI-authored software source; third-party licensing remains subject to review. Proposed, not final: API, technology versions, button mapping, UI details, power profile, partition design, roadmap sequencing and multi-board support. No firmware, integrations, hardware UAT or release are claimed by this blueprint.
