---
name: pcr-troubleshooting
description: "Diagnose reported PCR failure or unexpected bands using experimental evidence and prioritized control-based explanations."
license: MIT
metadata:
  version: "0.3.0"
  priority: "P1"
  provenance: "original-arf"
---

# pcr-troubleshooting

## Required inputs

Assay purpose, supplied primers, target context, protocol/reagent history, gel/qPCR results, positive/negative/extraction/inhibition controls and sample metadata.

## Method

1. Define the observed failure precisely: absent signal, extra products, contamination signal, variable replicates or inhibition evidence.
2. Check whether controls distinguish assay failure, extraction failure, inhibition, contamination and target absence before proposing causes.
3. Review target/primer evidence, expected product, template quality and procedural deviations. Rank hypotheses by support and discriminating tests.
4. Recommend a minimal documented follow-up plan within the provided assay context; preserve uncertainty and avoid claiming untested success.

## Expected outputs

Troubleshooting matrix linking observation, plausible cause, evidence, missing control, next discriminating step and expected interpretation.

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

Prefer an HTML contribution for substantive results with multiple records, comparisons or evidence links. Apply `interactive-scientific-reporting` and combine related skills in one task report. Include ranked diagnostic actions and missing controls using troubleshooting table; decision branches when supplied. Retain JSON observation-cause-action matrix; Markdown protocol. Show missing evidence as UNAVAILABLE/UNVERIFIED, preserve limitations and compare displayed IDs, values and coordinates against structured results before delivery.

## Verification and tools

Verify original gel labels, thresholds and replicate identities. Cross-check target/reference and primer evidence; local PCR prediction does not replace experimental controls.

When invoking a supported local operation, run `python tools/arf.py analyze OP input.json --output fresh.json` from the ARF root using the documented schema. Inspect help/fixtures before constructing input. Preserve raw inputs and write derived data separately. If execution is unavailable, report that limitation.

## Failure and escalation

Do not interpret a negative sample as target absent when positive or inhibition controls fail. Escalate missing essential assay context.

## Limitations

Many causes share the same band pattern. Recommendations are hypotheses until tested, and simulated specificity is not assay validation. Human review is required before treating conclusions as final.

## Test cases

Positive: failed positive control shifts interpretation toward assay/run failure. Negative: a no-band sample without an inhibition assessment cannot be confidently reported target-negative.

These acceptance scenarios are not execution claims; actual results belong in framework test reports.
