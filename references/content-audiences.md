# Content audiences and contracts

Choose the consumer before choosing a format. Machine content is for deterministic
processing, tool calls, state, agent handoffs and reuse. Human content is for understanding,
review, writing and decisions. Markdown instructions for an agent are instructions, not
a structured data API. JSON containing paragraphs is not automatically a useful data model.

## Routing

| Consumer | Required content | Delivery |
| --- | --- | --- |
| Tool, workflow or next agent | Typed fields, exact IDs, evidence status, provenance, limitations | Contracted JSON or a domain-native format |
| Researcher | Answer, significance, evidence, uncertainty and next decision in the requested language | Chat/Markdown; HTML for useful interaction; requested editable/document format |
| Both | Canonical data plus a separately identified presentation derived from it | Separate artifacts with source paths and hashes |

Do not generate two deliverables for every small answer. Pure teaching, editing and prose
requests can remain human-only. A machine-only stage does not need HTML or a polished report.
When a person requests raw JSON or a dataset, deliver that requested artifact. Respect the
receiving tool's existing schema instead of wrapping its input in this handoff format.

## Machine content

Keep stable field names and enums in English; preserve original IDs as strings, including
leading zeros. Use numbers and booleans as types, units and coordinate systems as explicit
fields, and null for unknown values with the reason/status separately recorded. Preserve
source language in quotations and free text. Never translate keys or round stored values
for presentation. Do not put Markdown fences or commentary around a parser-bound payload.

For new contracted workflow outputs, `arf-handoff-data/1` contains `schema`, `audience`
(`machine`), `artifact_id` (the exact produces key), `status`, `human_review` (`pending`),
nonempty `data` and `provenance` objects, and `limitations`/`contradictions` string arrays.
Status is PASS, FAIL, PARTIAL, NOT TESTED, UNAVAILABLE or UNVERIFIED and describes evidence,
not stage execution. A completed review may legitimately contain FAIL findings.
Put domain-specific records in `data`; retain complete existing analysis envelopes there
or reference native artifacts by path and hash. Do not flatten scientific records into
one summary paragraph. `templates/machine-handoff.json` is a synthetic structural example.
`templates/machine-handoff.schema.json` is the machine-readable interchange schema;
the workflow additionally checks artifact identity against the stage's declared output key.
To render a retained analysis, pass the original analysis file to `tools/report.py`;
do not pass the outer handoff envelope as though it were a report section.

The runtime checks envelope types, identity and finite JSON values. It does not validate
every domain field or prove the truth of supplied provenance. Use the skill's scientific
validator for sequences, citations, coordinates and other domain-specific semantics.

## Human content

Lead with the result or decision, explain its meaning, and make material limits visible.
Use accessible prose and labeled tables; keep technical logs and raw JSON in linked
artifacts or appendices. Show enough methods for review without exposing internal role
instructions or workflow plumbing as the main answer. A readable report must preserve
negative findings, uncertainty, evidence status and pending human review.

Presentations derive from canonical evidence. Record the artifact IDs and hashes used;
regenerate a presentation after source changes. Never scrape a rendered report to restore
canonical results when source records exist. A manuscript or original narrative input can
itself be primary evidence: review it directly and store review findings separately.

## Workflow enforcement and migration

New repository workflows declare `content_contract: arf-content-contract/1` and an
`output_contracts` entry for every produced artifact. Machine JSON is validated on submission;
native outputs retain their scientific formats and require the appropriate domain checks.
Human workflow outputs use Markdown, with optional HTML/DOCX/PDF presentation companions.
Receipts declare `presentation_sources` for each human output, listing required input IDs
or same-stage machine output IDs. The ledger resolves and records their hashes. This is
traceability, not proof that every sentence agrees with the sources; inspect that separately.

Existing ledger snapshots without this contract retain their previous semantics. Do not
rewrite old evidence, infer missing metadata, or retroactively call old outputs validated.
New runs use the updated workflow definitions. `templates/handoff.json` is an execution
receipt; `templates/machine-handoff.json` is a scientific data artifact, not a receipt.
Existing `arf.analyze` and `arf-report-section/1` schemas remain unchanged. Report companion
JSON is a presentation bundle; its retained analyses can be reused through their own schemas.
