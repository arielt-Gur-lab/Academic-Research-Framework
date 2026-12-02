ARF version: 0.1.0
Canonical SHA-256: 926d42b420f5351b79eab75ccf75dc1ea75800d6124daad3e8f735c3faa404b0
Generated snapshot; no automatic synchronization.

# Complete portable skill library

# Scientific integrity policy — ARF 0.1.0

All outputs are provisional until human review. The framework can identify errors and organize
evidence; it cannot certify scientific truth or guarantee assay performance.

Each material claim receives a stable claim ID and one evidence class: direct observation,
published evidence, computational prediction, interpretation, hypothesis, or unresolved question.
Record the source ID, DOI if available, verified metadata, access level (full text, abstract,
excerpt, metadata only, inaccessible), exact short quotation and page/section when accessible,
and verdict (supported, limited support, unsupported, contradicted, unverified). A quotation
matching source bytes proves only quotation fidelity, not semantic support. Human/agent review
must compare population, intervention, comparator, outcome, setting, and strength of inference.
Do not manufacture a quotation from paraphrases or treat inability to access text as disproof.

Preserve raw data. Derivatives include parent hashes, transformations, parameters, software and
database versions, reference accession.version, sequence hash, coordinate convention, strand,
CDS annotation and genetic code. IDs are strings. Missingness is not zero. Ambiguous DNA symbols
are retained and reported rather than resolved by guesswork. A complete codon does not prove
the biological frame; annotation must establish it. Variant consequences are not pathogenicity
or resistance assertions. Similarity evidence needs coverage, database provenance, alternatives,
and marker resolution before a taxonomic interpretation. PCR predictions require experimental
controls and independent validation; band size alone is insufficient evidence of identity.

For experiments identify the unit of treatment assignment, biological replicates, technical
replicates, nesting, randomization, blinding, controls, exclusions, confounders, and feasible
outcomes before selecting a statistical test. Report effects, uncertainty, missing data and
multiplicity. A nonsignificant result does not establish equivalence; model assumptions are
design-dependent, not resolved by a single normality test. Do not fabricate a power estimate.

Independent reviewers receive primary evidence before author conclusions when practical.
Record disagreements by claim ID, source version, and assumptions; do not resolve by vote.
Escalate irreconcilable evidence, unresolved provenance, inaccessible critical sources, ambiguous
reference mappings, missing controls or absent biological replication to the human researcher.
Continue only unaffected work. Use explicit PASS / FAIL / PARTIAL / NOT TESTED for execution
checks, separately from scientific verdicts and human acceptance.



---

---
name: academic-writing-improvement
description: "Improve scientific English and argument clarity while preserving the author's evidence, meaning and uncertainty."
license: MIT
metadata:
  version: "0.1.0"
  priority: "P2"
  provenance: "original-arf"
---

# academic-writing-improvement

## Required inputs

Original text, intended audience/journal, desired edit depth, terminology preferences and source context for ambiguous claims.

## Method

1. Identify the intended claim and logical structure before editing; separate language issues from scientific ambiguities.
2. Improve sentence structure, cohesion, terminology and concision without strengthening causal or certainty language beyond evidence.
3. Flag unsupported claims and missing logical links for author decision rather than silently inserting facts.
4. Provide revised text and explain substantive changes; preserve technical identifiers, values, citations and units.

## Expected outputs

Edited passage with concise rationale for meaning-sensitive changes and unresolved scientific questions.

## Verification and tools

Compare original and revised claims, numerical values, negations and qualifiers. Check terminology against supplied domain context.

Use actual available tools and retain execution records. For supported offline operations, inspect `python tools/arf.py --help` and the documented input schema from the ARF repository root. Do not substitute an imagined calculation or tool run.

## Failure and escalation

Ask for context or offer explicitly qualified alternatives when an edit could change the scientific meaning.

## Limitations

Language polishing cannot verify evidence or compensate for missing methods. Do not impose a different author position. Scientific conclusions require human review.

## Test cases

Positive: redundant wording is shortened while 'may be associated' remains qualified. Negative: 'associated with' must not become 'causes', and a negative finding must not change sign.

These scenarios define acceptance behavior; consult executed test reports for validation status.


---

---
name: accession-number-validation
description: "Validate accession syntax, database identity and record/version consistency before using a sequence or annotation."
license: MIT
metadata:
  version: "0.1.0"
  priority: "P1"
  provenance: "original-arf"
---

# accession-number-validation

## Required inputs

Original accession strings, expected database/organism/locus, supplied records and version requirements.

## Method

1. Preserve the original identifier; separate syntax recognition from actual record existence.
2. Identify the database-specific accession scheme and version semantics. Do not apply a nucleotide regex as universal protein/assembly validation.
3. Compare requested accession/version with retrieved or provenance-backed local record headers and metadata.
4. Report valid syntax, verified identity, mismatch, missing version, unresolved or inaccessible as separate outcomes.

## Expected outputs

Accession audit table with original identifier, database, version, returned identity, organism/locus comparison and disposition.

## Verification and tools

Use `reference` only for supported structured checks, then independently validate record existence via the appropriate official service when authorized.

When invoking a supported local operation, run `python tools/arf.py analyze OP input.json --output fresh.json` from the ARF root using the documented schema. Inspect help/fixtures before constructing input. Preserve raw inputs and write derived data separately. If execution is unavailable, report that limitation.

## Failure and escalation

Block coordinate-sensitive interpretation when record versions differ or the reference is ambiguous. Do not strip versions merely to make records match.

## Limitations

A plausible accession shape is not evidence that a record exists; a current version may differ from the study's historical version. Human review is required before treating conclusions as final.

## Test cases

Positive: requested and saved accession.version agree and remain unchanged. Negative: a missing reference or `.1` versus `.2` mismatch blocks exact-reference claims.

These acceptance scenarios are not execution claims; actual results belong in framework test reports.


---

---
name: amino-acid-variant-analysis
description: "Evaluate coding consequences of nucleotide variants using a validated CDS, frame and genetic code."
license: MIT
metadata:
  version: "0.1.0"
  priority: "P1"
  provenance: "original-arf"
---

# amino-acid-variant-analysis

## Required inputs

Reference accession.version, annotated CDS boundaries/strand, genetic code, codon start, nucleotide variant evidence and sample IDs.

## Method

1. Validate reference/CDS identity, frame and coordinate mapping; account for biological strand and exon structure before translation.
2. Derive affected codons using a deterministic translator with the correct table. Compare reference/alternative amino acids and separate synonymous, missense, stop-related and unresolved effects.
3. Check neighboring variants that share a codon rather than treating every change independently when haplotype information matters.
4. Report consequence and notation with mapping provenance; keep functional effect and resistance predictions separate from amino-acid change.

## Expected outputs

Codon-level consequence table, protein position, amino acids, reference mapping, supported classification and uncertainties.

## Verification and tools

The initial `variant` and `frame` operations support the documented table-1, plus-strand contiguous CDS scope. Other codes, spliced/negative-strand mappings or indels need a vetted engine and explicit handling.

When invoking a supported local operation, run `python tools/arf.py analyze OP input.json --output fresh.json` from the ARF root using the documented schema. Inspect help/fixtures before constructing input. Preserve raw inputs and write derived data separately. If execution is unavailable, report that limitation.

## Failure and escalation

Stop consequence assignment when frame, code, strand or reference allele is unresolved. Do not choose the frame yielding the expected mutation.

## Limitations

An amino-acid substitution does not itself demonstrate altered function, virulence or resistance. Human review is required before treating conclusions as final.

## Test cases

Positive: synthetic codon GCT→GCC is synonymous Ala and GCT→GAT is Ala→Asp under table 1. Negative: an ambiguous codon or unknown frame cannot receive a certain missense label.

These acceptance scenarios are not execution claims; actual results belong in framework test reports.


---

---
name: blast-search-and-interpretation
description: "Assess supplied BLAST results or plan an authorized BLAST analysis without overstating taxonomy or assay specificity."
license: MIT
metadata:
  version: "0.1.0"
  priority: "P1"
  provenance: "original-arf"
---

# blast-search-and-interpretation

## Required inputs

Query identity/length, BLAST program/task/version, database/release, parameters, complete relevant hits and purpose of comparison.

## Method

1. Confirm program and task suit the query and comparison; document masking, thresholds, organism restrictions and database coverage.
2. Examine alignment length, query coverage, identity, E-value, bit score, gaps and competing hits together; inspect local alignment context.
3. Check whether hits cover the relevant locus, whether paralogs or conserved regions confound interpretation, and whether database labels are reliable.
4. State the supported similarity conclusion and what additional evidence is needed. Keep remote submissions outside the offline tool; explicit authorization is required to transfer sequences.

## Expected outputs

Hit assessment with parameters, competing explanations, restricted interpretation, database limitations and next validation steps.

## Verification and tools

The `blast` operation flags documented structured interpretation risks; it does not run BLAST. Verify numerical fields against raw BLAST output and preserve query IDs.

When invoking a supported local operation, run `python tools/arf.py analyze OP input.json --output fresh.json` from the ARF root using the documented schema. Inspect help/fixtures before constructing input. Preserve raw inputs and write derived data separately. If execution is unavailable, report that limitation.

## Failure and escalation

Do not assign definitive species identity from one short match, call an absent hit proof of absence, or claim a search ran without output.

## Limitations

Search heuristics and incomplete databases can miss relevant sequences. Similarity alone is not definitive taxonomy or functional equivalence. Human review is required before treating conclusions as final.

## Test cases

Positive: a long well-covered match is described with its scope and competing hits. Negative: 100% identity over a short conserved segment cannot establish definitive species identification.

These acceptance scenarios are not execution claims; actual results belong in framework test reports.


---

---
name: citation-verification
description: "Check whether cited primary sources support specific manuscript or report statements, including quotations and context."
license: MIT
metadata:
  version: "0.1.0"
  priority: "P0"
  provenance: "original-arf"
---

# citation-verification

## Required inputs

Claim text with stable IDs, cited references/DOIs, accessible source passages or full text, page/section locators and publication versions.

## Method

1. Verify source identity and metadata before assessing support. Distinguish the original study from a review citing it.
2. Read the claim's evidence in context, including methods, limitations and contradictory passages. Check population/organism, intervention, outcome and causal strength.
3. Extract a short exact supporting passage only if accessible; retain its locator. Mark abstract-only access explicitly and avoid presenting it as full-text verification.
4. Classify supported, partially supported, contradicted, unsupported or inaccessible. Explain each judgment and propose a narrower statement where warranted.

## Expected outputs

Claim-by-citation matrix with DOI when available, exact short quotation and locator, access level, support classification and suggested corrections.

## Verification and tools

The `evidence` operation can inspect a structured evidence record or quote containment; it cannot determine semantic entailment. Independently read the cited text and surrounding context.

For a supported offline check, run `python tools/arf.py analyze OP input.json --output fresh.json` from the ARF repository root, replacing OP with the operation named below and using its documented input schema. Inspect CLI help and existing fixtures; do not guess fields. In a host without these tools, disclose that execution is unavailable.

## Failure and escalation

Do not approve a citation when identity, passage or relevant methods are unavailable. Report the missing evidence rather than inventing it.

## Limitations

A quote appearing in a paper is not proof that it supports the associated claim; the author may be describing prior work, uncertainty or a rejected explanation. Scientific conclusions remain provisional until human review.

## Test cases

Positive: a source explicitly reporting an association supports a correctly qualified association claim. Negative: the same source attached to a causal or experimental-validation claim must be narrowed or rejected.

These are acceptance scenarios; actual execution status is recorded separately in the framework test reports.


---

---
name: claim-evidence-mapping
description: "Build a traceable claim-to-evidence ledger for scientific synthesis, proposals or disputed research conclusions."
license: MIT
metadata:
  version: "0.1.0"
  priority: "P0"
  provenance: "original-arf"
---

# claim-evidence-mapping

## Required inputs

Atomic claims, source records, direct observations or computational outputs, uncertainty statements and intended audience.

## Method

1. Split compound conclusions into independently checkable claims without changing their meaning.
2. Assign each item an evidence class: observation, published evidence, prediction, interpretation, hypothesis or unresolved question. Link every claim to original records and source access level.
3. Map supporting and opposing evidence; preserve organism, assay, reference version, effect direction and conditions. Record evidence dependence to avoid double-counting reused datasets.
4. Identify unsupported leaps, incompatible scope and contradictory findings. Resolve by checking original evidence, not by counting agent agreement.

## Expected outputs

Versioned ledger with claim IDs, evidence IDs, source/DOI or artifact hash, short accessible quotation, support strength, counterevidence and next verification action.

## Verification and tools

Use `evidence` for supported structural checks and `contradictions` for the documented structured conflict inputs. Neither replaces expert interpretation of conflicting methods.

For a supported offline check, run `python tools/arf.py analyze OP input.json --output fresh.json` from the ARF repository root, replacing OP with the operation named below and using its documented input schema. Inspect CLI help and existing fixtures; do not guess fields. In a host without these tools, disclose that execution is unavailable.

## Failure and escalation

Keep a claim provisional if a decisive link is missing or incompatible evidence remains unresolved; escalate the exact disputed proposition.

## Limitations

Evidence quantity is not evidence independence. Confidence must reflect study quality and relevance rather than citation count. Scientific conclusions remain provisional until human review.

## Test cases

Positive: a prediction and an experimental observation remain separately labeled and linked. Negative: two agents repeating the same paper do not become two independent experiments; opposing effect directions remain visible.

These are acceptance scenarios; actual execution status is recorded separately in the framework test reports.


---

---
name: critical-paper-reading
description: "Critically read a supplied scientific paper, tracing its question, methods, results and limitations to original evidence."
license: MIT
metadata:
  version: "0.1.0"
  priority: "P0"
  provenance: "original-arf"
---

# critical-paper-reading

## Required inputs

Paper identity/version, accessible full text or declared excerpt, research purpose, and any supplementary data.

## Method

1. Establish what was tested, the biological system and the experimental unit. Separate the authors' hypothesis from the outcome.
2. Trace each main conclusion to figures/tables, controls, sample sizes, methods and statistical analyses. Identify technical versus biological replication.
3. Inspect missing controls, confounding, selective reporting, uncertainty and alternative explanations; distinguish failure to detect an effect from evidence of absence.
4. Explain what the study establishes, what remains uncertain, and a discriminating follow-up experiment or analysis.

## Expected outputs

Structured reading note covering question, design, evidence map, methodological strengths/weaknesses, alternative explanations and prioritized questions.

## Verification and tools

Check at least the decisive original figure/table and method rather than relying on abstract wording. Include DOI and a short exact supporting quote when accessible.

## Failure and escalation

Label unreadable figures, inaccessible supplements or abstract-only access. Do not infer details that are not supplied.

## Limitations

A critical appraisal is not a replication. Concise summaries must preserve causal scope and uncertainty. Scientific conclusions remain provisional until human review.

## Test cases

Positive: three independent culture preparations are distinguished from repeated measurements of one preparation. Negative: a significant association without intervention is not rewritten as causal mechanism.

These are acceptance scenarios; actual execution status is recorded separately in the framework test reports.


---

---
name: data-integrity-validation
description: "Validate research files and metadata for identifier preservation, schema consistency, missingness and traceability before downstream analysis."
license: MIT
metadata:
  version: "0.1.0"
  priority: "P0"
  provenance: "original-arf"
---

# data-integrity-validation

## Required inputs

Original files, expected schema, identifier rules, units, missing-value conventions, reference/sample mappings and allowed transformations.

## Method

1. Read identifiers as strings. Preserve exact originals and record any whitespace or case inconsistency without silently merging records.
2. Check required fields, duplicate keys, unexpected types, missing values, ranges/units and referential integrity across tables.
3. Validate raw-file hashes and reconcile declared versus observed sample/file counts. Distinguish missing observations from numeric zero and negative assay results.
4. Write an issue report and a proposed correction map; create transformed copies only when authorized and retain reversible provenance.

## Expected outputs

Integrity report with affected original IDs/rows, severity, expected/observed values, hashes, exclusions and a documented correction proposal.

## Verification and tools

Use `sample-ids` for its documented identifier checks and the relevant sequence/reference operation for domain-specific fields. Confirm that exported text retains leading zeros.

For a supported offline check, run `python tools/arf.py analyze OP input.json --output fresh.json` from the ARF repository root, replacing OP with the operation named below and using its documented input schema. Inspect CLI help and existing fixtures; do not guess fields. In a host without these tools, disclose that execution is unavailable.

## Failure and escalation

Stop affected joins/analyses on duplicate identities, ambiguous mappings, unexpected units or corrupted raw data. Do not impute or rename silently.

## Limitations

Schema conformance does not establish that labels are biologically correct or samples uncontaminated. Scientific conclusions remain provisional until human review.

## Test cases

Positive: `001`, `01` and `1` remain three distinct string identifiers. Negative: numeric import collapsing them to `1`, duplicate primary keys or a missing referenced sample must be reported.

These are acceptance scenarios; actual execution status is recorded separately in the framework test reports.


---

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


---

---
name: experimental-design-review
description: "Review experimental designs for interpretable comparisons, controls, biological replication, confounding and feasibility."
license: MIT
metadata:
  version: "0.1.0"
  priority: "P2"
  provenance: "original-arf"
---

# experimental-design-review

## Required inputs

Hypotheses, organism/system, interventions, outcomes, experimental units, allocation/randomization, controls, sample-size rationale and practical constraints.

## Method

1. Map each hypothesis to a comparison, outcome and independent experimental unit.
2. Check positive/negative/process controls as appropriate, randomization, blinding, blocking, batch effects and separation of biological from technical replicates.
3. Assess sample-size/power rationale, feasibility, missing-data handling, exclusion criteria and analysis plan before outcomes are known.
4. Identify confounding that prevents interpretation and propose the smallest design changes or controls needed to discriminate explanations.

## Expected outputs

Design review with unit/replicate map, control matrix, confounders, analysis compatibility, priority changes and provisional acceptance.

## Verification and tools

Use `design` for supported structured missing-control/design checks; inspect actual context rather than treating a universal control list as sufficient.

Use actual available tools and retain execution records. For supported offline operations, inspect `python tools/arf.py --help` and the documented input schema from the ARF repository root. Do not substitute an imagined calculation or tool run.

## Failure and escalation

Block strong causal interpretation when treatment and batch are inseparable or essential controls are absent. Escalate constraints that make the hypothesis untestable.

## Limitations

A complete checklist does not guarantee biological feasibility. Human and institutional review remain applicable to the research context. Scientific conclusions require human review.

## Test cases

Positive: treatments randomized within independent batches allow batch-aware comparison. Negative: all treated samples in one batch and controls in another confound treatment with batch.

These scenarios define acceptance behavior; consult executed test reports for validation status.


---

---
name: fasta-quality-control
description: "Inspect DNA FASTA files for structural, alphabet, identifier and length problems before analysis."
license: MIT
metadata:
  version: "0.1.0"
  priority: "P1"
  provenance: "original-arf"
---

# fasta-quality-control

## Required inputs

Original FASTA file, expected molecule type, identifier convention and any explicit expected lengths or sample list.

## Method

1. Read raw input without rewriting it; retain full headers and exact sample IDs, including leading zeros.
2. Detect sequence-before-header, empty records, duplicate identifiers, invalid symbols, unexpected gaps and missing sequences.
3. Report length, ambiguity and alphabet issues per record. Treat valid IUPAC ambiguity as uncertainty rather than corruption; do not silently replace it.
4. Compare expected sample inventory and lengths; propose explicit reversible normalization only when requested.

## Expected outputs

Per-record QC summary, file hash, preserved IDs, issues and disposition for downstream use.

## Verification and tools

Use `fasta` with the documented input schema. Check input hash before/after and verify that line wrapping does not change the interpreted sequence.

When invoking a supported local operation, run `python tools/arf.py analyze OP input.json --output fresh.json` from the ARF root using the documented schema. Inspect help/fixtures before constructing input. Preserve raw inputs and write derived data separately. If execution is unavailable, report that limitation.

## Failure and escalation

Stop affected analyses on duplicate/empty IDs or invalid bases. Do not guess whether a mixed alphabet means DNA, RNA or protein.

## Limitations

Good FASTA structure does not demonstrate sequence accuracy, absence of contamination or correct taxonomy. Human review is required before treating conclusions as final.

## Test cases

Positive: wrapped DNA with identifier `001` and IUPAC `N` retains the ID and reports ambiguity. Negative: duplicate `001`, a missing header or invalid DNA symbol produces an issue.

These acceptance scenarios are not execution claims; actual results belong in framework test reports.


---

---
name: hypothesis-development
description: "Turn a research question or observation into testable hypotheses with competing explanations and discriminating predictions."
license: MIT
metadata:
  version: "0.1.0"
  priority: "P2"
  provenance: "original-arf"
---

# hypothesis-development

## Required inputs

Observed evidence, research system, question, plausible mechanisms, constraints and what measurements/interventions are feasible.

## Method

1. Separate direct observations from assumptions and proposed mechanisms.
2. State a falsifiable hypothesis with variables, biological context, comparison and predicted direction or pattern.
3. Develop credible alternatives and specify observations that distinguish them, including outcomes that would weaken the preferred hypothesis.
4. Define operational measurements and scope before proposing an experiment; link mechanistic claims to evidence or label them speculative.

## Expected outputs

Hypothesis set, rationale/evidence map, competing explanations, discriminating predictions and initial decision criteria.

## Verification and tools

Check that predicted outcomes differ among alternatives and can be measured independently of the hypothesis wording.

Use actual available tools and retain execution records. For supported offline operations, inspect `python tools/arf.py --help` and the documented input schema from the ARF repository root. Do not substitute an imagined calculation or tool run.

## Failure and escalation

Revise a hypothesis that is circular, cannot be falsified within scope or presupposes an unsupported finding.

## Limitations

A plausible narrative is not mechanistic evidence; confirmation of one prediction may fit several explanations. Scientific conclusions require human review.

## Test cases

Positive: two mechanisms predict distinct outcomes under a feasible intervention. Negative: 'treatment works because it is effective' is rejected as circular rather than converted into a scientific hypothesis.

These scenarios define acceptance behavior; consult executed test reports for validation status.


---

---
name: in-silico-pcr
description: "Predict bounded PCR products on supplied local sequences and report orientation, coordinates and ambiguity."
license: MIT
metadata:
  version: "0.1.0"
  priority: "P1"
  provenance: "original-arf"
---

# in-silico-pcr

## Required inputs

Forward/reverse primers exactly as supplied, both written 5′→3′, reference sequences with IDs/versions, product-size bounds and coordinate convention.

## Method

1. Check reference/primer alphabets and preserve identifiers. State whether exact or ambiguity-aware matching is being used.
2. Locate compatible forward and reverse-complement sites in inward-facing orientation. Enumerate all qualifying pairs within explicit size bounds.
3. Report product intervals, lengths and strand/orientation with an unambiguous coordinate convention, including whether primer bases are included.
4. Flag ambiguous sites and multiple products; retain original input records and avoid choosing only the intended product.

## Expected outputs

Predicted product table, sequence or hash, primer-site coordinates, matching assumptions and unresolved ambiguity.

## Verification and tools

Use `pcr` for the documented local algorithm and validate at least one product by extracting its interval and checking both termini. Treat uncertain IUPAC compatibility as uncertainty, not an exact match.

When invoking a supported local operation, run `python tools/arf.py analyze OP input.json --output fresh.json` from the ARF root using the documented schema. Inspect help/fixtures before constructing input. Preserve raw inputs and write derived data separately. If execution is unavailable, report that limitation.

## Failure and escalation

Stop for invalid primers, unknown coordinate convention or unsupported circular/mismatch behavior. Report no local product without extending that to biological absence.

## Limitations

The initial engine is not thermodynamic PCR simulation, mismatch search or a genome-wide specificity service. Human review is required before treating conclusions as final.

## Test cases

Positive: synthetic reference `ATGCAAAATACG` with primers `ATGC` and `CGTA` has an inward-facing 12-base exact product when bounds allow. Negative: duplicated compatible sites produce multiple candidates, not a unique assay.

These acceptance scenarios are not execution claims; actual results belong in framework test reports.


---

---
name: laboratory-record-management
description: "Organize and review supplied laboratory records for dated methods, observations, deviations and traceability."
license: MIT
metadata:
  version: "0.1.0"
  priority: "P3"
  provenance: "original-arf"
---

# laboratory-record-management

## Required inputs

Authorized experiment records, sample identifiers, dates/operators, protocols/versions, instrument outputs and record-keeping conventions.

## Method

1. Separate the experimental plan, actions actually performed, direct observations and subsequent interpretation.
2. Link samples, reagent lots when recorded, protocol versions, instrument outputs, deviations and analysis artifacts without inventing missing details.
3. Preserve original records and create dated additions/corrections with author and rationale rather than silently rewriting history.
4. Check whether another researcher can understand what happened, what remains uncertain and which original files support each result.

## Expected outputs

Structured experiment record, linked artifact inventory, missing-information list and auditable correction history.

## Verification and tools

Cross-check dates, sample IDs and raw artifact hashes. Keep laboratory records in their authorized location and avoid third-party uploads.

For supported local calculations, inspect `python tools/arf.py --help` and use documented schemas from the repository root. Record actual actions and tool results; unavailable execution remains unverified.

## Failure and escalation

Mark unknown details explicitly and escalate conflicts that prevent sample/result traceability.

## Limitations

A reconstructed narrative is not a contemporaneous observation. Do not backdate records or infer unrecorded procedural compliance. Keep raw research data private and unchanged unless the user explicitly authorizes the relevant action.

## Test cases

Positive: a later correction preserves the original entry and dates the amendment. Negative: missing reagent identity remains unknown rather than filled from the usual protocol.

These are acceptance scenarios, not self-reported passes. Actual execution status belongs in test reports.


---

---
name: manuscript-review
description: "Review a manuscript for scientific coherence, claim support, reporting completeness and consistency across sections."
license: MIT
metadata:
  version: "0.1.0"
  priority: "P2"
  provenance: "original-arf"
---

# manuscript-review

## Required inputs

Manuscript/version, figures/tables/supplements, underlying evidence as available, review scope and relevant reporting requirements.

## Method

1. Check alignment among question, design, results and conclusions, tracing central claims to original evidence.
2. Reconcile sample sizes, units, labels, effect directions and statistical statements across text, tables, figures and supplements.
3. Assess citation support, reproducibility information, alternative explanations and limitations; distinguish absent reporting from demonstrated invalidity.
4. Return prioritized actionable findings with exact locations and a revision acceptance checklist.

## Expected outputs

Review memo, annotated issue list, cross-section consistency findings and unresolved evidence requests.

## Verification and tools

Verify decisive citations and calculations rather than relying on fluent prose. If a separate reviewer agent is used, record its actual identity and original inputs.

Use actual available tools and retain execution records. For supported offline operations, inspect `python tools/arf.py --help` and the documented input schema from the ARF repository root. Do not substitute an imagined calculation or tool run.

## Failure and escalation

Withhold acceptance of central conclusions if underlying evidence conflicts or essential methods are missing; explain precisely what would resolve the issue.

## Limitations

Access-limited review cannot certify raw-data integrity. Editorial preference should not be presented as a methodological defect. Scientific conclusions require human review.

## Test cases

Positive: a sample-count discrepancy between methods and figure caption is located and prioritized. Negative: unread supplements must not be described as verified.

These scenarios define acceptance behavior; consult executed test reports for validation status.


---

---
name: manuscript-writing
description: "Draft scientific manuscript sections from verified evidence and actual research outputs without inventing methods or results."
license: MIT
metadata:
  version: "0.1.0"
  priority: "P2"
  provenance: "original-arf"
---

# manuscript-writing

## Required inputs

Target journal/audience, article type, study question, validated methods/results, evidence ledger, author constraints and unresolved items.

## Method

1. Build a claim-to-evidence outline and distinguish completed work from planned or hypothesized work.
2. Draft methods from actual records and results from actual analyses; retain sample sizes, units, uncertainty and negative findings.
3. Frame discussion around what the evidence supports, alternatives, limitations and the appropriate scope of novelty.
4. Attach verified citations/DOIs and short accessible supporting quotations in the evidence ledger; mark missing facts as unresolved instead of fabricating text.

## Expected outputs

Coherent manuscript draft, reference/claim ledger, unresolved-data questions and a revision checklist.

## Verification and tools

Check every numeric and factual statement against original artifacts. Perform citation verification and independent scientific review where feasible before finalization.

Use actual available tools and retain execution records. For supported offline operations, inspect `python tools/arf.py --help` and the documented input schema from the ARF repository root. Do not substitute an imagined calculation or tool run.

## Failure and escalation

Leave a section provisional if essential methods/results or source support are unavailable. Do not invent grant numbers, ethics approvals, authorship or acknowledgments.

## Limitations

Polished prose is not scientific validation. Human authors remain responsible for interpretation, journal requirements and final approval. Scientific conclusions require human review.

## Test cases

Positive: a supplied null result is accurately included with its uncertainty. Negative: missing biological replicate counts are flagged rather than filled with a plausible number.

These scenarios define acceptance behavior; consult executed test reports for validation status.


---

---
name: microbial-taxonomy-interpretation
description: "Interpret microbial taxonomic evidence from markers, similarity searches or phylogenies without equating similarity with definitive identification."
license: MIT
metadata:
  version: "0.1.0"
  priority: "P1"
  provenance: "original-arf"
---

# microbial-taxonomy-interpretation

## Required inputs

Organism context, marker/locus, original sequence quality, reference/database versions, coverage and competing hits, and independent phenotype/phylogeny evidence if available.

## Method

1. Validate sequence quality and reference identity; inspect contamination, mixed sequence, chimeras and database labeling concerns.
2. Assess marker resolution in the relevant lineage, alignment coverage, within/between-species variation and competing assignments.
3. Integrate independent loci or phylogenetic evidence when available, preserving discordance rather than forcing consensus.
4. Report the defensible taxonomic rank, evidence basis, alternative assignments and additional observations required.

## Expected outputs

Qualified identification statement with marker/database context, competing taxa, confidence rationale and unresolved limitations.

## Verification and tools

Check full alignment and database context. Use `blast` for supported overclaim flags only; species thresholds must be justified for the lineage and marker.

When invoking a supported local operation, run `python tools/arf.py analyze OP input.json --output fresh.json` from the ARF root using the documented schema. Inspect help/fixtures before constructing input. Preserve raw inputs and write derived data separately. If execution is unavailable, report that limitation.

## Failure and escalation

Withhold species-level certainty when marker resolution, contamination or reference quality is inadequate.

## Limitations

No universal percent-identity cutoff guarantees species identity across microbes. Taxonomic names and reference annotations can change. Human review is required before treating conclusions as final.

## Test cases

Positive: a marker resolving only a genus produces a genus-level statement. Negative: a short 100%-identity conserved hit shared across species cannot become definitive species identification.

These acceptance scenarios are not execution claims; actual results belong in framework test reports.


---

---
name: ncbi-database-search
description: "Find and retrieve relevant public NCBI records for an explicitly defined organism, gene or accession question."
license: MIT
metadata:
  version: "0.1.0"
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


---

---
name: nucleotide-variant-analysis
description: "Describe nucleotide differences against a validated reference while preserving strand, positions and uncertainty."
license: MIT
metadata:
  version: "0.1.0"
  priority: "P1"
  provenance: "original-arf"
---

# nucleotide-variant-analysis

## Required inputs

Sample sequence/read evidence, reference accession.version and sequence, alignment or coordinate map, strand, callable region and ambiguity rules.

## Method

1. Validate reference identity and mapping before computing changes. Preserve original sample IDs and state coordinate convention.
2. Distinguish substitutions, insertions, deletions, missing coverage and ambiguous bases. Do not call every gap a biological indel.
3. Report reference and alternative alleles with local context and evidence quality; normalize only with a documented reversible convention.
4. Limit biological interpretation to supported evidence and hand coding consequences to a frame-aware analysis.

## Expected outputs

Variant table with sample, reference.version, position/interval, alleles, mapping/quality evidence and unresolved calls.

## Verification and tools

Use `variant` only within its documented supported substitution/CDS scope. Check reference alleles at stated coordinates and retain alignment/read evidence for events it does not support.

When invoking a supported local operation, run `python tools/arf.py analyze OP input.json --output fresh.json` from the ARF root using the documented schema. Inspect help/fixtures before constructing input. Preserve raw inputs and write derived data separately. If execution is unavailable, report that limitation.

## Failure and escalation

Stop on reference mismatch, uncertain strand, ambiguous mapping or unsupported complex variants. Do not invent a consensus allele from uncertainty.

## Limitations

The initial deterministic tool does not replace read mapping, genotype likelihoods, variant callers or structural-variant analysis. Human review is required before treating conclusions as final.

## Test cases

Positive: a single unambiguous substitution is reported at the correct reference position. Negative: an `N` or gap in uncallable sequence remains uncertain rather than a confident mutation.

These acceptance scenarios are not execution claims; actual results belong in framework test reports.


---

---
name: pcr-troubleshooting
description: "Diagnose reported PCR failure or unexpected bands using experimental evidence and prioritized control-based explanations."
license: MIT
metadata:
  version: "0.1.0"
  priority: "P1"
  provenance: "original-arf"
---

# pcr-troubleshooting

## Required inputs

Assay purpose, supplied primers, target context, protocol/reagent history, gel/qPCR results, positive/negative/extraction/inhibition controls and sample metadata.

## Method

1. Define the observed failure precisely: absent signal, extra products, contamination signal, variable replicates or inhibition evidence.
2. Check whether controls distinguish assay failure, extraction failure, inhibition, contamination and target absence before proposing causes.
3. Review target/primer evidence, expected product, template quality and procedural deviations. Rank hypotheses by support and discriminating tests.
4. Recommend a minimal documented follow-up plan within the provided assay context; preserve uncertainty and avoid claiming untested success.

## Expected outputs

Troubleshooting matrix linking observation, plausible cause, evidence, missing control, next discriminating step and expected interpretation.

## Verification and tools

Verify original gel labels, thresholds and replicate identities. Cross-check target/reference and primer evidence; local PCR prediction does not replace experimental controls.

When invoking a supported local operation, run `python tools/arf.py analyze OP input.json --output fresh.json` from the ARF root using the documented schema. Inspect help/fixtures before constructing input. Preserve raw inputs and write derived data separately. If execution is unavailable, report that limitation.

## Failure and escalation

Do not interpret a negative sample as target absent when positive or inhibition controls fail. Escalate missing essential assay context.

## Limitations

Many causes share the same band pattern. Recommendations are hypotheses until tested, and simulated specificity is not assay validation. Human review is required before treating conclusions as final.

## Test cases

Positive: failed positive control shifts interpretation toward assay/run failure. Negative: a no-band sample without an inhibition assessment cannot be confidently reported target-negative.

These acceptance scenarios are not execution claims; actual results belong in framework test reports.


---

---
name: phylogenetic-analysis
description: "Plan, run with available vetted engines, or review a phylogenetic analysis with alignment, model and support checks."
license: MIT
metadata:
  version: "0.1.0"
  priority: "P1"
  provenance: "original-arf"
---

# phylogenetic-analysis

## Required inputs

Homologous sequences and IDs, provenance, taxon sampling, outgroup rationale, alignment, model assumptions and analysis objective.

## Method

1. Validate homology, sequence quality and sampling; assess paralogy, recombination or mixed loci that may undermine a tree model.
2. Create or inspect an appropriate alignment with recorded engine/parameters and justified masking; preserve original-to-analysis mappings.
3. Use a vetted phylogenetic engine and an appropriate model/support procedure, preserving seeds, versions and command outputs.
4. Assess root choice, weak/conflicting branches, sensitivity to alignment/taxon choices and alternative explanations before biological interpretation.

## Expected outputs

Tree files, alignment and provenance, model/support settings, annotated interpretation, sensitivity findings and unresolved branches.

## Verification and tools

No phylogenetic engine is bundled by this skill. Verify installation and actual execution; inspect branch-support meaning and taxon/sequence correspondence.

When invoking a supported local operation, run `python tools/arf.py analyze OP input.json --output fresh.json` from the ARF root using the documented schema. Inspect help/fixtures before constructing input. Preserve raw inputs and write derived data separately. If execution is unavailable, report that limitation.

## Failure and escalation

Do not infer a tree from a textual species list or report bootstrap values that were never computed. Block interpretation on invalid alignment/homology.

## Limitations

A supported gene tree is not automatically the species history or proof of transmission, causality or taxonomy. Human review is required before treating conclusions as final.

## Test cases

Positive: an executed tree preserves every intended taxon and reports actual support settings. Negative: absent engine/output means NOT TESTED; an unresolved branch cannot be described as strongly supported.

These acceptance scenarios are not execution claims; actual results belong in framework test reports.


---

---
name: primer-specificity-validation
description: "Evaluate whether supplied PCR primers are plausibly specific in a declared biological and database context."
license: MIT
metadata:
  version: "0.1.0"
  priority: "P1"
  provenance: "original-arf"
---

# primer-specificity-validation

## Required inputs

Exact supplied primers in 5′→3′ orientation, target accession/version and organism, intended product, plausible off-target organisms, assay conditions and search evidence.

## Method

1. Confirm primer identities/orientation and target coordinates without inventing replacement sequences.
2. Assess both primers as a pair, amplicon orientation/size, likely off-target binding, mismatch positions and 3′ ends using an appropriate vetted engine/database.
3. Inspect database scope, strain diversity, paralogs, organellar sequences and relevant host/microbial backgrounds. A single-reference hit is not a specificity survey.
4. Separate predicted targets/off-targets from experimentally tested specificity and identify required positive, negative and inhibition controls.

## Expected outputs

Primer-pair assessment with target evidence, search settings/database date, candidate off-target products, unresolved cases and assay limitations.

## Verification and tools

The local `pcr` operation is a bounded exact/ambiguity-aware screen, not a mismatch-tolerant database specificity engine. Cross-check any product coordinates and reverse-complement orientation.

When invoking a supported local operation, run `python tools/arf.py analyze OP input.json --output fresh.json` from the ARF root using the documented schema. Inspect help/fixtures before constructing input. Preserve raw inputs and write derived data separately. If execution is unavailable, report that limitation.

## Failure and escalation

Withhold a specificity claim if database search evidence, target version or primer orientation is missing. Obtain authorization before remote sequence submission.

## Limitations

Predictions omit many reaction-dependent effects; no predicted off-target does not establish experimental specificity. Human review is required before treating conclusions as final.

## Test cases

Positive: a unique local product is reported only for the supplied reference. Negative: an additional plausible product or no background database search prevents a genome-wide specificity claim.

These acceptance scenarios are not execution claims; actual results belong in framework test reports.


---

---
name: protein-functional-annotation
description: "Evaluate protein function from validated sequences, curated records, domains and primary experimental evidence."
license: MIT
metadata:
  version: "0.1.0"
  priority: "P1"
  provenance: "original-arf"
---

# protein-functional-annotation

## Required inputs

Protein sequence/identifier/version, organism, query coverage, supplied annotation/search/domain outputs and the functional question.

## Method

1. Validate sequence identity, completeness, isoform and coding provenance before interpreting hits.
2. Separate experimentally supported annotations from curated inference and automated prediction. Trace evidence tags and primary studies.
3. Assess domain architecture, active-site/context conservation, alignment coverage, paralogs, localization and incompatible evidence.
4. Assign the narrowest supported function and propose discriminating validation where predictions remain uncertain.

## Expected outputs

Annotation table with accession/version, evidence type, feature coordinates, source/DOI, support level, contradictions and limitations.

## Verification and tools

Use official UniProt/InterPro or other vetted tools only when available and authorized; record their database/tool versions. Do not invent database hits.

When invoking a supported local operation, run `python tools/arf.py analyze OP input.json --output fresh.json` from the ARF root using the documented schema. Inspect help/fixtures before constructing input. Preserve raw inputs and write derived data separately. If execution is unavailable, report that limitation.

## Failure and escalation

Stop specific functional claims if sequence identity or essential evidence is missing; report a broader hypothesis if justified.

## Limitations

Sequence similarity or a shared domain alone does not prove identical substrate, pathway role or experimental activity. Human review is required before treating conclusions as final.

## Test cases

Positive: an experimentally studied ortholog is cited with qualified transfer limits. Negative: a conserved generic domain is not enough to assign a precise enzymatic substrate.

These acceptance scenarios are not execution claims; actual results belong in framework test reports.


---

---
name: reading-frame-validation
description: "Check whether a supplied coding sequence and annotation support the intended reading frame and translation."
license: MIT
metadata:
  version: "0.1.0"
  priority: "P1"
  provenance: "original-arf"
---

# reading-frame-validation

## Required inputs

Sequence, complete/partial CDS status, reference annotation, strand, codon start/frame, genetic code and expected boundaries.

## Method

1. Establish frame and genetic code from evidence rather than selecting the longest convenient open reading frame.
2. Check coding length modulo three after documented offsets, start/terminal expectations, internal stops and ambiguous codons.
3. Compare translation with annotated protein when available and inspect discrepancies in raw sequence/alignment evidence.
4. Report verified scope, frame conflicts and unresolved positions; preserve original sequence and coordinates.

## Expected outputs

Frame/translation QC with code, offset, strand, length, stop positions, ambiguous codons and annotation comparison.

## Verification and tools

Use `frame` for its documented standard-code plus-strand contiguous-CDS scope. Independently check a small codon example; unsupported codes require explicit alternative tooling.

When invoking a supported local operation, run `python tools/arf.py analyze OP input.json --output fresh.json` from the ARF root using the documented schema. Inspect help/fixtures before constructing input. Preserve raw inputs and write derived data separately. If execution is unavailable, report that limitation.

## Failure and escalation

Block downstream coding interpretation on unexplained frameshifts, internal stops, uncertain CDS boundaries or incompatible code.

## Limitations

A divisible length is necessary in some contexts but not sufficient to establish the biological reading frame. Partial CDS need different boundary expectations. Human review is required before treating conclusions as final.

## Test cases

Positive: synthetic complete table-1 CDS `ATGGCTTAA` translates to Met-Ala-stop. Negative: `ATGTAAGCT` contains an internal stop under that assumption; silently shifting frame is unacceptable.

These acceptance scenarios are not execution claims; actual results belong in framework test reports.


---

---
name: reference-sequence-validation
description: "Verify that a proposed reference is identifiable, versioned and biologically appropriate for the planned sequence analysis."
license: MIT
metadata:
  version: "0.1.0"
  priority: "P1"
  provenance: "original-arf"
---

# reference-sequence-validation

## Required inputs

Reference accession.version or local provenance, sequence/hash, organism/strain/locus, annotation, intended coordinates and study requirements.

## Method

1. Verify record identity/version and compare retrieved or saved metadata against expected organism, locus and molecule.
2. Inspect completeness, annotation, assembly/contig context, strand and CDS/translation-table information needed by the task.
3. Confirm local sequence bytes or declared normalization match the referenced record; preserve a hash and retrieval time.
4. Assess suitability for the query samples and record differences between historical and current versions.

## Expected outputs

Reference acceptance record with source/version, hash, relevant annotations, suitability rationale and unresolved mismatches.

## Verification and tools

Use `reference` for supported identity/consistency checks. Retrieve the exact authoritative record where authorized; an identifier regex is insufficient.

When invoking a supported local operation, run `python tools/arf.py analyze OP input.json --output fresh.json` from the ARF root using the documented schema. Inspect help/fixtures before constructing input. Preserve raw inputs and write derived data separately. If execution is unavailable, report that limitation.

## Failure and escalation

Do not proceed with coordinate-dependent variants when reference identity, version or annotation is inconsistent. Keep alternative candidates separate.

## Limitations

A well-formed or popular reference may be incomplete, misannotated or inappropriate for the organism/strain or locus. Human review is required before treating conclusions as final.

## Test cases

Positive: a provenance-backed sequence and accession.version agree with the requested locus. Negative: a correct-looking accession paired with a different sequence hash or organism is rejected for that analysis.

These acceptance scenarios are not execution claims; actual results belong in framework test reports.


---

---
name: reproducibility-audit
description: "Audit whether a computational research result can be traced and rerun from its inputs, methods, software and reference versions."
license: MIT
metadata:
  version: "0.1.0"
  priority: "P0"
  provenance: "original-arf"
---

# reproducibility-audit

## Required inputs

Input/output artifacts, commands or scripts, environment/dependency records, reference/database identities, seeds, expected results and permissible execution scope.

## Method

1. Inventory raw inputs without changing them; compute hashes and verify sample IDs, file formats and reference versions.
2. Trace the pipeline from input to reported result, including preprocessing, filtering, stochastic steps, dependencies and external service snapshots.
3. Rerun authorized deterministic steps in an isolated output directory using documented commands. Compare scientific payloads separately from timestamps and absolute paths.
4. Classify exact replication, scientifically equivalent result, discrepancy or not executable. Identify the first divergent stage and preserve evidence.

## Expected outputs

Audit report with artifact manifest, command/environment record, rerun comparison, discrepancies, unresolved dependencies and acceptance decision.

## Verification and tools

Use supported hash/manifest utilities and the benchmark runner; preserve actual stdout/errors and exit status. A repeated identical fixture run proves only that tested computation.

## Failure and escalation

Stop when raw input provenance is missing, reference versions conflict or rerunning would expose private data or modify originals.

## Limitations

Reproducibility is not biological validity; a consistently wrong algorithm remains wrong. External databases may change between retrievals. Scientific conclusions remain provisional until human review.

## Test cases

Positive: a local deterministic fixture reproduces the expected scientific payload in a fresh directory. Negative: a silently replaced reference hash or missing preprocessing command prevents an exact-reproduction claim.

These are acceptance scenarios; actual execution status is recorded separately in the framework test reports.


---

---
name: research-code-review
description: "Review research code for scientific correctness, data handling, reproducibility and meaningful verification."
license: MIT
metadata:
  version: "0.1.0"
  priority: "P3"
  provenance: "original-arf"
---

# research-code-review

## Required inputs

Code/version/diff, scientific method specification, sample inputs, expected outputs, environment/dependency records and review scope.

## Method

1. Trace the scientific assumptions and data transformations through actual code, including coordinate systems, strand/frame, identifiers and units.
2. Inspect missingness, ambiguity, error handling, stochastic seeds, dependency versions, reference provenance and raw-data protection.
3. Design or run focused tests using independent expected values and edge cases that could change conclusions; inspect network/file side effects.
4. Report actionable findings with exact locations, consequences, reproduction evidence and proposed fixes, separating observed defects from unverified concerns.

## Expected outputs

Prioritized review, executed-test evidence, scientific-method concerns, reproducibility gaps and acceptance recommendation.

## Verification and tools

Use actual test commands in an isolated scope and retain exit/output evidence. Review upstream scripts/hooks/dependencies before execution; code comments are not proof of behavior.

For supported local calculations, inspect `python tools/arf.py --help` and use documented schemas from the repository root. Record actual actions and tool results; unavailable execution remains unverified.

## Failure and escalation

Escalate unsupported algorithms, silent data loss, reference/frame errors, unbounded uploads or irreproducible dependencies before trusting results.

## Limitations

Passing tests cover the tested domain; tests that merely repeat implementation logic are weak evidence of scientific correctness. Keep raw research data private and unchanged unless the user explicitly authorizes the relevant action.

## Test cases

Positive: a leading-zero ID regression is reproduced with a string-preservation test. Negative: a test asserting only that a result file exists cannot validate its biological calculations.

These are acceptance scenarios, not self-reported passes. Actual execution status belongs in test reports.


---

---
name: research-file-organization
description: "Organize research files with explicit inventories, provenance and reversible mappings while protecting original data."
license: MIT
metadata:
  version: "0.1.0"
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


---

---
name: research-gap-identification
description: "Identify defensible research gaps from a mapped body of evidence rather than from unsupported claims of novelty."
license: MIT
metadata:
  version: "0.1.0"
  priority: "P2"
  provenance: "original-arf"
---

# research-gap-identification

## Required inputs

Research scope, completed search log, evidence map, competing findings, methodological constraints and practical research priorities.

## Method

1. Define the searched domain and coverage so absence claims have a bounded meaning.
2. Distinguish evidence absence, inconsistency, measurement limits, untested mechanisms, population gaps and translation/replication gaps.
3. Test each proposed gap against adjacent terminology, negative results and relevant alternative systems; link it to explicit sources.
4. Rank gaps by consequence, tractability, discriminatory value and resources, labeling novelty as provisional when coverage is incomplete.

## Expected outputs

Gap table with supporting evidence/search boundary, uncertainty, candidate question, value, feasibility and next verification search.

## Verification and tools

Check the strongest novelty statement against current primary literature and record what was inaccessible. A missing search hit is not proof no work exists.

Use actual available tools and retain execution records. For supported offline operations, inspect `python tools/arf.py --help` and the documented input schema from the ARF repository root. Do not substitute an imagined calculation or tool run.

## Failure and escalation

Escalate when a gap depends on incomplete or ambiguous terminology; narrow the claim instead of asserting universal absence.

## Limitations

Novelty and scientific importance differ. An unstudied question may be infeasible or uninformative. Scientific conclusions require human review.

## Test cases

Positive: conflicting well-described findings yield a specific replication/mechanism gap. Negative: no hit from one query cannot justify 'this has never been studied'.

These scenarios define acceptance behavior; consult executed test reports for validation status.


---

---
name: research-progress-review
description: "Assess current research progress against evidence-based milestones and produce a prioritized, feasible next-action plan."
license: MIT
metadata:
  version: "0.1.0"
  priority: "P2"
  provenance: "original-arf"
---

# research-progress-review

## Required inputs

Project aims, dated milestones, completed artifacts/results, current tasks/resources, blockers and upcoming commitments.

## Method

1. Establish a dated baseline and distinguish planned, started, completed and independently verified work.
2. Map each milestone to observable evidence and identify unresolved scientific, technical and operational dependencies.
3. Evaluate whether new evidence changes the hypothesis or plan; retain failed/negative results and challenge unsupported progress claims.
4. Prioritize a small set of next actions by information value, dependency, effort and deadline, assigning owners only when known.

## Expected outputs

Progress report with verified milestones, evidence links, blockers, revised priorities and concrete next acceptance criteria.

## Verification and tools

Check artifacts rather than treating status labels or agent summaries as proof of completion. Preserve the date and assumptions behind the plan.

Use actual available tools and retain execution records. For supported offline operations, inspect `python tools/arf.py --help` and the documented input schema from the ARF repository root. Do not substitute an imagined calculation or tool run.

## Failure and escalation

Mark a milestone unverified if its acceptance evidence is missing; escalate decisions requiring unavailable resources or researcher input.

## Limitations

A plan is a forecast, not a promise. Do not invent collaborator commitments or silently close unresolved work. Scientific conclusions require human review.

## Test cases

Positive: a reproducible analysis artifact supports a completed computational milestone. Negative: a configuration file alone does not establish a validated assay or completed research result.

These scenarios define acceptance behavior; consult executed test reports for validation status.


---

---
name: research-proposal-development
description: "Develop an evidence-based research proposal with testable aims, feasible design, risks and measurable milestones."
license: MIT
metadata:
  version: "0.1.0"
  priority: "P2"
  provenance: "original-arf"
---

# research-proposal-development

## Required inputs

Research question, funder/format constraints, available evidence, resources/timeline, preliminary results if any and evaluation criteria.

## Method

1. Define significance and a bounded evidence-supported gap; avoid declaring novelty from incomplete searches.
2. Construct aims with hypotheses, outcomes, controls, replication and analysis plans that match available resources.
3. Identify dependencies, failure modes and alternative strategies, distinguishing actual preliminary data from proposed or illustrative outcomes.
4. Create a realistic milestone plan and explain what each result would establish or leave unresolved.

## Expected outputs

Proposal draft, aims/design matrix, evidence ledger, feasibility/risk plan and milestone criteria.

## Verification and tools

Review literature claims and methodological feasibility independently where possible; check that each aim has a measurable outcome and interpretation plan.

Use actual available tools and retain execution records. For supported offline operations, inspect `python tools/arf.py --help` and the documented input schema from the ARF repository root. Do not substitute an imagined calculation or tool run.

## Failure and escalation

Flag unsupported preliminary claims, impossible resource assumptions or aims dependent on an unvalidated prerequisite.

## Limitations

A compelling rationale is not a feasibility demonstration. Do not invent budget quotes, approvals, collaborators or results. Scientific conclusions require human review.

## Test cases

Positive: a risky prerequisite has a stated milestone and alternative path. Negative: nonexistent preliminary data must not be manufactured to strengthen the application.

These scenarios define acceptance behavior; consult executed test reports for validation status.


---

---
name: research-report-generation
description: "Assemble a research report from traceable evidence, executed analyses and explicit limitations."
license: MIT
metadata:
  version: "0.1.0"
  priority: "P3"
  provenance: "original-arf"
---

# research-report-generation

## Required inputs

Reporting purpose/audience, source artifacts, evidence/claim ledger, actual execution logs, reporting period and required format.

## Method

1. Inventory sources and separate completed observations/results from predictions, interpretations, hypotheses and unverified work.
2. Organize the report around the research question, methods, findings, uncertainties and decisions; preserve negative results and contradictions.
3. Link each material claim to original data/artifact or verified publication, including DOI and short accessible supporting quotation where appropriate.
4. State what was implemented, executed, tested, unavailable and awaiting human review; provide actionable next checks.

## Expected outputs

Self-contained report, evidence/provenance appendix, unresolved issues and a clear status distinction for each deliverable.

## Verification and tools

Verify numbers, identities, methods and test statuses against originals. Use deterministic summaries where supported; inspect generated document artifacts if applicable.

For supported local calculations, inspect `python tools/arf.py --help` and use documented schemas from the repository root. Record actual actions and tool results; unavailable execution remains unverified.

## Failure and escalation

Do not present unexecuted workflows, inaccessible sources or simulated results as verified findings.

## Limitations

A report summarizes evidence but does not make it independent. Fluent synthesis must not hide contradictory data. Keep raw research data private and unchanged unless the user explicitly authorizes the relevant action.

## Test cases

Positive: an unsuccessful live lookup is recorded separately from passing offline fixtures. Negative: a tool configuration without execution evidence cannot be reported as a tested scientific capability.

These are acceptance scenarios, not self-reported passes. Actual execution status belongs in test reports.


---

---
name: research-task-management
description: "Convert a research objective or status update into trackable tasks with scientific acceptance criteria and dependencies."
license: MIT
metadata:
  version: "0.1.0"
  priority: "P3"
  provenance: "original-arf"
---

# research-task-management

## Required inputs

Research objective, existing task list, evidence/status artifacts, priorities, resources, deadlines and destination constraints.

## Method

1. Break work into concrete actions tied to questions, artifacts or decisions rather than vague activity labels.
2. Define completion evidence, dependencies, owner when known and realistic priority; distinguish experiments from administrative tasks.
3. Update status from actual evidence, retaining blocked/failed outcomes and reasons. Avoid treating an agent's promise as completion.
4. Present the next feasible actions and decisions; write to an external tracker only when the user's request authorizes that destination/action.

## Expected outputs

Task plan or authorized tracker update with dependencies, status evidence, acceptance criteria and next actions.

## Verification and tools

Reconcile task states with artifacts and check that blocked prerequisites prevent dependent completion claims.

For supported local calculations, inspect `python tools/arf.py --help` and use documented schemas from the repository root. Record actual actions and tool results; unavailable execution remains unverified.

## Failure and escalation

Escalate missing ownership or resource decisions only when they affect execution; do not invent deadlines or commitments.

## Limitations

Task completion does not equal scientific validation. No message to collaborators is authorized merely by creating a plan. Keep raw research data private and unchanged unless the user explicitly authorizes the relevant action.

## Test cases

Positive: a task to validate references is complete only with an audit artifact and resolved criteria. Negative: generating a script alone does not complete its analysis or validation task.

These are acceptance scenarios, not self-reported passes. Actual execution status belongs in test reports.


---

---
name: restriction-enzyme-analysis
description: "Predict restriction recognition sites on local DNA and assess cleavage only when verified definitions and a suitable external engine are available."
license: MIT
metadata:
  version: "0.1.0"
  priority: "P1"
  provenance: "original-arf"
---

# restriction-enzyme-analysis

## Required inputs

DNA sequence and topology, verified enzyme or supplied motif/cut definitions, strand conventions, methylation context and intended analysis.

## Method

1. Identify the provenance of recognition and cleavage definitions; do not invent enzyme properties or assume REBASE access.
2. Search both orientations as required, distinguish recognition intervals from cut positions and state coordinate conventions.
3. Use a separately vetted engine if cleavage/fragment prediction is required. With verified cut definitions, check total fragment length conservation and duplicate sites. Otherwise limit output to recognition sites.
4. Report ambiguity, methylation/reaction limitations and unmodeled enzyme behavior.

## Expected outputs

Recognition-site table, definition provenance, topology assumptions and assay limitations. Add cuts/fragments only when a suitable external calculation was actually executed and documented.

## Verification and tools

The core `restriction` operation scans supplied recognition motifs on linear DNA, including possible IUPAC matches. It does not calculate cleavage offsets, digest fragments or consult an enzyme database. Verify a recognition-site example manually; validate fragment conservation separately if an external digest engine is used.

When invoking a supported local operation, run `python tools/arf.py analyze OP input.json --output fresh.json` from the ARF root using the documented schema. Inspect help/fixtures before constructing input. Preserve raw inputs and write derived data separately. If execution is unavailable, report that limitation.

## Failure and escalation

Stop on unsupported topology, missing cleavage offsets or ambiguous recognition definitions rather than substituting defaults.

## Limitations

Recognition motifs alone do not establish actual digestion, star activity, methylation sensitivity or enzyme reaction performance. Human review is required before treating conclusions as final.

## Test cases

Positive: an explicitly supplied synthetic motif is found at its known recognition-site location. Negative: motif-only core output cannot be reported as a computed cleavage position or digestion pattern, even if a cut offset was supplied.

These acceptance scenarios are not execution claims; actual results belong in framework test reports.


---

---
name: sample-metadata-management
description: "Validate and maintain research sample metadata while preserving exact identifiers and experimental relationships."
license: MIT
metadata:
  version: "0.1.0"
  priority: "P3"
  provenance: "original-arf"
---

# sample-metadata-management

## Required inputs

Original sample sheet, schema/codebook, sample-ID rules, biological/technical replicate relationships, units and raw-file mappings.

## Method

1. Load identifiers as strings and preserve original values, including leading zeros and meaningful case.
2. Validate uniqueness and required fields; distinguish sample, biological unit, extraction, aliquot, library and measurement identifiers as appropriate.
3. Check parent-child relationships, batch/treatment fields, units, missingness and file links; report inconsistent mappings.
4. Propose a reversible normalization/correction map and create a derived table only within authorized scope.

## Expected outputs

Validated metadata table or issue report, codebook, identifier relationship map and change/provenance record.

## Verification and tools

Use `sample-ids` for supported integrity checks and verify exports retain identifiers as text. Reconcile expected versus observed sample counts.

For supported local calculations, inspect `python tools/arf.py --help` and use documented schemas from the repository root. Record actual actions and tool results; unavailable execution remains unverified.

## Failure and escalation

Stop affected joins when IDs collide, parent relationships are ambiguous or files cannot be assigned uniquely. Never merge on approximate identity silently.

## Limitations

A clean schema does not prove labels were applied correctly in the laboratory. Keep raw research data private and unchanged unless the user explicitly authorizes the relevant action.

## Test cases

Positive: samples `001` and `01` remain distinct and map to declared biological units. Negative: duplicate IDs or a numeric import that removes zeros must fail integrity review.

These are acceptance scenarios, not self-reported passes. Actual execution status belongs in test reports.


---

---
name: sanger-ab1-quality-control
description: "Review Sanger AB1 trace quality, base calls and mixed peaks using a vetted trace reader and original chromatogram."
license: MIT
metadata:
  version: "0.1.0"
  priority: "P1"
  provenance: "original-arf"
---

# sanger-ab1-quality-control

## Required inputs

Original AB1 files, sample IDs, sequencing direction/primer, expected target/reference, trace metadata and chosen quality/trimming criteria.

## Method

1. Preserve AB1 bytes and hash each input; inspect actual channel traces and base-call quality using a documented reader.
2. Examine signal saturation, baseline/noise, peak separation, mixed peaks and deterioration across the read. Record explicit trimming criteria and excluded intervals.
3. Compare forward/reverse reads where available, preserving orientation and reporting unresolved conflicts. Inspect variant-associated peaks in original trace context.
4. Produce derived sequence calls with uncertainty and an auditable trim/consensus record; keep raw data untouched.

## Expected outputs

Trace QC report, retained intervals, quality/mixed-peak findings, derived sequence provenance and unresolved calls.

## Verification and tools

An AB1 reader and trace visualization are optional external capabilities; verify installation/version before use. FASTA-only checks cannot substitute for chromatogram inspection.

When invoking a supported local operation, run `python tools/arf.py analyze OP input.json --output fresh.json` from the ARF root using the documented schema. Inspect help/fixtures before constructing input. Preserve raw inputs and write derived data separately. If execution is unavailable, report that limitation.

## Failure and escalation

If traces cannot be decoded or viewed, mark trace QC NOT TESTED. Do not assign confident bases or variants from a text sequence alone.

## Limitations

Mixed peaks can reflect several causes and are not automatically heterozygosity. Quality thresholds depend on instrument/context and must be explicit. Human review is required before treating conclusions as final.

## Test cases

Positive: a provided trace with a clear high-quality region yields a recorded retained interval. Negative: FASTA without AB1 cannot be declared chromatogram-validated; a mixed variant peak remains unresolved.

These acceptance scenarios are not execution claims; actual results belong in framework test reports.


---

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


---

---
name: scientific-peer-review
description: "Perform a skeptical scientific review of a study, analysis or research conclusion with actionable evidence-based findings."
license: MIT
metadata:
  version: "0.1.0"
  priority: "P0"
  provenance: "original-arf"
---

# scientific-peer-review

## Required inputs

Original evidence, methods, claims, target review scope and any journal or project criteria; prior reviewer conclusions should initially be withheld when feasible.

## Method

1. Read original evidence before other agents' conclusions. Identify the strongest claim and the evidence required to support it.
2. Assess experimental design, controls, reference validity, statistics, reproducibility and alternative explanations. Trace findings to exact artifacts or passages.
3. Separate major validity issues from correctable reporting gaps and editorial preferences. For each, explain consequence and a feasible resolution.
4. After independent assessment, compare reviews, log disagreements and resolve them against evidence. Request actual host delegation when an independent agent review materially helps and is available.

## Expected outputs

Prioritized review with evidence locations, impact, requested correction, unresolved disagreements and a provisional acceptance recommendation.

## Verification and tools

Reproduce critical calculations with supported deterministic tools where inputs permit. Record whether review was a separate agent run or a single-model role pass.

## Failure and escalation

Escalate unsupported central claims, contradictory primary evidence, missing critical controls and unavailable raw data. Do not certify conclusions as final.

## Limitations

Agreement among reviewers does not validate a result. Do not invent faults merely to sound skeptical or demand irrelevant experiments. Scientific conclusions remain provisional until human review.

## Test cases

Positive: a missing negative control produces a specific validity concern and remedy. Negative: a stylistic preference cannot justify rejection or be described as a demonstrated methodological failure.

These are acceptance scenarios; actual execution status is recorded separately in the framework test reports.


---

---
name: scientific-presentation
description: "Plan and draft a scientific talk or slide narrative grounded in verified research evidence and audience needs."
license: MIT
metadata:
  version: "0.1.0"
  priority: "P2"
  provenance: "original-arf"
---

# scientific-presentation

## Required inputs

Audience, duration, purpose, venue constraints, research evidence/results, reusable figures and speaker priorities.

## Method

1. Choose one defensible central message and organize question, approach, findings, limitations and next steps around it.
2. Select evidence appropriate to the audience without deleting uncertainty or changing the comparison; preserve figure units and sample sizes.
3. Draft concise slide content and speaker notes, citing primary sources and distinguishing proposed work from completed results.
4. Review timing, figure legibility and likely questions; prepare backup evidence for contentious claims.

## Expected outputs

Slide/story outline or presentation artifact, speaker notes, source list and an anticipated-question checklist.

## Verification and tools

Cross-check every number/figure with source data and inspect rendered slides if an artifact is generated. Do not claim a deck was rendered when only an outline exists.

Use actual available tools and retain execution records. For supported offline operations, inspect `python tools/arf.py --help` and the documented input schema from the ARF repository root. Do not substitute an imagined calculation or tool run.

## Failure and escalation

Pause unsupported claims or inaccessible figure reproduction; request the relevant original evidence rather than inventing visuals.

## Limitations

A presentation compresses detail but must retain qualifications that change the scientific conclusion. Scientific conclusions require human review.

## Test cases

Positive: a prediction slide is explicitly labeled and linked to its assumptions. Negative: a simulated result cannot be presented as an experimental finding or a completed validation.

These scenarios define acceptance behavior; consult executed test reports for validation status.


---

---
name: scientific-visualization
description: "Create or review scientific figures that faithfully represent data, uncertainty, units and biological replication."
license: MIT
metadata:
  version: "0.1.0"
  priority: "P2"
  provenance: "original-arf"
---

# scientific-visualization

## Required inputs

Data with provenance, intended comparison/message, experimental units, variable types/units, uncertainty definitions and publication/display constraints.

## Method

1. Choose a plot that exposes the relevant comparison and distribution; distinguish individual observations from summaries.
2. Preserve scales, denominators, units, missingness and group sizes. Label whether uncertainty is SD, SE, CI or another quantity.
3. Generate figures with reproducible plotting code and accessible labels/colors; avoid visual encodings that imply unsupported precision.
4. Inspect the rendered artifact, verify plotted values against the data and add a caption describing methods, units and limitations.

## Expected outputs

Figure artifact, source data/code, reproducibility metadata and a self-contained caption.

## Verification and tools

Use a vetted plotting engine when available and inspect the actual image. Numeric summaries can use `summary` within its documented scope; never hand-draw scientific values from memory.

Use actual available tools and retain execution records. For supported offline operations, inspect `python tools/arf.py --help` and the documented input schema from the ARF repository root. Do not substitute an imagined calculation or tool run.

## Failure and escalation

Stop on unknown units, ambiguous uncertainty or inconsistent group definitions. Mark any illustrative schematic distinctly from measured data.

## Limitations

Good visual design cannot repair biased sampling or pseudoreplication. Axis choices must not exaggerate or conceal the finding. Scientific conclusions require human review.

## Test cases

Positive: plotted sample points and a clearly labeled interval match the supplied data. Negative: an unlabeled error bar or truncated axis that materially misleads the comparison must be corrected.

These scenarios define acceptance behavior; consult executed test reports for validation status.


---

---
name: sequence-alignment-validation
description: "Validate a supplied sequence alignment for preserved identities, coordinate mapping and biologically plausible comparison."
license: MIT
metadata:
  version: "0.1.0"
  priority: "P1"
  provenance: "original-arf"
---

# sequence-alignment-validation

## Required inputs

Unaligned originals, aligned output, molecule type, reference identity, aligner/version/parameters and intended downstream analysis.

## Method

1. Match alignment records to original IDs and confirm each aligned sequence removes to its original ungapped sequence under documented normalization.
2. Check equal alignment widths, legal gaps/alphabet, empty columns and missing/duplicate records.
3. Inspect low-complexity regions, end gaps, poorly aligned blocks, strand and codon context where relevant; retain a reference-coordinate map.
4. Evaluate whether ambiguous regions should be excluded by a declared rule and document the effect on downstream claims.

## Expected outputs

Alignment QC, preserved identifier mapping, reference/alignment coordinate map, questionable regions and justified exclusions.

## Verification and tools

Use `alignment` for supported structural/reference checks; it is not an aligner or proof of homology. Its reference round-trip check does not validate every sample against an unaligned original; explicitly compare those originals separately. Compare sensitive conclusions with an appropriate alternative alignment if warranted.

When invoking a supported local operation, run `python tools/arf.py analyze OP input.json --output fresh.json` from the ARF root using the documented schema. Inspect help/fixtures before constructing input. Preserve raw inputs and write derived data separately. If execution is unavailable, report that limitation.

## Failure and escalation

Block variant or phylogenetic inference when original sequences fail round-trip checks, orientation is uncertain or critical mapping is ambiguous.

## Limitations

Equal widths and high similarity do not prove biological alignment correctness. Coding alignments need frame-aware review. Human review is required before treating conclusions as final.

## Test cases

Positive: adding alignment gaps preserves each original ungapped sequence and IDs. Negative: a dropped sample or substituted base in the aligned output is detected rather than accepted as alignment.

These acceptance scenarios are not execution claims; actual results belong in framework test reports.


---

---
name: statistical-analysis
description: "Conduct or plan reproducible statistical analyses that match the biological design and report effect sizes and uncertainty."
license: MIT
metadata:
  version: "0.1.0"
  priority: "P2"
  provenance: "original-arf"
---

# statistical-analysis

## Required inputs

Question/hypotheses, original data and codebook, experimental units, design, planned comparisons, missingness/exclusions and available vetted software.

## Method

1. Validate data and design assumptions before fitting a model; preserve raw values and sample identities.
2. Specify estimand, method, contrast, uncertainty calculation, multiplicity handling and sensitivity analyses with rationale.
3. Execute analyses in an appropriate documented statistical engine with versioned code, parameters and seeds; inspect model diagnostics.
4. Report effect sizes, intervals and test statistics with sample sizes and limitations, separating exploratory from planned inference.

## Expected outputs

Analysis script, environment/parameter record, derived results, diagnostics, sensitivity findings and evidence-limited interpretation.

## Verification and tools

The core `statistics` operation is a structured review gate; `summary` supports only its documented descriptive calculations. Neither substitutes for a full inferential engine.

Use actual available tools and retain execution records. For supported offline operations, inspect `python tools/arf.py --help` and the documented input schema from the ARF repository root. Do not substitute an imagined calculation or tool run.

## Failure and escalation

Do not fabricate p-values, fit results or power estimates when the required data/engine is absent. Resolve pairing, clustering and unit ambiguity first.

## Limitations

Statistical significance is not effect importance or causality; non-significance is not equivalence or proof of no effect. Scientific conclusions require human review.

## Test cases

Positive: paired observations retain pairing and report an appropriate effect estimate. Negative: pooled technical replicates are not analyzed as independent biological units; unsupported inferential numbers stay NOT COMPUTED.

These scenarios define acceptance behavior; consult executed test reports for validation status.


---

---
name: statistical-assumption-validation
description: "Assess whether an intended or reported statistical inference satisfies design and model assumptions before interpreting p-values or intervals."
license: MIT
metadata:
  version: "0.1.0"
  priority: "P0"
  provenance: "original-arf"
---

# statistical-assumption-validation

## Required inputs

Raw/summary data as available, experimental unit, grouping/pairing, model and hypothesis, sample sizes, exclusions, multiplicity and diagnostic outputs.

## Method

1. Identify the independent biological unit and repeated/nested measurements before choosing an inferential sample size.
2. Match method to outcome scale and design. Assess independence, distributional/residual assumptions, variance structure, model specification and missingness as applicable.
3. Inspect diagnostics and sensitivity analyses in context. A non-significant diagnostic test does not prove an assumption, especially with small samples.
4. Check effect size, uncertainty, planned versus exploratory testing, multiplicity and causal scope; recommend a justified alternative when assumptions fail.

## Expected outputs

Assumption checklist with evidence, unmet/unknown conditions, likely consequences, defensible alternatives and limits on the conclusion.

## Verification and tools

The `statistics` operation checks documented structured reporting/design conditions; it is not a universal model-diagnostic engine. Use a vetted statistical engine for fitted models and retain its code/version.

For a supported offline check, run `python tools/arf.py analyze OP input.json --output fresh.json` from the ARF repository root, replacing OP with the operation named below and using its documented input schema. Inspect CLI help and existing fixtures; do not guess fields. In a host without these tools, disclose that execution is unavailable.

## Failure and escalation

Do not approve inference if biological replication, pairing or model inputs are unknown. Avoid silently switching tests after viewing results.

## Limitations

Small n, pseudoreplication and selective analysis cannot be fixed by choosing a convenient p-value threshold. Scientific conclusions remain provisional until human review.

## Test cases

Positive: paired before/after measurements are analyzed with pairing preserved. Negative: three technical reads from each of two plants are not six independent plants; p > 0.05 alone does not establish equivalence.

These are acceptance scenarios; actual execution status is recorded separately in the framework test reports.


---

---
name: systematic-literature-review
description: "Develop and execute a reproducible systematic literature review protocol with transparent screening and synthesis decisions."
license: MIT
metadata:
  version: "0.1.0"
  priority: "P2"
  provenance: "original-arf"
---

# systematic-literature-review

## Required inputs

Review question, eligible study designs/populations/outcomes, resources, database access, date limits, team/reviewer arrangement and planned synthesis.

## Method

1. Define the protocol before screening: research question, inclusion/exclusion rules, databases, complete queries, duplicate handling, extraction fields and bias appraisal.
2. Run and preserve reproducible searches; distinguish records, reports and studies. Track duplicates, screening stages, exclusion reasons and inaccessible sources.
3. Use independent screening/extraction where practical and actually available, recording disagreements and adjudication. Do not label one model's repeated pass independent.
4. Synthesize compatible evidence with explicit heterogeneity and risk-of-bias assessment; document protocol deviations and avoid quantitative pooling when unjustified.

## Expected outputs

Protocol, complete search/screening logs, study-level extraction table, selection counts, bias assessment and qualified synthesis.

## Verification and tools

Reconcile counts through every selection stage. Verify included studies and decisive claims against primary sources; preserve search exports and dates.

Use actual available tools and retain execution records. For supported offline operations, inspect `python tools/arf.py --help` and the documented input schema from the ARF repository root. Do not substitute an imagined calculation or tool run.

## Failure and escalation

Do not call a review systematic when searches, screening criteria or source coverage cannot be reconstructed. Mark uncompleted stages explicitly.

## Limitations

A systematic process cannot eliminate publication bias or repair invalid studies. Meta-analysis requires a justified design and statistical engine. Scientific conclusions require human review.

## Test cases

Positive: duplicate reports from one study remain linked to one study-level extraction. Negative: a convenient first-page search with no exclusion log is not reported as an exhaustive systematic review.

These scenarios define acceptance behavior; consult executed test reports for validation status.
