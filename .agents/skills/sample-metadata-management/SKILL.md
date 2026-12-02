---
name: sample-metadata-management
description: "Validate and maintain research sample metadata while preserving exact identifiers and experimental relationships."
license: MIT
metadata:
  version: "0.3.0"
  priority: "P3"
  provenance: "original-arf"
---

# sample-metadata-management

## Required inputs

Original sample sheet, schema/codebook, sample-ID rules, biological/technical replicate relationships, units and raw-file mappings.

## Method

1. Load identifiers as strings and preserve original values, including leading zeros and meaningful case.
2. Validate uniqueness and required fields; distinguish sample, biological unit, extraction, aliquot, library and measurement identifiers as appropriate.
3. Check parent-child relationships, batch/treatment fields, units, missingness and file links; report inconsistent mappings.
4. Propose a reversible normalization/correction map and create a derived table only within authorized scope.

## Expected outputs

Validated metadata table or issue report, codebook, identifier relationship map and change/provenance record.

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

Keep Metadata, codebook and ID relationships in the requested native format. Preserve CSV/Excel metadata; JSON codebook/change ledger; Markdown issues. Contribute evidence or issue tables to an integrated research report only when useful; do not create a standalone HTML report for this skill by default.

## Verification and tools

Use `sample-ids` for supported integrity checks and verify exports retain identifiers as text. Reconcile expected versus observed sample counts.

For supported local calculations, inspect `python tools/arf.py --help` and use documented schemas from the repository root. Record actual actions and tool results; unavailable execution remains unverified.

## Failure and escalation

Stop affected joins when IDs collide, parent relationships are ambiguous or files cannot be assigned uniquely. Never merge on approximate identity silently.

## Limitations

A clean schema does not prove labels were applied correctly in the laboratory. Keep raw research data private and unchanged unless the user explicitly authorizes the relevant action.

## Test cases

Positive: samples `001` and `01` remain distinct and map to declared biological units. Negative: duplicate IDs or a numeric import that removes zeros must fail integrity review.

These are acceptance scenarios, not self-reported passes. Actual execution status belongs in test reports.
