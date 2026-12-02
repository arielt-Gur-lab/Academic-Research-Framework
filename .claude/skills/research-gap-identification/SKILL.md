---
name: research-gap-identification
description: "Identify defensible research gaps from a mapped body of evidence rather than from unsupported claims of novelty."
license: MIT
metadata:
  version: "0.3.0"
  priority: "P2"
  provenance: "original-arf"
---

# research-gap-identification

## Required inputs

Research scope, completed search log, evidence map, competing findings, methodological constraints and practical research priorities.

## Method

1. Define the searched domain and coverage so absence claims have a bounded meaning.
2. Distinguish evidence absence, inconsistency, measurement limits, untested mechanisms, population gaps and translation/replication gaps.
3. Test each proposed gap against adjacent terminology, negative results and relevant alternative systems; link it to explicit sources.
4. Rank gaps by consequence, tractability, discriminatory value and resources, labeling novelty as provisional when coverage is incomplete.

## Expected outputs

Gap table with supporting evidence/search boundary, uncertainty, candidate question, value, feasibility and next verification search.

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

Prefer an HTML contribution for substantive results with multiple records, comparisons or evidence links. Apply `interactive-scientific-reporting` and combine related skills in one task report. Include research gaps and feasibility using evidence/decision table. Retain JSON gap ledger; CSV candidates; Markdown rationale. Show missing evidence as UNAVAILABLE/UNVERIFIED, preserve limitations and compare displayed IDs, values and coordinates against structured results before delivery.

## Verification and tools

Check the strongest novelty statement against current primary literature and record what was inaccessible. A missing search hit is not proof no work exists.

Consensus may generate candidate gaps or surface adjacent mechanisms; use `references/consensus-literature-discovery.md` from the ARF root when doing so. Challenge every candidate with alternative terminology, relevant subject databases and backward/forward citation searches. An empty ranked result set, sparse generated gap matrix or absent Meter cannot establish novelty. Bound statements to the searches actually executed and the studies actually screened.

Use actual available tools and retain execution records. For supported offline operations, inspect `python tools/arf.py --help` and the documented input schema from the ARF repository root. Do not substitute an imagined calculation or tool run.

## Failure and escalation

Escalate when a gap depends on incomplete or ambiguous terminology; narrow the claim instead of asserting universal absence.

## Limitations

Novelty and scientific importance differ. An unstudied question may be infeasible or uninformative. Scientific conclusions require human review.

## Test cases

Positive: conflicting well-described findings yield a specific replication/mechanism gap. Negative: no hit from one query cannot justify 'this has never been studied'.

These scenarios define acceptance behavior; consult executed test reports for validation status.
