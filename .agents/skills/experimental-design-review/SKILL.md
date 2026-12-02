---
name: experimental-design-review
description: "Review experimental designs for interpretable comparisons, controls, biological replication, confounding and feasibility."
license: MIT
metadata:
  version: "0.2.0"
  priority: "P2"
  provenance: "original-arf"
---

# experimental-design-review

## Required inputs

Hypotheses, organism/system, interventions, outcomes, experimental units, allocation/randomization, controls, sample-size rationale and practical constraints.

## Method

1. Map each hypothesis to a comparison, outcome and independent experimental unit.
2. Check positive/negative/process controls as appropriate, randomization, blinding, blocking, batch effects and separation of biological from technical replicates.
3. Assess sample-size/power rationale, feasibility, missing-data handling, exclusion criteria and analysis plan before outcomes are known.
4. Identify confounding that prevents interpretation and propose the smallest design changes or controls needed to discriminate explanations.

## Expected outputs

Design review with unit/replicate map, control matrix, confounders, analysis compatibility, priority changes and provisional acceptance.

## Reporting contract

Prefer an HTML contribution for substantive results with multiple records, comparisons or evidence links. Apply `interactive-scientific-reporting` and combine related skills in one task report. Include units, controls and design limitations using control matrix; design diagram when supported. Retain JSON design and assumptions; CSV groups/replicates; Markdown protocol. Show missing evidence as UNAVAILABLE/UNVERIFIED, preserve limitations and compare displayed IDs, values and coordinates against structured results before delivery.

## Verification and tools

Use `design` for supported structured missing-control/design checks; inspect actual context rather than treating a universal control list as sufficient.

Use actual available tools and retain execution records. For supported offline operations, inspect `python tools/arf.py --help` and the documented input schema from the ARF repository root. Do not substitute an imagined calculation or tool run.

## Failure and escalation

Block strong causal interpretation when treatment and batch are inseparable or essential controls are absent. Escalate constraints that make the hypothesis untestable.

## Limitations

A complete checklist does not guarantee biological feasibility. Human and institutional review remain applicable to the research context. Scientific conclusions require human review.

## Test cases

Positive: treatments randomized within independent batches allow batch-aware comparison. Negative: all treated samples in one batch and controls in another confound treatment with batch.

These scenarios define acceptance behavior; consult executed test reports for validation status.
