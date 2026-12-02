# Scientific output-format audit

All 44 canonical skill and 12 portable agent Expected outputs sections before reporting integration. Original text and hashes are retained below.

HTML is a task-level human-readable companion when filtering, comparison, coordinate inspection or evidence navigation has practical value. Native files and machine-readable contracts remain authoritative.

Phases describe implementation order, not proof of execution. External trace/tree viewers require verified input and capability.

## Canonical skills

### academic-writing-improvement

**Original expected outputs:** Edited passage with concise rationale for meaning-sensitive changes and unresolved scientific questions.

**Format decision:** native. Markdown or DOCX edited text and rationale.

**Components:** revision notes.

**Preserved companions:** JSON change ledger.

**Reason and phase:** A short edit gains little from an interactive report. Phase 1.

### accession-number-validation

**Original expected outputs:** Accession audit table with original identifier, database, version, returned identity, organism/locus comparison and disposition.

**Format decision:** html. Reference identity and acceptance.

**Components:** reference table.

**Preserved companions:** JSON records; CSV accession audit; original database records.

**Reason and phase:** Compare multiple versioned records and unresolved identities. Phase 2.

### amino-acid-variant-analysis

**Original expected outputs:** Codon-level consequence table, protein position, amino acids, reference mapping, supported classification and uncertainties.

**Format decision:** html. Codons and consequence classifications.

**Components:** codon comparison; variant map.

**Preserved companions:** JSON results; CSV consequences; protein FASTA.

**Reason and phase:** Inspect sample and reference coordinates together. Phase 2.

### blast-search-and-interpretation

**Original expected outputs:** Hit assessment with parameters, competing explanations, restricted interpretation, database limitations and next validation steps.

**Format decision:** html. Hit assessment and competing interpretations.

**Components:** sortable hit table.

**Preserved companions:** JSON search parameters and hits; native BLAST output.

**Reason and phase:** Compare coverage and identity without hiding competing hits. Phase 2.

### citation-verification

**Original expected outputs:** Claim-by-citation matrix with DOI when available, exact short quotation and locator, access level, support classification and suggested corrections.

**Format decision:** html. Claim support and corrections.

**Components:** evidence matrix.

**Preserved companions:** JSON claim-source ledger; CSV matrix.

**Reason and phase:** Filter unresolved claims while retaining quotations and locators. Phase 2.

### claim-evidence-mapping

**Original expected outputs:** Versioned ledger with claim IDs, evidence IDs, source/DOI or artifact hash, short accessible quotation, support strength, counterevidence and next verification action.

**Format decision:** html. Claims, counterevidence and actions.

**Components:** evidence matrix.

**Preserved companions:** JSON versioned ledger; CSV matrix.

**Reason and phase:** Trace every claim across supporting and conflicting evidence. Phase 2.

### critical-paper-reading

**Original expected outputs:** Structured reading note covering question, design, evidence map, methodological strengths/weaknesses, alternative explanations and prioritized questions.

**Format decision:** conditional. Evidence and methodological critique.

**Components:** evidence matrix; prioritized findings.

**Preserved companions:** Markdown reading note; JSON evidence ledger.

**Reason and phase:** HTML helps multi-study comparison; one reading note can remain Markdown. Phase 2.

### data-integrity-validation

**Original expected outputs:** Integrity report with affected original IDs/rows, severity, expected/observed values, hashes, exclusions and a documented correction proposal.

**Format decision:** html. Affected records, severity and correction proposals.

**Components:** filterable issue table.

**Preserved companions:** JSON checks and hashes; CSV affected rows; original dataset.

**Reason and phase:** Locate discrepancies while preserving exact identifiers. Phase 2.

### doi-validation

**Original expected outputs:** DOI audit table with supplied and normalized identifier, metadata comparisons, source provenance, status, reasons and unresolved checks.

**Format decision:** html. DOI metadata and unresolved checks.

**Components:** reference table.

**Preserved companions:** JSON lookup evidence; CSV DOI audit.

**Reason and phase:** Compare metadata status separately from semantic claim support. Phase 2.

### experimental-design-review

**Original expected outputs:** Design review with unit/replicate map, control matrix, confounders, analysis compatibility, priority changes and provisional acceptance.

**Format decision:** html. Units, controls and design limitations.

**Components:** control matrix; design diagram when supported.

**Preserved companions:** JSON design and assumptions; CSV groups/replicates; Markdown protocol.

**Reason and phase:** Expose treatment units and missing controls together. Phase 2.

### fasta-quality-control

**Original expected outputs:** Per-record QC summary, file hash, preserved IDs, issues and disposition for downstream use.

**Format decision:** html. Per-record QC and disposition.

**Components:** sequence table; QC findings.

**Preserved companions:** JSON QC; original FASTA; derived FASTA only after authorized transformation.

**Reason and phase:** Inspect ambiguous records without replacing sequence artifacts. Phase 2.

### hypothesis-development

**Original expected outputs:** Hypothesis set, rationale/evidence map, competing explanations, discriminating predictions and initial decision criteria.

**Format decision:** conditional. Competing hypotheses and discriminating predictions.

**Components:** evidence matrix; decision table.

**Preserved companions:** Markdown hypotheses; JSON evidence and criteria.

**Reason and phase:** HTML helps comparison of several hypotheses; brief rationale remains Markdown. Phase 2.

### in-silico-pcr

**Original expected outputs:** Predicted product table, sequence or hash, primer-site coordinates, matching assumptions and unresolved ambiguity.

**Format decision:** html. Predicted products and matching assumptions.

**Components:** primer/product map; product table.

**Preserved companions:** JSON parameters/results; CSV products; amplicon FASTA when produced.

**Reason and phase:** Relate predicted products to template coordinates and orientation. Phase 2.

### laboratory-record-management

**Original expected outputs:** Structured experiment record, linked artifact inventory, missing-information list and auditable correction history.

**Format decision:** native. Structured experiment record and correction history.

**Components:** artifact inventory.

**Preserved companions:** Markdown or DOCX record; CSV/Excel inventory; JSON changes.

**Reason and phase:** Preserve the editable laboratory record as the primary artifact. Phase 1.

### manuscript-review

**Original expected outputs:** Review memo, annotated issue list, cross-section consistency findings and unresolved evidence requests.

**Format decision:** conditional. Prioritized issues and evidence requests.

**Components:** finding table; evidence matrix.

**Preserved companions:** Markdown or DOCX review; JSON issue ledger.

**Reason and phase:** A long review benefits from severity filters; short feedback does not. Phase 2.

### manuscript-writing

**Original expected outputs:** Coherent manuscript draft, reference/claim ledger, unresolved-data questions and a revision checklist.

**Format decision:** native. Manuscript and revision checklist.

**Components:** claim ledger as optional companion.

**Preserved companions:** DOCX or Markdown manuscript; JSON claim ledger; bibliography native format.

**Reason and phase:** The editable manuscript remains the requested deliverable. Phase 1.

### microbial-taxonomy-interpretation

**Original expected outputs:** Qualified identification statement with marker/database context, competing taxa, confidence rationale and unresolved limitations.

**Format decision:** conditional. Qualified identification and competing taxa.

**Components:** comparison table; evidence matrix.

**Preserved companions:** Markdown identification statement; JSON evidence and parameters.

**Reason and phase:** HTML helps competing-hit review without implying definitive taxonomy. Phase 2.

### ncbi-database-search

**Original expected outputs:** Search log, candidate records with accession.version and selection rationale, retrieved artifacts and unresolved record-identity questions.

**Format decision:** html. Candidate records and selection rationale.

**Components:** searchable reference table.

**Preserved companions:** JSON query log and candidate records; native GenBank/FASTA.

**Reason and phase:** Keep accession versions and retrieval boundaries visible. Phase 2.

### nucleotide-variant-analysis

**Original expected outputs:** Variant table with sample, reference.version, position/interval, alleles, mapping/quality evidence and unresolved calls.

**Format decision:** html. Variants, coordinates and unresolved calls.

**Components:** variant table; nucleotide map.

**Preserved companions:** JSON results; CSV variants; native alignment/read evidence.

**Reason and phase:** Compare variants and reference coordinates with explicit uncertainty. Phase 2.

### pcr-troubleshooting

**Original expected outputs:** Troubleshooting matrix linking observation, plausible cause, evidence, missing control, next discriminating step and expected interpretation.

**Format decision:** html. Ranked diagnostic actions and missing controls.

**Components:** troubleshooting table; decision branches when supplied.

**Preserved companions:** JSON observation-cause-action matrix; Markdown protocol.

**Reason and phase:** Filter plausible causes and preserve conditional diagnostic logic. Phase 2.

### phylogenetic-analysis

**Original expected outputs:** Tree files, alignment and provenance, model/support settings, annotated interpretation, sensitivity findings and unresolved branches.

**Format decision:** external. Tree interpretation and uncertain branches.

**Components:** tree visualization only from executed external analysis.

**Preserved companions:** Newick/Nexus tree; alignment FASTA; JSON settings/support; SVG/PDF figure.

**Reason and phase:** A renderer cannot infer a tree; preserve topology and support from actual analysis. Phase 4.

### primer-specificity-validation

**Original expected outputs:** Primer-pair assessment with target evidence, search settings/database date, candidate off-target products, unresolved cases and assay limitations.

**Format decision:** html. Target and off-target evidence with assay limitations.

**Components:** product map; candidate table.

**Preserved companions:** JSON search settings/results; CSV candidates; native search output.

**Reason and phase:** Separate local predictions, search coverage and experimental validation. Phase 2.

### protein-functional-annotation

**Original expected outputs:** Annotation table with accession/version, evidence type, feature coordinates, source/DOI, support level, contradictions and limitations.

**Format decision:** html. Feature annotations and evidence levels.

**Components:** feature table; evidence matrix.

**Preserved companions:** JSON annotations; CSV features; native protein records.

**Reason and phase:** Review coordinate and evidence consistency across annotations. Phase 2.

### reading-frame-validation

**Original expected outputs:** Frame/translation QC with code, offset, strand, length, stop positions, ambiguous codons and annotation comparison.

**Format decision:** html. Frame, translation and unresolved annotation.

**Components:** codon/translation table.

**Preserved companions:** JSON frame checks; source annotation; derived protein FASTA when valid.

**Reason and phase:** Expose strand/code assumptions before interpreting consequences. Phase 2.

### reference-sequence-validation

**Original expected outputs:** Reference acceptance record with source/version, hash, relevant annotations, suitability rationale and unresolved mismatches.

**Format decision:** html. Reference suitability and mismatches.

**Components:** reference table.

**Preserved companions:** JSON acceptance record; original GenBank/FASTA; hashes.

**Reason and phase:** Connect sequence identity, version and annotation acceptance. Phase 2.

### reproducibility-audit

**Original expected outputs:** Audit report with artifact manifest, command/environment record, rerun comparison, discrepancies, unresolved dependencies and acceptance decision.

**Format decision:** html. Execution, discrepancies and dependencies.

**Components:** artifact table; discrepancy matrix.

**Preserved companions:** JSON manifest/logs; native scripts/environment files; Markdown decision.

**Reason and phase:** Make actual execution and unavailable dependencies independently inspectable. Phase 3.

### research-code-review

**Original expected outputs:** Prioritized review, executed-test evidence, scientific-method concerns, reproducibility gaps and acceptance recommendation.

**Format decision:** conditional. Prioritized scientific and code findings.

**Components:** finding table; test-evidence table.

**Preserved companions:** Markdown review; JSON findings; native test logs.

**Reason and phase:** HTML helps large reviews; inline code comments remain in their native surface. Phase 3.

### research-file-organization

**Original expected outputs:** File inventory, organization plan or authorized reorganized files, path mapping and integrity verification.

**Format decision:** native. Inventory and reversible path plan.

**Components:** file inventory.

**Preserved companions:** CSV/Excel inventory; JSON hashes/path mapping; Markdown plan.

**Reason and phase:** File operations and path mappings should remain machine-readable. Phase 1.

### research-gap-identification

**Original expected outputs:** Gap table with supporting evidence/search boundary, uncertainty, candidate question, value, feasibility and next verification search.

**Format decision:** html. Research gaps and feasibility.

**Components:** evidence/decision table.

**Preserved companions:** JSON gap ledger; CSV candidates; Markdown rationale.

**Reason and phase:** Compare evidence boundaries and practical next searches. Phase 2.

### research-progress-review

**Original expected outputs:** Progress report with verified milestones, evidence links, blockers, revised priorities and concrete next acceptance criteria.

**Format decision:** html. Verified milestones, blockers and next actions.

**Components:** milestone table; evidence links.

**Preserved companions:** JSON milestone/evidence ledger; Markdown short update.

**Reason and phase:** Review actual research progress without building a framework dashboard. Phase 3.

### research-proposal-development

**Original expected outputs:** Proposal draft, aims/design matrix, evidence ledger, feasibility/risk plan and milestone criteria.

**Format decision:** native. Proposal, aims and feasibility plan.

**Components:** aims/design matrix as optional companion.

**Preserved companions:** DOCX or Markdown proposal; JSON evidence; CSV milestone criteria.

**Reason and phase:** A proposal is an editable narrative, with optional interactive evidence appendix. Phase 1.

### research-report-generation

**Original expected outputs:** Self-contained report, evidence/provenance appendix, unresolved issues and a clear status distinction for each deliverable.

**Format decision:** html. Integrated findings, limitations and provenance.

**Components:** combined scientific sections; evidence matrix; methods.

**Preserved companions:** JSON report companion; all native source artifacts; DOCX/PDF when requested.

**Reason and phase:** Integrate a research task once instead of creating a report per skill. Phase 3.

### research-task-management

**Original expected outputs:** Task plan or authorized tracker update with dependencies, status evidence, acceptance criteria and next actions.

**Format decision:** native. Task plan and authorized tracker update.

**Components:** dependency and acceptance table.

**Preserved companions:** Markdown plan or native tracker; JSON status evidence.

**Reason and phase:** Task management does not inherently need a standalone HTML report. Phase 1.

### restriction-enzyme-analysis

**Original expected outputs:** Recognition-site table, definition provenance, topology assumptions and assay limitations. Add cuts/fragments only when a suitable external calculation was actually executed and documented.

**Format decision:** html. Recognition sites and documented assay limits.

**Components:** recognition-site map; comparison table.

**Preserved companions:** JSON motif parameters/results; CSV sites; native digest output if executed.

**Reason and phase:** Keep motif recognition separate from verified cleavage/fragments. Phase 2.

### sample-metadata-management

**Original expected outputs:** Validated metadata table or issue report, codebook, identifier relationship map and change/provenance record.

**Format decision:** native. Metadata, codebook and ID relationships.

**Components:** optional issue table.

**Preserved companions:** CSV/Excel metadata; JSON codebook/change ledger; Markdown issues.

**Reason and phase:** The reusable dataset and identifier mapping are primary outputs. Phase 1.

### sanger-ab1-quality-control

**Original expected outputs:** Trace QC report, retained intervals, quality/mixed-peak findings, derived sequence provenance and unresolved calls.

**Format decision:** external. Trace quality, retained regions and unresolved calls.

**Components:** chromatogram only from decoded channels; quality and call table.

**Preserved companions:** Original AB1; decoded trace/quality JSON; derived FASTA; trim/correction ledger.

**Reason and phase:** FASTA cannot reconstruct traces; original and proposed calls must remain distinct. Phase 4.

### scientific-literature-search

**Original expected outputs:** Search log, deduplicated candidate bibliography, screening decisions, accessible-source summary and gaps requiring further search.

**Format decision:** html. Search and screening evidence.

**Components:** searchable bibliography; screening table.

**Preserved companions:** JSON query/retrieval log; CSV screening; RIS/BibTeX bibliography.

**Reason and phase:** Filter candidates while preserving reproducible search boundaries. Phase 2.

### scientific-peer-review

**Original expected outputs:** Prioritized review with evidence locations, impact, requested correction, unresolved disagreements and a provisional acceptance recommendation.

**Format decision:** html. Prioritized findings and required revisions.

**Components:** finding table; evidence matrix.

**Preserved companions:** JSON findings; Markdown or DOCX review letter.

**Reason and phase:** Navigate severity, evidence locations and unresolved disagreements. Phase 3.

### scientific-presentation

**Original expected outputs:** Slide/story outline or presentation artifact, speaker notes, source list and an anticipated-question checklist.

**Format decision:** native. Slides, speaker notes and questions.

**Components:** native slide figures.

**Preserved companions:** PPTX or requested presentation format; notes; source bibliography.

**Reason and phase:** HTML should not replace an explicitly requested presentation. Phase 1.

### scientific-visualization

**Original expected outputs:** Figure artifact, source data/code, reproducibility metadata and a self-contained caption.

**Format decision:** native. Scientific figure and caption.

**Components:** scientific plot from actual data.

**Preserved companions:** SVG/PDF/PNG figure; source CSV/JSON; plotting code; caption.

**Reason and phase:** Publication figures need standalone reproducible artifacts; HTML is optional context. Phase 1.

### sequence-alignment-validation

**Original expected outputs:** Alignment QC, preserved identifier mapping, reference/alignment coordinate map, questionable regions and justified exclusions.

**Format decision:** html. Alignment QC and coordinate mapping.

**Components:** color-coded alignment; variable-position table.

**Preserved companions:** Alignment FASTA; JSON coordinate map/QC; CSV exclusions.

**Reason and phase:** Inspect insertions and reference coordinates without inventing mapping. Phase 2.

### statistical-analysis

**Original expected outputs:** Analysis script, environment/parameter record, derived results, diagnostics, sensitivity findings and evidence-limited interpretation.

**Format decision:** html. Results, diagnostics and bounded interpretation.

**Components:** result table; figures from executed analysis.

**Preserved companions:** Native analysis code; CSV results; JSON parameters/diagnostics; SVG/PDF figures.

**Reason and phase:** Inspect estimates and uncertainty; the renderer does not fit statistical models. Phase 2.

### statistical-assumption-validation

**Original expected outputs:** Assumption checklist with evidence, unmet/unknown conditions, likely consequences, defensible alternatives and limits on the conclusion.

**Format decision:** html. Assumptions, evidence and defensible alternatives.

**Components:** assumption matrix.

**Preserved companions:** JSON assumption checks; Markdown analysis plan.

**Reason and phase:** Distinguish unmet conditions from missing evidence. Phase 2.

### systematic-literature-review

**Original expected outputs:** Protocol, complete search/screening logs, study-level extraction table, selection counts, bias assessment and qualified synthesis.

**Format decision:** html. Screening, study evidence and synthesis.

**Components:** searchable extraction and bias tables.

**Preserved companions:** JSON protocol/logs; CSV extraction/screening; RIS/BibTeX bibliography; Markdown protocol.

**Reason and phase:** Navigate a large evidence base while retaining the complete review records. Phase 2.

## Portable agents

### academic-mentor

**Original expected outputs:** Targeted explanation and feedback; explicit reasoning checkpoints; focused practice task or reading plan; progress review; next actions linked to observable learning outcomes.

**Format decision:** native. Task-level synthesis of assigned skill outputs; preserve requested native deliverables.

**Components:** decision table; evidence links; evidence matrix; evidence/decision table; milestone table; native slide figures; prioritized findings; revision notes.

**Preserved companions:** CSV candidates; JSON change ledger; JSON evidence and criteria; JSON evidence ledger; JSON gap ledger; JSON milestone/evidence ledger; Markdown hypotheses; Markdown rationale; Markdown reading note; Markdown short update; PPTX or requested presentation format; notes; source bibliography.

**Reason and phase:** Combine relevant skill contributions in one research-task report when comparison, evidence navigation or coordinate inspection adds value; keep concise advice and editable source artifacts native.. Phase 3.

### bioinformatics-specialist

**Original expected outputs:** QC findings; derived alignments or variant tables as applicable; explicit coordinate maps and reference provenance; commands and versions; parameterized results; interpretation with uncertainty and limitations.

**Format decision:** html. Task-level synthesis of assigned skill outputs; preserve requested native deliverables.

**Components:** QC findings; chromatogram only from decoded channels; codon comparison; codon/translation table; color-coded alignment; comparison table; evidence matrix; feature table; nucleotide map; quality and call table; recognition-site map; reference table; searchable reference table; sequence table; sortable hit table; tree visualization only from executed external analysis; variable-position table; variant map; variant table.

**Preserved companions:** Alignment FASTA; CSV accession audit; CSV consequences; CSV exclusions; CSV features; CSV sites; CSV variants; JSON QC; JSON acceptance record; JSON annotations; JSON coordinate map/QC; JSON evidence and parameters; JSON frame checks; JSON motif parameters/results; JSON query log and candidate records; JSON records; JSON results; JSON search parameters and hits; JSON settings/support; Markdown identification statement; Newick/Nexus tree; Original AB1; SVG/PDF figure; alignment FASTA; decoded trace/quality JSON; derived FASTA; derived FASTA only after authorized transformation; derived protein FASTA when valid; hashes; native BLAST output; native GenBank/FASTA; native alignment/read evidence; native digest output if executed; native protein records; original FASTA; original GenBank/FASTA; original database records; protein FASTA; source annotation; trim/correction ledger.

**Reason and phase:** Combine relevant skill contributions in one research-task report when comparison, evidence navigation or coordinate inspection adds value; keep concise advice and editable source artifacts native.. Phase 3.

### evidence-validator

**Original expected outputs:** Claim-to-source table with DOI status, metadata match, access level, short exact supporting or conflicting quotation and locator; support classification; unresolved verification issues.

**Format decision:** html. Task-level synthesis of assigned skill outputs; preserve requested native deliverables.

**Components:** evidence matrix; reference table.

**Preserved companions:** CSV DOI audit; CSV accession audit; CSV matrix; JSON acceptance record; JSON claim-source ledger; JSON lookup evidence; JSON records; JSON versioned ledger; hashes; original GenBank/FASTA; original database records.

**Reason and phase:** Combine relevant skill contributions in one research-task report when comparison, evidence navigation or coordinate inspection adds value; keep concise advice and editable source artifacts native.. Phase 3.

### experimental-designer

**Original expected outputs:** Design review; explicit experimental unit and estimand; control rationale; replication/randomization/blinding plan; confounder register; feasibility and decision criteria; unresolved design choices.

**Format decision:** html. Task-level synthesis of assigned skill outputs; preserve requested native deliverables.

**Components:** aims/design matrix as optional companion; assumption matrix; control matrix; decision table; design diagram when supported; evidence matrix.

**Preserved companions:** CSV groups/replicates; CSV milestone criteria; DOCX or Markdown proposal; JSON assumption checks; JSON design and assumptions; JSON evidence; JSON evidence and criteria; Markdown analysis plan; Markdown hypotheses; Markdown protocol.

**Reason and phase:** Combine relevant skill contributions in one research-task report when comparison, evidence navigation or coordinate inspection adds value; keep concise advice and editable source artifacts native.. Phase 3.

### literature-researcher

**Original expected outputs:** Search log with database, exact query, filters and timestamp; deduplicated candidate table; screening decisions; primary-source links and identifiers; evidence map; retrieval and coverage limitations.

**Format decision:** html. Task-level synthesis of assigned skill outputs; preserve requested native deliverables.

**Components:** evidence matrix; evidence/decision table; prioritized findings; screening table; searchable bibliography; searchable extraction and bias tables; searchable reference table.

**Preserved companions:** CSV candidates; CSV extraction/screening; CSV screening; JSON evidence ledger; JSON gap ledger; JSON protocol/logs; JSON query log and candidate records; JSON query/retrieval log; Markdown protocol; Markdown rationale; Markdown reading note; RIS/BibTeX bibliography; native GenBank/FASTA.

**Reason and phase:** Combine relevant skill contributions in one research-task report when comparison, evidence navigation or coordinate inspection adds value; keep concise advice and editable source artifacts native.. Phase 3.

### molecular-biology-specialist

**Original expected outputs:** Primer and assay assessment; predicted specificity and in-silico amplification findings when actually computed; control and inhibition assessment; ranked troubleshooting hypotheses; validation plan with unresolved issues.

**Format decision:** html. Task-level synthesis of assigned skill outputs; preserve requested native deliverables.

**Components:** candidate table; comparison table; control matrix; decision branches when supplied; design diagram when supported; primer/product map; product map; product table; recognition-site map; reference table; troubleshooting table.

**Preserved companions:** CSV candidates; CSV groups/replicates; CSV products; CSV sites; JSON acceptance record; JSON design and assumptions; JSON motif parameters/results; JSON observation-cause-action matrix; JSON parameters/results; JSON search settings/results; Markdown protocol; amplicon FASTA when produced; hashes; native digest output if executed; native search output; original GenBank/FASTA.

**Reason and phase:** Combine relevant skill contributions in one research-task report when comparison, evidence navigation or coordinate inspection adds value; keep concise advice and editable source artifacts native.. Phase 3.

### reproducibility-auditor

**Original expected outputs:** Provenance audit; rerun commands and actual logs; input/output hashes; discrepancy table; dependency/security observations; reproducibility classification and missing components.

**Format decision:** html. Task-level synthesis of assigned skill outputs; preserve requested native deliverables.

**Components:** artifact table; discrepancy matrix; filterable issue table; finding table; reference table; test-evidence table.

**Preserved companions:** CSV affected rows; JSON acceptance record; JSON checks and hashes; JSON findings; JSON manifest/logs; Markdown decision; Markdown review; hashes; native scripts/environment files; native test logs; original GenBank/FASTA; original dataset.

**Reason and phase:** Combine relevant skill contributions in one research-task report when comparison, evidence navigation or coordinate inspection adds value; keep concise advice and editable source artifacts native.. Phase 3.

### research-data-manager

**Original expected outputs:** Dataset inventory and dictionary; validated metadata table; sample-ID mapping when explicitly needed; checksums; raw/derived separation plan; missingness and inconsistency report; reversible organization proposal.

**Format decision:** native. Task-level synthesis of assigned skill outputs; preserve requested native deliverables.

**Components:** artifact inventory; dependency and acceptance table; file inventory; filterable issue table; optional issue table.

**Preserved companions:** CSV affected rows; CSV/Excel inventory; CSV/Excel metadata; JSON changes; JSON checks and hashes; JSON codebook/change ledger; JSON hashes/path mapping; JSON status evidence; Markdown issues; Markdown or DOCX record; Markdown plan; Markdown plan or native tracker; original dataset.

**Reason and phase:** Combine relevant skill contributions in one research-task report when comparison, evidence navigation or coordinate inspection adds value; keep concise advice and editable source artifacts native.. Phase 3.

### research-director

**Original expected outputs:** A task plan with named acceptance criteria; artifact and delegation log; evidence-status summary; conflict register; integrated report; prioritized next actions and explicit human-review gate.

**Format decision:** html. Task-level synthesis of assigned skill outputs; preserve requested native deliverables.

**Components:** combined scientific sections; dependency and acceptance table; evidence links; evidence matrix; evidence/decision table; methods; milestone table.

**Preserved companions:** CSV candidates; CSV matrix; DOCX/PDF when requested; JSON gap ledger; JSON milestone/evidence ledger; JSON report companion; JSON status evidence; JSON versioned ledger; Markdown plan or native tracker; Markdown rationale; Markdown short update; all native source artifacts.

**Reason and phase:** Combine relevant skill contributions in one research-task report when comparison, evidence navigation or coordinate inspection adds value; keep concise advice and editable source artifacts native.. Phase 3.

### scientific-reviewer

**Original expected outputs:** Prioritized review with evidence locators; unsupported or overstated claims; alternative explanations; methodological limitations; required versus optional revisions; contradiction log.

**Format decision:** html. Task-level synthesis of assigned skill outputs; preserve requested native deliverables.

**Components:** control matrix; design diagram when supported; evidence matrix; finding table; prioritized findings.

**Preserved companions:** CSV groups/replicates; CSV matrix; JSON design and assumptions; JSON evidence ledger; JSON findings; JSON issue ledger; JSON versioned ledger; Markdown or DOCX review; Markdown or DOCX review letter; Markdown protocol; Markdown reading note.

**Reason and phase:** Combine relevant skill contributions in one research-task report when comparison, evidence navigation or coordinate inspection adds value; keep concise advice and editable source artifacts native.. Phase 3.

### scientific-writer

**Original expected outputs:** Structured manuscript, abstract, proposal or report; citation-to-claim traceability; explicit limitations; unresolved evidence markers; revision response where requested.

**Format decision:** conditional. Task-level synthesis of assigned skill outputs; preserve requested native deliverables.

**Components:** aims/design matrix as optional companion; claim ledger as optional companion; combined scientific sections; evidence matrix; finding table; methods; native slide figures; revision notes.

**Preserved companions:** CSV matrix; CSV milestone criteria; DOCX or Markdown manuscript; DOCX or Markdown proposal; DOCX/PDF when requested; JSON change ledger; JSON claim ledger; JSON claim-source ledger; JSON evidence; JSON issue ledger; JSON report companion; Markdown or DOCX review; PPTX or requested presentation format; all native source artifacts; bibliography native format; notes; source bibliography.

**Reason and phase:** Combine relevant skill contributions in one research-task report when comparison, evidence navigation or coordinate inspection adds value; keep concise advice and editable source artifacts native.. Phase 3.

### statistical-analyst

**Original expected outputs:** Analysis plan; data and assumption checks; documented model and diagnostics; effect sizes and uncertainty; multiplicity treatment; reproducible code and figures; interpretation bounded to design.

**Format decision:** html. Task-level synthesis of assigned skill outputs; preserve requested native deliverables.

**Components:** assumption matrix; figures from executed analysis; filterable issue table; result table; scientific plot from actual data.

**Preserved companions:** CSV affected rows; CSV results; JSON assumption checks; JSON checks and hashes; JSON parameters/diagnostics; Markdown analysis plan; Native analysis code; SVG/PDF figures; SVG/PDF/PNG figure; caption; original dataset; plotting code; source CSV/JSON.

**Reason and phase:** Combine relevant skill contributions in one research-task report when comparison, evidence navigation or coordinate inspection adds value; keep concise advice and editable source artifacts native.. Phase 3.
