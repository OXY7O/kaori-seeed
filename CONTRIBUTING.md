# Contributing to KAORI Seeed

KAORI Seeed is in engineering foundation. Contributions and release acceptance are governed by maintainers; this file does not announce an open contribution program.

## Workflow

1. Start with an accepted issue defining scope, dependencies, acceptance criteria and risk.
2. Work on local `main` and keep changes small, issue-linked and focused. No feature, staging or release branches.
3. Run relevant local checks, review the diff, commit using Conventional Commits and push normally to `main`.
4. Verify exact-head CI and record evidence in the issue. If CI fails, stop unrelated work and fix forward or revert; never force push.
5. Require maintainer acceptance and applicable hardware UAT before release.

Do not use production credentials, private device backups or live infrastructure data in tests. Use synthetic fixtures. Do not enable irreversible security fuses or overwrite factory firmware without the documented recovery gate.

See [Development](docs/DEVELOPMENT.md), [Testing](docs/TESTING.md), [Blueprint](docs/KAORI-SEEED-BLUEPRINT.md), [Security](SECURITY.md), [License](LICENSE) and [Notice](NOTICE). New third-party code, drivers, fonts and icons require provenance and licensing review before inclusion. No deployment or release is implied by a push. See [Delivery governance](docs/engineering/DELIVERY.md) for the active single-branch policy.
