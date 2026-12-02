---
name: claim-evidence-mapping
description: "Build a traceable claim-to-evidence ledger for scientific synthesis, proposals or disputed research conclusions."
license: MIT
metadata:
  version: "0.3.0"
  priority: "P0"
  provenance: "original-arf"
---

# claim-evidence-mapping

## Required inputs

Atomic claims, source records, direct observations or computational outputs, uncertainty statements and intended audience.

## Method

1. Split compound conclusions into independently checkable claims without changing their meaning.
2. Assign each item an evidence class: observation, published evidence, prediction, interpretation, hypothesis or unresolved question. Link every claim to original records and source access level.
3. Map supporting and opposing evidence; preserve organism, assay, reference version, effect direction and conditions. Record evidence dependence to avoid double-counting reused datasets.
4. Identify unsupported leaps, incompatible scope and contradictory findings. Resolve by checking original evidence, not by counting agent agreement.

Keep Consensus discovery provenance (query/result URL, mode and access date) separate from primary evidence (paper/version, DOI, accessible passage and locator). Classify its generated synthesis as interpretation until checked against the cited studies. The same study retrieved from Consensus, PubMed and a review remains one evidence unit; Meter votes are not additional experiments or pooled effect estimates. Retain conflicting papers even when the generated answer omits them.

## Expected outputs

Versioned ledger with claim IDs, evidence IDs, source/DOI or artifact hash, short accessible quotation, support strength, counterevidence and next verification action.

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

Prefer an HTML contribution for substantive results with multiple records, comparisons or evidence links. Apply `interactive-scientific-reporting` and combine related skills in one task report. Include claims, counterevidence and actions using evidence matrix. Retain JSON versioned ledger; CSV matrix. Show missing evidence as UNAVAILABLE/UNVERIFIED, preserve limitations and compare displayed IDs, values and coordinates against structured results before delivery.

## Verification and tools

Use `evidence` for supported structural checks and `contradictions` for the documented structured conflict inputs. Neither replaces expert interpretation of conflicting methods.

For a supported offline check, run `python tools/arf.py analyze OP input.json --output fresh.json` from the ARF repository root, replacing OP with the operation named below and using its documented input schema. Inspect CLI help and existing fixtures; do not guess fields. In a host without these tools, disclose that execution is unavailable.

## Failure and escalation

Keep a claim provisional if a decisive link is missing or incompatible evidence remains unresolved; escalate the exact disputed proposition.

## Limitations

Evidence quantity is not evidence independence. Confidence must reflect study quality and relevance rather than citation count. Scientific conclusions remain provisional until human review.

## Test cases

Positive: a prediction and an experimental observation remain separately labeled and linked. Negative: two agents repeating the same paper do not become two independent experiments; opposing effect directions remain visible.

These are acceptance scenarios; actual execution status is recorded separately in the framework test reports.
