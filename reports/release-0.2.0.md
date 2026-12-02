# ARF 0.2.0 release checks

Release date: 2026-12-02 (Asia/Jerusalem).

This release includes 52 canonical skills, 13 agent definitions, eight workflows and
15 bounded deterministic operations. The README follows the offline HTML overview,
with capability counts, navigation and explicit scientific limits.

## Executed checks

- Export generation: PASS; Codex, ChatGPT, Claude and plugin artifacts use version 0.2.0.
- Unit suite: 108 tests run; 107 PASS, zero failures/errors, one skipped.
  Command: python -m unittest discover -s tests -v.
  Full output: [release-0.2.0-tests.txt](release-0.2.0-tests.txt).
- The skipped test requires directory symlinks, which this host does not permit unprivileged.
- Benchmarks: 14 PASS, zero FAIL/PARTIAL, six NOT TESTED; synthetic deterministic fixtures.
- Structural/source validation: PASS; 52 skills, 13 agents, eight workflows.
- Dashboard generation and --check: PASS.
- Staged credential-pattern scan: no matches; this is a bounded check, not a security certification.

## Release changes

Scientific HTML/JSON reporting, the offline framework dashboard and catalog, Claude adapters,
seven biotechnology product skills and a product-engineer workflow, Consensus discovery guidance,
and current-version archive validation. Historical ZIPs no longer invalidate a current release;
missing current archives are reported, with regression tests for both cases.

Earlier transition errors were caused by concurrent skill-count changes and are superseded by
the completed test run above. Historical 0.1.0, browser, behavioral and native-role reports
retain their original scope. No new live Claude execution, Project upload, independent
scientific review or experimental validation was performed for this release.
