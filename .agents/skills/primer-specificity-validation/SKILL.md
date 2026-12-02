---
name: primer-specificity-validation
description: "Evaluate whether supplied PCR primers are plausibly specific in a declared biological and database context."
license: MIT
metadata:
  version: "0.3.0"
  priority: "P1"
  provenance: "original-arf"
---

# primer-specificity-validation

## Required inputs

Exact supplied primers in 5′→3′ orientation, target accession/version and organism, intended product, plausible off-target organisms, assay conditions and search evidence.

## Method

1. Confirm primer identities/orientation and target coordinates without inventing replacement sequences.
2. Assess both primers as a pair, amplicon orientation/size, likely off-target binding, mismatch positions and 3′ ends using an appropriate vetted engine/database.
3. Inspect database scope, strain diversity, paralogs, organellar sequences and relevant host/microbial backgrounds. A single-reference hit is not a specificity survey.
4. Separate predicted targets/off-targets from experimentally tested specificity and identify required positive, negative and inhibition controls.

## Expected outputs

Primer-pair assessment with target evidence, search settings/database date, candidate off-target products, unresolved cases and assay limitations.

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

Prefer an HTML contribution for substantive results with multiple records, comparisons or evidence links. Apply `interactive-scientific-reporting` and combine related skills in one task report. Include target and off-target evidence with assay limitations using product map; candidate table. Retain JSON search settings/results; CSV candidates; native search output. Show missing evidence as UNAVAILABLE/UNVERIFIED, preserve limitations and compare displayed IDs, values and coordinates against structured results before delivery.

## Verification and tools

The local `pcr` operation is a bounded exact/ambiguity-aware screen, not a mismatch-tolerant database specificity engine. Cross-check any product coordinates and reverse-complement orientation.

When invoking a supported local operation, run `python tools/arf.py analyze OP input.json --output fresh.json` from the ARF root using the documented schema. Inspect help/fixtures before constructing input. Preserve raw inputs and write derived data separately. If execution is unavailable, report that limitation.

## Failure and escalation

Withhold a specificity claim if database search evidence, target version or primer orientation is missing. Obtain authorization before remote sequence submission.

## Limitations

Predictions omit many reaction-dependent effects; no predicted off-target does not establish experimental specificity. Human review is required before treating conclusions as final.

## Test cases

Positive: a unique local product is reported only for the supplied reference. Negative: an additional plausible product or no background database search prevents a genome-wide specificity claim.

These acceptance scenarios are not execution claims; actual results belong in framework test reports.
