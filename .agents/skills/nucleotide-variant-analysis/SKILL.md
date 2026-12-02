---
name: nucleotide-variant-analysis
description: "Describe nucleotide differences against a validated reference while preserving strand, positions and uncertainty."
license: MIT
metadata:
  version: "0.3.0"
  priority: "P1"
  provenance: "original-arf"
---

# nucleotide-variant-analysis

## Required inputs

Sample sequence/read evidence, reference accession.version and sequence, alignment or coordinate map, strand, callable region and ambiguity rules.

## Method

1. Validate reference identity and mapping before computing changes. Preserve original sample IDs and state coordinate convention.
2. Distinguish substitutions, insertions, deletions, missing coverage and ambiguous bases. Do not call every gap a biological indel.
3. Report reference and alternative alleles with local context and evidence quality; normalize only with a documented reversible convention.
4. Limit biological interpretation to supported evidence and hand coding consequences to a frame-aware analysis.

## Expected outputs

Variant table with sample, reference.version, position/interval, alleles, mapping/quality evidence and unresolved calls.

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

Prefer an HTML contribution for substantive results with multiple records, comparisons or evidence links. Apply `interactive-scientific-reporting` and combine related skills in one task report. Include variants, coordinates and unresolved calls using variant table; nucleotide map. Retain JSON results; CSV variants; native alignment/read evidence. Show missing evidence as UNAVAILABLE/UNVERIFIED, preserve limitations and compare displayed IDs, values and coordinates against structured results before delivery.

## Verification and tools

Use `variant` only within its documented supported substitution/CDS scope. Check reference alleles at stated coordinates and retain alignment/read evidence for events it does not support.

When invoking a supported local operation, run `python tools/arf.py analyze OP input.json --output fresh.json` from the ARF root using the documented schema. Inspect help/fixtures before constructing input. Preserve raw inputs and write derived data separately. If execution is unavailable, report that limitation.

## Failure and escalation

Stop on reference mismatch, uncertain strand, ambiguous mapping or unsupported complex variants. Do not invent a consensus allele from uncertainty.

## Limitations

The initial deterministic tool does not replace read mapping, genotype likelihoods, variant callers or structural-variant analysis. Human review is required before treating conclusions as final.

## Test cases

Positive: a single unambiguous substitution is reported at the correct reference position. Negative: an `N` or gap in uncallable sequence remains uncertain rather than a confident mutation.

These acceptance scenarios are not execution claims; actual results belong in framework test reports.
