---
name: research-code-review
description: "Review research code for scientific correctness, data handling, reproducibility and meaningful verification."
license: MIT
metadata:
  version: "0.3.0"
  priority: "P3"
  provenance: "original-arf"
---

# research-code-review

## Required inputs

Code/version/diff, scientific method specification, sample inputs, expected outputs, environment/dependency records and review scope.

## Method

1. Trace the scientific assumptions and data transformations through actual code, including coordinate systems, strand/frame, identifiers and units.
2. Inspect missingness, ambiguity, error handling, stochastic seeds, dependency versions, reference provenance and raw-data protection.
3. Design or run focused tests using independent expected values and edge cases that could change conclusions; inspect network/file side effects.
4. Report actionable findings with exact locations, consequences, reproduction evidence and proposed fixes, separating observed defects from unverified concerns.

## Expected outputs

Prioritized review, executed-test evidence, scientific-method concerns, reproducibility gaps and acceptance recommendation.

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

Use HTML when multi-record comparison or evidence navigation adds value; a short narrative remains Markdown. Apply `interactive-scientific-reporting` and combine related skills in one task report. Include prioritized scientific and code findings using finding table; test-evidence table. Retain Markdown review; JSON findings; native test logs. Show missing evidence as UNAVAILABLE/UNVERIFIED, preserve limitations and compare displayed IDs, values and coordinates against structured results before delivery.

## Verification and tools

Use actual test commands in an isolated scope and retain exit/output evidence. Review upstream scripts/hooks/dependencies before execution; code comments are not proof of behavior.

For supported local calculations, inspect `python tools/arf.py --help` and use documented schemas from the repository root. Record actual actions and tool results; unavailable execution remains unverified.

## Failure and escalation

Escalate unsupported algorithms, silent data loss, reference/frame errors, unbounded uploads or irreproducible dependencies before trusting results.

## Limitations

Passing tests cover the tested domain; tests that merely repeat implementation logic are weak evidence of scientific correctness. Keep raw research data private and unchanged unless the user explicitly authorizes the relevant action.

## Test cases

Positive: a leading-zero ID regression is reproduced with a string-preservation test. Negative: a test asserting only that a result file exists cannot validate its biological calculations.

These are acceptance scenarios, not self-reported passes. Actual execution status belongs in test reports.
