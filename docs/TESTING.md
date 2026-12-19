# Quality engineering and acceptance

Every result must identify the exact commit, toolchain, target board/revision (for hardware tests), date, result and sanitized evidence. Statuses: PASS, FAIL, BLOCKED, DEFERRED, NOT RUN. Simulated results cannot substitute for physical acceptance.

| Gate | Required evidence | Initial status |
|---|---|---|
| Repository | Required files, valid local links and SVG | CI configured; verify exact head |
| Build | ESP-IDF v5.4.5 ESP32-S3 starter cross-build; reproducibility and board partition budget separate | CI configured; verify exact head |
| Unit | Application logic, schema, lifecycle and error paths | NOT RUN |
| Simulator | Portrait/landscape and offline/low-battery/timeout cases | NOT RUN |
| Security | Secret/dependency/license review, TLS failure, scoped tokens | NOT RUN |
| Hardware | Display refresh, touch, buttons, storage, sensors, charging | BLOCKED |
| Recovery | Factory backup and restore, interrupted update, rollback | BLOCKED |
| Power | Actual current, wake time, refresh cost and battery duty cycle | BLOCKED |
| Release | Approved UAT, hashes, SBOM, signed artifact/provenance policy | BLOCKED |

## Trunk integration

Local checks precede a PR to main. Require successful PR CI and independent Doni approval, then squash merge and verify CI on the merged main SHA. Required check enforcement is pending observed bootstrap results. If main fails, stop unrelated changes and fix forward or revert through a reviewed PR. Release qualification requires accepted CI and applicable physical evidence. See [Delivery governance](engineering/DELIVERY.md) and [Quality](engineering/QUALITY.md).

## Regression expectations

Check stale and unknown states, malformed or oversized payloads, network timeouts, SD removal, low battery, orientation changes and restart persistence. Define measurable memory, flash and power budgets only after baseline measurement. Publish no battery claims without measured evidence.

See [hardware acceptance](hardware/ACCEPTANCE.md) and [blueprint](KAORI-SEEED-BLUEPRINT.md).
