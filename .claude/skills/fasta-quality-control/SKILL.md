---
name: fasta-quality-control
description: "Inspect DNA FASTA files for structural, alphabet, identifier and length problems before analysis."
license: MIT
metadata:
  version: "0.3.0"
  priority: "P1"
  provenance: "original-arf"
---

# fasta-quality-control

## Required inputs

Original FASTA file, expected molecule type, identifier convention and any explicit expected lengths or sample list.

## Method

1. Read raw input without rewriting it; retain full headers and exact sample IDs, including leading zeros.
2. Detect sequence-before-header, empty records, duplicate identifiers, invalid symbols, unexpected gaps and missing sequences.
3. Report length, ambiguity and alphabet issues per record. Treat valid IUPAC ambiguity as uncertainty rather than corruption; do not silently replace it.
4. Compare expected sample inventory and lengths; propose explicit reversible normalization only when requested.

## Expected outputs

Per-record QC summary, file hash, preserved IDs, issues and disposition for downstream use.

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

Prefer an HTML contribution for substantive results with multiple records, comparisons or evidence links. Apply `interactive-scientific-reporting` and combine related skills in one task report. Include per-record qc and disposition using sequence table; QC findings. Retain JSON QC; original FASTA; derived FASTA only after authorized transformation. Show missing evidence as UNAVAILABLE/UNVERIFIED, preserve limitations and compare displayed IDs, values and coordinates against structured results before delivery.

## Verification and tools

Use `fasta` with the documented input schema. Check input hash before/after and verify that line wrapping does not change the interpreted sequence.

When invoking a supported local operation, run `python tools/arf.py analyze OP input.json --output fresh.json` from the ARF root using the documented schema. Inspect help/fixtures before constructing input. Preserve raw inputs and write derived data separately. If execution is unavailable, report that limitation.

## Failure and escalation

Stop affected analyses on duplicate/empty IDs or invalid bases. Do not guess whether a mixed alphabet means DNA, RNA or protein.

## Limitations

Good FASTA structure does not demonstrate sequence accuracy, absence of contamination or correct taxonomy. Human review is required before treating conclusions as final.

## Test cases

Positive: wrapped DNA with identifier `001` and IUPAC `N` retains the ID and reports ambiguity. Negative: duplicate `001`, a missing header or invalid DNA symbol produces an issue.

These acceptance scenarios are not execution claims; actual results belong in framework test reports.
