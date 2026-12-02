# Biotechnology product engineering and Consensus update

Date: 2026-12-02. Current framework version: 0.2.0. This report covers the local capability update, not an assay development project or publication of the repository.

## General product-engineering capability

Added `biotechnology_product_engineer` and seven canonical skills:

- `technology-feasibility-assessment`
- `biosensor-development`
- `molecular-assay-development`
- `microfluidic-system-design`
- `biotechnology-prototyping`
- `product-cost-optimization`
- `assay-user-experience-design`

The agent starts with intended users, biological function and measurable product requirements. It selects relevant mechanisms and specialist work, compares evidence and quantitative budgets, and plans staged prototypes. The generic workflow is `workflows/biotechnology-product-development.json`. Research Director, Molecular Biology Specialist and Experimental Designer routing/assignments were updated.

The user clarified that the SNP project is illustrative only. `references/instrument-free-genotyping.md` is therefore an optional case. It does not set the general agent's target, equipment, power, action count, readout, time, currency or cost limits. The skill set supports non-genetic sensing and non-assay biological products, while identifying specialist expertise outside its coverage.

## Consensus literature capability

Extended scientific-literature-search, systematic-literature-review, critical-paper-reading, citation-verification, claim-evidence-mapping, research-gap-identification and doi-validation. Updated Literature Researcher, Evidence Validator and Scientific Reviewer and added `references/consensus-literature-discovery.md` with official-source links and access guidance.

Consensus is a discovery source with conditional use of actually available connectors, authorized browsing or supplied results. The guidance records queries, filters, result provenance and access limitations; verifies claims in original sources; preserves contradictory evidence; and does not treat ranked search or generated summaries as exhaustive or authoritative evidence.

No Consensus account was connected, no credentials were created, no live Consensus research query was run and no client was installed. Official documentation retrieval is not an integration test. The three optional SNP literature seeds were not full-text-verified: the available web tool encountered PMC browser checks and a publisher access error. Their numerical claims remain unverified.

## Integration

The framework now contains 52 skills, 13 roles and eight workflows. Updated exporters and structural validation counts and embedded shared reference guides in portable cores. Regenerated registries and Codex/ChatGPT/plugin distributions, preserving the concurrently added Claude adapter and generating its updated definitions/bundle too. Refreshed the existing dashboard catalog without changing its layout.

The concurrently updated framework VERSION was 0.2.0; canonical skill and portable-role version labels were synchronized to it. Existing unrelated work was preserved. No commit, push, publication or account configuration was performed by this task.

## Behavioral review

Actual host subagent: `/root/consensus_integration`. It read the role, assigned skills and relevant reference/workflow artifacts and returned hypothetical engineering decisions. This was instruction-driven review, not a blinded efficacy benchmark or experimental validation.

- A hypothetical single-copy SNP scenario exposed target-input limitations, incompatible synthetic-target detection-limit evidence, an invalid genotype interpretation, missing locus information and unsupported currency/cost inference. The subagent executed the simple input arithmetic; no biological measurements were made.
- After the scope clarification, a six-month enzyme reagent kit with an allowed powered reader and a $12-per-kit target routed to activity/formulation, stability, manufacturing and unit-scoped costing.
- A qualitative protein biosensor with an allowed pump and a five-minute target routed to protein recognition, matrix interference, result thresholds, fluidics and complete timing.
- The review found residual genotype/visible-readout language in the early generalized skills. It was changed to conditional genotype branches, intended readout, mechanism-specific selectivity controls, realistic matrices and the product's declared costing unit. The parent inspected the final edits. The role/workflow does not impose the illustrative SNP, no-power, three-action or 20-ILS constraints on those other products.

## Verification

- ARF structural/source validation: PASS after generation, 52 skills / 13 roles / eight workflows.
- Deterministic benchmark run: 14 PASS, 0 FAIL, 0 PARTIAL, 6 NOT TESTED. These pre-existing benchmark fixtures do not validate new product chemistry or all skill behavior.
- Dashboard generation and source-consistency check: PASS; no new visual design or browser visual review was performed in this task.
- Full unit/integration/export tests: 108 tests, OK (107 passed, one skipped because the host does not permit unprivileged directory-symlink creation); see `biotechnology-consensus-tests.txt`. This includes all eight workflow ledgers, generated distribution fidelity, shared-reference embedding and Claude adapters.
- The skill-creator `quick_validate.py` was attempted but could not start because PyYAML is absent in the local environment. No dependency was installed. ARF's own parser, required-section, mapping, version, hash and export validators were used successfully instead.

Scientific performance, manufacturing feasibility, shelf life, intended-user performance, live Consensus account access and fresh host-native activation of the new role remain unvalidated. Generated role definitions and portable instructions are available; availability in a running host session depends on that host's discovery state.

Final generated canonical SHA-256: `ce3336c8a713a6f8ba1e906563f1a7c89445f851180a329c7b2c5682afcbb2bf`.
