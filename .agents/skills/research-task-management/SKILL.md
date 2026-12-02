---
name: research-task-management
description: "Convert a research objective or status update into trackable tasks with scientific acceptance criteria and dependencies."
license: MIT
metadata:
  version: "0.3.0"
  priority: "P3"
  provenance: "original-arf"
---

# research-task-management

## Required inputs

Research objective, existing task list, evidence/status artifacts, priorities, resources, deadlines and destination constraints.

## Method

1. Use a short action list for focused tasks; do not introduce a workflow, tracker, delegation or separate report unless dependencies or the requested destination require it. Break work into concrete actions tied to questions, artifacts or decisions rather than vague activity labels.
2. Define completion evidence, dependencies, owner when known and realistic priority; distinguish experiments from administrative tasks.
3. Update status from actual evidence, retaining blocked/failed outcomes and reasons. Avoid treating an agent's promise as completion.
4. Present the next feasible actions and decisions; write to an external tracker only when the user's request authorizes that destination/action.

## Expected outputs

Task plan or authorized tracker update with dependencies, status evidence, acceptance criteria and next actions.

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

Keep Task plan and authorized tracker update in the requested native format. Preserve Markdown plan or native tracker; JSON status evidence. Contribute evidence or issue tables to an integrated research report only when useful; do not create a standalone HTML report for this skill by default.

## Verification and tools

Reconcile task states with artifacts and check that blocked prerequisites prevent dependent completion claims.

For supported local calculations, inspect `python tools/arf.py --help` and use documented schemas from the repository root. Record actual actions and tool results; unavailable execution remains unverified.

## Failure and escalation

Escalate missing ownership or resource decisions only when they affect execution; do not invent deadlines or commitments.

## Limitations

Task completion does not equal scientific validation. No message to collaborators is authorized merely by creating a plan. Keep raw research data private and unchanged unless the user explicitly authorizes the relevant action.

## Test cases

Positive: a task to validate references is complete only with an audit artifact and resolved criteria. Negative: generating a script alone does not complete its analysis or validation task.

These are acceptance scenarios, not self-reported passes. Actual execution status belongs in test reports.
