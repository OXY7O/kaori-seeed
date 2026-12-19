# Software quality engineering

Related work: [#3](https://github.com/OXY7O/kaori-seeed/issues/3). The initial PR admission baseline is repository validation plus ESP32-S3 starter cross-build. Both must succeed on the PR's current head/merge candidate before squash merge; verify the merged main SHA afterward. Required contexts repository and firmware-build are active per operator readback; bootstrap PR #4 and merged main CI passed.

| Control | Baseline / status |
|---|---|
| Repository policy, local links, SVG | Existing Python validation |
| Python validator unit tests | Added in bootstrap |
| ESP-IDF v5.4.5 build | Pinned SDK image in firmware/sdk-image.txt; PR and candidate execution acceptance pending |
| C/C++ formatting and static analysis | clang-format-18 and cppcheck mandatory baseline passed in PR #5 and merged main CI; exact package versions still pending |
| Host and embedded unit tests | Pending application implementation |
| GitHub secret scanning / push protection | Enabled per operator readback |
| Dependabot alerts / security updates | Enabled per operator readback; Actions update config added |
| CodeQL | Default setup configured; operator CLI evidence: actions, C/C++, Python, zero reported results and no analysis errors on PR #6 and its base |
| Dependency review | PR dependency-review-action v4.9.0 (SHA-pinned), blocks moderate or higher vulnerabilities in runtime, development and unknown scopes; PR #6 CI passed. GitHub dependency graph coverage does not certify ESP-IDF or firmware transitive dependencies. |
| Size / memory / visual regression | Pending measured budgets, simulator and hardware |
| Hardware UAT / power / recovery | Blocked until physical device and recovery readiness |
| SBOM / provenance / release signing | Candidate build and SHA-256 verified; SDK container and firmware-source SBOM scans plus provenance action proposed. Full linked firmware dependency coverage and signing remain pending |

No privileged pull_request_target workflow, production secrets, shared self-hosted runner or automatic bot merge. Review dependency changes through the same PR gate. A passing starter build is not hardware validation. No unsupported checks are reported as passed. See [Testing](../TESTING.md), [Delivery](DELIVERY.md), [Release](RELEASE.md).
