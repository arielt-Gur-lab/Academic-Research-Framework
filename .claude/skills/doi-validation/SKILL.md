---
name: doi-validation
description: "Validate supplied DOIs and publication metadata when checking a bibliography or source identity; does not establish scientific claim support."
license: MIT
metadata:
  version: "0.3.0"
  priority: "P0"
  provenance: "original-arf"
---

# doi-validation

## Required inputs

Supplied DOI, expected title/authors/year, source citation, and permission for public metadata retrieval; otherwise a saved registry response with provenance.

## Method

1. Normalize only a recognized DOI resolver prefix and surrounding whitespace; preserve the original string. Check syntax separately from registration.
2. Retrieve the exact DOI record from an authoritative registration agency or inspect an authenticated saved response. Record endpoint, time, status and response identity. Crossref is not the registry for every DOI.
3. Compare DOI, title, authors and publication dates; distinguish online and print dates and document substantive mismatches. Never repair a DOI by silently substituting a similar paper.
4. Classify syntax-invalid, metadata-mismatch, verified-metadata, unresolved or inaccessible. Do not label network errors or a Crossref-only 404 as fabricated.

## Expected outputs

DOI audit table with supplied and normalized identifier, metadata comparisons, source provenance, status, reasons and unresolved checks.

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

Prefer an HTML contribution for substantive results with multiple records, comparisons or evidence links. Apply `interactive-scientific-reporting` and combine related skills in one task report. Include doi metadata and unresolved checks using reference table. Retain JSON lookup evidence; CSV DOI audit. Show missing evidence as UNAVAILABLE/UNVERIFIED, preserve limitations and compare displayed IDs, values and coordinates against structured results before delivery.

## Verification and tools

Use the repository's `doi` operation for supported offline normalization/metadata comparisons. Registry fixtures test logic only; they do not demonstrate a live lookup. Verify any replacement candidate independently.

A DOI returned by Consensus is a candidate identifier. Retain its discovery provenance, then check it against the registration record and original publication as above; a Consensus paper card or generated bibliography is not authoritative DOI validation.

For a supported offline check, run `python tools/arf.py analyze OP input.json --output fresh.json` from the ARF repository root, replacing OP with the operation named below and using its documented input schema. Inspect CLI help and existing fixtures; do not guess fields. In a host without these tools, disclose that execution is unavailable.

## Failure and escalation

Stop a claim depending on an unresolved source identity. Request the actual source when metadata cannot disambiguate it.

## Limitations

Metadata verification does not establish source quality, retraction status or claim support. Never infer a supporting quotation from a DOI record. Scientific conclusions remain provisional until human review.

## Test cases

Positive: a saved, clearly labeled fixture whose DOI/title match returns a metadata match. Negative: a different title attached to the same DOI is flagged; a timeout stays unresolved rather than fabricated.

These are acceptance scenarios; actual execution status is recorded separately in the framework test reports.
