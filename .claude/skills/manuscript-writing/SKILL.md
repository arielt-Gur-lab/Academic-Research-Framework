---
name: manuscript-writing
description: "Draft scientific manuscript sections from verified evidence and actual research outputs without inventing methods or results."
license: MIT
metadata:
  version: "0.3.0"
  priority: "P2"
  provenance: "original-arf"
---

# manuscript-writing

## Required inputs

Target journal/audience, article type, study question, validated methods/results, evidence ledger, author constraints and unresolved items.

## Method

1. Build a claim-to-evidence outline and distinguish completed work from planned or hypothesized work.
2. Draft methods from actual records and results from actual analyses; retain sample sizes, units, uncertainty and negative findings.
3. Frame discussion around what the evidence supports, alternatives, limitations and the appropriate scope of novelty.
4. Attach verified citations/DOIs and short accessible supporting quotations in the evidence ledger; mark missing facts as unresolved instead of fabricating text.

## Expected outputs

Coherent manuscript draft, reference/claim ledger, unresolved-data questions and a revision checklist.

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

Keep Manuscript and revision checklist in the requested native format. Preserve DOCX or Markdown manuscript; JSON claim ledger; bibliography native format. Contribute evidence or issue tables to an integrated research report only when useful; do not create a standalone HTML report for this skill by default.

## Verification and tools

Check every numeric and factual statement against original artifacts. Perform citation verification and independent scientific review where feasible before finalization.

Use actual available tools and retain execution records. For supported offline operations, inspect `python tools/arf.py --help` and the documented input schema from the ARF repository root. Do not substitute an imagined calculation or tool run.

## Failure and escalation

Leave a section provisional if essential methods/results or source support are unavailable. Do not invent grant numbers, ethics approvals, authorship or acknowledgments.

## Limitations

Polished prose is not scientific validation. Human authors remain responsible for interpretation, journal requirements and final approval. Scientific conclusions require human review.

## Test cases

Positive: a supplied null result is accurately included with its uncertainty. Negative: missing biological replicate counts are flagged rather than filled with a plausible number.

These scenarios define acceptance behavior; consult executed test reports for validation status.
