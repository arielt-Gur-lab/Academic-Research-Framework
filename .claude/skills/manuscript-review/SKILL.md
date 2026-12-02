---
name: manuscript-review
description: "Review a manuscript for scientific coherence, claim support, reporting completeness and consistency across sections."
license: MIT
metadata:
  version: "0.3.0"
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

Use HTML when multi-record comparison or evidence navigation adds value; a short narrative remains Markdown. Apply `interactive-scientific-reporting` and combine related skills in one task report. Include prioritized issues and evidence requests using finding table; evidence matrix. Retain Markdown or DOCX review; JSON issue ledger. Show missing evidence as UNAVAILABLE/UNVERIFIED, preserve limitations and compare displayed IDs, values and coordinates against structured results before delivery.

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
