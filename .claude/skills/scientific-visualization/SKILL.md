---
name: scientific-visualization
description: "Create or review scientific figures that faithfully represent data, uncertainty, units and biological replication."
license: MIT
metadata:
  version: "0.3.0"
  priority: "P2"
  provenance: "original-arf"
---

# scientific-visualization

## Required inputs

Data with provenance, intended comparison/message, experimental units, variable types/units, uncertainty definitions and publication/display constraints.

## Method

1. Choose a plot that exposes the relevant comparison and distribution; distinguish individual observations from summaries.
2. Preserve scales, denominators, units, missingness and group sizes. Label whether uncertainty is SD, SE, CI or another quantity.
3. Generate figures with reproducible plotting code and accessible labels/colors; avoid visual encodings that imply unsupported precision.
4. Inspect the rendered artifact, verify plotted values against the data and add a caption describing methods, units and limitations.

## Expected outputs

Figure artifact, source data/code, reproducibility metadata and a self-contained caption.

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

Keep Scientific figure and caption in the requested native format. Preserve SVG/PDF/PNG figure; source CSV/JSON; plotting code; caption. Contribute evidence or issue tables to an integrated research report only when useful; do not create a standalone HTML report for this skill by default.

## Verification and tools

Use a vetted plotting engine when available and inspect the actual image. Numeric summaries can use `summary` within its documented scope; never hand-draw scientific values from memory.

Use actual available tools and retain execution records. For supported offline operations, inspect `python tools/arf.py --help` and the documented input schema from the ARF repository root. Do not substitute an imagined calculation or tool run.

## Failure and escalation

Stop on unknown units, ambiguous uncertainty or inconsistent group definitions. Mark any illustrative schematic distinctly from measured data.

## Limitations

Good visual design cannot repair biased sampling or pseudoreplication. Axis choices must not exaggerate or conceal the finding. Scientific conclusions require human review.

## Test cases

Positive: plotted sample points and a clearly labeled interval match the supplied data. Negative: an unlabeled error bar or truncated axis that materially misleads the comparison must be corrected.

These scenarios define acceptance behavior; consult executed test reports for validation status.
