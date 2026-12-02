---
name: protein-functional-annotation
description: "Evaluate protein function from validated sequences, curated records, domains and primary experimental evidence."
license: MIT
metadata:
  version: "0.3.0"
  priority: "P1"
  provenance: "original-arf"
---

# protein-functional-annotation

## Required inputs

Protein sequence/identifier/version, organism, query coverage, supplied annotation/search/domain outputs and the functional question.

## Method

1. Validate sequence identity, completeness, isoform and coding provenance before interpreting hits.
2. Separate experimentally supported annotations from curated inference and automated prediction. Trace evidence tags and primary studies.
3. Assess domain architecture, active-site/context conservation, alignment coverage, paralogs, localization and incompatible evidence.
4. Assign the narrowest supported function and propose discriminating validation where predictions remain uncertain.

## Expected outputs

Annotation table with accession/version, evidence type, feature coordinates, source/DOI, support level, contradictions and limitations.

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

Prefer an HTML contribution for substantive results with multiple records, comparisons or evidence links. Apply `interactive-scientific-reporting` and combine related skills in one task report. Include feature annotations and evidence levels using feature table; evidence matrix. Retain JSON annotations; CSV features; native protein records. Show missing evidence as UNAVAILABLE/UNVERIFIED, preserve limitations and compare displayed IDs, values and coordinates against structured results before delivery.

## Verification and tools

Use official UniProt/InterPro or other vetted tools only when available and authorized; record their database/tool versions. Do not invent database hits.

When invoking a supported local operation, run `python tools/arf.py analyze OP input.json --output fresh.json` from the ARF root using the documented schema. Inspect help/fixtures before constructing input. Preserve raw inputs and write derived data separately. If execution is unavailable, report that limitation.

## Failure and escalation

Stop specific functional claims if sequence identity or essential evidence is missing; report a broader hypothesis if justified.

## Limitations

Sequence similarity or a shared domain alone does not prove identical substrate, pathway role or experimental activity. Human review is required before treating conclusions as final.

## Test cases

Positive: an experimentally studied ortholog is cited with qualified transfer limits. Negative: a conserved generic domain is not enough to assign a precise enzymatic substrate.

These acceptance scenarios are not execution claims; actual results belong in framework test reports.
