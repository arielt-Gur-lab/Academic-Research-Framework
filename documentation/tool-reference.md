# Deterministic tools

Run from the repository root with Python 3.11+. `python tools/arf.py analyze OP input.json
--output new-result.json` reads one JSON object and writes a new JSON file. An existing output
is never overwritten. Without `--output`, JSON goes to stdout. Invalid input returns exit 2;
a successfully calculated scientific BLOCKED/UNRESOLVED verdict returns 0, so inspect
`result.status`. Results contain parameters, framework version, raw input hash, normalized input
hash, result hash and a pending human-review flag. Parameters may include private data; keep
result files private too. Hashes do not anonymize small or guessable identifiers.

| OP | Required JSON fields | Scope |
|---|---|---|
| `pcr-bench` | `experiment`, `programs`, `recipes`, `groups`, `excess_percent`, `gel`; see references/pcr-bench-sheet.md | Explicit reaction expansion, controls, decimal mix volumes, cycles, strips, sample key and gel capacity; supplied conditions only. Optional ReportLab PDF renderer |
| `fasta` | `fasta`: FASTA string | IUPAC DNA, full headers and IDs, invalid symbols, ambiguity, duplicate/empty IDs; preserves sequence case |
| `frame` | `sequence`, `cds_start` (1-based), `strand:"+"`, `genetic_code:1`; optional `cds_end`, `require_start_stop` | Contiguous plus-strand CDS arithmetic, internal stops, ambiguity. No biological frame discovery |
| `variant` | `reference_id`, `reference_sequence`, `sample_id` string, `position`, `reference_allele`, `alternate_allele`, `cds_start`, `strand:"+"`, `genetic_code:1`; optional `cds_end` | Single-base coding consequence, not phenotype. One-based positions on supplied reference. No splicing, indels, minus strand or alternate genetic codes |
| `reference` | `reference_accession` or `requested_accession`; when requesting, `retrieved_accession`; optional `sequence`, `expected_sequence_sha256` | Version/provenance consistency; not database existence. SHA is exact supplied sequence UTF-8 bytes |
| `sample-ids` | `csv`: CSV string; optional `identifier_column` (default sample_id) | Preserve strings/leading zeros; reject ragged rows/duplicate columns and flag missing/duplicate IDs |
| `doi` | `doi`, `resolver_state`, `registry_fixture` mapping DOI to `{title,year,authors}`; optional `claimed_title`, `claimed_year`, `claimed_authors`, `source_kind` | Offline record comparison; `success` and `successful_lookup_no_record` distinguish successful requests from timeouts. No comparison → RECORD_FOUND |
| `evidence` | `claims`: list `{claim_id,claim,source_id,quotation,locator,support_verdict}`; `sources`: mapping ID to `{text,access_level}` | Exact quotation fidelity and completeness only; semantic entailment requires review. Verdict values supported/limited/unsupported/contradicted/unverified |
| `blast` | `query_length`, `hit:{alignment_length,percent_identity,query_coverage_percent}`, `database_name`, `database_release`; optional `review_coverage_threshold` | Flag insufficient coverage/provenance. Threshold default 80 is a review trigger, never species boundary. No search executed |
| `design` | `included_controls`: string list; optional `required_controls` | Default PCR controls: no-template, extraction-blank, known-positive, inhibition. Tailor required set to assay |
| `statistics` | supplied structured fields `biological_n_per_group`, `reported_n_per_group`, `conclusion_type`, `equivalence_margin`, `equivalence_test_performed`, `p_value` | Guard replication and equivalence claims. Does not interpret raw study prose or run a test |
| `contradictions` | `agent_findings`: list `{claim_id,conclusion,agent,evidence_ids}` | Different conclusions on same ID require evidence review. Wording differences can be false positives |
| `alignment` | `records`: ID→aligned string, `reference_id`; optional `ungapped_reference` | Existing alignment checks and 1-based ungapped coordinate mapping. `-` is gap. No aligner or indel normalization |
| `pcr` | `sequence`, `forward_primer`, `reverse_primer` (both 5′→3′); optional `min_product_length`/`max_product_length` | Both template orientations, inward nonoverlapping primers, IUPAC-compatible possible products, inclusive intervals with primer bases. No incompatible-base mismatches, circular DNA or thermodynamics |
| `restriction` | `sequence`, `recognition_site` | User-supplied motif on both strands; palindrome deduplication. No REBASE lookup, cut positions or methylation inference |
| `summary` | `values`: finite-number list | n, mean, median, sample SD, extrema. Explicit missing-data handling required; no inferential statistics |

Use `fixtures/examples/` for runnable inputs and `fixtures/acceptance.json` for labeled synthetic
scientific tests. Do not submit fixture identifiers to online services as genuine references.
Complete codons, a start codon or a stop codon do not establish the biologically correct frame.
For actual alignments, AB1 traces, phylogenetic inference, mismatched primer searches or complex
statistics use an audited established engine and retain its versions/parameters/output files.

## Public retrieval

`python tools/public_api.py doi 10.1038/171737a0 --allow-network --output new-doi.json`
retrieves public Crossref metadata. Compare it with the claimed citation separately.
`literature "public search terms" --page-size 25 --cursor "*"` retrieves one Europe PMC page;
pass its next cursor explicitly to continue. `accession ACCESSION.VERSION --email your-real-contact`
retrieves a nucleotide GenBank record and compares its returned version. All commands require
`--allow-network` and a fresh `--output` path. Contact email is sent to NCBI and redacted from
provenance. The client does not read API keys or account configuration.

Each process is sequential, paced at at most one request/second, with a 20-second timeout,
8 MiB response bound, HTTPS host allowlist and no automatic retries. Do not launch concurrent
processes to bypass service limits. 404, 429, timeouts, malformed data and mismatched records are
distinct outcomes. A Crossref 404 is not proof of fabrication. Returned source text is retained
with its hash; copyright/terms still apply. See `service-access.md` before use.

## Workflow ledger

`python tools/workflow.py init workflows/NAME.json inputs.json state-01.json` takes a JSON mapping
of required initial artifact names to existing file paths. `status state-01.json` verifies hashes.
Use `submit state-01.json STAGE receipt.json state-02.json` to advance with a new immutable state.
Receipt: `agent_role`, `execution_mode` (actual_subagent or single_model), `agent_run_id` for actual
execution, `status:"complete"`, `outputs` mapping expected artifact names to fresh nonempty files,
and `original_evidence_reviewed_first:true` for review stages. Record limits and findings alongside.
Missing outputs, changed originals and reused inputs block advancement. Completed workflows remain
AWAITING_HUMAN_REVIEW. This ledger records caller attestations; it does not authenticate host runs,
run agents itself, judge scientific content, or convert role-play into independent review.

## PCR bench sheet

`pcr-bench` validates an explicit PCR plan. See `references/pcr-bench-sheet.md` for fields,
examples, controls and supported limits. `tools/pcr_bench_pdf.py` renders the validated plan
to A4 PDF with an optional ReportLab installation; it does not design or optimize an assay.
