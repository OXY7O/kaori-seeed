# Security policy

## Supported versions

No firmware release exists yet. No supported-version or response-time commitment is made.

## Reporting

Report potential vulnerabilities privately using GitHub's private vulnerability reporting if enabled, or follow the [OXY7O organization security guidance](https://github.com/OXY7O/.github/blob/main/SECURITY.md). Availability of private reporting for this repository has not been verified. Never post credentials, device dumps, private logs or exploit details in public issues.

Provide affected version or commit, affected component, impact, sanitized reproduction information and any mitigations through the confidential channel.

## Security boundaries

- Initial KAORI integration is scoped and read-only. No administrator tokens, kubeconfigs or SSH keys on the device.
- Verify TLS and artifact authenticity; avoid default shared credentials. Document token revocation, offline data handling and lost-device risk.
- Treat backup images and diagnostics as sensitive. Keep them outside Git and use synthetic fixtures.
- Hardware recovery must be verified before experimental flashing; irreversible eFuse changes require separately reviewed authorization.
- Review upstream licenses, dependencies, SBOM and release integrity before firmware distribution.

See [Blueprint](docs/KAORI-SEEED-BLUEPRINT.md) for proposed trust boundaries and release controls.
