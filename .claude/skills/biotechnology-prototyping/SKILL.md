---
name: biotechnology-prototyping
description: "Turn a biotechnology product hypothesis into staged prototypes with measurable go/no-go gates, separate reference testing and explicit evidence required before integrated or intended-user claims."
license: MIT
metadata:
  version: "0.3.0"
  priority: "P2"
  provenance: "original-arf"
---

# biotechnology-prototyping

## Required inputs

Product requirements; architecture candidates; evidence and uncertainty register; available materials, resources and permissions; reference-assay plan and intended decision.

## Method

1. Select the uncertainty most likely to invalidate the product, not simply the easiest component to demonstrate. Define each gate with input, comparison, measurement, acceptance criterion, failure consequence and required evidence.
2. Adapt stages to the product: biological function under controlled conditions; realistic inputs and use environment; subsystem integration; manufacture/lot variation and storage; intended-user evaluation. Define the relevant performance measure at each stage. Do not require genomic samples, genotyping or fluidics for products that do not use them.
3. Keep reference/characterization testing parallel and independent of the product mechanism. Confirm relevant biological/material identity and functional output before interpreting apparent success; retain reference disagreements, failures and invalid outputs.
4. Challenge the mechanism-specific failure modes early: for example loss of activity in an enzyme reagent, analyte interference in a biosensor, or allele dropout in genotyping. Select examples that match the actual use case, not a fixed SNP checklist.
5. Set decision thresholds before seeing results, with justification and uncertainty. Include replicates appropriate to donor, lot, device and operator effects rather than counting all repeats as independent samples. Use `experimental-design-review` for design and statistical handoff.
6. Map failures to redesign, alternate architecture, further evidence or stop. Do not advance a claimed integrated performance by averaging away a hard-constraint failure. Identify any change in product requirements for the user's decision.

## Expected outputs

Milestone table; prototype scope and interfaces; reference/controls plan; measurable gates; resource estimates; risk-reduction rationale; evidence-status and decision log.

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

Use available calculations and project tools with provenance; do not record simulated milestones as executed. Use `research-proposal-development` for the consolidated proposal and `interactive-scientific-reporting` for substantial decision/evidence comparisons.

## Failure and escalation

Mark a gate BLOCKED/UNRESOLVED when required evidence is missing, and FAILED when measured performance misses its predefined criterion. Continue independent preparation, but do not represent the next-stage product as validated.

## Limitations

A staged plan is not a working prototype. Accelerated storage observations alone do not prove a room-temperature shelf-life claim without an appropriate model and confirmation. Planning does not authorize human studies or procurement.

## Test cases

Positive: an enzyme kit separates activity, six-month storage, manufacturing-lot and reconstitution gates; a powered reader remains allowed when the brief permits it. Negative: successful synthetic-target detection bypasses realistic matrix, integration and usability gates; reject the completion claim. Genotyping-specific gates apply only to that use case.

These scenarios define acceptance behavior, not executed product validation.
