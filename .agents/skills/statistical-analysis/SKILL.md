---
name: statistical-analysis
description: "Conduct or plan reproducible statistical analyses that match the biological design and report effect sizes and uncertainty."
license: MIT
metadata:
  version: "0.3.0"
  priority: "P2"
  provenance: "original-arf"
---

# statistical-analysis

## Required inputs

Question/hypotheses, original data and codebook, experimental units, design, planned comparisons, missingness/exclusions and available vetted software.

## Method

1. Validate data and design assumptions before fitting a model; preserve raw values and sample identities.
2. Specify estimand, method, contrast, uncertainty calculation, multiplicity handling and sensitivity analyses with rationale.
3. Execute analyses in an appropriate documented statistical engine with versioned code, parameters and seeds; inspect model diagnostics.
4. Report effect sizes, intervals and test statistics with sample sizes and limitations, separating exploratory from planned inference.

## Expected outputs

Analysis script, environment/parameter record, derived results, diagnostics, sensitivity findings and evidence-limited interpretation.

## Content audience

Choose machine, human, or separate outputs for both from the task's actual consumer.
For tools and agent handoffs, preserve typed domain data, exact IDs, evidence status,
provenance and limitations under the receiving schema; no prose wrappers or HTML requirement.
For a person, provide the requested readable deliverable, explaining findings and uncertainty.
When both are needed, derive the presentation from the machine records and link its sources;
do not replace canonical records with a polished summary. Existing native formats stay native.
Read `references/content-audiences.md` for routing, workflow schemas and migration rules.
The reporting guidance below applies only when a human presentation is needed.

## Reporting contract

Prefer an HTML contribution for substantive results with multiple records, comparisons or evidence links. Apply `interactive-scientific-reporting` and combine related skills in one task report. Include results, diagnostics and bounded interpretation using result table; figures from executed analysis. Retain Native analysis code; CSV results; JSON parameters/diagnostics; SVG/PDF figures. Show missing evidence as UNAVAILABLE/UNVERIFIED, preserve limitations and compare displayed IDs, values and coordinates against structured results before delivery.

## Verification and tools

The core `statistics` operation is a structured review gate; `summary` supports only its documented descriptive calculations. Neither substitutes for a full inferential engine.

Use actual available tools and retain execution records. For supported offline operations, inspect `python tools/arf.py --help` and the documented input schema from the ARF repository root. Do not substitute an imagined calculation or tool run.

## Failure and escalation

Do not fabricate p-values, fit results or power estimates when the required data/engine is absent. Resolve pairing, clustering and unit ambiguity first.

## Limitations

Statistical significance is not effect importance or causality; non-significance is not equivalence or proof of no effect. Scientific conclusions require human review.

## Test cases

Positive: paired observations retain pairing and report an appropriate effect estimate. Negative: pooled technical replicates are not analyzed as independent biological units; unsupported inferential numbers stay NOT COMPUTED.

These scenarios define acceptance behavior; consult executed test reports for validation status.
