---
name: sanger-ab1-quality-control
description: "Review Sanger AB1 trace quality, base calls and mixed peaks using a vetted trace reader and original chromatogram."
license: MIT
metadata:
  version: "0.3.0"
  priority: "P1"
  provenance: "original-arf"
---

# sanger-ab1-quality-control

## Required inputs

Original AB1 files, sample IDs, sequencing direction/primer, expected target/reference, trace metadata and chosen quality/trimming criteria.

## Method

1. Preserve AB1 bytes and hash each input; inspect actual channel traces and base-call quality using a documented reader.
2. Examine signal saturation, baseline/noise, peak separation, mixed peaks and deterioration across the read. Record explicit trimming criteria and excluded intervals.
3. Compare forward/reverse reads where available, preserving orientation and reporting unresolved conflicts. Inspect variant-associated peaks in original trace context.
4. Produce derived sequence calls with uncertainty and an auditable trim/consensus record; keep raw data untouched.

## Expected outputs

Trace QC report, retained intervals, quality/mixed-peak findings, derived sequence provenance and unresolved calls.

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

Use HTML only when actual externally produced data and a suitable viewer are available; unavailable visualization remains NOT TESTED. Apply `interactive-scientific-reporting` and combine related skills in one task report. Include trace quality, retained regions and unresolved calls using chromatogram only from decoded channels; quality and call table. Retain Original AB1; decoded trace/quality JSON; derived FASTA; trim/correction ledger. Show missing evidence as UNAVAILABLE/UNVERIFIED, preserve limitations and compare displayed IDs, values and coordinates against structured results before delivery.

## Verification and tools

An AB1 reader and trace visualization are optional external capabilities; verify installation/version before use. FASTA-only checks cannot substitute for chromatogram inspection.

When invoking a supported local operation, run `python tools/arf.py analyze OP input.json --output fresh.json` from the ARF root using the documented schema. Inspect help/fixtures before constructing input. Preserve raw inputs and write derived data separately. If execution is unavailable, report that limitation.

## Failure and escalation

If traces cannot be decoded or viewed, mark trace QC NOT TESTED. Do not assign confident bases or variants from a text sequence alone.

## Limitations

Mixed peaks can reflect several causes and are not automatically heterozygosity. Quality thresholds depend on instrument/context and must be explicit. Human review is required before treating conclusions as final.

## Test cases

Positive: a provided trace with a clear high-quality region yields a recorded retained interval. Negative: FASTA without AB1 cannot be declared chromatogram-validated; a mixed variant peak remains unresolved.

These acceptance scenarios are not execution claims; actual results belong in framework test reports.
