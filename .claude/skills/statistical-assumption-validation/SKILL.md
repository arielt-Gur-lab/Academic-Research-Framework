---
name: statistical-assumption-validation
description: "Assess whether an intended or reported statistical inference satisfies design and model assumptions before interpreting p-values or intervals."
license: MIT
metadata:
  version: "0.3.0"
  priority: "P0"
  provenance: "original-arf"
---

# statistical-assumption-validation

## Required inputs

Raw/summary data as available, experimental unit, grouping/pairing, model and hypothesis, sample sizes, exclusions, multiplicity and diagnostic outputs.

## Method

1. Identify the independent biological unit and repeated/nested measurements before choosing an inferential sample size.
2. Match method to outcome scale and design. Assess independence, distributional/residual assumptions, variance structure, model specification and missingness as applicable.
3. Inspect diagnostics and sensitivity analyses in context. A non-significant diagnostic test does not prove an assumption, especially with small samples.
4. Check effect size, uncertainty, planned versus exploratory testing, multiplicity and causal scope; recommend a justified alternative when assumptions fail.

## Expected outputs

Assumption checklist with evidence, unmet/unknown conditions, likely consequences, defensible alternatives and limits on the conclusion.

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

Prefer an HTML contribution for substantive results with multiple records, comparisons or evidence links. Apply `interactive-scientific-reporting` and combine related skills in one task report. Include assumptions, evidence and defensible alternatives using assumption matrix. Retain JSON assumption checks; Markdown analysis plan. Show missing evidence as UNAVAILABLE/UNVERIFIED, preserve limitations and compare displayed IDs, values and coordinates against structured results before delivery.

## Verification and tools

The `statistics` operation checks documented structured reporting/design conditions; it is not a universal model-diagnostic engine. Use a vetted statistical engine for fitted models and retain its code/version.

For a supported offline check, run `python tools/arf.py analyze OP input.json --output fresh.json` from the ARF repository root, replacing OP with the operation named below and using its documented input schema. Inspect CLI help and existing fixtures; do not guess fields. In a host without these tools, disclose that execution is unavailable.

## Failure and escalation

Do not approve inference if biological replication, pairing or model inputs are unknown. Avoid silently switching tests after viewing results.

## Limitations

Small n, pseudoreplication and selective analysis cannot be fixed by choosing a convenient p-value threshold. Scientific conclusions remain provisional until human review.

## Test cases

Positive: paired before/after measurements are analyzed with pairing preserved. Negative: three technical reads from each of two plants are not six independent plants; p > 0.05 alone does not establish equivalence.

These are acceptance scenarios; actual execution status is recorded separately in the framework test reports.
