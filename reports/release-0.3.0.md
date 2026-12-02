# ARF 0.3.0 release verification

Prepared 2026-12-02. This release integrates the pending content-audience contracts,
task-based dashboard, proportional execution, offline diagrams and five-domain showcase.
It also incorporates upstream commits 5c12251 and b06e34e (overview SVG assets and readable
routes with guarded obsolete-output cleanup).

## Executed checks

- Windows / Python 3.12.14: 125 unit tests, 124 passed and one skipped; no failures.
- Deterministic benchmark: 14 PASS, zero FAIL/PARTIAL, six behavioral cases NOT TESTED.
- Export/package validation: PASS, covering 52 skills, 13 roles and eight workflows.
- Dashboard source consistency: PASS; deterministic regeneration and all generated links/anchors checked.
- Showcase checks: five research domains, explicit authored/computed labels, input hashes,
  retained sample ID 001 and calculated synonymous consequence verified.
- Merge checks: no unresolved conflict markers; canonical sources regenerated after merging.
- Credential-pattern scan before integration: no matches across 568 candidate files.

The first Linux/Python 3.11 CI run stopped on a dashboard f-string using syntax accepted
by Python 3.12. The expression was moved outside the f-string; rerun evidence is pending.

## Scientific and testing limits

Literature, design, writing and planning examples are authored synthetic walkthroughs,
not independent agent runs. Bioinformatics calculations are executed during the build;
interpretation is separately authored. No real publication, assay, field trial or model
superiority is established. Original behavioral comparison results remain historical.
The four harder behavioral scenarios remain unexecuted.

Local browser verification was blocked by localhost connectivity and file-URL policy.
Public deployment and browser verification are pending the release push. No visual or
accessibility certification is claimed. A skipped test is not counted as a pass.

## Distribution

VERSION and canonical skill/role versions are 0.3.0. Host adapters, manifests and current
ChatGPT/Claude/plugin ZIP bundles are regenerated from canonical sources. The README and
repository homepage direct visitors to the dashboard. Pages runs full tests and benchmarks
before publishing pushes to main. No raw research data or virtual environment is included.
