---
name: interactive-scientific-reporting
description: "Present executed research results and evidence in an offline interactive HTML report when comparisons, coordinate inspection or evidence navigation add practical value."
license: MIT
metadata:
  version: "0.3.0"
  priority: "P1"
  provenance: "original-arf"
---

# interactive-scientific-reporting

## Required inputs

Research question and audience; executed analysis results with parameters and provenance; native scientific artifacts; evidence status and limitations; requested output language and format. A result envelope is not proof of the scientific correctness of its analysis.

## Method

1. Choose HTML for substantive record comparison, sequence/coordinate inspection or navigable evidence. Keep short answers in Markdown, editable manuscripts in DOCX/Markdown, presentations in their requested format and datasets in CSV/Excel or native scientific formats. Do not build a framework dashboard.
2. Combine relevant skills into one research-task report; create separate reports only for independently useful deliverables. Lead with findings and limitations, then evidence and methods. Keep observations, predictions, interpretations and unresolved questions distinct.
3. Render existing structured results with the shared renderer; do not recompute scientific conclusions in presentation code. Use tables for records and claim-source matrices; use coordinate diagrams only with explicit mapping. Preserve sample IDs, accession versions, strands, reading frames and units. Distinguish original calls from proposed corrections, predicted specificity from experimental validation, and recognition sites from verified cleavage.
4. Use actual trace channels for chromatograms, an executed tree for phylogeny and actual model output for statistical figures. Missing inputs or unsupported viewers stay UNAVAILABLE/NOT TESTED. Never reconstruct traces from FASTA, infer a tree for decoration or invent values to fill a component.
5. Keep raw artifacts and machine-readable results beside the report. Use restrained scientific styling, readable tables, expandable methods, print-friendly layout and RTL when requested. Default to concise scientific English. Reports must work offline without a web server, CDN or telemetry.

## Expected outputs

An actual HTML research report when supported, its JSON companion preserving source result envelopes, unchanged native scientific artifacts, and a verification record distinguishing executed checks from unavailable checks. No standalone report is required for every contributing skill.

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

From the ARF root, run `python tools/report.py result1.json result2.json --output fresh.html --title "Research findings"` to combine supported `arf.analyze` envelopes, existing report companions or supplied `arf-report-section/1` records. The renderer writes a same-stem JSON companion and refuses existing destinations. For a supported calculation, `python tools/arf.py analyze OP input.json --output fresh-result.json --html fresh-report.html` generates the result and report together. Inspect `--help` and the input schema before execution. Both commands accept `--synthetic` for labeled synthetic demonstration data; the report command accepts `--lang he` for RTL layout (it does not translate English interface labels).

For literature, design, progress or review material not produced by `arf.analyze`, supply an `arf-report-section/1` JSON object with `title`, `status`, `kind` (`observations`, `predictions`, `interpretation` or `unresolved`) and nonempty `provenance`. Optional `notes` and `limitations` are string arrays; `tables` contains objects with `caption`, optional `columns` and `rows` of field/value objects. Missing values may be `null` and remain unresolved. Preserve source locators, evidence status and uncertainty as table columns. Do not fabricate native result hashes or imply that supplied provenance is independently authenticated. See `documentation/scientific-reporting.md` for the complete supported presentation boundary.

Compare displayed results with structured values, exact identifiers, coordinates and evidence statuses. Open the actual file in a browser, inspect screenshots, exercise filtering/sorting, check offline behavior and inspect print layout. Record unperformed checks as NOT TESTED. A valid file or matching hash does not prove scientific validity.

In portable ChatGPT, use the same selection and integrity rules. Local commands are examples, not available tools. If the environment cannot create or inspect HTML, return the available Markdown/native results and explicitly state which generation or verification step could not be performed.

## Failure and escalation

Stop affected rendering on malformed results or inconsistent hashes/mapping; preserve the error and original input. Do not silently overwrite prior results. Missing engines, source access or original traces must remain visible and must not be relabeled as passed checks. A renderer error does not invalidate an otherwise preserved analysis result.

## Limitations

This skill presents evidence; it does not run BLAST, decode AB1, infer phylogenies, fit statistical models or certify experimental outcomes. The current renderer does not render external chromatograms, tree viewers, arbitrary figures or decision-tree diagrams. Keep those external artifacts native and describe their availability in a supplied section; do not call them rendered. Scientific conclusions remain subject to human review.

## Test cases

Positive: an executed SNV result retains sample `001`, its reference version, codon and coordinate convention in HTML and JSON. Negative: a missing trace reader produces an explicit NOT TESTED limitation rather than a fabricated chromatogram. A blocked variant must remain blocked in the report, and a synthetic example must remain labeled as synthetic.

These scenarios define acceptance behavior; execution evidence belongs in test and visual-verification records.
