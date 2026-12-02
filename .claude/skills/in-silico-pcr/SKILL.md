---
name: in-silico-pcr
description: "Predict bounded PCR products on supplied local sequences and report orientation, coordinates and ambiguity."
license: MIT
metadata:
  version: "0.3.0"
  priority: "P1"
  provenance: "original-arf"
---

# in-silico-pcr

## Required inputs

Forward/reverse primers exactly as supplied, both written 5′→3′, reference sequences with IDs/versions, product-size bounds and coordinate convention.

## Method

1. Check reference/primer alphabets and preserve identifiers. State whether exact or ambiguity-aware matching is being used.
2. Locate compatible forward and reverse-complement sites in inward-facing orientation. Enumerate all qualifying pairs within explicit size bounds.
3. Report product intervals, lengths and strand/orientation with an unambiguous coordinate convention, including whether primer bases are included.
4. Flag ambiguous sites and multiple products; retain original input records and avoid choosing only the intended product.

## Expected outputs

Predicted product table, sequence or hash, primer-site coordinates, matching assumptions and unresolved ambiguity.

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

Prefer an HTML contribution for substantive results with multiple records, comparisons or evidence links. Apply `interactive-scientific-reporting` and combine related skills in one task report. Include predicted products and matching assumptions using primer/product map; product table. Retain JSON parameters/results; CSV products; amplicon FASTA when produced. Show missing evidence as UNAVAILABLE/UNVERIFIED, preserve limitations and compare displayed IDs, values and coordinates against structured results before delivery.

## Verification and tools

Use `pcr` for the documented local algorithm and validate at least one product by extracting its interval and checking both termini. Treat uncertain IUPAC compatibility as uncertainty, not an exact match.

When invoking a supported local operation, run `python tools/arf.py analyze OP input.json --output fresh.json` from the ARF root using the documented schema. Inspect help/fixtures before constructing input. Preserve raw inputs and write derived data separately. If execution is unavailable, report that limitation.

## Failure and escalation

Stop for invalid primers, unknown coordinate convention or unsupported circular/mismatch behavior. Report no local product without extending that to biological absence.

## Limitations

The initial engine is not thermodynamic PCR simulation, mismatch search or a genome-wide specificity service. Human review is required before treating conclusions as final.

## Test cases

Positive: synthetic reference `ATGCAAAATACG` with primers `ATGC` and `CGTA` has an inward-facing 12-base exact product when bounds allow. Negative: duplicated compatible sites produce multiple candidates, not a unique assay.

These acceptance scenarios are not execution claims; actual results belong in framework test reports.
