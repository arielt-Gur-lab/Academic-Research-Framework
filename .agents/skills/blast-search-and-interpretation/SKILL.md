---
name: blast-search-and-interpretation
description: "Assess supplied BLAST results or plan an authorized BLAST analysis without overstating taxonomy or assay specificity."
license: MIT
metadata:
  version: "0.3.0"
  priority: "P1"
  provenance: "original-arf"
---

# blast-search-and-interpretation

## Required inputs

Query identity/length, BLAST program/task/version, database/release, parameters, complete relevant hits and purpose of comparison.

## Method

1. Confirm program and task suit the query and comparison; document masking, thresholds, organism restrictions and database coverage.
2. Examine alignment length, query coverage, identity, E-value, bit score, gaps and competing hits together; inspect local alignment context.
3. Check whether hits cover the relevant locus, whether paralogs or conserved regions confound interpretation, and whether database labels are reliable.
4. State the supported similarity conclusion and what additional evidence is needed. Keep remote submissions outside the offline tool; explicit authorization is required to transfer sequences.

## Expected outputs

Hit assessment with parameters, competing explanations, restricted interpretation, database limitations and next validation steps.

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

Prefer an HTML contribution for substantive results with multiple records, comparisons or evidence links. Apply `interactive-scientific-reporting` and combine related skills in one task report. Include hit assessment and competing interpretations using sortable hit table. Retain JSON search parameters and hits; native BLAST output. Show missing evidence as UNAVAILABLE/UNVERIFIED, preserve limitations and compare displayed IDs, values and coordinates against structured results before delivery.

## Verification and tools

The `blast` operation flags documented structured interpretation risks; it does not run BLAST. Verify numerical fields against raw BLAST output and preserve query IDs.

When invoking a supported local operation, run `python tools/arf.py analyze OP input.json --output fresh.json` from the ARF root using the documented schema. Inspect help/fixtures before constructing input. Preserve raw inputs and write derived data separately. If execution is unavailable, report that limitation.

## Failure and escalation

Do not assign definitive species identity from one short match, call an absent hit proof of absence, or claim a search ran without output.

## Limitations

Search heuristics and incomplete databases can miss relevant sequences. Similarity alone is not definitive taxonomy or functional equivalence. Human review is required before treating conclusions as final.

## Test cases

Positive: a long well-covered match is described with its scope and competing hits. Negative: 100% identity over a short conserved segment cannot establish definitive species identification.

These acceptance scenarios are not execution claims; actual results belong in framework test reports.
