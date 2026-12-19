# Quality engineering and acceptance

Every result must identify the exact commit, toolchain, target board/revision (for hardware tests), date, result and sanitized evidence. Statuses: PASS, FAIL, BLOCKED, DEFERRED, NOT RUN. Simulated results cannot substitute for physical acceptance.

| Gate | Required evidence | Initial status |
|---|---|---|
| Repository | Required files, valid local links and SVG | Initial check planned |
| Build | Pinned toolchain, reproducible build, partition budget | NOT RUN |
| Unit | Application logic, schema, lifecycle and error paths | NOT RUN |
| Simulator | Portrait/landscape and offline/low-battery/timeout cases | NOT RUN |
| Security | Secret/dependency/license review, TLS failure, scoped tokens | NOT RUN |
| Hardware | Display refresh, touch, buttons, storage, sensors, charging | BLOCKED |
| Recovery | Factory backup and restore, interrupted update, rollback | BLOCKED |
| Power | Actual current, wake time, refresh cost and battery duty cycle | BLOCKED |
| Release | Approved UAT, hashes, SBOM, signed artifact/provenance policy | BLOCKED |

## Regression expectations

Check stale and unknown states, malformed or oversized payloads, network timeouts, SD removal, low battery, orientation changes and restart persistence. Define measurable memory, flash and power budgets only after baseline measurement. Publish no battery claims without measured evidence.

See [hardware acceptance](hardware/ACCEPTANCE.md) and [blueprint](KAORI-SEEED-BLUEPRINT.md).
