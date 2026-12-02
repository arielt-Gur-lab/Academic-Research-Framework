---
name: technology-feasibility-assessment
description: "Compare biotechnology product architectures against user requirements, primary evidence and quantitative biological, material, energy, time and cost budgets before selecting a platform."
license: MIT
metadata:
  version: "0.3.0"
  priority: "P2"
  provenance: "original-arf"
---

# technology-feasibility-assessment

## Required inputs

Requirement matrix; intended biological function and operating environment; candidate mechanisms; input/output ranges; accessible papers and supplements; engineering/resource constraints. Add sample/target abundance for sensing, or activity, yield and delivery parameters for other biological products. Essential identity may remain unknown for platform-level work, but not for identity-specific design.

## Method

1. Decompose each architecture into input preparation, biological function, transport/delivery, output, controls and physical interfaces. Identify which functions are actually needed. For sensing, distinguish recognition, signal generation and readout; LFA or a nanoparticle reporter alone does not establish analyte selectivity.
2. Search broadly through `scientific-literature-search` for mechanisms serving the required functions and competing solutions. Preserve a user's preferred candidate without assuming it wins. Do not inherit a preferred mechanism, home-use setting or equipment limit from an illustrative example.
3. Extract actual inputs/matrix, quantities, preparation, biological activity or analytical performance, temperatures, equipment, elapsed time, controls, storage evidence, manufacturing assumptions and cost scope. Record source locators and access. Whole-system evidence outranks combining component successes.
4. Build the relevant quantitative budget with recovery, active/accessible fraction, allocation and losses: target/signal for detection; activity, mass balance, yield or delivery for other products. Select relevant variables only, state units and do not double-count input or yield. Use bounded assumptions and identify the limiting step.
5. For molecular detection specifically, convert copies to molarity only with volume and Avogadro's constant. Keep target abundance distinct from reporter count/signal gain. Compare to detection limits measured under compatible matrix and readout conditions. Genotyping, when relevant, additionally needs ploidy, allele fraction and channel splitting; do not equate total specimen DNA with target-organism genomes. Use stochastic sampling models only with stated assumptions.
6. Compare hard constraints first; do not let a weighted score conceal a failed requirement. Label each requirement met-in-study, projected, contradicted or unknown. Include low/central/high assumptions and identify the experiment most likely to reject each candidate.
7. Return go, conditional-go, no-go or insufficient-evidence for the specified stage. Preserve independent reference/characterization testing. A failed candidate can justify a different architecture without claiming the original development target has been achieved.

Read `references/instrument-free-genotyping.md` only when working on that optional example. Its numerical targets, SNP biology and preferred AuNP/LFA mechanism are not general requirements.

## Expected outputs

Evidence-linked architecture matrix; unit-checked performance, material/energy, time and cost budgets as relevant; hard-constraint gaps; sensitivity to assumptions; prioritized falsification tests and recommendation with evidence status.

## Content audience

Choose machine, human, or separate outputs for both from the task's actual consumer.
For tools and agent handoffs, preserve typed domain data, exact IDs, evidence status,
provenance and limitations under the receiving schema; no prose wrappers or HTML requirement.
For a person, provide the requested readable deliverable, explaining findings and uncertainty.
When both are needed, derive the presentation from the machine records and link its sources;
do not replace canonical records with a polished summary. Existing native formats stay native.
Read `references/content-audiences.md` for routing, workflow schemas and migration rules.
The reporting guidance below applies only when a human presentation is needed.

## Verification and tools

Use accessible primary methods/supplements with `critical-paper-reading` and `citation-verification`. Run numerical calculations with an available local tool and retain inputs, units and output; if not run, label them proposed. Apply `interactive-scientific-reporting` when comparison tables merit it.

## Failure and escalation

Mark the affected feasibility question unresolved when a critical input, operating condition, performance measure or preparation step lacks evidence. Do not transfer performance across incompatible systems; for example a visible endpoint does not establish instrument-free operation.

## Limitations

Calculated margins and published component performance do not validate an integrated device. Novelty cannot be established from an incomplete search or absence of Consensus results.

## Test cases

Positive: an enzyme-kit concept uses activity retention, reconstitution and storage budgets without imposing genotyping or no-power requirements. Negative: claim a visible direct SNP result from high-copy pathogen data without an appropriate target budget; reject the inference. A protein sensor with an allowed pump must not be rejected for using power.

These scenarios define acceptance behavior, not executed product validation.
