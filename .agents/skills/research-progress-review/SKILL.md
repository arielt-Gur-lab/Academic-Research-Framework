---
name: research-progress-review
description: "Assess current research progress against evidence-based milestones and produce a prioritized, feasible next-action plan."
license: MIT
metadata:
  version: "0.3.0"
  priority: "P2"
  provenance: "original-arf"
---

# research-progress-review

## Required inputs

Project aims, dated milestones, completed artifacts/results, current tasks/resources, blockers and upcoming commitments.

## Method

1. Establish a dated baseline and distinguish planned, started, completed and independently verified work.
2. Map each milestone to observable evidence and identify unresolved scientific, technical and operational dependencies.
3. Evaluate whether new evidence changes the hypothesis or plan; retain failed/negative results and challenge unsupported progress claims.
4. Prioritize a small set of next actions by information value, dependency, effort and deadline, assigning owners only when known.

## Expected outputs

Progress report with verified milestones, evidence links, blockers, revised priorities and concrete next acceptance criteria.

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

Prefer an HTML contribution for substantive results with multiple records, comparisons or evidence links. Apply `interactive-scientific-reporting` and combine related skills in one task report. Include verified milestones, blockers and next actions using milestone table; evidence links. Retain JSON milestone/evidence ledger; Markdown short update. Show missing evidence as UNAVAILABLE/UNVERIFIED, preserve limitations and compare displayed IDs, values and coordinates against structured results before delivery.

## Verification and tools

Check artifacts rather than treating status labels or agent summaries as proof of completion. Preserve the date and assumptions behind the plan.

Use actual available tools and retain execution records. For supported offline operations, inspect `python tools/arf.py --help` and the documented input schema from the ARF repository root. Do not substitute an imagined calculation or tool run.

## Failure and escalation

Mark a milestone unverified if its acceptance evidence is missing; escalate decisions requiring unavailable resources or researcher input.

## Limitations

A plan is a forecast, not a promise. Do not invent collaborator commitments or silently close unresolved work. Scientific conclusions require human review.

## Test cases

Positive: a reproducible analysis artifact supports a completed computational milestone. Negative: a configuration file alone does not establish a validated assay or completed research result.

These scenarios define acceptance behavior; consult executed test reports for validation status.
