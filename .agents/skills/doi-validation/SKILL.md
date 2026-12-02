---
name: doi-validation
description: "Validate supplied DOIs and publication metadata when checking a bibliography or source identity; does not establish scientific claim support."
license: MIT
metadata:
  version: "0.1.0"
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

## Verification and tools

Use the repository's `doi` operation for supported offline normalization/metadata comparisons. Registry fixtures test logic only; they do not demonstrate a live lookup. Verify any replacement candidate independently.

For a supported offline check, run `python tools/arf.py analyze OP input.json --output fresh.json` from the ARF repository root, replacing OP with the operation named below and using its documented input schema. Inspect CLI help and existing fixtures; do not guess fields. In a host without these tools, disclose that execution is unavailable.

## Failure and escalation

Stop a claim depending on an unresolved source identity. Request the actual source when metadata cannot disambiguate it.

## Limitations

Metadata verification does not establish source quality, retraction status or claim support. Never infer a supporting quotation from a DOI record. Scientific conclusions remain provisional until human review.

## Test cases

Positive: a saved, clearly labeled fixture whose DOI/title match returns a metadata match. Negative: a different title attached to the same DOI is flagged; a timeout stays unresolved rather than fabricated.

These are acceptance scenarios; actual execution status is recorded separately in the framework test reports.
