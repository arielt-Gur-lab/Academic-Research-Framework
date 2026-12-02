---
name: reference-sequence-validation
description: "Verify that a proposed reference is identifiable, versioned and biologically appropriate for the planned sequence analysis."
license: MIT
metadata:
  version: "0.2.0"
  priority: "P1"
  provenance: "original-arf"
---

# reference-sequence-validation

## Required inputs

Reference accession.version or local provenance, sequence/hash, organism/strain/locus, annotation, intended coordinates and study requirements.

## Method

1. Verify record identity/version and compare retrieved or saved metadata against expected organism, locus and molecule.
2. Inspect completeness, annotation, assembly/contig context, strand and CDS/translation-table information needed by the task.
3. Confirm local sequence bytes or declared normalization match the referenced record; preserve a hash and retrieval time.
4. Assess suitability for the query samples and record differences between historical and current versions.

## Expected outputs

Reference acceptance record with source/version, hash, relevant annotations, suitability rationale and unresolved mismatches.

## Reporting contract

Prefer an HTML contribution for substantive results with multiple records, comparisons or evidence links. Apply `interactive-scientific-reporting` and combine related skills in one task report. Include reference suitability and mismatches using reference table. Retain JSON acceptance record; original GenBank/FASTA; hashes. Show missing evidence as UNAVAILABLE/UNVERIFIED, preserve limitations and compare displayed IDs, values and coordinates against structured results before delivery.

## Verification and tools

Use `reference` for supported identity/consistency checks. Retrieve the exact authoritative record where authorized; an identifier regex is insufficient.

When invoking a supported local operation, run `python tools/arf.py analyze OP input.json --output fresh.json` from the ARF root using the documented schema. Inspect help/fixtures before constructing input. Preserve raw inputs and write derived data separately. If execution is unavailable, report that limitation.

## Failure and escalation

Do not proceed with coordinate-dependent variants when reference identity, version or annotation is inconsistent. Keep alternative candidates separate.

## Limitations

A well-formed or popular reference may be incomplete, misannotated or inappropriate for the organism/strain or locus. Human review is required before treating conclusions as final.

## Test cases

Positive: a provenance-backed sequence and accession.version agree with the requested locus. Negative: a correct-looking accession paired with a different sequence hash or organism is rejected for that analysis.

These acceptance scenarios are not execution claims; actual results belong in framework test reports.
