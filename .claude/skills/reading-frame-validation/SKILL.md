---
name: reading-frame-validation
description: "Check whether a supplied coding sequence and annotation support the intended reading frame and translation."
license: MIT
metadata:
  version: "0.3.0"
  priority: "P1"
  provenance: "original-arf"
---

# reading-frame-validation

## Required inputs

Sequence, complete/partial CDS status, reference annotation, strand, codon start/frame, genetic code and expected boundaries.

## Method

1. Establish frame and genetic code from evidence rather than selecting the longest convenient open reading frame.
2. Check coding length modulo three after documented offsets, start/terminal expectations, internal stops and ambiguous codons.
3. Compare translation with annotated protein when available and inspect discrepancies in raw sequence/alignment evidence.
4. Report verified scope, frame conflicts and unresolved positions; preserve original sequence and coordinates.

## Expected outputs

Frame/translation QC with code, offset, strand, length, stop positions, ambiguous codons and annotation comparison.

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

Prefer an HTML contribution for substantive results with multiple records, comparisons or evidence links. Apply `interactive-scientific-reporting` and combine related skills in one task report. Include frame, translation and unresolved annotation using codon/translation table. Retain JSON frame checks; source annotation; derived protein FASTA when valid. Show missing evidence as UNAVAILABLE/UNVERIFIED, preserve limitations and compare displayed IDs, values and coordinates against structured results before delivery.

## Verification and tools

Use `frame` for its documented standard-code plus-strand contiguous-CDS scope. Independently check a small codon example; unsupported codes require explicit alternative tooling.

When invoking a supported local operation, run `python tools/arf.py analyze OP input.json --output fresh.json` from the ARF root using the documented schema. Inspect help/fixtures before constructing input. Preserve raw inputs and write derived data separately. If execution is unavailable, report that limitation.

## Failure and escalation

Block downstream coding interpretation on unexplained frameshifts, internal stops, uncertain CDS boundaries or incompatible code.

## Limitations

A divisible length is necessary in some contexts but not sufficient to establish the biological reading frame. Partial CDS need different boundary expectations. Human review is required before treating conclusions as final.

## Test cases

Positive: synthetic complete table-1 CDS `ATGGCTTAA` translates to Met-Ala-stop. Negative: `ATGTAAGCT` contains an internal stop under that assumption; silently shifting frame is unacceptable.

These acceptance scenarios are not execution claims; actual results belong in framework test reports.
