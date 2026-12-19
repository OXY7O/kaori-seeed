# Contributing to KAORI Seeed

KAORI Seeed is in engineering foundation. Contributions and release acceptance are governed by maintainers; this file does not announce an open contribution program.

## Workflow

1. Start with an accepted issue defining scope, dependencies, acceptance criteria and risk.
2. Synchronize main and create a short-lived issue-linked `work/*` branch. No permanent development, staging or release branches.
3. Run local checks, review the diff, commit using Conventional Commits and open a PR to main.
4. Obtain required CI and independent approval by @donibawono after the latest reviewable push, resolve threads, then squash merge and delete the branch. Direct push to main is prohibited.
5. Verify merged main CI and record evidence. Fix forward or revert through a reviewed PR if needed. Release requires separate acceptance and applicable hardware UAT.

Do not use production credentials, private device backups or live infrastructure data in tests. Use synthetic fixtures. Do not enable irreversible security fuses or overwrite factory firmware without the documented recovery gate.

See [Development](docs/DEVELOPMENT.md), [Testing](docs/TESTING.md), [Blueprint](docs/KAORI-SEEED-BLUEPRINT.md), [Security](SECURITY.md), [License](LICENSE) and [Notice](NOTICE). New third-party code, drivers, fonts and icons require provenance and licensing review before inclusion. No deployment or release is implied by a push. See [Delivery governance](docs/engineering/DELIVERY.md) for the mandatory PR trunk policy.
