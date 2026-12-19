# Changelog

All notable project changes are recorded here. This project intends to follow [Keep a Changelog](https://keepachangelog.com/en/1.1.0/) and [Semantic Versioning](https://semver.org/).

## [Unreleased]

### Added

- Product & Engineering Blueprint v1.0 for the Seeed reTerminal Sticky target.
- KAORI Violet SVG identity and ecosystem-aligned README.
- Apache-2.0 software license and copyright/brand notice.
- Initial repository contribution, security, development, testing and review guidance.

- Native VS Code / official ESP-IDF workflow, ESP-IDF v5.4.5 baseline and minimal ESP32-S3 build-only starter.
- Separate CI firmware build check; physical flashing remains gated.

### Changed

- Superseded direct-push governance with PR-gated trunk development, independent Doni CODEOWNER review, squash merge, protected tags and PR/main CI. Added release and quality policies, Dependabot Actions updates and repository validator tests.

- Added C/C++ formatting and static analysis checks and manual build-only candidate packaging with SHA-256 and resolved SDK image identity.

- Pin the CI and candidate ESP-IDF image by digest; add candidate packaging regression tests, SDK/source SPDX inventories and GitHub provenance attestation.

No firmware has been released. Hardware and recovery acceptance remain pending.
