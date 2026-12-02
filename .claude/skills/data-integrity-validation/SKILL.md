---
name: data-integrity-validation
description: "Validate research files and metadata for identifier preservation, schema consistency, missingness and traceability before downstream analysis."
license: MIT
metadata:
  version: "0.3.0"
  priority: "P0"
  provenance: "original-arf"
---

# data-integrity-validation

## Required inputs

Original files, expected schema, identifier rules, units, missing-value conventions, reference/sample mappings and allowed transformations.

## Method

1. Read identifiers as strings. Preserve exact originals and record any whitespace or case inconsistency without silently merging records.
2. Check required fields, duplicate keys, unexpected types, missing values, ranges/units and referential integrity across tables.
3. Validate raw-file hashes and reconcile declared versus observed sample/file counts. Distinguish missing observations from numeric zero and negative assay results.
4. Write an issue report and a proposed correction map; create transformed copies only when authorized and retain reversible provenance.

## Expected outputs

Integrity report with affected original IDs/rows, severity, expected/observed values, hashes, exclusions and a documented correction proposal.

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

Prefer an HTML contribution for substantive results with multiple records, comparisons or evidence links. Apply `interactive-scientific-reporting` and combine related skills in one task report. Include affected records, severity and correction proposals using filterable issue table. Retain JSON checks and hashes; CSV affected rows; original dataset. Show missing evidence as UNAVAILABLE/UNVERIFIED, preserve limitations and compare displayed IDs, values and coordinates against structured results before delivery.

## Verification and tools

Use `sample-ids` for its documented identifier checks and the relevant sequence/reference operation for domain-specific fields. Confirm that exported text retains leading zeros.

For a supported offline check, run `python tools/arf.py analyze OP input.json --output fresh.json` from the ARF repository root, replacing OP with the operation named below and using its documented input schema. Inspect CLI help and existing fixtures; do not guess fields. In a host without these tools, disclose that execution is unavailable.

## Failure and escalation

Stop affected joins/analyses on duplicate identities, ambiguous mappings, unexpected units or corrupted raw data. Do not impute or rename silently.

## Limitations

Schema conformance does not establish that labels are biologically correct or samples uncontaminated. Scientific conclusions remain provisional until human review.

## Test cases

Positive: `001`, `01` and `1` remain three distinct string identifiers. Negative: numeric import collapsing them to `1`, duplicate primary keys or a missing referenced sample must be reported.

These are acceptance scenarios; actual execution status is recorded separately in the framework test reports.
