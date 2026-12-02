---
name: research-proposal-development
description: "Develop an evidence-based research proposal with testable aims, feasible design, risks and measurable milestones."
license: MIT
metadata:
  version: "0.2.0"
  priority: "P2"
  provenance: "original-arf"
---

# research-proposal-development

## Required inputs

Research question, funder/format constraints, available evidence, resources/timeline, preliminary results if any and evaluation criteria.

## Method

1. Define significance and a bounded evidence-supported gap; avoid declaring novelty from incomplete searches.
2. Construct aims with hypotheses, outcomes, controls, replication and analysis plans that match available resources.
3. Identify dependencies, failure modes and alternative strategies, distinguishing actual preliminary data from proposed or illustrative outcomes.
4. Create a realistic milestone plan and explain what each result would establish or leave unresolved.

## Expected outputs

Proposal draft, aims/design matrix, evidence ledger, feasibility/risk plan and milestone criteria.

## Reporting contract

Keep Proposal, aims and feasibility plan in the requested native format. Preserve DOCX or Markdown proposal; JSON evidence; CSV milestone criteria. Contribute evidence or issue tables to an integrated research report only when useful; do not create a standalone HTML report for this skill by default.

## Verification and tools

Review literature claims and methodological feasibility independently where possible; check that each aim has a measurable outcome and interpretation plan.

Use actual available tools and retain execution records. For supported offline operations, inspect `python tools/arf.py --help` and the documented input schema from the ARF repository root. Do not substitute an imagined calculation or tool run.

## Failure and escalation

Flag unsupported preliminary claims, impossible resource assumptions or aims dependent on an unvalidated prerequisite.

## Limitations

A compelling rationale is not a feasibility demonstration. Do not invent budget quotes, approvals, collaborators or results. Scientific conclusions require human review.

## Test cases

Positive: a risky prerequisite has a stated milestone and alternative path. Negative: nonexistent preliminary data must not be manufactured to strengthen the application.

These scenarios define acceptance behavior; consult executed test reports for validation status.
