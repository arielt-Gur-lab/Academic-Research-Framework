---
name: accession-number-validation
description: "Validate accession syntax, database identity and record/version consistency before using a sequence or annotation."
license: MIT
metadata:
  version: "0.3.0"
  priority: "P1"
  provenance: "original-arf"
---

# accession-number-validation

## Required inputs

Original accession strings, expected database/organism/locus, supplied records and version requirements.

## Method

1. Preserve the original identifier; separate syntax recognition from actual record existence.
2. Identify the database-specific accession scheme and version semantics. Do not apply a nucleotide regex as universal protein/assembly validation.
3. Compare requested accession/version with retrieved or provenance-backed local record headers and metadata.
4. Report valid syntax, verified identity, mismatch, missing version, unresolved or inaccessible as separate outcomes.

## Expected outputs

Accession audit table with original identifier, database, version, returned identity, organism/locus comparison and disposition.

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

Prefer an HTML contribution for substantive results with multiple records, comparisons or evidence links. Apply `interactive-scientific-reporting` and combine related skills in one task report. Include reference identity and acceptance using reference table. Retain JSON records; CSV accession audit; original database records. Show missing evidence as UNAVAILABLE/UNVERIFIED, preserve limitations and compare displayed IDs, values and coordinates against structured results before delivery.

## Verification and tools

Use `reference` only for supported structured checks, then independently validate record existence via the appropriate official service when authorized.

When invoking a supported local operation, run `python tools/arf.py analyze OP input.json --output fresh.json` from the ARF root using the documented schema. Inspect help/fixtures before constructing input. Preserve raw inputs and write derived data separately. If execution is unavailable, report that limitation.

## Failure and escalation

Block coordinate-sensitive interpretation when record versions differ or the reference is ambiguous. Do not strip versions merely to make records match.

## Limitations

A plausible accession shape is not evidence that a record exists; a current version may differ from the study's historical version. Human review is required before treating conclusions as final.

## Test cases

Positive: requested and saved accession.version agree and remain unchanged. Negative: a missing reference or `.1` versus `.2` mismatch blocks exact-reference claims.

These acceptance scenarios are not execution claims; actual results belong in framework test reports.
