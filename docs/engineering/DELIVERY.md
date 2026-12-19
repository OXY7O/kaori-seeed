# Repository and delivery governance

**Decision:** accepted 2026-12-19. Single-branch trunk-based development in a monorepo. Applies to firmware, simulator, integrations, tests, tooling, assets and documentation.

## Branch policy

- `main` is the only remote branch and integration trunk. No feature, develop, staging or release branches. Authorized maintainers push small, issue-linked, fast-forward commits directly to main.
- Do not force push, delete main, or introduce merge commits. No bypass actors. Local unpushed work is not a release or an alternate integration branch.
- Pull requests are not the normal delivery path; external contribution acceptance is not launched. Fork proposals do not authorize integration.
- CI is post-integration, not an admission gate. Required pre-push GitHub status checks and mandatory PRs are deliberately not configured for this direct-push model. A failing main blocks subsequent unrelated work and release; fix forward or revert with a new commit.
- Use Conventional Commits, scoped changes, local validation and GitHub Issues for evidence and review.

## Verified ruleset baseline

The maintainer's GitHub CLI output dated 2026-12-19 reports default branch main, branch inventory containing only main, and the following active repository rulesets with empty bypass actor lists:

| Ruleset | Scope | Effective rules |
|---|---|---|
| [KAORI Trunk Protection (29965052)](https://github.com/OXY7O/kaori-seeed/rules/29965052) | refs/heads/main | deletion, non_fast_forward, required_linear_history |
| [KAORI Single Branch Policy (29965053)](https://github.com/OXY7O/kaori-seeed/rules/29965053) | all branches except refs/heads/main | creation |

This records operator-provided readback evidence, not independent destructive enforcement tests. Recheck effective rules, including inherited organization rules, after changes. Administrators may still be able to edit rulesets; no bypass is not an immutable administrative lock.

```sh
REPO=OXY7O/kaori-seeed
gh api "repos/$REPO/branches" --paginate --jq '.[].name'
gh api "repos/$REPO/rulesets" --paginate --jq '.[] | {id,name,enforcement}'
gh api "repos/$REPO/rules/branches/main" --jq '.[].type'
gh api "repos/$REPO/rules/branches/develop" --jq '.[].type'
```

## Daily workflow

From a clean local main, synchronize with `git pull --ff-only`. Implement the accepted issue, run applicable local checks, inspect the diff, and commit. Fetch before pushing; if remote main has advanced, reconcile unpublished commits with rebase, resolve conflicts and rerun validation. Push normally, never force. Verify CI for the exact pushed SHA; record results and review in the issue. If a gate fails, stop unrelated integration and repair or revert. Do not close an issue until its acceptance criteria are met or explicitly deferred by the maintainer.

## Releases

Use Semantic Versioning, reviewed Git tags and GitHub Releases, not release branches. Release only an explicitly accepted commit with exact-head CI, applicable hardware UAT, recovery evidence and verified artifacts. Tag protection/signing policy and release automation are separate future controls. No release is implied by a push to main.

See [Development](../DEVELOPMENT.md), [Testing](../TESTING.md), [Contributing](../../CONTRIBUTING.md) and [Blueprint](../KAORI-SEEED-BLUEPRINT.md).
