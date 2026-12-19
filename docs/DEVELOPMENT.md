# Development guide

Status: planning / engineering foundation. No target firmware build or flash procedure is available yet.

## Before implementation

- Read the [blueprint](KAORI-SEEED-BLUEPRINT.md) and record architecture decisions, including alternatives and tradeoffs.
- Review the official Seeed board source and documentation. Pin the hardware revision, supported ESP-IDF toolchain and dependencies with license/provenance evidence.
- Establish a reproducible VS Code Dev Container with pinned tools, a non-root development user and no production secrets.
- Build minimal firmware and host simulator separately. Share application contracts and synthetic fixtures rather than board-specific assumptions.

## Local repository validation

Once the repository validation script is available, run from the repository root:

```sh
python3 scripts/check_repository.py
```

This checks repository documentation and branding only; it is not firmware validation.

## Physical device

Do not flash until the [hardware acceptance checklist](hardware/ACCEPTANCE.md) is reviewed and factory recovery is demonstrated. Keep raw backups, serial identifiers and logs outside the public repository.

## Delivery

Issue → local implementation and tests → PR → exact-head CI → hardware UAT if applicable → explicit release approval. Follow [Contributing](../CONTRIBUTING.md) and [Testing](TESTING.md). Branch protection, staging and production release automation are not configured by this guide.
