---
name: sequence-alignment-validation
description: "Validate a supplied sequence alignment for preserved identities, coordinate mapping and biologically plausible comparison."
license: MIT
metadata:
  version: "0.3.0"
  priority: "P1"
  provenance: "original-arf"
---

# sequence-alignment-validation

## Required inputs

Unaligned originals, aligned output, molecule type, reference identity, aligner/version/parameters and intended downstream analysis.

## Method

1. Match alignment records to original IDs and confirm each aligned sequence removes to its original ungapped sequence under documented normalization.
2. Check equal alignment widths, legal gaps/alphabet, empty columns and missing/duplicate records.
3. Inspect low-complexity regions, end gaps, poorly aligned blocks, strand and codon context where relevant; retain a reference-coordinate map.
4. Evaluate whether ambiguous regions should be excluded by a declared rule and document the effect on downstream claims.

## Expected outputs

Alignment QC, preserved identifier mapping, reference/alignment coordinate map, questionable regions and justified exclusions.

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

Prefer an HTML contribution for substantive results with multiple records, comparisons or evidence links. Apply `interactive-scientific-reporting` and combine related skills in one task report. Include alignment qc and coordinate mapping using color-coded alignment; variable-position table. Retain Alignment FASTA; JSON coordinate map/QC; CSV exclusions. Show missing evidence as UNAVAILABLE/UNVERIFIED, preserve limitations and compare displayed IDs, values and coordinates against structured results before delivery.

## Verification and tools

Use `alignment` for supported structural/reference checks; it is not an aligner or proof of homology. Its reference round-trip check does not validate every sample against an unaligned original; explicitly compare those originals separately. Compare sensitive conclusions with an appropriate alternative alignment if warranted.

When invoking a supported local operation, run `python tools/arf.py analyze OP input.json --output fresh.json` from the ARF root using the documented schema. Inspect help/fixtures before constructing input. Preserve raw inputs and write derived data separately. If execution is unavailable, report that limitation.

## Failure and escalation

Block variant or phylogenetic inference when original sequences fail round-trip checks, orientation is uncertain or critical mapping is ambiguous.

## Limitations

Equal widths and high similarity do not prove biological alignment correctness. Coding alignments need frame-aware review. Human review is required before treating conclusions as final.

## Test cases

Positive: adding alignment gaps preserves each original ungapped sequence and IDs. Negative: a dropped sample or substituted base in the aligned output is detected rather than accepted as alignment.

These acceptance scenarios are not execution claims; actual results belong in framework test reports.
