---
name: hypothesis-development
description: "Turn a research question or observation into testable hypotheses with competing explanations and discriminating predictions."
license: MIT
metadata:
  version: "0.2.0"
  priority: "P2"
  provenance: "original-arf"
---

# hypothesis-development

## Required inputs

Observed evidence, research system, question, plausible mechanisms, constraints and what measurements/interventions are feasible.

## Method

1. Separate direct observations from assumptions and proposed mechanisms.
2. State a falsifiable hypothesis with variables, biological context, comparison and predicted direction or pattern.
3. Develop credible alternatives and specify observations that distinguish them, including outcomes that would weaken the preferred hypothesis.
4. Define operational measurements and scope before proposing an experiment; link mechanistic claims to evidence or label them speculative.

## Expected outputs

Hypothesis set, rationale/evidence map, competing explanations, discriminating predictions and initial decision criteria.

## Reporting contract

Use HTML when multi-record comparison or evidence navigation adds value; a short narrative remains Markdown. Apply `interactive-scientific-reporting` and combine related skills in one task report. Include competing hypotheses and discriminating predictions using evidence matrix; decision table. Retain Markdown hypotheses; JSON evidence and criteria. Show missing evidence as UNAVAILABLE/UNVERIFIED, preserve limitations and compare displayed IDs, values and coordinates against structured results before delivery.

## Verification and tools

Check that predicted outcomes differ among alternatives and can be measured independently of the hypothesis wording.

Use actual available tools and retain execution records. For supported offline operations, inspect `python tools/arf.py --help` and the documented input schema from the ARF repository root. Do not substitute an imagined calculation or tool run.

## Failure and escalation

Revise a hypothesis that is circular, cannot be falsified within scope or presupposes an unsupported finding.

## Limitations

A plausible narrative is not mechanistic evidence; confirmation of one prediction may fit several explanations. Scientific conclusions require human review.

## Test cases

Positive: two mechanisms predict distinct outcomes under a feasible intervention. Negative: 'treatment works because it is effective' is rejected as circular rather than converted into a scientific hypothesis.

These scenarios define acceptance behavior; consult executed test reports for validation status.
