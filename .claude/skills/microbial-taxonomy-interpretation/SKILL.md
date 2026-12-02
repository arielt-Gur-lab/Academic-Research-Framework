---
name: microbial-taxonomy-interpretation
description: "Interpret microbial taxonomic evidence from markers, similarity searches or phylogenies without equating similarity with definitive identification."
license: MIT
metadata:
  version: "0.3.0"
  priority: "P1"
  provenance: "original-arf"
---

# microbial-taxonomy-interpretation

## Required inputs

Organism context, marker/locus, original sequence quality, reference/database versions, coverage and competing hits, and independent phenotype/phylogeny evidence if available.

## Method

1. Validate sequence quality and reference identity; inspect contamination, mixed sequence, chimeras and database labeling concerns.
2. Assess marker resolution in the relevant lineage, alignment coverage, within/between-species variation and competing assignments.
3. Integrate independent loci or phylogenetic evidence when available, preserving discordance rather than forcing consensus.
4. Report the defensible taxonomic rank, evidence basis, alternative assignments and additional observations required.

## Expected outputs

Qualified identification statement with marker/database context, competing taxa, confidence rationale and unresolved limitations.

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

Use HTML when multi-record comparison or evidence navigation adds value; a short narrative remains Markdown. Apply `interactive-scientific-reporting` and combine related skills in one task report. Include qualified identification and competing taxa using comparison table; evidence matrix. Retain Markdown identification statement; JSON evidence and parameters. Show missing evidence as UNAVAILABLE/UNVERIFIED, preserve limitations and compare displayed IDs, values and coordinates against structured results before delivery.

## Verification and tools

Check full alignment and database context. Use `blast` for supported overclaim flags only; species thresholds must be justified for the lineage and marker.

When invoking a supported local operation, run `python tools/arf.py analyze OP input.json --output fresh.json` from the ARF root using the documented schema. Inspect help/fixtures before constructing input. Preserve raw inputs and write derived data separately. If execution is unavailable, report that limitation.

## Failure and escalation

Withhold species-level certainty when marker resolution, contamination or reference quality is inadequate.

## Limitations

No universal percent-identity cutoff guarantees species identity across microbes. Taxonomic names and reference annotations can change. Human review is required before treating conclusions as final.

## Test cases

Positive: a marker resolving only a genus produces a genus-level statement. Negative: a short 100%-identity conserved hit shared across species cannot become definitive species identification.

These acceptance scenarios are not execution claims; actual results belong in framework test reports.
