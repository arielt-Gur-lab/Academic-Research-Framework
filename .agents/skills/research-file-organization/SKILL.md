---
name: research-file-organization
description: "Organize research files with explicit inventories, provenance and reversible mappings while protecting original data."
license: MIT
metadata:
  version: "0.3.0"
  priority: "P3"
  provenance: "original-arf"
---

# research-file-organization

## Required inputs

Authorized directory scope, current inventory, project/sample identifiers, desired organization, retention constraints and duplicate policy.

## Method

1. Inventory names, types, sizes and hashes as needed without reading unrelated private content.
2. Design a simple raw/derived/reference/report structure and a mapping from existing paths to proposed locations.
3. Detect name/ID collisions and distinguish byte-identical files from similar names; preserve metadata/provenance and original sample IDs.
4. Perform only authorized reversible changes, record old/new paths and verify hashes afterward. Prefer a proposed manifest when moving originals is unnecessary.

## Expected outputs

File inventory, organization plan or authorized reorganized files, path mapping and integrity verification.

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

Keep Inventory and reversible path plan in the requested native format. Preserve CSV/Excel inventory; JSON hashes/path mapping; Markdown plan. Contribute evidence or issue tables to an integrated research report only when useful; do not create a standalone HTML report for this skill by default.

## Verification and tools

Resolve every source/destination within the intended scope before moving. Confirm hashes and counts after changes and retain rollback information.

For supported local calculations, inspect `python tools/arf.py --help` and use documented schemas from the repository root. Record actual actions and tool results; unavailable execution remains unverified.

## Failure and escalation

Stop on collisions, ambiguous ownership, unknown retention requirements or a move crossing the authorized boundary. No silent deletion or overwrite.

## Limitations

Same filename does not mean same content; same content can still carry distinct provenance. Keep raw research data private and unchanged unless the user explicitly authorizes the relevant action.

## Test cases

Positive: derived outputs are organized separately with original raw hashes unchanged. Negative: two different `sample001.fasta` files are not overwritten or deduplicated by name.

These are acceptance scenarios, not self-reported passes. Actual execution status belongs in test reports.
