---
name: systematic-literature-review
description: "Develop and execute a reproducible systematic literature review protocol with transparent screening and synthesis decisions."
license: MIT
metadata:
  version: "0.1.0"
  priority: "P2"
  provenance: "original-arf"
---

# systematic-literature-review

## Required inputs

Review question, eligible study designs/populations/outcomes, resources, database access, date limits, team/reviewer arrangement and planned synthesis.

## Method

1. Define the protocol before screening: research question, inclusion/exclusion rules, databases, complete queries, duplicate handling, extraction fields and bias appraisal.
2. Run and preserve reproducible searches; distinguish records, reports and studies. Track duplicates, screening stages, exclusion reasons and inaccessible sources.
3. Use independent screening/extraction where practical and actually available, recording disagreements and adjudication. Do not label one model's repeated pass independent.
4. Synthesize compatible evidence with explicit heterogeneity and risk-of-bias assessment; document protocol deviations and avoid quantitative pooling when unjustified.

## Expected outputs

Protocol, complete search/screening logs, study-level extraction table, selection counts, bias assessment and qualified synthesis.

## Verification and tools

Reconcile counts through every selection stage. Verify included studies and decisive claims against primary sources; preserve search exports and dates.

Use actual available tools and retain execution records. For supported offline operations, inspect `python tools/arf.py --help` and the documented input schema from the ARF repository root. Do not substitute an imagined calculation or tool run.

## Failure and escalation

Do not call a review systematic when searches, screening criteria or source coverage cannot be reconstructed. Mark uncompleted stages explicitly.

## Limitations

A systematic process cannot eliminate publication bias or repair invalid studies. Meta-analysis requires a justified design and statistical engine. Scientific conclusions require human review.

## Test cases

Positive: duplicate reports from one study remain linked to one study-level extraction. Negative: a convenient first-page search with no exclusion log is not reported as an exhaustive systematic review.

These scenarios define acceptance behavior; consult executed test reports for validation status.
