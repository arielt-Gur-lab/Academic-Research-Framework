# Claude compatibility verification

Date: 2026-12-02

Implemented: repository-scoped CLAUDE.md, native Claude skills and subagent Markdown,
assigned-skill preloading, portable Claude Projects knowledge/instructions, deterministic
ZIP generation and shared source/output hashes. Canonical scientific instructions are
reused. No account upload, global installation or permission changes were performed.

Observed verification:

- Initial 45-skill / 12-agent export and structural validation: PASS.
- Full test run: 106 tests, 103 passed, one symlink test skipped by host restrictions,
  two setup errors as concurrently added skills changed the expected source count.
- Isolated export-suite snapshot during the 0.2.0 transition: 18 tests, 15 passed,
  one symlink skip, two validation failures. The snapshot contained the release's
  temporarily inconsistent skill metadata versions and workflow count.
- Claude-specific tests: role bodies and assigned-skill preloading PASS; modified
  Claude skill detection PASS; unexpected Project export file rejection PASS.
- Repeated ZIP generation was byte-identical in the isolated export tests.
- Benchmarks run: 14 PASS, 6 NOT TESTED, 0 FAIL. These do not test Claude behavior.

The parallel framework expansion is responsible for final release synchronization;
rerun export.py and validate.py after its canonical changes. The Claude adapter also
generated 52 skills and 13 agents during that expansion. Do not interpret the above
as an all-green validation of the unfinished 0.2.0 release.

Claude Code was not found on PATH. Native discovery, real Claude delegation, authenticated
Project upload and retrieval remain NOT TESTED. Follow documentation/claude.md for the
host smoke checks. Portable role text does not prove independently executed review.

## Completed framework release checks

The synchronized 0.2.0 release subsequently passed 107 tests with one host symlink skip,
plus export and structural validation. See [release-0.2.0.md](release-0.2.0.md).
The transition results above are historical; live Claude checks remain NOT TESTED.
