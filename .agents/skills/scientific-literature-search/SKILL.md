---
name: scientific-literature-search
description: "Search scientific literature for a defined research question and create an auditable search record; use the systematic-review skill for exhaustive review protocols."
license: MIT
metadata:
  version: "0.1.0"
  priority: "P0"
  provenance: "original-arf"
---

# scientific-literature-search

## Required inputs

Research question, organism/population, concepts, date/language constraints, intended scope and permitted public search terms.

## Method

1. Translate the question into concept groups with synonyms, controlled vocabulary where supported, and explicit inclusion/exclusion criteria.
2. Choose relevant primary databases; record exact syntax, filters, database, date, retrieval method and returned counts. Search terms can disclose unpublished ideas, so respect authorized scope.
3. Screen titles/abstracts, deduplicate by DOI and source identifiers while preserving provenance, and obtain primary text where possible.
4. Seek opposing results and alternative terminology. Report incomplete coverage, inaccessible papers and any query/page truncation; do not imply exhaustiveness from a first page.

## Expected outputs

Search log, deduplicated candidate bibliography, screening decisions, accessible-source summary and gaps requiring further search.

## Verification and tools

Verify selected citations against original metadata. Europe PMC/NCBI/Crossref clients, where available, require explicit network use; retain full queries and retrieval limits.

## Failure and escalation

Pause synthesis when a key source is inaccessible or the question is too broad to define useful inclusion criteria. Continue only independent retrieval that is already authorized.

## Limitations

Search ranking, citation counts and language-model memory are not study-quality measures. Database coverage is uneven across plant pathology and biotechnology. Scientific conclusions remain provisional until human review.

## Test cases

Positive: two concept groups produce a saved query and a bounded screened set. Negative: a search returning only one page cannot be described as all studies; a plausible paper absent from records is not added.

These are acceptance scenarios; actual execution status is recorded separately in the framework test reports.
