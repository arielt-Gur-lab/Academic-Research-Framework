# PCR bench-sheet validation — 2026-12-03

Implemented on `codex/pcr-bench-sheet`, based on fetched `origin/main` at `d2e3f1e`.
The original checkout was 17 commits behind and contained pre-existing edits to 13 portable
roles plus an untracked `tools/report_contracts.py`. Those files were left untouched in that
checkout. A separate Git worktree isolates this change. No role or workflow was added.

## Scope and integration

- Canonical skill follows ARF frontmatter, headings and consumer-specific output conventions.
- `pcr-bench` is registered in the CLI, registry, dashboard tool reference and generated catalogs.
- The plugin packages both Python helpers, the shared reference and both input fixtures.
- Claude native skills and ChatGPT/Claude portable libraries are regenerated from canonical sources.
- Generated dashboard changes also reconcile previously unbuilt skill-first changes already on main;
  they do not introduce unrelated canonical source changes.

## Executed checks

- Full standard-library test suite: final results in `pcr-bench-sheet/unit-tests-final.txt`.
  PCR regressions cover controls/replicates, preserved and blank IDs, decimal volumes, stock-aware
  mix compatibility, cycle totals, strip preferences, mapping corruption, gel/marker capacity,
  CLI provenance and overwrite refusal, PDF language guards and page counts.
- The new isolated plugin test executes the shipped fixture through the shipped CLI.
- An initial full run exposed a test comparing Windows CRLF source bytes to normalized LF exports.
  The assertion now compares decoded text, consistent with ARF's text exporter. The initial failure
  is retained in `pcr-bench-sheet/unit-tests-first-run.txt` rather than hidden.
- `python benchmarks/run.py`: 14 PASS, 0 FAIL, 0 PARTIAL, 6 NOT TESTED. The six unevaluated
  reasoning cases remain unevaluated; no independent-agent evaluation is claimed.
- `python tools/validate.py`: PASS, 53 skills, 13 existing agents, 8 existing workflows.
- `python tools/build_dashboard.py --check`: PASS, no stale generated files.
- `git diff --check`: PASS after normalizing generated benchmark report line endings.

## PDF verification

Generated and visually inspected every page of `pcr-bench-sheet/single-qia.pdf` (8 reactions)
and `pcr-bench-sheet/multiple-qia.pdf` (12 reactions). Each is exactly one A4 page. English text,
restrained section colors, readable thermal blocks, separate template/water addition, sequential
strip IDs, one two-column sample key and blank handwriting slots were checked. QIA gel rows
have 12 wells; the 12-tube example loads in one row. Strips still have eight positions.
Neither markers nor results tables appear by default. A larger synthetic plan paginates in tests.
Poppler emitted missing fallback-font notices, but the rendered Helvetica pages showed no missing
glyphs, clipping or overlap. Same-stem JSON receipts record exact input, result and PDF hashes,
Python and ReportLab versions and the rendering command.

## Limits

Optional ReportLab is needed only for PDF output. Non-English Latin text needs complete translated
labels and a covering TTF; RTL/complex shaping requires another visually verified renderer.
The Windows host skips the existing directory-symlink creation test. Arithmetic validation is not
assay validation. No missing scientific settings are inferred from the synthetic examples.
Installed plugin-cache activation and authenticated ChatGPT/Claude imports were not performed;
repository discovery and generated export execution were verified locally.
