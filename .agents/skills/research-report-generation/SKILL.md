---
name: research-report-generation
description: "Assemble a research report from traceable evidence, executed analyses and explicit limitations."
license: MIT
metadata:
  version: "0.3.0"
  priority: "P3"
  provenance: "original-arf"
---

# research-report-generation

## Required inputs

Reporting purpose/audience, source artifacts, evidence/claim ledger, actual execution logs, reporting period and required format.

## Method

1. Inventory sources and separate completed observations/results from predictions, interpretations, hypotheses and unverified work.
2. Organize the report around the research question, methods, findings, uncertainties and decisions; preserve negative results and contradictions.
3. Link each material claim to original data/artifact or verified publication, including DOI and short accessible supporting quotation where appropriate.
4. State what was implemented, executed, tested, unavailable and awaiting human review; provide actionable next checks.

## Expected outputs

Self-contained report, evidence/provenance appendix, unresolved issues and a clear status distinction for each deliverable.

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

Prefer an HTML contribution for substantive results with multiple records, comparisons or evidence links. Apply `interactive-scientific-reporting` and combine related skills in one task report. Include integrated findings, limitations and provenance using combined scientific sections; evidence matrix; methods. Retain JSON report companion; all native source artifacts; DOCX/PDF when requested. Show missing evidence as UNAVAILABLE/UNVERIFIED, preserve limitations and compare displayed IDs, values and coordinates against structured results before delivery.

## Verification and tools

Verify numbers, identities, methods and test statuses against originals. Use deterministic summaries where supported; inspect generated document artifacts if applicable.

For supported local calculations, inspect `python tools/arf.py --help` and use documented schemas from the repository root. Record actual actions and tool results; unavailable execution remains unverified.

## Failure and escalation

Do not present unexecuted workflows, inaccessible sources or simulated results as verified findings.

## Limitations

A report summarizes evidence but does not make it independent. Fluent synthesis must not hide contradictory data. Keep raw research data private and unchanged unless the user explicitly authorizes the relevant action.

## Test cases

Positive: an unsuccessful live lookup is recorded separately from passing offline fixtures. Negative: a tool configuration without execution evidence cannot be reported as a tested scientific capability.

These are acceptance scenarios, not self-reported passes. Actual execution status belongs in test reports.
