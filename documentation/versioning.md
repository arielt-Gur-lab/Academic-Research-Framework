# Versioning and maintenance

`VERSION` is the release version. Use semantic versioning: incompatible input or scientific
interpretation changes increase major, new compatible capabilities increase minor, corrections
increase patch. This initial 0.x release remains a research support MVP, not a validated assay.

The only authored skill copies are `.agents/skills/*/SKILL.md`; the only authored agent definitions
are `agents/portable-definitions/*.md`. `python tools/export.py` deterministically regenerates
the ChatGPT files, native TOML roles, registry hashes and plugin package. Generated manifests
record source hashes so stale bundles can be detected. Do not edit exported copies directly.

To update: review upstream changes at a pinned commit, compare licenses/instructions/scripts/hooks
and dependency changes, update the audit and provenance decisions, make a narrow local change,
run tests and benchmarks, regenerate exports, validate, and document actual evidence in CHANGELOG.
Do not auto-pull or execute upstream code. Do not replace raw data to make a test pass.

For GitHub sharing, create a private remote only with authorization, review `git status` and staged
diffs for research data/secrets, and push the reviewed release commit. GitHub is a shared source
only after a remote exists; a local commit does not publish anything. ChatGPT updates are manual:
remove old Project files, upload the current generated bundle and confirm its version/hash manifest.
No cross-product automatic synchronization is implemented.

Retire a skill by recording its replacement and validation status, updating agent/workflow mappings,
and regenerating all exports. Retain benchmark regressions as fixtures. Recheck host configuration
schemas when upgrading Codex, especially this alpha CLI. Review API terms before new integrations.
