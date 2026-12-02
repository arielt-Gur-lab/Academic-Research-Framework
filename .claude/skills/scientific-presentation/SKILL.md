---
name: scientific-presentation
description: "Plan and draft a scientific talk or slide narrative grounded in verified research evidence and audience needs."
license: MIT
metadata:
  version: "0.3.0"
  priority: "P2"
  provenance: "original-arf"
---

# scientific-presentation

## Required inputs

Audience, duration, purpose, venue constraints, research evidence/results, reusable figures and speaker priorities.

## Method

1. Choose one defensible central message and organize question, approach, findings, limitations and next steps around it.
2. Select evidence appropriate to the audience without deleting uncertainty or changing the comparison; preserve figure units and sample sizes.
3. Draft concise slide content and speaker notes, citing primary sources and distinguishing proposed work from completed results.
4. Review timing, figure legibility and likely questions; prepare backup evidence for contentious claims.

## Expected outputs

Slide/story outline or presentation artifact, speaker notes, source list and an anticipated-question checklist.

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

Keep Slides, speaker notes and questions in the requested native format. Preserve PPTX or requested presentation format; notes; source bibliography. Contribute evidence or issue tables to an integrated research report only when useful; do not create a standalone HTML report for this skill by default.

## Verification and tools

Cross-check every number/figure with source data and inspect rendered slides if an artifact is generated. Do not claim a deck was rendered when only an outline exists.

Use actual available tools and retain execution records. For supported offline operations, inspect `python tools/arf.py --help` and the documented input schema from the ARF repository root. Do not substitute an imagined calculation or tool run.

## Failure and escalation

Pause unsupported claims or inaccessible figure reproduction; request the relevant original evidence rather than inventing visuals.

## Limitations

A presentation compresses detail but must retain qualifications that change the scientific conclusion. Scientific conclusions require human review.

## Test cases

Positive: a prediction slide is explicitly labeled and linked to its assumptions. Negative: a simulated result cannot be presented as an experimental finding or a completed validation.

These scenarios define acceptance behavior; consult executed test reports for validation status.
