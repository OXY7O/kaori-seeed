# Repository and delivery governance

**Decision:** 2026-12-19, supersedes the initial direct-push model. Trunk-based monorepo development; main is the only permanent branch. Applies to all repository content.

## Branch and review policy

- No direct push to main. Use a short-lived issue-linked `work/<issue>-<slug>` branch or an authorized Dependabot branch; no permanent develop, staging or release branches.
- Every change requires a pull request to main, successful required CI, independent approval by @donibawono, and resolved review conversations. Dismiss stale reviews after new commits; require approval of the latest reviewable push. Doni must not author the PR that he is required to approve.
- The sole wildcard CODEOWNER is @donibawono. The bootstrap PR adding CODEOWNERS must explicitly receive his approval because the base branch controls code ownership. After merge, GitHub enforces code owner review for subsequent PRs.
- Squash merge only; auto-delete short-lived branches. No force push, main deletion, or bypass. No automatic bot merge.
- Require current base checks and successful repository and firmware-build contexts. Verify merged main SHA afterward. Bootstrap PR #4 and merged main CI passed.

## Operator configuration readback

On 2026-12-19 the maintainer supplied readback showing the following active rulesets:

| Ruleset | Purpose |
|---|---|
| [29965052](https://github.com/OXY7O/kaori-seeed/rules/29965052) | Main deletion, non-fast-forward, linear history, mandatory PR, code owner review, 1 approval, latest push approval, stale-review dismissal, resolved discussions, squash |
| [29965053](https://github.com/OXY7O/kaori-seeed/rules/29965053) | Restrict creation outside main, work/* and Dependabot namespaces |
| [29965434](https://github.com/OXY7O/kaori-seeed/rules/29965434) | Tag immutability |
| [29965435](https://github.com/OXY7O/kaori-seeed/rules/29965435) | Release tag creation authorization |

Squash-only and delete-on-merge are enabled in the readback. Required status checks repository and firmware-build are active with strict up-to-date policy per operator readback. Recheck full effective rules, bypass actors, and tag creation authorization before release. Administrators can still change settings; rule names alone do not prove enforcement.

## Daily workflow

Synchronize main with `git pull --ff-only`; create the issue-linked work branch; implement small changes, run local checks, review the diff, and commit using Conventional Commits. Open a PR and request @donibawono. If the base advances, incorporate the current base on the work branch and re-run checks; do not rewrite main. Obtain fresh approval after changes, verify required CI, then squash merge and delete the branch. Record acceptance evidence. If main fails, stop unrelated work and repair or revert through another reviewed PR.

See [Development](../DEVELOPMENT.md), [Testing](../TESTING.md), [Quality](QUALITY.md), [Release](RELEASE.md) and [Contributing](../../CONTRIBUTING.md).
