# Coordinated research workflows

Workflows are optional. ARF is first a skill library: for a focused task, discover and apply the
relevant skill directly. A workflow is useful when distinct stages have real dependencies or need
independent review. Do not initialize a ledger merely to demonstrate that a skill was consulted.

## Machine data and human presentation

The [content audience policy](../references/content-audiences.md) defines two distinct purposes. Use contracted data for automation and handoffs; use readable narrative or interactive reports for people. Create separate source-linked artifacts when both are needed. New workflow runs validate declared output contracts; old ledger snapshots retain their original semantics. A report JSON companion is a presentation bundle, not a replacement for the domain data contract.

These eight JSON definitions specify artifact handoffs between the canonical portable roles in `agents/portable-definitions`. The `agent` values use native role identifiers with underscores. They are execution plans, not claims that every specialized tool is installed or every workflow has passed an end-to-end scientific evaluation.

## Inputs and execution

Before a run, identify the requested workflow, assign a run ID, record the framework version, and inventory each artifact required by a stage. A required artifact that no earlier stage produces is an initial user/project input. The planner should list those inputs explicitly. Artifact keys name logical records, not hidden local files. An unavailable artifact must be recorded as unavailable; do not fill it with invented evidence.

Each stage declares `id`, `agent`, `skills`, `requires`, `produces` and `independent_review`. Run stages in order unless a documented parallel execution has independent inputs and measurable benefit. Give the agent only the required artifacts and the relevant skill instructions. Record actual agent identity, model/runtime if available, input hashes, start/end status, outputs and limitations. Store artifacts in a dedicated run directory, preserving original inputs.

Check the installed host's actual delegation interface. In Codex, use the corresponding custom agent if discovered; otherwise use an actual host subagent with the portable role and disclose the fallback. In ChatGPT without native delegation, perform an explicitly labeled single-model role pass. Never label that pass an independent agent execution. A JSON plan or role TOML is not execution evidence.

A stage with `independent_review: true` must inspect original evidence before reading another reviewer's interpretation whenever practical. The literature critique therefore does not receive the evidence validator's conclusions. The design and manuscript reviewers receive the design/manuscript they must review but do not receive the preceding reviewer's endorsement. Reproducibility and discrepancy reviewers necessarily receive the computational artifacts they audit; that is independent review of results, not blinded reproduction.

## Gates and failures

Check each produced artifact against the role's acceptance criteria and the applicable skill before starting dependent interpretation. Stop the affected branch for unresolved reference identity, coordinate mapping, reading frame, data integrity or essential provenance. Report a blocker with evidence and an explicit next step. A partial workflow can produce a limitations report, but must not silently be marked complete.

The primer workflow requires either an approved local database snapshot or explicit permission for remote sequence submission. A specificity-search plan does not authorize an upload. A local database name without release and scope does not establish database coverage. Mark specificity computation NOT TESTED when unavailable; continue only with an explicitly limited assay assessment.

The sequence workflow selects FASTA or AB1 quality control according to the actual input format. A called sequence alone does not provide chromatogram evidence. Variant analysis requires valid reference and CDS context before an amino-acid interpretation.

The study-replication workflow inspects source code, hooks, network calls and dependencies before execution. `execution_authorization` records the already-authorized, bounded run; it is not a request to bypass host permissions. Reproduction status is distinct from a judgment that the study's scientific conclusion is correct.

All eight workflows set `human_review_required: true`. Draft outputs may be computationally complete while final scientific conclusions remain pending human review.

## Run record

Retain a machine-readable or tabular record with: run ID; workflow ID; framework version/commit; input artifact identifiers and hashes; each stage's actual execution identity; commands/tool and database versions; parameters; output artifacts; acceptance findings; contradictions; final human-review status.

Use PASS, FAIL, PARTIAL and NOT TESTED for executed validation results. Keep execution failures separate from scientific findings. A failed DOI lookup is not evidence of fabrication. A majority of agent opinions is not evidence of truth.

## Workflow inventory

| Workflow file | Initial purpose | Final artifacts |
|---|---|---|
| `literature-evidence-summary.json` | Search and assess a research question | Scientific summary; unresolved claims |
| `sequence-reference-variants.json` | Analyze sequence evidence against a validated reference | Interpretation; limitations; reproducibility report |
| `primer-specificity-assessment.json` | Assess primer predictions and assay context | Assay limitations; experimental validation plan |
| `hypothesis-design-review.json` | Challenge an experimental hypothesis and design | Reviewed design; decision log |
| `manuscript-verification-revision.json` | Draft, verify, review and revise a manuscript | Revised manuscript; response; remaining issues |
| `research-status-action-plan.json` | Reconcile project status with objectives | Prioritized actions; dependencies; success criteria |
| `published-study-replication.json` | Attempt a bounded computational replication | Reproducibility report; limitations; follow-up plan |

For small tasks, use an individual skill rather than forcing a full workflow. Parallel execution is optional and should only be used when independent work justifies the coordination cost.

## Biotechnology product development

`biotechnology-product-development.json` starts with the intended user, biological function and requirements. It compares mechanisms and budgets before prototype planning. Its specialist routing map is conditional and does not automatically run every assay, sequence or fluidic skill. Preserve unresolved specialist questions as gates. The SNP scenario in `references/instrument-free-genotyping.md` is optional illustration only; no target, instrument constraint, cost ceiling or readout is inherited from it.

For biotechnology product requirements and literature-discovery examples, see the
[dedicated usage guide](../documentation/biotechnology-and-literature-discovery.md).
