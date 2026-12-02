---
name: amino-acid-variant-analysis
description: "Evaluate coding consequences of nucleotide variants using a validated CDS, frame and genetic code."
license: MIT
metadata:
  version: "0.3.0"
  priority: "P1"
  provenance: "original-arf"
---

# amino-acid-variant-analysis

## Required inputs

Reference accession.version, annotated CDS boundaries/strand, genetic code, codon start, nucleotide variant evidence and sample IDs.

## Method

1. Validate reference/CDS identity, frame and coordinate mapping; account for biological strand and exon structure before translation.
2. Derive affected codons using a deterministic translator with the correct table. Compare reference/alternative amino acids and separate synonymous, missense, stop-related and unresolved effects.
3. Check neighboring variants that share a codon rather than treating every change independently when haplotype information matters.
4. Report consequence and notation with mapping provenance; keep functional effect and resistance predictions separate from amino-acid change.

## Expected outputs

Codon-level consequence table, protein position, amino acids, reference mapping, supported classification and uncertainties.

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

Prefer an HTML contribution for substantive results with multiple records, comparisons or evidence links. Apply `interactive-scientific-reporting` and combine related skills in one task report. Include codons and consequence classifications using codon comparison; variant map. Retain JSON results; CSV consequences; protein FASTA. Show missing evidence as UNAVAILABLE/UNVERIFIED, preserve limitations and compare displayed IDs, values and coordinates against structured results before delivery.

## Verification and tools

The initial `variant` and `frame` operations support the documented table-1, plus-strand contiguous CDS scope. Other codes, spliced/negative-strand mappings or indels need a vetted engine and explicit handling.

When invoking a supported local operation, run `python tools/arf.py analyze OP input.json --output fresh.json` from the ARF root using the documented schema. Inspect help/fixtures before constructing input. Preserve raw inputs and write derived data separately. If execution is unavailable, report that limitation.

## Failure and escalation

Stop consequence assignment when frame, code, strand or reference allele is unresolved. Do not choose the frame yielding the expected mutation.

## Limitations

An amino-acid substitution does not itself demonstrate altered function, virulence or resistance. Human review is required before treating conclusions as final.

## Test cases

Positive: synthetic codon GCT→GCC is synonymous Ala and GCT→GAT is Ala→Asp under table 1. Negative: an ambiguous codon or unknown frame cannot receive a certain missense label.

These acceptance scenarios are not execution claims; actual results belong in framework test reports.
