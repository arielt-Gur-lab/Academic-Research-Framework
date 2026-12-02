---
name: critical-paper-reading
description: "Critically read a supplied scientific paper, tracing its question, methods, results and limitations to original evidence."
license: MIT
metadata:
  version: "0.3.0"
  priority: "P0"
  provenance: "original-arf"
---

# critical-paper-reading

## Required inputs

Paper identity/version, accessible full text or declared excerpt, research purpose, and any supplementary data.

## Method

1. Establish what was tested, the biological system and the experimental unit. Separate the authors' hypothesis from the outcome.
2. Trace each main conclusion to figures/tables, controls, sample sizes, methods and statistical analyses. Identify technical versus biological replication.
3. Inspect missing controls, confounding, selective reporting, uncertainty and alternative explanations; distinguish failure to detect an effect from evidence of absence.
4. Explain what the study establishes, what remains uncertain, and a discriminating follow-up experiment or analysis.

## Expected outputs

Structured reading note covering question, design, evidence map, methodological strengths/weaknesses, alternative explanations and prioritized questions.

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

Use HTML when multi-record comparison or evidence navigation adds value; a short narrative remains Markdown. Apply `interactive-scientific-reporting` and combine related skills in one task report. Include evidence and methodological critique using evidence matrix; prioritized findings. Retain Markdown reading note; JSON evidence ledger. Show missing evidence as UNAVAILABLE/UNVERIFIED, preserve limitations and compare displayed IDs, values and coordinates against structured results before delivery.

## Verification and tools

Check at least the decisive original figure/table and method rather than relying on abstract wording. Include DOI and a short exact supporting quote when accessible.

For a paper found through Consensus, retain its discovery link but appraise the original paper/version. Treat generated takeaways, study labels and citation-grounding excerpts as pointers to inspect in context. Record whether access is metadata-only, abstract, partial text or full text, including missing figures/supplements; a full-text badge does not demonstrate that you inspected them. Compare claimed assay performance with the actual sample preparation, instruments, readout and validation population. Do not quote a generated summary as an author's words.

## Failure and escalation

Label unreadable figures, inaccessible supplements or abstract-only access. Do not infer details that are not supplied.

## Limitations

A critical appraisal is not a replication. Concise summaries must preserve causal scope and uncertainty. Scientific conclusions remain provisional until human review.

## Test cases

Positive: three independent culture preparations are distinguished from repeated measurements of one preparation. Negative: a significant association without intervention is not rewritten as causal mechanism.

These are acceptance scenarios; actual execution status is recorded separately in the framework test reports.
