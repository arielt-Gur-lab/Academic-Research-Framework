# Scientific service access

Reviewed 2026-12-02. This document records official access guidance and ARF's integration boundary. It is not a live-service availability guarantee. API execution results belong in release/test reports; reading API documentation is not an integration test.

## Integration boundary

The v1 implementation scope is bounded, explicitly enabled GET retrieval for Crossref DOI metadata, Europe PMC literature search and NCBI public accession records. The offline core and fixtures require no internet access. BLAST submissions, EMBL-EBI analysis jobs, UniProt queries, REBASE retrieval and FRAC browsing are external/manual procedures unless separately added and tested. No service is granted access to local files merely because a skill mentions it.

Only send public identifiers or search text the researcher has authorized for the destination. GET parameters can reveal unpublished hypotheses, sample identifiers, sequences and contact details. Do not include those unintentionally. Prefer existing public identifiers to sequence submissions. An email parameter is an intentional disclosure, not a value to discover automatically from private settings. API keys, if ever introduced, must stay outside version control and provenance URLs.

## Service matrix

| Service | ARF scope | Scientific boundary |
| --- | --- | --- |
| Crossref | Opt-in metadata lookup | A registered DOI and matching metadata do not prove a claim |
| Europe PMC | Opt-in literature search | Search recall and accessible evidence differ; snippets are insufficient for detailed claims |
| Consensus | Available host connector or authorized website/manual discovery; no bundled ARF client | AI summaries and Meter classifications require original-paper verification; ranked coverage is not exhaustive |
| NCBI E-utilities | Opt-in public accession retrieval | Syntax, retrieval, exact version and biological suitability are separate checks |
| NCBI BLAST / Primer-BLAST | External tool or authorized manual workflow | Query submission transfers sequence data; no automatic upload |
| UniProt | External/manual reference source | Distinguish reviewed annotation, inferred annotation and experimental evidence |
| EMBL-EBI Job Dispatcher | External/manual analysis service | Remote jobs transfer inputs; local engines preferred for restricted data |
| REBASE | External/manual reference source | Restriction recognition, cleavage, methylation sensitivity and experimental activity differ |
| FRAC | External/manual primary organizational source | Mode-of-action group and resistance guidance are not proof of a sample's phenotype |

## Crossref

Use the documented HTTPS API at `https://api.crossref.org/` for DOI metadata. Public access needs no signup; polite access provides a contact email via `mailto` or the documented agent header. Metadata Plus is a separate paid service and is not required by ARF. Current public limits are five DOI lookups/second or one query/second, with concurrency one. Polite limits differ. Inspect rate/concurrency headers and handle HTTP 429 rather than assuming those values are permanent. [Official access and authentication](https://www.crossref.org/documentation/retrieve-metadata/rest-api/access-and-authentication/)

Bibliographic records are deposited metadata. Some abstracts have copyright restrictions, and records can be incomplete. Verify titles, authors, dates and DOI identity before attaching a source to a claim. A Crossref 404 is not sufficient to call a DOI fabricated: other registration agencies and unresolved access conditions require separate consideration. [Official REST API](https://www.crossref.org/documentation/retrieve-metadata/rest-api/)

ARF design rule: sequential requests, conservative pacing, bounded response sizes/timeouts, explicit failures and retained provenance. Do not retry indefinitely. Review the implemented client and test report for the exact limits actually enforced.

## Consensus

Official documentation checked 2026-12-02 describes website search, an MCP connector and a self-service API. The published MCP endpoint is `https://mcp.consensus.app/mcp`. Search, full-text retrieval and asynchronous research capabilities depend on the exposed tools and account access; inspect their live schemas rather than guessing operations. [Official MCP documentation](https://docs.consensus.app/consensus-mcp), [API overview](https://help.consensus.app/en/articles/16516328-the-consensus-api)

ARF integrates the research workflow in its literature skills and roles; it does not include a Consensus HTTP client, configure credentials or establish a connection. No Consensus tool was exposed in the maintenance session that added this guidance, and no live Consensus research query was executed. Use an available host connector, an authorized browser, or supplied results. Account configuration and paid usage remain separate actions. Do not send private papers or hypotheses without authorization. Feature availability, quotas and pricing should be checked when needed, not inferred from this snapshot.

Read [the Consensus workflow guide](../references/consensus-literature-discovery.md) for query logging, fallback behavior and primary-evidence verification. Preserve discovery provenance separately from metadata and claim-support checks. Website modes and filters are useful for discovery, while the Meter's query-dependent subset can be incomplete or misclassified; it is not a systematic review or meta-analysis. [Search guidance](https://help.consensus.app/en/articles/9922660-how-to-search-best-practices), [Meter limitations](https://help.consensus.app/en/articles/10069920-the-consensus-meter)

## NCBI / PubMed / E-utilities

The documented base is `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/`. `ESearch`, `ESummary` and `EFetch` serve different discovery/metadata/record functions; use the appropriate database and return type. Public nucleotide/protein accessions can be retrieved through sequence-database EFetch. Preserve the returned accession.version and source record, and compare it with the requested identifier. PubMed references can be searched through the literature workflow; the accession client is not a comprehensive Entrez client. [E-utilities parameter reference](https://www.ncbi.nlm.nih.gov/books/NBK25499/?report=printable)

Without a key, NCBI allows up to three requests/second per IP; a key normally permits up to ten. Multiple programs sharing an IP count toward the same limit. Supply legitimate `tool` and contact `email` values as directed, and use batching for substantial retrieval. Large jobs should follow NCBI's off-peak guidance. Key issuance or registration is outside ARF setup. NCBI distinguishes registered tool/contact information from simply adding query parameters. [Official usage and API key guidance](https://eutilities.github.io/site/API_Key/usageandkey/)

The service's copyright/disclaimer notice applies; PubMed abstracts can carry third-party rights. ARF does not acquire redistribution rights by downloading a record. [NCBI disclaimer](https://www.ncbi.nlm.nih.gov/About/disclaimer.html)

The retrieval client must report an empty/error response, invalid version or wrong returned accession instead of treating a successful HTTP status as successful reference validation. Missing species context, CDS features, strand or translation table remain unresolved until supported by an appropriate annotated source.

## Europe PMC

Official documentation identifies the Articles REST interface under `https://www.ebi.ac.uk/europepmc/webservices/rest/`. Search uses query parameters and can return JSON. Pagination uses the returned `nextCursorMark` as the next `cursorMark`, starting with `*`; numeric page increments are not a substitute. [Europe PMC REST documentation](https://europepmc.org/RestfulWebService), [Europe PMC team's pagination explanation](https://groups.google.com/a/ebi.ac.uk/g/epmc-webservices/c/iTKxSLyRcyk)

The main documentation page was not fully retrievable through this audit's web tool; the official search index and EBI-hosted support explanation were accessible. No numeric current rate guarantee was verified. ARF therefore uses bounded sequential retrieval rather than asserting unlimited access. If the client only retrieves one page, report the page size and truncation explicitly; it is not a systematic review search export.

Record the exact query, filters, search date, source database and returned identifiers. An abstract may support a narrower statement than the full text. Do not invent quotations or assert full-text review from metadata alone. Apply the relevant article license to any copied material.

## NCBI BLAST and primer specificity

NCBI documents a remote REST submission interface. Its usage guidance limits server contacts to at most once per ten seconds and polling of a single RID to once per minute. Contact email/tool identifiers are requested; large workloads should use stand-alone or suitable cloud BLAST rather than overloading the public server. [BLAST developer guidance](https://blast.ncbi.nlm.nih.gov/doc/blast-help/developerinfo.html)

ARF does not implement remote BLAST submission. Before an authorized manual analysis, record the database/release, program, task, masking, scoring, thresholds, query coverage, organism filters and complete hit context. Preserve query IDs. A high identity over a short conserved segment is not definitive taxonomy, and predicted primer specificity is not experimentally established specificity. No-hit outcomes require consideration of database coverage and search sensitivity.

## UniProt

The official UniProt manual documents `https://rest.uniprot.org/uniprotkb/search`, single-entry retrieval, requested formats/fields and pagination. Paged retrieval is preferred for large result sets; streaming can return HTTP 429. The main help page returned a JavaScript fallback during this audit, so the maintainer's official manual repository was inspected instead. No current universal numeric rate allowance was established. [Official UniProt programmatic query manual](https://github.com/ebi-uniprot/uniprot-manual/blob/main/help/api_queries.md)

No UniProt client is included in the core integration scope. For manual use, retain accession, entry/sequence version, isoform identity, reviewed status, evidence tags, retrieval date and cited primary source. Do not convert an inferred functional annotation into an experimental observation.

## EMBL-EBI Job Dispatcher

Job Dispatcher provides web and REST access to sequence tools. Its official fair-use guidance asks for no more than thirty simultaneous jobs and a valid email address; wait for completion before sending another batch. The service publishes API documentation and clients, but ARF does not execute or install those clients by default. [Official programmatic access and fair-use policy](https://www.ebi.ac.uk/jdispatcher/docs/webservices/)

Remote alignment, similarity and annotation jobs expose their inputs to the service. Obtain authorization before sending private sequences. Prefer a separately installed, pinned local engine for restricted data. Record engine version, database version, full parameters, output files and the service job identifier if a remote run is explicitly authorized.

## REBASE

The requested [REBASE site](https://rebase.neb.com/rebase/rebase.html) and attempted FAQ were inaccessible through this audit's web tool. A current supported API, authentication requirement, rate allowance and redistribution license were therefore **NOT VERIFIED**. ARF must not claim a working REBASE connector, bundle a guessed enzyme database or infer permission to mirror the site.

Use an accessible official record manually when available, recording its release/date and source. For local restriction calculations, use explicitly supplied recognition/cut definitions or a separately vetted library with clear provenance. A motif match alone does not account for methylation, reaction conditions or enzyme performance.

## FRAC

FRAC provides public downloadable resistance-management resources; its homepage currently links the 2026 Code List and dated working-group material. Use the exact edition and crop/pathogen context, and retain its URL and retrieval date. No general-purpose public API was verified. [FRAC resources](https://www.frac.info/), [2026 Code List](https://www.frac.info/media/s1zfrjqa/frac-code-list-2026.pdf)

FRAC is external/manual in ARF. Do not automatically label a detected variant as phenotypic resistance without validated organism-specific evidence. Do not substitute group guidance for local product authorization or experimental validation.

## Account and host capability inspection

Available plugin-management tools were inspected read-only. They expose named-plugin permissions, dependency metadata, catalog search, suggestions and mutations; they do not expose a general account/workspace entitlement query for custom skill import or private plugin creation. A named plugin's permission setting cannot establish those entitlements, so no misleading permissions query was made. No browser access, installation or account mutation occurred in this check.

Account-specific direct skill import and private publication therefore remain **NOT VERIFIED**. Use the portable Project bundle until the authenticated target surface demonstrates native import and activation. Documentation about product support and local CLI feature flags must not be substituted for that demonstration.
