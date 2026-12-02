---
name: scientific-literature-search
description: "Search scientific literature through relevant databases and Consensus when available, preserving an auditable search record; use the systematic-review skill for exhaustive review protocols."
license: MIT
metadata:
  version: "0.3.0"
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

## Consensus discovery

For topic exploration, related papers, competing findings or a requested Consensus search, read `references/consensus-literature-discovery.md` from the ARF root (or its embedded portable copy). Discover an available Consensus connector first; otherwise use the website through an authorized browser, or work from user-supplied results. If access is unavailable, record NOT RUN and continue other authorized searches; a general web search is not a Consensus search.

Start with a focused question or concept query and vary mechanism, outcome and alternative terminology. Record the actual mode, corpus, exact query, requested and applied filters, date, result URL/identifiers, retrieved count and any truncation. Keep ranked candidates and AI summaries separate. Verify chosen papers through original metadata and accessible primary text before using them as evidence. Consensus complements subject databases; its ranking, summaries and Meter do not establish exhaustive coverage or claim validity.

## Expected outputs

Search log, deduplicated candidate bibliography, screening decisions, accessible-source summary and gaps requiring further search.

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

Prefer an HTML contribution for substantive results with multiple records, comparisons or evidence links. Apply `interactive-scientific-reporting` and combine related skills in one task report. Include search and screening evidence using searchable bibliography; screening table. Retain JSON query/retrieval log; CSV screening; RIS/BibTeX bibliography. Show missing evidence as UNAVAILABLE/UNVERIFIED, preserve limitations and compare displayed IDs, values and coordinates against structured results before delivery.

## Verification and tools

Verify selected citations against original metadata. Europe PMC/NCBI/Crossref clients, where available, require explicit network use; retain full queries and retrieval limits.

## Failure and escalation

Pause synthesis when a key source is inaccessible or the question is too broad to define useful inclusion criteria. Continue only independent retrieval that is already authorized.

## Limitations

Search ranking, citation counts and language-model memory are not study-quality measures. Database coverage is uneven across plant pathology and biotechnology. Scientific conclusions remain provisional until human review.

## Test cases

Positive: two concept groups produce a saved query and a bounded screened set. Negative: a search returning only one page cannot be described as all studies; a plausible paper absent from records is not added.

Consensus scenario: a returned paper is retained with its discovery URL, independently checked DOI and actual access level; an inaccessible connector yields a NOT RUN entry rather than fabricated results.

These are acceptance scenarios; actual execution status is recorded separately in the framework test reports.
