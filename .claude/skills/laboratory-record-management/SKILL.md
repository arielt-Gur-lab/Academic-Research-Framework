---
name: laboratory-record-management
description: "Organize and review supplied laboratory records for dated methods, observations, deviations and traceability."
license: MIT
metadata:
  version: "0.3.0"
  priority: "P3"
  provenance: "original-arf"
---

# laboratory-record-management

## Required inputs

Authorized experiment records, sample identifiers, dates/operators, protocols/versions, instrument outputs and record-keeping conventions.

## Method

1. Separate the experimental plan, actions actually performed, direct observations and subsequent interpretation.
2. Link samples, reagent lots when recorded, protocol versions, instrument outputs, deviations and analysis artifacts without inventing missing details.
3. Preserve original records and create dated additions/corrections with author and rationale rather than silently rewriting history.
4. Check whether another researcher can understand what happened, what remains uncertain and which original files support each result.

## Expected outputs

Structured experiment record, linked artifact inventory, missing-information list and auditable correction history.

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

Keep Structured experiment record and correction history in the requested native format. Preserve Markdown or DOCX record; CSV/Excel inventory; JSON changes. Contribute evidence or issue tables to an integrated research report only when useful; do not create a standalone HTML report for this skill by default.

## Verification and tools

Cross-check dates, sample IDs and raw artifact hashes. Keep laboratory records in their authorized location and avoid third-party uploads.

For supported local calculations, inspect `python tools/arf.py --help` and use documented schemas from the repository root. Record actual actions and tool results; unavailable execution remains unverified.

## Failure and escalation

Mark unknown details explicitly and escalate conflicts that prevent sample/result traceability.

## Limitations

A reconstructed narrative is not a contemporaneous observation. Do not backdate records or infer unrecorded procedural compliance. Keep raw research data private and unchanged unless the user explicitly authorizes the relevant action.

## Test cases

Positive: a later correction preserves the original entry and dates the amendment. Negative: missing reagent identity remains unknown rather than filled from the usual protocol.

These are acceptance scenarios, not self-reported passes. Actual execution status belongs in test reports.
