---
name: academic-writing-improvement
description: "Improve scientific English and argument clarity while preserving the author's evidence, meaning and uncertainty."
license: MIT
metadata:
  version: "0.3.0"
  priority: "P2"
  provenance: "original-arf"
---

# academic-writing-improvement

## Required inputs

Original text, intended audience/journal, desired edit depth, terminology preferences and source context for ambiguous claims.

## Method

1. Identify the intended claim and logical structure before editing; separate language issues from scientific ambiguities.
2. Improve sentence structure, cohesion, terminology and concision without strengthening causal or certainty language beyond evidence.
3. Flag unsupported claims and missing logical links for author decision rather than silently inserting facts.
4. Provide revised text and explain substantive changes; preserve technical identifiers, values, citations and units.

## Expected outputs

Edited passage with concise rationale for meaning-sensitive changes and unresolved scientific questions.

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

Keep Markdown or DOCX edited text and rationale in the requested native format. Preserve JSON change ledger. Contribute evidence or issue tables to an integrated research report only when useful; do not create a standalone HTML report for this skill by default.

## Verification and tools

Compare original and revised claims, numerical values, negations and qualifiers. Check terminology against supplied domain context.

Use actual available tools and retain execution records. For supported offline operations, inspect `python tools/arf.py --help` and the documented input schema from the ARF repository root. Do not substitute an imagined calculation or tool run.

## Failure and escalation

Ask for context or offer explicitly qualified alternatives when an edit could change the scientific meaning.

## Limitations

Language polishing cannot verify evidence or compensate for missing methods. Do not impose a different author position. Scientific conclusions require human review.

## Test cases

Positive: redundant wording is shortened while 'may be associated' remains qualified. Negative: 'associated with' must not become 'causes', and a negative finding must not change sign.

These scenarios define acceptance behavior; consult executed test reports for validation status.
