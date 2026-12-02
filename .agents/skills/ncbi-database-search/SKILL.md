---
name: ncbi-database-search
description: "Find and retrieve relevant public NCBI records for an explicitly defined organism, gene or accession question."
license: MIT
metadata:
  version: "0.3.0"
  priority: "P1"
  provenance: "original-arf"
---

# ncbi-database-search

## Required inputs

Question, target database, organism/taxid when known, locus/identifier, search constraints and authorization to disclose the query.

## Method

1. Select the relevant Entrez database and distinguish broad discovery from exact accession retrieval. Record the literal query and filters.
2. Use current official NCBI access guidance and a bounded client; preserve tool/contact settings without discovering private credentials. Do not substitute remote BLAST for record search.
3. Inspect returned metadata for organism, molecule, locus, record version and annotation. Follow primary accession links rather than relying on search snippets.
4. Save a provenance-rich candidate list and state result limits, ambiguity and incompleteness.

## Expected outputs

Search log, candidate records with accession.version and selection rationale, retrieved artifacts and unresolved record-identity questions.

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

Prefer an HTML contribution for substantive results with multiple records, comparisons or evidence links. Apply `interactive-scientific-reporting` and combine related skills in one task report. Include candidate records and selection rationale using searchable reference table. Retain JSON query log and candidate records; native GenBank/FASTA. Show missing evidence as UNAVAILABLE/UNVERIFIED, preserve limitations and compare displayed IDs, values and coordinates against structured results before delivery.

## Verification and tools

Use the framework's documented opt-in NCBI retrieval interface if present; consult CLI help. Match requested and returned identifiers, and hash saved source records.

When invoking a supported local operation, run `python tools/arf.py analyze OP input.json --output fresh.json` from the ARF root using the documented schema. Inspect help/fixtures before constructing input. Preserve raw inputs and write derived data separately. If execution is unavailable, report that limitation.

## Failure and escalation

Stop reference selection on conflicting species/locus metadata or missing versions; disclose service failures without inventing results.

## Limitations

Database annotation can be incomplete or erroneous. Public search terms may disclose private hypotheses. Retrieval does not establish reference suitability. Human review is required before treating conclusions as final.

## Test cases

Positive: an exact public accession request preserves its returned version and metadata. Negative: same gene names from different organisms are not silently treated as equivalent references.

These acceptance scenarios are not execution claims; actual results belong in framework test reports.
