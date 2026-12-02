# Scientific reporting upgrade — implementation and verification

Scope: research-task outputs only. The supplied partial contracts were connected to a modular reusable renderer. Existing native envelopes and CLI are preserved. All 13 portable roles and eight workflows have additive task-specific reporting profiles. No new agent or scientific inference engine was added. P1 remains appropriate because HTML is conditional, not a prerequisite for machine work.

## Executed evidence

- Initial component CI run 46973312403: Python 3.11, 132 tests, structural validation, deterministic benchmarks and eight synthetic reports completed.
- Integrated CI run 46974764495, commit 5190b00: export and structural validation PASS (52 skills, 13 roles, eight workflows); 133 unit tests, no failures; deterministic benchmark 14 PASS, zero FAIL/PARTIAL, six behavioral NOT TESTED; all eight synthetic reports generated.
- Actual headless Chromium, Playwright 1.65.3 (Apache-2.0, pinned test-only dependency, not required for report generation or offline viewing): eight file-URL reports opened offline with zero HTTP requests and zero page errors. Search/column filters and visible/total counts, sort, exact-ID linked selection, reset, CSV/JSON/SVG downloads, zoom, print media including hidden rows, and RTL narrow layout passed automated browser assertions.
- Statistics and synthetic trace screenshots were actually inspected: labels, units, plot and exact source tables were readable. Plots currently use basic endpoint ticks, not publication-quality statistical chart formatting; trace fixture has nine indices and does not establish long-read navigation quality.
- All eight desktop screenshots, narrow RTL screenshot, print PDF and examples are retained in the CI artifact at https://github.com/arielt-Gur-lab/Academic-Research-Framework/actions/runs/46974764495/artifacts/15656647012 . Full visual inspection across all screens and physical print inspection remain NOT TESTED.
- The first browser dependency install failed because the selected version was unavailable; corrected to a version listed by pip. The following generated-artifact commit step initially failed because ignored plugin paths were explicitly staged. Corrected staging to tracked files and new synthetic examples only; ignored ZIP/plugin outputs remain generated artifacts, not tracked source.

## Capability and limitations

See references/scientific-reporting-components.md for contracts, interaction families, roles, workflows and per-component boundaries. All ten registered types are exercised by synthetic tests. Browser checks cover the eight composed reports and representative interactions. Trace and topology require externally supplied data; no real AB1 decoding or tree inference was performed. Dedicated distribution, observed/predicted gel/fragment, geographic and decision-tree viewers and PNG export remain deferred. No independent agent execution, experimental verification or model superiority is established. Behavioral evaluation remains separate from deterministic tests.

The active main branch is not modified by this feature branch. Existing local Codex work was not accessible. Concurrent upstream changes to the overview and showcase fixtures were incorporated without altering their content. Generated distributions must pass canonical consistency checks before merge; no public deployment from this feature branch.
