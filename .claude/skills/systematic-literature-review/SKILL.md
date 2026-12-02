---
name: systematic-literature-review
description: "Develop and execute a reproducible systematic literature review protocol with transparent screening and synthesis decisions."
license: MIT
metadata:
  version: "0.3.0"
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

When Consensus is included, prespecify it as a supplementary discovery source and read `references/consensus-literature-discovery.md` from the ARF root. Preserve query variants, modes, filters, retrieval date, returned records and ranking/export limits; keep its records in the same deduplication and screening flow. Include relevant subject databases and citation chasing according to the review question. A Consensus Deep/Pro synthesis or Meter is not a systematic-review protocol, exhaustive search export, independent reviewer or meta-analysis. If the exact result set cannot be reconstructed, disclose that limitation and do not claim complete coverage.

## Expected outputs

Protocol, complete search/screening logs, study-level extraction table, selection counts, bias assessment and qualified synthesis.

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

Prefer an HTML contribution for substantive results with multiple records, comparisons or evidence links. Apply `interactive-scientific-reporting` and combine related skills in one task report. Include screening, study evidence and synthesis using searchable extraction and bias tables. Retain JSON protocol/logs; CSV extraction/screening; RIS/BibTeX bibliography; Markdown protocol. Show missing evidence as UNAVAILABLE/UNVERIFIED, preserve limitations and compare displayed IDs, values and coordinates against structured results before delivery.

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
