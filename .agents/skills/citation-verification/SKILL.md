---
name: citation-verification
description: "Check whether cited primary sources support specific manuscript or report statements, including quotations and context."
license: MIT
metadata:
  version: "0.3.0"
  priority: "P0"
  provenance: "original-arf"
---

# citation-verification

## Required inputs

Claim text with stable IDs, cited references/DOIs, accessible source passages or full text, page/section locators and publication versions.

## Method

1. Verify source identity and metadata before assessing support. Distinguish the original study from a review citing it.
2. Read the claim's evidence in context, including methods, limitations and contradictory passages. Check population/organism, intervention, outcome and causal strength.
3. Extract a short exact supporting passage only if accessible; retain its locator. Mark abstract-only access explicitly and avoid presenting it as full-text verification.
4. Classify supported, partially supported, contradicted, unsupported or inaccessible. Explain each judgment and propose a narrower statement where warranted.

For Consensus-derived citations, carry the discovery URL separately from the original source URL/DOI. Verify citation identity independently, then inspect the actual supporting passage and its context. A generated answer, Meter classification or linked citation is not a verified claim; even a displayed grounding quote needs source/locator verification. Mark unverifiable wording UNVERIFIED rather than reconstructing it from a summary.

## Expected outputs

Claim-by-citation matrix with DOI when available, exact short quotation and locator, access level, support classification and suggested corrections.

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

Prefer an HTML contribution for substantive results with multiple records, comparisons or evidence links. Apply `interactive-scientific-reporting` and combine related skills in one task report. Include claim support and corrections using evidence matrix. Retain JSON claim-source ledger; CSV matrix. Show missing evidence as UNAVAILABLE/UNVERIFIED, preserve limitations and compare displayed IDs, values and coordinates against structured results before delivery.

## Verification and tools

The `evidence` operation can inspect a structured evidence record or quote containment; it cannot determine semantic entailment. Independently read the cited text and surrounding context.

For a supported offline check, run `python tools/arf.py analyze OP input.json --output fresh.json` from the ARF repository root, replacing OP with the operation named below and using its documented input schema. Inspect CLI help and existing fixtures; do not guess fields. In a host without these tools, disclose that execution is unavailable.

## Failure and escalation

Do not approve a citation when identity, passage or relevant methods are unavailable. Report the missing evidence rather than inventing it.

## Limitations

A quote appearing in a paper is not proof that it supports the associated claim; the author may be describing prior work, uncertainty or a rejected explanation. Scientific conclusions remain provisional until human review.

## Test cases

Positive: a source explicitly reporting an association supports a correctly qualified association claim. Negative: the same source attached to a causal or experimental-validation claim must be narrowed or rejected.

These are acceptance scenarios; actual execution status is recorded separately in the framework test reports.
