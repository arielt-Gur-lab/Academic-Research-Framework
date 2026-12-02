---
name: interactive-scientific-reporting
description: "Compose reusable, evidence-linked scientific reports from validated native results and supplied presentation components; choose HTML only when inspection and comparison add value."
license: MIT
metadata:
  version: "0.3.0"
  priority: "P1"
  provenance: "original-arf"
---

# interactive-scientific-reporting

## Required inputs

Research question, intended audience, actual analysis results and source artifacts, exact identifiers/units/coordinate conventions, provenance, evidence state and unresolved limitations.

## Method

1. Choose the format for the consumer. Use HTML for substantial comparison, inspection or navigation; short explanations remain Markdown, editable manuscripts DOCX/Markdown, presentations PPTX, and scientific datasets/native artifacts remain native. No framework dashboard.
2. Assemble one task report from specialist-owned results and interpretations. Lead with findings, evidence state and limitations. Use the relevant workflow component profile, not every available visualization.
3. Preserve native ARF envelopes and use optional validated components inside supplied `arf-report-section/1` sections for other evidence. Select tables, matrices, scatter/line/interval plots, timelines, feature maps, layouts, supplied decoded traces or supplied rooted topology only when the required data exist. Read `references/scientific-reporting-components.md` for contracts, profiles, interactions and limits.
4. Never infer or repair scientific data in presentation code. Keep predictions, observations, proposals and interpretations separate; retain original/proposed calls, reference version, strand, frame, quality and units. Link selections only through an explicit shared namespace and exact string IDs.
5. Render, check against source records, and retain the HTML/JSON companions, native files and verification record. Disclose unavailable viewers, sources, engines and unperformed checks.

## Expected outputs

Human-facing integrated report when justified, same-stem JSON retaining full supplied/native inputs, original native artifacts and actual verification record. Machine-only handoffs use their existing typed domain contracts without a report.

## Content audience

Choose machine, human, or separate outputs for both from the task's actual consumer.
For tools and agent handoffs, preserve typed domain data, exact IDs, evidence status,
provenance and limitations under the receiving schema; no prose wrappers or HTML requirement.
For a person, provide the requested readable deliverable, explaining findings and uncertainty.
When both are needed, derive the presentation from the machine records and link its sources;
do not replace canonical records with a polished summary. Existing native formats stay native.
Read `references/content-audiences.md` for routing, workflow schemas and migration rules.
The reporting guidance below applies only when a human presentation is needed.

## Verification and tools

Run `python tools/report.py result.json section.json --output fresh.html --title "Research findings"` from the repository root; `--lang he` requests RTL and `--synthetic` labels fixtures. Use `python tools/arf.py analyze OP input.json --output fresh-result.json --html fresh-report.html` for existing native operations. Inspect help and contracts before execution. Check exact source values, IDs, missingness, coordinate mapping, original/proposed calls, and source evidence. Exercise browser filters, linked selections, export, zoom and print where applicable, recording unperformed checks as NOT TESTED. A hash verifies consistency, not scientific validity.

In a portable host without the renderer, preserve available structured/native data and provide readable Markdown or other supported output. Disclose unavailable generation or browser verification rather than claim it ran.

## Failure and escalation

Reject malformed component data or inconsistent native hashes/mapping before writing results. Use a native artifact or table when the viewer is unsupported. Display budgets preserve the complete data in JSON and explicitly state when a visualization is unavailable; never silently truncate. Do not overwrite existing outputs.

## Limitations

The renderer does not run BLAST, decode AB1, infer phylogeny, estimate intervals, fit models, generate observed gels or validate scientific claims. Trace and tree components require decoded measurements and supplied topology; topology is not branch-length scaled. Specialized statistical distributions, geographic maps and decision-tree diagrams remain deferred; use documented existing primitives or native evidence. Human review remains required.

## Test cases

Positive: retain sample `001`, exact reference positions and missing values through HTML and JSON; link a matrix and table through an explicit namespace. Negative: reject mismatched coordinates, invalid interval bounds, malformed trace channels and cyclic topology. Verify the actual execution record separately.
