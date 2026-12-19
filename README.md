<p align="center">
  <img src="assets/branding/kaori-seeed-logo.svg" alt="KAORI Seeed" width="112" />
</p>

<h1 align="center">KAORI Seeed</h1>
<p align="center"><strong>Your world, at a glance.</strong></p>
<p align="center">A personal E-Ink companion for connected operations, productivity, and calm technology.</p>

<p align="center">
  <img alt="Status: Planning" src="https://img.shields.io/badge/Status-Planning-7C3AED" />
  <img alt="Target: ESP32-S3" src="https://img.shields.io/badge/Target-ESP32--S3-475569?logo=espressif&amp;logoColor=white" />
  <img alt="Display: E-Ink" src="https://img.shields.io/badge/Display-E--Ink-475569" />
  <img alt="Framework candidate: ESP-IDF" src="https://img.shields.io/badge/Framework-ESP--IDF-7C3AED" />
  <a href="LICENSE"><img alt="License: Apache-2.0" src="https://img.shields.io/badge/License-Apache--2.0-7C3AED" /></a>
</p>

<p align="center">
  <a href="docs/KAORI-SEEED-BLUEPRINT.md">Project Blueprint</a> ·
  <a href="https://kaori.cloud">Website</a> ·
  <a href="https://app.kaori.cloud">Application</a> ·
  <a href="https://docs.kaori.cloud/">Documentation</a>
</p>

## What is KAORI Seeed?

KAORI Seeed is a planned, independently programmable embedded E-Ink companion within the KAORI ecosystem. It brings essential information into view without the distractions of a general-purpose smartphone or tablet.

The first target is **Seeed reTerminal Sticky**. Local applications are designed to work without a KAORI server; optional integrations provide connected context when available. This repository is an independent firmware project, not an official Seeed Studio product.

## What you will be able to do

- **Observe:** View read-only infrastructure health, alerts, capacity and security summaries from KAORI.
- **Organize:** Manage daily tasks, agendas, reminders and local notes.
- **Read:** Access local documents and technical references.
- **Glance:** Use a low-power ambient dashboard with time, room conditions and daily focus.

These are planned capabilities, not currently shipped features.

## Architecture

The proposed platform uses a modular C/C++ firmware architecture with ESP-IDF and FreeRTOS, a board-specific hardware abstraction layer, an E-Ink application framework, bounded synchronization services, and a desktop simulator.

KAORI Application remains authoritative for aggregated operational evidence. The companion is designed for scoped, read-only HTTPS access, with explicit freshness and offline states. No infrastructure administrator credentials or production data belong on the device or in this repository.

See the [architecture and trust boundaries](docs/KAORI-SEEED-BLUEPRINT.md#5-architecture) and [KAORI integration](docs/KAORI-SEEED-BLUEPRINT.md#6-kaori-integration-and-trust-boundaries).

## Development

The primary development environment is native VS Code with the official ESP-IDF extension and ESP-IDF v5.4.5. Open the `firmware/` directory as the VS Code project. Dev Containers are optional, not required. A host simulator is planned for UI development and regression testing before physical hardware UAT.

A minimal ESP32-S3 starter project is available for build-only validation. See [firmware quick start](firmware/README.md) for build commands. Do not flash the generic starter: factory firmware backup, validated recovery and board-specific configuration must precede experimental flashing.

Run the initial repository-only check from the root with `python3 scripts/check_repository.py` (Python 3.9+). See [Development](docs/DEVELOPMENT.md) and [Testing](docs/TESTING.md).

## Repository workflow

KAORI Seeed is a trunk-based monorepo. `main` is the only permanent branch; short-lived issue-linked work branches and Dependabot branches enter main through mandatory PRs, independent approval by @donibawono and CI. Squash merge and delete the branch after integration. Direct pushes are prohibited. Required repository and firmware-build checks are active with strict up-to-date policy.

See [Delivery governance](docs/engineering/DELIVERY.md) for the verified ruleset baseline and release policy.

## Roadmap & release

The project is in planning and engineering foundation. Track [v0.0.1 readiness (#1)](https://github.com/OXY7O/kaori-seeed/issues/1). No firmware release, hardware acceptance or battery-life guarantee is claimed. Repository checks do not certify firmware or hardware.

The [release roadmap](docs/KAORI-SEEED-BLUEPRINT.md#11-release-roadmap) starts with the engineering foundation, then core firmware, personal companion applications, KAORI integration, productivity, and optional voice features. Stable releases require physical hardware validation and reviewed recovery evidence.

## Documentation

- [Product & Engineering Blueprint v1.0](docs/KAORI-SEEED-BLUEPRINT.md)
- [Development guide](docs/DEVELOPMENT.md)
- [Delivery governance](docs/engineering/DELIVERY.md)
- [Software quality engineering](docs/engineering/QUALITY.md)
- [Release governance](docs/engineering/RELEASE.md)
- [Testing and acceptance](docs/TESTING.md)
- [Physical hardware and recovery checklist](docs/hardware/ACCEPTANCE.md)
- [Changelog](CHANGELOG.md)
- [Hardware baseline and acceptance](docs/KAORI-SEEED-BLUEPRINT.md#2-hardware-baseline-and-acceptance)
- [Design system](docs/KAORI-SEEED-BLUEPRINT.md#3-design-system-and-interaction)
- [Quality engineering](docs/KAORI-SEEED-BLUEPRINT.md#9-simulator-and-quality-engineering)
- [Initial engineering backlog](docs/KAORI-SEEED-BLUEPRINT.md#12-initial-engineering-backlog)
- [Seeed hardware documentation](https://www.seeedstudio.com/sticky/docs/en/device-guide/hardware-overview/)

## Feedback, security & license

See [Contributing](CONTRIBUTING.md) for initial delivery guidance and [Security](SECURITY.md) for confidential reporting. Public contribution acceptance is not yet launched. Do not disclose credentials, private operational data, or vulnerability details in public issues.

KAORI-authored software source is licensed under the [Apache License 2.0](LICENSE). See [NOTICE](NOTICE) for copyright, brand exclusions and third-party attribution requirements. KAORI names, trademarks and brand artwork are excluded from the software license. Third-party dependencies remain subject to their respective licenses and must be reviewed before incorporation.
