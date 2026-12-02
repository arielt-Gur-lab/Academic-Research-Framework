---
name: reproducibility-audit
description: "Audit whether a computational research result can be traced and rerun from its inputs, methods, software and reference versions."
license: MIT
metadata:
  version: "0.3.0"
  priority: "P0"
  provenance: "original-arf"
---

# reproducibility-audit

## Required inputs

Input/output artifacts, commands or scripts, environment/dependency records, reference/database identities, seeds, expected results and permissible execution scope.

## Method

1. Inventory raw inputs without changing them; compute hashes and verify sample IDs, file formats and reference versions.
2. Trace the pipeline from input to reported result, including preprocessing, filtering, stochastic steps, dependencies and external service snapshots.
3. Rerun authorized deterministic steps in an isolated output directory using documented commands. Compare scientific payloads separately from timestamps and absolute paths.
4. Classify exact replication, scientifically equivalent result, discrepancy or not executable. Identify the first divergent stage and preserve evidence.

## Expected outputs

Audit report with artifact manifest, command/environment record, rerun comparison, discrepancies, unresolved dependencies and acceptance decision.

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

Prefer an HTML contribution for substantive results with multiple records, comparisons or evidence links. Apply `interactive-scientific-reporting` and combine related skills in one task report. Include execution, discrepancies and dependencies using artifact table; discrepancy matrix. Retain JSON manifest/logs; native scripts/environment files; Markdown decision. Show missing evidence as UNAVAILABLE/UNVERIFIED, preserve limitations and compare displayed IDs, values and coordinates against structured results before delivery.

## Verification and tools

Use supported hash/manifest utilities and the benchmark runner; preserve actual stdout/errors and exit status. A repeated identical fixture run proves only that tested computation.

## Failure and escalation

Stop when raw input provenance is missing, reference versions conflict or rerunning would expose private data or modify originals.

## Limitations

Reproducibility is not biological validity; a consistently wrong algorithm remains wrong. External databases may change between retrievals. Scientific conclusions remain provisional until human review.

## Test cases

Positive: a local deterministic fixture reproduces the expected scientific payload in a fresh directory. Negative: a silently replaced reference hash or missing preprocessing command prevents an exact-reproduction claim.

These are acceptance scenarios; actual execution status is recorded separately in the framework test reports.
