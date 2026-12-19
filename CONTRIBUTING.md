# Contributing to KAORI Seeed

KAORI Seeed is in engineering foundation. Contributions and release acceptance are governed by maintainers; this file does not announce an open contribution program.

## Workflow

1. Start with an accepted issue defining scope, dependencies, acceptance criteria and risk.
2. Use an issue-linked branch after branch governance is established. Keep changes small and avoid unrelated refactoring.
3. Run relevant local checks, document results and open a pull request with evidence.
4. Require maintainer review, exact-head CI and applicable hardware UAT before release acceptance.

Do not use production credentials, private device backups or live infrastructure data in tests. Use synthetic fixtures. Do not enable irreversible security fuses or overwrite factory firmware without the documented recovery gate.

See [Development](docs/DEVELOPMENT.md), [Testing](docs/TESTING.md), [Blueprint](docs/KAORI-SEEED-BLUEPRINT.md), [Security](SECURITY.md), [License](LICENSE) and [Notice](NOTICE). New third-party code, drivers, fonts and icons require provenance and licensing review before inclusion. No deployment or release is implied by a merged PR.
