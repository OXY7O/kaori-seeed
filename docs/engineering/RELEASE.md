# Release governance

Status: policy baseline; no firmware release authorized. Related work: [#2](https://github.com/OXY7O/kaori-seeed/issues/2).

## Protected release identity

The operator's configuration readback on 2026-12-19 reports active tag rulesets [29965434](https://github.com/OXY7O/kaori-seeed/rules/29965434) (immutability) and [29965435](https://github.com/OXY7O/kaori-seeed/rules/29965435) (creation). Immutable releases are enabled according to the setup readback. Confirm full conditions, rules and authorized creation actors before first release; rule names alone do not prove enforcement. No test tags are needed.

## Acceptance

1. Approved issue-linked PR, independent Doni approval and successful required CI; squash merge to main.
2. Verify exact main commit CI. Prepare version and changelog through a reviewed PR.
3. Build candidate artifacts using a reviewed, digest-pinned SDK and record source SHA, toolchain, board, partition layout and SHA-256 manifest. Generate SBOM, provenance/attestation and verification instructions.
4. Obtain applicable physical UAT, recovery, upgrade/rollback and security evidence. Explicitly record deferred tests; do not publish unsupported claims.
5. Obtain explicit release authorization. The designated operator creates the protected semantic-version tag at the accepted SHA and publishes only the accepted artifacts. Verify immutable release and artifact integrity.

Never auto-publish on push or tag alone, mutate an accepted tag, or replace published immutable assets. Correct defects with a new reviewed version. Signing and key management require separate review; never put private keys or device backups in Git.

Engineering Candidate is a manual main-only build workflow, not publication. It records the resolved SDK image digest and source SHA, packages the application binary and SHA-256 manifest, and uploads a short-lived Actions artifact explicitly marked build-only. It does not create tags or releases. The SDK image lock is tracked in firmware/sdk-image.txt, based on successful candidate run 50448323524. Candidate workflow generates separate SPDX JSON inventories for SDK container and firmware source using pinned Syft tooling, includes both in SHA-256 verification, and requests GitHub build provenance for manifest subjects. These inventories are not a complete linked-firmware SBOM; reconcile against actual ESP-IDF components before release. Verify downloaded candidate with `sha256sum -c SHA256SUMS` and `gh attestation verify kaori_seeed.bin --repo OXY7O/kaori-seeed`. Candidate execution with these new controls, complete linked-component inventory, artifact promotion, signing and physical acceptance remain pending. Do not flash candidate artifacts. Do not publish firmware before these gates are met.
