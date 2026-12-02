# Consensus literature discovery

Official documentation reviewed 2026-12-02. This is an ARF workflow guide, not evidence that an account is connected or a search has run. Essential evidence rules also appear in the calling skills so they remain usable without this file.

## Access and routing

Use Consensus for discovering papers, exploring terminology and comparing candidate findings. Its official service supports an MCP connector and an API; the published MCP endpoint is `https://mcp.consensus.app/mcp`. Inspect the tools actually exposed by the current host and their schemas before calling them. ARF does not bundle a Consensus client, credentials or account connection. Do not invent a tool name from documentation or modify global configuration as a side effect of searching. [Official MCP documentation](https://docs.consensus.app/consensus-mcp), [official API overview](https://help.consensus.app/en/articles/16516328-the-consensus-api)

Prefer an already available connector. If none is available, use an authorized browser at [Consensus search](https://consensus.app/search/) or inspect results supplied by the user. If login, entitlement, quotas or browser access prevent retrieval, record the attempt and limitation. Continue relevant authorized database searches; distinguish these from an unexecuted Consensus query. Reading this guide or the official documentation is not a live integration test. Do not enable paid overages, create accounts or upload unpublished work merely to fill a search gap.

## Choose a search

Translate the question into concepts and synonyms. Use a focused natural-language question, keywords, a known title or DOI; preserve the exact syntax submitted. Broaden with related mechanisms and search for contrary findings. Supported website modes include Paper search, Pro and Deep; search scope and modes may differ by surface and account. Record what was actually selected rather than assuming the website and connector expose identical features. [Search practices](https://help.consensus.app/en/articles/9922660-how-to-search-best-practices)

When available, apply relevant date, field, study-design or access filters and log both requested and applied filters. Avoid imposing clinical-trial filters on engineering or bench research. Citation counts and journal rank are not replacements for methodological assessment; open-access filtering can exclude relevant evidence. Recheck filters that an agent applied automatically. [Official filter definitions](https://help.consensus.app/en/articles/9922799-advanced-search-filters)

Prefer bounded paper search when the deliverable is a candidate bibliography. Official MCP documentation also describes open-access full-text retrieval and asynchronous research Threads; availability and usage depend on account/tool access. Use those capabilities only when present and appropriate to the requested scope. A remote research Thread is a separate service operation, not a Codex chat or an independent scientific reviewer. If a requested run is started, retain its identifier/status and follow it through completion or failure within the tool's polling guidance. Do not present a running job as a finished search. [MCP search and Threads](https://docs.consensus.app/mcp-tools/quickstart)

## Preserve provenance and verify evidence

For each executed query preserve: source; UTC timestamp; exact query; translated query if any; surface/tool and mode; corpus; requested/applied filters; result URL or run ID; status; number retrieved; service-reported total if available; pagination/limit/truncation; and export or response location. Do not invent a total when only a ranked subset is visible. For an inaccessible attempt record NOT RUN or FAILED with its reason.

For each candidate preserve: title; supplied authors/year/DOI; Consensus URL or identifier; original publication URL; retrieval provenance; duplicate/study identity; screening decision and reason; metadata-verification status; primary-text access level; and decisive figure/table/passage locator where inspected. Missing fields stay unknown. Deduplicate across databases without losing the source-specific retrieval record.

Use original metadata to establish identity and the original paper to assess claim support. Generated summaries, labels, gap suggestions and grounding excerpts are discovery aids. Check quotations against the accessible source and retain only short, permitted excerpts. An inaccessible method or supplement remains unverified. Read opposing studies and preserve population, assay, sample preparation, experimental controls and outcome differences. Apply `doi-validation`, `citation-verification`, `critical-paper-reading` and `claim-evidence-mapping` as relevant.

The Consensus Meter summarizes a query-dependent subset of papers; its documentation acknowledges incomplete coverage, possible classification errors and loss of question-specific nuance. Do not interpret a percentage as the proportion of all science, a probability that a claim is true, a pooled effect size or evidence of product readiness. [Meter methodology and limitations](https://help.consensus.app/en/articles/10069920-the-consensus-meter)

For systematic work, prespecify Consensus as supplementary discovery, retain its records in the review's screening flow, and document ranking and reconstruction limitations. Use subject databases and citation chasing appropriate to the question. No result, generated gap or Deep label establishes exhaustive coverage or absence of prior work.

## Example queries for a product feasibility search

These are proposed queries, not executed results:

- `Human SNP discrimination in unamplified genomic DNA using gold nanoparticle probes`
- `Allele-specific lateral flow genotyping from buccal swabs or saliva: target concentration and sample preparation`
- `Instrument-free nucleic acid testing with self-heating cartridges and visual readout`
- `Limitations of amplification-free detection of single-copy human genomic loci`

Search components separately before asking whether one prototype meets all product requirements. A sensor demonstrated with purified or synthetic DNA does not by itself establish a saliva-to-genotype home test. Preserve measurement conditions and separate demonstrated results from design targets.
