---
name: manuscript-review
description: "Review a manuscript for scientific coherence, claim support, reporting completeness and consistency across sections."
license: MIT
metadata:
  version: "0.1.0"
  priority: "P2"
  provenance: "original-arf"
---

# manuscript-review

## Required inputs

Manuscript/version, figures/tables/supplements, underlying evidence as available, review scope and relevant reporting requirements.

## Method

1. Check alignment among question, design, results and conclusions, tracing central claims to original evidence.
2. Reconcile sample sizes, units, labels, effect directions and statistical statements across text, tables, figures and supplements.
3. Assess citation support, reproducibility information, alternative explanations and limitations; distinguish absent reporting from demonstrated invalidity.
4. Return prioritized actionable findings with exact locations and a revision acceptance checklist.

## Expected outputs

Review memo, annotated issue list, cross-section consistency findings and unresolved evidence requests.

## Verification and tools

Verify decisive citations and calculations rather than relying on fluent prose. If a separate reviewer agent is used, record its actual identity and original inputs.

Use actual available tools and retain execution records. For supported offline operations, inspect `python tools/arf.py --help` and the documented input schema from the ARF repository root. Do not substitute an imagined calculation or tool run.

## Failure and escalation

Withhold acceptance of central conclusions if underlying evidence conflicts or essential methods are missing; explain precisely what would resolve the issue.

## Limitations

Access-limited review cannot certify raw-data integrity. Editorial preference should not be presented as a methodological defect. Scientific conclusions require human review.

## Test cases

Positive: a sample-count discrepancy between methods and figure caption is located and prioritized. Negative: unread supplements must not be described as verified.

These scenarios define acceptance behavior; consult executed test reports for validation status.
