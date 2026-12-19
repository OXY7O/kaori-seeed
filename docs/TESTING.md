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

Local checks precede direct push to main; GitHub Actions validates the exact integrated commit afterward. This is post-integration CI, not a pre-push admission gate. Stop unrelated changes when CI fails, fix forward or revert without rewriting history. Release qualification requires accepted exact-head CI and applicable physical evidence. See [Delivery governance](engineering/DELIVERY.md).

## Regression expectations

Check stale and unknown states, malformed or oversized payloads, network timeouts, SD removal, low battery, orientation changes and restart persistence. Define measurable memory, flash and power budgets only after baseline measurement. Publish no battery claims without measured evidence.

See [hardware acceptance](hardware/ACCEPTANCE.md) and [blueprint](KAORI-SEEED-BLUEPRINT.md).
