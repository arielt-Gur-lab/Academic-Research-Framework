---
name: scientific-peer-review
description: "Perform a skeptical scientific review of a study, analysis or research conclusion with actionable evidence-based findings."
license: MIT
metadata:
  version: "0.3.0"
  priority: "P0"
  provenance: "original-arf"
---

# scientific-peer-review

## Required inputs

Original evidence, methods, claims, target review scope and any journal or project criteria; prior reviewer conclusions should initially be withheld when feasible.

## Method

1. Read original evidence before other agents' conclusions. Identify the strongest claim and the evidence required to support it.
2. Assess experimental design, controls, reference validity, statistics, reproducibility and alternative explanations. Trace findings to exact artifacts or passages.
3. Separate major validity issues from correctable reporting gaps and editorial preferences. For each, explain consequence and a feasible resolution.
4. After independent assessment, compare reviews, log disagreements and resolve them against evidence. Request actual host delegation when an independent agent review materially helps and is available.

## Expected outputs

Prioritized review with evidence locations, impact, requested correction, unresolved disagreements and a provisional acceptance recommendation.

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

Prefer an HTML contribution for substantive results with multiple records, comparisons or evidence links. Apply `interactive-scientific-reporting` and combine related skills in one task report. Include prioritized findings and required revisions using finding table; evidence matrix. Retain JSON findings; Markdown or DOCX review letter. Show missing evidence as UNAVAILABLE/UNVERIFIED, preserve limitations and compare displayed IDs, values and coordinates against structured results before delivery.

## Verification and tools

Reproduce critical calculations with supported deterministic tools where inputs permit. Record whether review was a separate agent run or a single-model role pass.

## Failure and escalation

Escalate unsupported central claims, contradictory primary evidence, missing critical controls and unavailable raw data. Do not certify conclusions as final.

## Limitations

Agreement among reviewers does not validate a result. Do not invent faults merely to sound skeptical or demand irrelevant experiments. Scientific conclusions remain provisional until human review.

## Test cases

Positive: a missing negative control produces a specific validity concern and remedy. Negative: a stylistic preference cannot justify rejection or be described as a demonstrated methodological failure.

These are acceptance scenarios; actual execution status is recorded separately in the framework test reports.
