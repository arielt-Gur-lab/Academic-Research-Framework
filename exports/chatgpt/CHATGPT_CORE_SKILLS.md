ARF version: 0.3.0
Canonical SHA-256: 475b1bc36fb4168554c43773fdd4dac66b03310e8dfe8a352bc0f9bc87556ec7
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
  version: "0.3.0"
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

Keep Markdown or DOCX edited text and rationale in the requested native format. Preserve JSON change ledger. Contribute evidence or issue tables to an integrated research report only when useful; do not create a standalone HTML report for this skill by default.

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
  version: "0.3.0"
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

Prefer an HTML contribution for substantive results with multiple records, comparisons or evidence links. Apply `interactive-scientific-reporting` and combine related skills in one task report. Include reference identity and acceptance using reference table. Retain JSON records; CSV accession audit; original database records. Show missing evidence as UNAVAILABLE/UNVERIFIED, preserve limitations and compare displayed IDs, values and coordinates against structured results before delivery.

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
  version: "0.3.0"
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

Prefer an HTML contribution for substantive results with multiple records, comparisons or evidence links. Apply `interactive-scientific-reporting` and combine related skills in one task report. Include codons and consequence classifications using codon comparison; variant map. Retain JSON results; CSV consequences; protein FASTA. Show missing evidence as UNAVAILABLE/UNVERIFIED, preserve limitations and compare displayed IDs, values and coordinates against structured results before delivery.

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
name: assay-user-experience-design
description: "Translate intended users and use environments into measurable assay-product requirements, an action sequence and interpretable result states before choosing chemistry."
license: MIT
metadata:
  version: "0.3.0"
  priority: "P2"
  provenance: "original-arf"
---

# assay-user-experience-design

## Required inputs

Intended user, sample, decision, use environment, result states and constraints on actions, equipment, electricity, measurement, time, storage and cost. Record missing values as unknown. Users may be trained operators, laboratory staff or lay users; do not assume a home-use setting.

## Method

1. Turn each requested property into a requirement ID with target, hard/preferred status, rationale, measurement method and evidence status. Separate analytical accuracy from usability and downstream phenotype interpretation.
2. Storyboard the full path from opening the package through sampling, activation, waiting, reading and disposal. Count all user manipulations; do not hide pipetting, extra transfers, heating or cap changes inside one numbered instruction. State whether packaging/disposal count toward the user's action limit and report both the operational and complete counts.
3. Work backward from that path to device functions: built-in collection volume, reagent release, timing, mixing, containment and readout. A smartphone, powered heater or reader violates a strict no-external-equipment target unless the user changes it.
4. Define valid positive/negative, quantitative or categorical outputs according to the intended assay, plus invalid/indeterminate states. Distinguish transport/reagent controls from adequate sample and successful detection. For a biallelic genotyping example, include A/A, A/B and B/B; absent allele signals must not silently become a genotype call. Do not impose genotype outputs on other assays.
5. Plan observation with intended users: action errors, completion, interpretation agreement, ambiguous outputs and invalid handling. Adapt to the readout (for example faint lines, reader errors or numeric thresholds). Specify candidate pass criteria before testing; do not invent usability results.

An optional worked brief is `references/instrument-free-genotyping.md` in the repository/package root or embedded ChatGPT core. Read it only for that example. User type, action count, equipment, time, readout and cost must come from the current request, not the example.

## Expected outputs

Requirement matrix; complete action map; result legend including invalid states; failure/recovery map; planned usability evaluation and assumptions requiring user input.

## Content audience

Choose machine, human, or separate outputs for both from the task's actual consumer.
For tools and agent handoffs, preserve typed domain data, exact IDs, evidence status,
provenance and limitations under the receiving schema; no prose wrappers or HTML requirement.
For a person, provide the requested readable deliverable, explaining findings and uncertainty.
When both are needed, derive the presentation from the machine records and link its sources;
do not replace canonical records with a polished summary. Existing native formats stay native.
Read `references/content-audiences.md` for routing, workflow schemas and migration rules.
The reporting guidance below applies only when a human presentation is needed.

## Verification and tools

Trace each requirement to a feature and measurable acceptance criterion. Use a table or mock-up when it resolves ambiguity; label untested interfaces as concepts. Use actual available tools and keep execution records. Apply `interactive-scientific-reporting` for substantial comparisons while preserving structured source tables.

## Failure and escalation

Expose conflicts such as four mandatory manipulations against a three-action limit. Missing assay controls prevent a reliable result legend, even when flow appears normal. Continue independent design work while identifying the missing decision.

## Limitations

An intuitive storyboard does not establish usability, analytical validity, shelf life or consumer readiness. An analytical output alone does not establish a downstream clinical, functional or sensory outcome.

## Test cases

Positive: a concept records sampling, activation and readout plus separate package/disposal actions and marks all as untested. Negative: a nominal three-step test hides measured liquid transfers and an external heater; reject the claimed requirement fit.

These scenarios define acceptance behavior, not executed product validation.


---

---
name: biosensor-development
description: "Develop biological recognition and signal-transduction concepts for biosensors, selecting suitable receptor, reporter and readout mechanisms with explicit specificity, sensitivity and controls."
license: MIT
metadata:
  version: "0.3.0"
  priority: "P2"
  provenance: "original-arf"
---

# biosensor-development

## Required inputs

Target/analyte and variants; matrix; concentration/copy range; candidate recognition and reporter mechanisms; readout and operating constraints; evidence and target-reference status.

## Method

1. Separate target recognition, transduction/signal gain, capture and intended readout. Draw the molecular species and relevant transport paths needed for a signal; distinguish target amplification, reporter amplification and concentration/enrichment when applicable.
2. Compare relevant recognition mechanisms such as antibody/antigen binding, aptamers, enzymes or nucleic-acid hybridization. Assess affinity, cross-reactivity, kinetics and matrix effects under actual operating conditions. If single-base discrimination is required, evaluate mismatch selectivity and verified reference/nearby variation; do not invent sequences. Genetic specificity is irrelevant to a non-genetic analyte unless the mechanism actually requires it.
3. Select transduction and readout against the current product requirements: optical, electrochemical, fluorescent, colorimetric or other supported mechanisms. Powered readers are acceptable when permitted. For AuNP/LFA specifically assess conjugate release, aggregation, nonspecific retention, background, flow and lot variation; establish why reporter accumulation indicates the intended analyte. AuNP/LFA is an option, not the default.
4. Plan target levels around the decision range, no-target and cross-reactive targets, matrix blanks and interference. Separate analytical discrimination, readout threshold and invalid-rate criteria. Include saturation/hook effects or competitive capture when relevant. For genotyping specifically add both homozygotes, heterozygotes and asymmetric allele signals.
5. Map instrument/reagent, sample adequacy and detection-process controls to the failures each detects. A transport control alone does not establish target availability or recognition success. Tie readout to the intended qualitative, quantitative or categorical output and invalid states; include a genotype legend only for genotyping.

## Expected outputs

Mechanism diagram; recognition/readout alternatives; evidence-linked signal budget; control-to-failure matrix; candidate validation design and decision thresholds labeled provisional.

## Content audience

Choose machine, human, or separate outputs for both from the task's actual consumer.
For tools and agent handoffs, preserve typed domain data, exact IDs, evidence status,
provenance and limitations under the receiving schema; no prose wrappers or HTML requirement.
For a person, provide the requested readable deliverable, explaining findings and uncertainty.
When both are needed, derive the presentation from the machine records and link its sources;
do not replace canonical records with a polished summary. Existing native formats stay native.
Read `references/content-audiences.md` for routing, workflow schemas and migration rules.
The reporting guidance below applies only when a human presentation is needed.

## Verification and tools

Use `technology-feasibility-assessment` for architecture selection and `molecular-assay-development` for sample/genotype validation. Verify sources and units; record actual tools and calculations. Use `interactive-scientific-reporting` for substantial comparisons and preserve native evidence tables.

## Failure and escalation

Block specificity claims if recognition is inferred only from reporter output, or if mechanism-specific selectivity/background controls are absent. Report the unresolved matrix/performance gap when only defined or purified targets have been studied.

## Limitations

A transducer's apparent sensitivity does not establish complete-assay detection limits, intended-matrix performance or downstream interpretation. A concept is not a validated sensor.

## Test cases

Positive: two allele channels are evaluated on all three genotypes and low-input invalids. Negative: interpret AuNP aggregation in saliva as a specific SNP signal without matrix/nonspecific controls; reject the inference.

These scenarios define acceptance behavior, not executed product validation.


---

---
name: biotechnology-prototyping
description: "Turn a biotechnology product hypothesis into staged prototypes with measurable go/no-go gates, separate reference testing and explicit evidence required before integrated or intended-user claims."
license: MIT
metadata:
  version: "0.3.0"
  priority: "P2"
  provenance: "original-arf"
---

# biotechnology-prototyping

## Required inputs

Product requirements; architecture candidates; evidence and uncertainty register; available materials, resources and permissions; reference-assay plan and intended decision.

## Method

1. Select the uncertainty most likely to invalidate the product, not simply the easiest component to demonstrate. Define each gate with input, comparison, measurement, acceptance criterion, failure consequence and required evidence.
2. Adapt stages to the product: biological function under controlled conditions; realistic inputs and use environment; subsystem integration; manufacture/lot variation and storage; intended-user evaluation. Define the relevant performance measure at each stage. Do not require genomic samples, genotyping or fluidics for products that do not use them.
3. Keep reference/characterization testing parallel and independent of the product mechanism. Confirm relevant biological/material identity and functional output before interpreting apparent success; retain reference disagreements, failures and invalid outputs.
4. Challenge the mechanism-specific failure modes early: for example loss of activity in an enzyme reagent, analyte interference in a biosensor, or allele dropout in genotyping. Select examples that match the actual use case, not a fixed SNP checklist.
5. Set decision thresholds before seeing results, with justification and uncertainty. Include replicates appropriate to donor, lot, device and operator effects rather than counting all repeats as independent samples. Use `experimental-design-review` for design and statistical handoff.
6. Map failures to redesign, alternate architecture, further evidence or stop. Do not advance a claimed integrated performance by averaging away a hard-constraint failure. Identify any change in product requirements for the user's decision.

## Expected outputs

Milestone table; prototype scope and interfaces; reference/controls plan; measurable gates; resource estimates; risk-reduction rationale; evidence-status and decision log.

## Content audience

Choose machine, human, or separate outputs for both from the task's actual consumer.
For tools and agent handoffs, preserve typed domain data, exact IDs, evidence status,
provenance and limitations under the receiving schema; no prose wrappers or HTML requirement.
For a person, provide the requested readable deliverable, explaining findings and uncertainty.
When both are needed, derive the presentation from the machine records and link its sources;
do not replace canonical records with a polished summary. Existing native formats stay native.
Read `references/content-audiences.md` for routing, workflow schemas and migration rules.
The reporting guidance below applies only when a human presentation is needed.

## Verification and tools

Use available calculations and project tools with provenance; do not record simulated milestones as executed. Use `research-proposal-development` for the consolidated proposal and `interactive-scientific-reporting` for substantial decision/evidence comparisons.

## Failure and escalation

Mark a gate BLOCKED/UNRESOLVED when required evidence is missing, and FAILED when measured performance misses its predefined criterion. Continue independent preparation, but do not represent the next-stage product as validated.

## Limitations

A staged plan is not a working prototype. Accelerated storage observations alone do not prove a room-temperature shelf-life claim without an appropriate model and confirmation. Planning does not authorize human studies or procurement.

## Test cases

Positive: an enzyme kit separates activity, six-month storage, manufacturing-lot and reconstitution gates; a powered reader remains allowed when the brief permits it. Negative: successful synthetic-target detection bypasses realistic matrix, integration and usability gates; reject the completion claim. Genotyping-specific gates apply only to that use case.

These scenarios define acceptance behavior, not executed product validation.


---

---
name: blast-search-and-interpretation
description: "Assess supplied BLAST results or plan an authorized BLAST analysis without overstating taxonomy or assay specificity."
license: MIT
metadata:
  version: "0.3.0"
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

Prefer an HTML contribution for substantive results with multiple records, comparisons or evidence links. Apply `interactive-scientific-reporting` and combine related skills in one task report. Include hit assessment and competing interpretations using sortable hit table. Retain JSON search parameters and hits; native BLAST output. Show missing evidence as UNAVAILABLE/UNVERIFIED, preserve limitations and compare displayed IDs, values and coordinates against structured results before delivery.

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
  version: "0.3.0"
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

For Consensus-derived citations, carry the discovery URL separately from the original source URL/DOI. Verify citation identity independently, then inspect the actual supporting passage and its context. A generated answer, Meter classification or linked citation is not a verified claim; even a displayed grounding quote needs source/locator verification. Mark unverifiable wording UNVERIFIED rather than reconstructing it from a summary.

## Expected outputs

Claim-by-citation matrix with DOI when available, exact short quotation and locator, access level, support classification and suggested corrections.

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

Prefer an HTML contribution for substantive results with multiple records, comparisons or evidence links. Apply `interactive-scientific-reporting` and combine related skills in one task report. Include claim support and corrections using evidence matrix. Retain JSON claim-source ledger; CSV matrix. Show missing evidence as UNAVAILABLE/UNVERIFIED, preserve limitations and compare displayed IDs, values and coordinates against structured results before delivery.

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
  version: "0.3.0"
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

Keep Consensus discovery provenance (query/result URL, mode and access date) separate from primary evidence (paper/version, DOI, accessible passage and locator). Classify its generated synthesis as interpretation until checked against the cited studies. The same study retrieved from Consensus, PubMed and a review remains one evidence unit; Meter votes are not additional experiments or pooled effect estimates. Retain conflicting papers even when the generated answer omits them.

## Expected outputs

Versioned ledger with claim IDs, evidence IDs, source/DOI or artifact hash, short accessible quotation, support strength, counterevidence and next verification action.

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

Prefer an HTML contribution for substantive results with multiple records, comparisons or evidence links. Apply `interactive-scientific-reporting` and combine related skills in one task report. Include claims, counterevidence and actions using evidence matrix. Retain JSON versioned ledger; CSV matrix. Show missing evidence as UNAVAILABLE/UNVERIFIED, preserve limitations and compare displayed IDs, values and coordinates against structured results before delivery.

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
  version: "0.3.0"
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

Use HTML when multi-record comparison or evidence navigation adds value; a short narrative remains Markdown. Apply `interactive-scientific-reporting` and combine related skills in one task report. Include evidence and methodological critique using evidence matrix; prioritized findings. Retain Markdown reading note; JSON evidence ledger. Show missing evidence as UNAVAILABLE/UNVERIFIED, preserve limitations and compare displayed IDs, values and coordinates against structured results before delivery.

## Verification and tools

Check at least the decisive original figure/table and method rather than relying on abstract wording. Include DOI and a short exact supporting quote when accessible.

For a paper found through Consensus, retain its discovery link but appraise the original paper/version. Treat generated takeaways, study labels and citation-grounding excerpts as pointers to inspect in context. Record whether access is metadata-only, abstract, partial text or full text, including missing figures/supplements; a full-text badge does not demonstrate that you inspected them. Compare claimed assay performance with the actual sample preparation, instruments, readout and validation population. Do not quote a generated summary as an author's words.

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
  version: "0.3.0"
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

Prefer an HTML contribution for substantive results with multiple records, comparisons or evidence links. Apply `interactive-scientific-reporting` and combine related skills in one task report. Include affected records, severity and correction proposals using filterable issue table. Retain JSON checks and hashes; CSV affected rows; original dataset. Show missing evidence as UNAVAILABLE/UNVERIFIED, preserve limitations and compare displayed IDs, values and coordinates against structured results before delivery.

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


---

---
name: experimental-design-review
description: "Review experimental designs for interpretable comparisons, controls, biological replication, confounding and feasibility."
license: MIT
metadata:
  version: "0.3.0"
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

Prefer an HTML contribution for substantive results with multiple records, comparisons or evidence links. Apply `interactive-scientific-reporting` and combine related skills in one task report. Include units, controls and design limitations using control matrix; design diagram when supported. Retain JSON design and assumptions; CSV groups/replicates; Markdown protocol. Show missing evidence as UNAVAILABLE/UNVERIFIED, preserve limitations and compare displayed IDs, values and coordinates against structured results before delivery.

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
  version: "0.3.0"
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

Prefer an HTML contribution for substantive results with multiple records, comparisons or evidence links. Apply `interactive-scientific-reporting` and combine related skills in one task report. Include per-record qc and disposition using sequence table; QC findings. Retain JSON QC; original FASTA; derived FASTA only after authorized transformation. Show missing evidence as UNAVAILABLE/UNVERIFIED, preserve limitations and compare displayed IDs, values and coordinates against structured results before delivery.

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
  version: "0.3.0"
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

Use HTML when multi-record comparison or evidence navigation adds value; a short narrative remains Markdown. Apply `interactive-scientific-reporting` and combine related skills in one task report. Include competing hypotheses and discriminating predictions using evidence matrix; decision table. Retain Markdown hypotheses; JSON evidence and criteria. Show missing evidence as UNAVAILABLE/UNVERIFIED, preserve limitations and compare displayed IDs, values and coordinates against structured results before delivery.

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
  version: "0.3.0"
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

Prefer an HTML contribution for substantive results with multiple records, comparisons or evidence links. Apply `interactive-scientific-reporting` and combine related skills in one task report. Include predicted products and matching assumptions using primer/product map; product table. Retain JSON parameters/results; CSV products; amplicon FASTA when produced. Show missing evidence as UNAVAILABLE/UNVERIFIED, preserve limitations and compare displayed IDs, values and coordinates against structured results before delivery.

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
name: interactive-scientific-reporting
description: "Present executed research results and evidence in an offline interactive HTML report when comparisons, coordinate inspection or evidence navigation add practical value."
license: MIT
metadata:
  version: "0.3.0"
  priority: "P1"
  provenance: "original-arf"
---

# interactive-scientific-reporting

## Required inputs

Research question and audience; executed analysis results with parameters and provenance; native scientific artifacts; evidence status and limitations; requested output language and format. A result envelope is not proof of the scientific correctness of its analysis.

## Method

1. Choose HTML for substantive record comparison, sequence/coordinate inspection or navigable evidence. Keep short answers in Markdown, editable manuscripts in DOCX/Markdown, presentations in their requested format and datasets in CSV/Excel or native scientific formats. Do not build a framework dashboard.
2. Combine relevant skills into one research-task report; create separate reports only for independently useful deliverables. Lead with findings and limitations, then evidence and methods. Keep observations, predictions, interpretations and unresolved questions distinct.
3. Render existing structured results with the shared renderer; do not recompute scientific conclusions in presentation code. Use tables for records and claim-source matrices; use coordinate diagrams only with explicit mapping. Preserve sample IDs, accession versions, strands, reading frames and units. Distinguish original calls from proposed corrections, predicted specificity from experimental validation, and recognition sites from verified cleavage.
4. Use actual trace channels for chromatograms, an executed tree for phylogeny and actual model output for statistical figures. Missing inputs or unsupported viewers stay UNAVAILABLE/NOT TESTED. Never reconstruct traces from FASTA, infer a tree for decoration or invent values to fill a component.
5. Keep raw artifacts and machine-readable results beside the report. Use restrained scientific styling, readable tables, expandable methods, print-friendly layout and RTL when requested. Default to concise scientific English. Reports must work offline without a web server, CDN or telemetry.

## Expected outputs

An actual HTML research report when supported, its JSON companion preserving source result envelopes, unchanged native scientific artifacts, and a verification record distinguishing executed checks from unavailable checks. No standalone report is required for every contributing skill.

## Content audience

Choose machine, human, or separate outputs for both from the task's actual consumer.
For tools and agent handoffs, preserve typed domain data, exact IDs, evidence status,
provenance and limitations under the receiving schema; no prose wrappers or HTML requirement.
For a person, provide the requested readable deliverable, explaining findings and uncertainty.
When both are needed, derive the presentation from the machine records and link its sources;
do not replace canonical records with a polished summary. Existing native formats stay native.
Read `references/content-audiences.md` for routing, workflow schemas and migration rules.
The reporting guidance below applies only when a human presentation is needed.

## Verification and tools

From the ARF root, run `python tools/report.py result1.json result2.json --output fresh.html --title "Research findings"` to combine supported `arf.analyze` envelopes, existing report companions or supplied `arf-report-section/1` records. The renderer writes a same-stem JSON companion and refuses existing destinations. For a supported calculation, `python tools/arf.py analyze OP input.json --output fresh-result.json --html fresh-report.html` generates the result and report together. Inspect `--help` and the input schema before execution. Both commands accept `--synthetic` for labeled synthetic demonstration data; the report command accepts `--lang he` for RTL layout (it does not translate English interface labels).

For literature, design, progress or review material not produced by `arf.analyze`, supply an `arf-report-section/1` JSON object with `title`, `status`, `kind` (`observations`, `predictions`, `interpretation` or `unresolved`) and nonempty `provenance`. Optional `notes` and `limitations` are string arrays; `tables` contains objects with `caption`, optional `columns` and `rows` of field/value objects. Missing values may be `null` and remain unresolved. Preserve source locators, evidence status and uncertainty as table columns. Do not fabricate native result hashes or imply that supplied provenance is independently authenticated. See `documentation/scientific-reporting.md` for the complete supported presentation boundary.

Compare displayed results with structured values, exact identifiers, coordinates and evidence statuses. Open the actual file in a browser, inspect screenshots, exercise filtering/sorting, check offline behavior and inspect print layout. Record unperformed checks as NOT TESTED. A valid file or matching hash does not prove scientific validity.

In portable ChatGPT, use the same selection and integrity rules. Local commands are examples, not available tools. If the environment cannot create or inspect HTML, return the available Markdown/native results and explicitly state which generation or verification step could not be performed.

## Failure and escalation

Stop affected rendering on malformed results or inconsistent hashes/mapping; preserve the error and original input. Do not silently overwrite prior results. Missing engines, source access or original traces must remain visible and must not be relabeled as passed checks. A renderer error does not invalidate an otherwise preserved analysis result.

## Limitations

This skill presents evidence; it does not run BLAST, decode AB1, infer phylogenies, fit statistical models or certify experimental outcomes. The current renderer does not render external chromatograms, tree viewers, arbitrary figures or decision-tree diagrams. Keep those external artifacts native and describe their availability in a supplied section; do not call them rendered. Scientific conclusions remain subject to human review.

## Test cases

Positive: an executed SNV result retains sample `001`, its reference version, codon and coordinate convention in HTML and JSON. Negative: a missing trace reader produces an explicit NOT TESTED limitation rather than a fabricated chromatogram. A blocked variant must remain blocked in the report, and a synthetic example must remain labeled as synthetic.

These scenarios define acceptance behavior; execution evidence belongs in test and visual-verification records.


---

---
name: laboratory-record-management
description: "Organize and review supplied laboratory records for dated methods, observations, deviations and traceability."
license: MIT
metadata:
  version: "0.3.0"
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

Keep Structured experiment record and correction history in the requested native format. Preserve Markdown or DOCX record; CSV/Excel inventory; JSON changes. Contribute evidence or issue tables to an integrated research report only when useful; do not create a standalone HTML report for this skill by default.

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
  version: "0.3.0"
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

Use HTML when multi-record comparison or evidence navigation adds value; a short narrative remains Markdown. Apply `interactive-scientific-reporting` and combine related skills in one task report. Include prioritized issues and evidence requests using finding table; evidence matrix. Retain Markdown or DOCX review; JSON issue ledger. Show missing evidence as UNAVAILABLE/UNVERIFIED, preserve limitations and compare displayed IDs, values and coordinates against structured results before delivery.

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
  version: "0.3.0"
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

Keep Manuscript and revision checklist in the requested native format. Preserve DOCX or Markdown manuscript; JSON claim ledger; bibliography native format. Contribute evidence or issue tables to an integrated research report only when useful; do not create a standalone HTML report for this skill by default.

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
  version: "0.3.0"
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

Use HTML when multi-record comparison or evidence navigation adds value; a short narrative remains Markdown. Apply `interactive-scientific-reporting` and combine related skills in one task report. Include qualified identification and competing taxa using comparison table; evidence matrix. Retain Markdown identification statement; JSON evidence and parameters. Show missing evidence as UNAVAILABLE/UNVERIFIED, preserve limitations and compare displayed IDs, values and coordinates against structured results before delivery.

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
name: microfluidic-system-design
description: "Plan active or passive microfluidic transport, reagent sequencing and thermal interfaces in biological devices under explicit volume, timing, materials and operating constraints."
license: MIT
metadata:
  version: "0.3.0"
  priority: "P2"
  provenance: "original-arf"
---

# microfluidic-system-design

## Required inputs

User-action map; sample/reagent properties and volumes or ranges; assay timing/temperature requirements; channel architecture; containment, manufacturing, storage and power constraints.

## Method

1. Draw reservoirs, flow paths, splitting, mixing, valves, reaction zones, readout and waste. Account for delivered volume, dead volume, retained fluid, evaporation and input routed to controls; do not assume the entire input reaches every channel.
2. Identify drive and sequencing mechanisms appropriate to the requirements: capillarity, pumps, user pressure, preloaded release or passive timing. Powered actuation is acceptable when allowed. Examine relevant fluid viscosity, bubbles, input retention, wetting variation, clogging, orientation and incomplete activation; do not assume saliva or swabs.
3. Define interfaces between input preparation, reagent delivery/rehydration, reaction zones and the intended output or detection interface. Assess adsorption, fouling, carryover and wetted-material compatibility where relevant. A fluid-transport demonstration alone does not establish integrated biological function.
4. If thermal control is needed, compare permitted powered, passive or chemical heating/cooling. Map activation, warm-up, hold and cool-down to process requirements. Evaluate ambient range, gradients, volume, heat loss, containment and failure indication. Distinguish development instrumentation from equipment included in the final product; instrument-free operation is required only if the current brief says so.
5. Plan sealed operation, backflow prevention and waste containment, especially when amplification is present. List reagent-contact materials, storage barriers and compatibility evidence required before integration.
6. Define bench acceptance measures for volume balance, routing, timing, temperature profile, leakage and readout under intended-use variation. Keep unmeasured geometry/performance assumptions visible.

## Expected outputs

Fluidic/thermal schematic; volume and timing budgets; reagent/interface table; failure-mode map; testable subsystem acceptance criteria and missing physical data.

## Content audience

Choose machine, human, or separate outputs for both from the task's actual consumer.
For tools and agent handoffs, preserve typed domain data, exact IDs, evidence status,
provenance and limitations under the receiving schema; no prose wrappers or HTML requirement.
For a person, provide the requested readable deliverable, explaining findings and uncertainty.
When both are needed, derive the presentation from the machine records and link its sources;
do not replace canonical records with a polished summary. Existing native formats stay native.
Read `references/content-audiences.md` for routing, workflow schemas and migration rules.
The reporting guidance below applies only when a human presentation is needed.

## Verification and tools

Use dimensional calculations or simulation only with available tools and stated material/geometry assumptions. Preserve model inputs and execution status. Use `product-cost-optimization` for fabrication tradeoffs and `interactive-scientific-reporting` for meaningful comparisons.

## Failure and escalation

Flag a candidate as unresolved when the selected active/passive sequencing, thermal profile, material compatibility or adequate delivery lacks support. For an amplified assay, do not claim sealed operation when its protocol requires opening after amplification.

## Limitations

A schematic or idealized calculation does not validate manufacturing yield, shelf life, heat safety or sample robustness. Internal chemical heating is a subsystem to verify, not an automatic solution to no electricity.

## Test cases

Positive: a pumped protein sensor evaluates adsorption, dead volume and timing with its allowed pump. Negative: a split-channel cartridge assigns the entire input to two independent channels simultaneously; reject the mass balance. A separate SNP example may evaluate per-allele delivery but is not the default.

These scenarios define acceptance behavior, not executed product validation.


---

---
name: molecular-assay-development
description: "Develop molecular assay strategies from specimen preparation through detection or quantification, including mechanism-specific controls and comparison with a separate reference method; add genotype calling only when relevant."
license: MIT
metadata:
  version: "0.3.0"
  priority: "P1"
  provenance: "original-arf"
---

# molecular-assay-development

## Required inputs

Intended use and reportable analyte/output; target identity and relevant interferents; sample/collection format; concentration range; candidate chemistry; reference method/evidence; product/resource constraints. For sequence-dependent assays add reference version, strand and variants; for protein or biochemical assays add relevant molecular form, binding/activity and reference material information.

## Method

1. Define qualitative, quantitative or categorical result and analytical unit before selecting chemistry, including invalid/indeterminate states. For a biallelic diploid locus specifically distinguish A/A, A/B and B/B. Do not equate an analytical result with an unsupported downstream phenotype or functional claim.
2. Map collection, release, purification or inhibitor tolerance, target accessibility, recognition, signal generation and readout. Check compatibility between stages; preparation may inhibit the reaction, alter protein conformation or destabilize the reporter.
3. Evaluate relevant direct, enzymatic or amplified mechanisms against the same requirements. Include activation, temperature/time, containment and transfers. Avoid sequence/probe design until chemistry and target-reference gates justify it; no amplification route is mandatory.
4. Validate target identity and reference material suitability. For sequence-dependent assays use `reference-sequence-validation` and Bioinformatics Specialist to resolve strand, context, variation and off-target candidates. For other analytes use the appropriate identity/form/activity evidence. Missing identity blocks the affected detailed design, not unrelated platform comparisons.
5. Design controls for sample adequacy, recovery, inhibition/detection failure, specificity and contamination. Challenge low input, background and interfering compounds. Genotyping additionally requires all genotype classes, allele imbalance and dropout. Predefine conflicting/weak signal and invalid handling.
6. Keep the reference track separate: choose an independently justified method, blinded comparisons and discrepancy adjudication. Report appropriate agreement or bias/precision, invalid fraction, repeatability and low-input performance with denominators and uncertainty. Do not discard invalids to inflate agreement or count repeated measures as independent samples.
7. Stage evaluation from characterized materials to realistic intended specimens, matrix and integrated device. Record untested transitions, using `experimental-design-review` for replication and sample-size rationale.

## Expected outputs

Sample-to-answer assay map; target/reference specification; control and result-interpretation tables (genotype calling only when relevant); staged analytical validation plan; evidence gaps and reference-comparison design.

## Content audience

Choose machine, human, or separate outputs for both from the task's actual consumer.
For tools and agent handoffs, preserve typed domain data, exact IDs, evidence status,
provenance and limitations under the receiving schema; no prose wrappers or HTML requirement.
For a person, provide the requested readable deliverable, explaining findings and uncertainty.
When both are needed, derive the presentation from the machine records and link its sources;
do not replace canonical records with a polished summary. Existing native formats stay native.
Read `references/content-audiences.md` for routing, workflow schemas and migration rules.
The reporting guidance below applies only when a human presentation is needed.

## Verification and tools

Use only available sequence/analysis engines, distinguish computed predictions from wet-lab observations, and retain source provenance and parameters. No universal buffer, probe, temperature or incubation recipe should be invented to fill missing evidence. Apply `interactive-scientific-reporting` to substantial comparative outputs.

## Failure and escalation

Stop definitive results when required sample, target or detection controls are unresolved. Escalate incompatible chemistry, unknown reference identity, uncontrolled contamination and reference disagreements rather than selecting the preferred answer.

## Limitations

Analytical agreement does not establish clinical or sensory prediction, user performance, storage stability or regulatory suitability. Research planning does not authorize human sampling.

## Test cases

Positive: a low-input apparent A/A call with inadequate sample control becomes invalid pending reference comparison. Negative: a visible pathogen test is described as validated human heterozygote discrimination; reject that transfer.

These scenarios define acceptance behavior, not executed product validation.


---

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


---

---
name: nucleotide-variant-analysis
description: "Describe nucleotide differences against a validated reference while preserving strand, positions and uncertainty."
license: MIT
metadata:
  version: "0.3.0"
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

Prefer an HTML contribution for substantive results with multiple records, comparisons or evidence links. Apply `interactive-scientific-reporting` and combine related skills in one task report. Include variants, coordinates and unresolved calls using variant table; nucleotide map. Retain JSON results; CSV variants; native alignment/read evidence. Show missing evidence as UNAVAILABLE/UNVERIFIED, preserve limitations and compare displayed IDs, values and coordinates against structured results before delivery.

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
name: pcr-bench-sheet
description: "Turn an already-defined PCR experiment into a validated printable bench sheet with reaction counts, master mixes, thermal programs, tube mapping and gel loading."
license: MIT
metadata:
  version: "0.3.0"
  priority: "P1"
  provenance: "original-arf"
---

# pcr-bench-sheet

## Economy default

Use the lowest-cost available model capable of preserving the input schema, calling local tools
and inspecting the rendered PDF. Prefer low reasoning effort where supported. Determine cost
from the host's current model catalog or configured economy tier; do not guess prices from model
names or claim that an untested model is proven sufficient. An explicit user model choice wins.
When the host supports authorized per-task model selection, select that economy model. If selection
is available only through delegation, use at most one economy worker with just this skill, its
reference and the supplied experiment; do not build a reviewer team or repeat the worker's work.
This is a routing instruction, not a native per-skill model setting: SKILL.md cannot itself change
the active chat model. If the host cannot switch or delegate, briefly disclose that limitation
and use the current model only for input preparation and the required visual check.

Run the existing deterministic scripts for all calculations, allocation and PDF generation;
do not rewrite them, calculate manually, browse for routine setup or rerun the ARF test suite
for each bench sheet. For complete JSON input, go directly to the PDF command, which validates
the plan itself. Ask for missing scientific facts in one concise request. Retain every required
validation and visual check. Escalate model capability only for a demonstrated parsing or layout
failure; missing experimental parameters require the user's facts, not a more expensive model.

## Required inputs

Experiment title, gene and primer names, explicit sample/primer-pair/program/replicate combinations,
reaction and template volumes, component volumes and stock concentrations, complete thermal blocks
and expected cycling total, chosen mix excess and actual gel row capacities. Positive controls follow
the supplied plan. Unknown sample codes may be null writing slots; preserve known codes exactly.
Read `references/pcr-bench-sheet.md` for the executable JSON schema and synthetic examples.

## Method

1. Convert only the already-defined experiment into explicit groups; do not generate an unintended
   Cartesian product. Count each sample x primer pair x program x replicate that is actually planned.
   Add one NTC per used primer-pair/program by default; record explicit overrides, including zero.
   Ask for missing chemistry, timings, concentrations, capacities or excess; never borrow them from examples.
2. Run `python tools/arf.py analyze pcr-bench input.json --output plan.json` from the repository or
   generated plugin root. Deterministic decimal calculations check volume conservation. DNA/template
   (or matching water volume for NTC) is added separately, never included in the master mix excess.
   Share mixes only for identical primer identity, composition, stock concentrations and volumes.
3. Check the thermal blocks and sum of cycling repeats. Allocate unique sequential tube numbers,
   default eight-position strips, separate programs per strip, and dash-marked unused positions.
   Strip size and explicit mixed-program allocation are configurable; mixed programs require suitable
   equipment and explicit user intent. Tube ranges such as 1-6/7-12 are examples, not fixed rules.
4. Produce exactly one two-column tube-number/sample-or-DNA-code key. Each row is one physical
   tube, including repeat samples in other programs. Leave handwriting space for unknown codes;
   prefill controls. Write only tube numbers on caps. Show tube-to-mix assignments at the strips.
5. Allocate gel row ranges in numerical tube order against the actual supplied capacities. Reserve
   marker lanes only when requested. Results tables are also opt-in; do not fabricate results.
   For the user's QIA gels, use 12 wells per row (including any marker); this is separate from
   eight-position PCR strips. Other gel formats require their actual capacity.
6. Run `python tools/pcr_bench_pdf.py input.json --output fresh.pdf` with the optional ReportLab
   dependency available. This revalidates the source and writes an A4 PDF and hashed JSON receipt.
   Default language is English, with restrained section colors and repeatable headers. Prefer one
   A4 page for small experiments; the renderer measures a two-column layout before using it and
   paginates larger plans without shrinking text or removing writing space. Follow the
   language/font options and renderer limits in the reference for another requested language.
7. Render every PDF page to images and inspect legibility, clipping, table splits, blank writing
   space and identifier fidelity. Check the final PDF against the JSON before handing it to the bench.

## Expected outputs

Printable English A4 PDF and separate source-linked JSON plan/receipt with counts, mixtures,
reaction identities, strip positions, one sample key, gel allocation and explicit limitations.
Keep the source JSON unchanged. Date and run identifier remain writable at the top.

## Content audience

The PDF is a human bench document; the JSON is the machine-readable calculation record.
Use `references/content-audiences.md` for other consumers. No HTML report, dedicated agent or
coordinated workflow is needed for this focused skill.

## Verification and tools

`tools/pcr_bench.py` is standard-library-only and exposed as `pcr-bench` in the normal ARF CLI.
The optional PDF renderer is `tools/pcr_bench_pdf.py`; it imports ReportLab only for PDF output.
Check `tests/test_pcr_bench.py` for regression cases. Every tube must occur once in strips, key,
mix allocation and gel loading, and mix count must include controls. Retain hashes and rendering
versions from the receipt. Report visual inspection separately from arithmetic validation.

## Failure and escalation

Stop the affected output for missing parameters, conflicting recipes for one pair/program,
duplicate reaction identities, invalid volumes/cycles, insufficient gel capacity or unsupported
text rendering. Ask only for the missing facts; never silently adjust chemistry or omit tubes.
If PDF tooling is unavailable, provide the validated JSON and disclose that no PDF was generated.
Use fresh output paths; do not overwrite raw files. Scientific review remains the researcher's role.

## Limitations

This formats a supplied plan; it does not design primers, optimize PCR, establish assay validity,
or infer positive controls. Concentration values and units are supplied and compared conservatively;
the utility does not convert units or compute chemistry from desired final concentrations.
It supports fixed-temperature blocks and final indefinite holds, not instrument programming or
automatic gradients. Synthetic conditions are software fixtures, not recommended protocols.

## Test cases

Single program: three sample slots in duplicate plus one positive control and one default NTC
produce eight tubes in one default strip. Two programs: five sample tubes and one NTC each
produce twelve tubes in two strips, sharing a mix only if recipes are compatible. Changed stocks
must split mixes; wrong volume sums, cycling totals and insufficient gel capacity must fail.
Actual test and visual-review results belong in `reports/pcr-bench-sheet-validation.md`.


---

---
name: pcr-troubleshooting
description: "Diagnose reported PCR failure or unexpected bands using experimental evidence and prioritized control-based explanations."
license: MIT
metadata:
  version: "0.3.0"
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

Prefer an HTML contribution for substantive results with multiple records, comparisons or evidence links. Apply `interactive-scientific-reporting` and combine related skills in one task report. Include ranked diagnostic actions and missing controls using troubleshooting table; decision branches when supplied. Retain JSON observation-cause-action matrix; Markdown protocol. Show missing evidence as UNAVAILABLE/UNVERIFIED, preserve limitations and compare displayed IDs, values and coordinates against structured results before delivery.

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
  version: "0.3.0"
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

Use HTML only when actual externally produced data and a suitable viewer are available; unavailable visualization remains NOT TESTED. Apply `interactive-scientific-reporting` and combine related skills in one task report. Include tree interpretation and uncertain branches using tree visualization only from executed external analysis. Retain Newick/Nexus tree; alignment FASTA; JSON settings/support; SVG/PDF figure. Show missing evidence as UNAVAILABLE/UNVERIFIED, preserve limitations and compare displayed IDs, values and coordinates against structured results before delivery.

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
  version: "0.3.0"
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

Prefer an HTML contribution for substantive results with multiple records, comparisons or evidence links. Apply `interactive-scientific-reporting` and combine related skills in one task report. Include target and off-target evidence with assay limitations using product map; candidate table. Retain JSON search settings/results; CSV candidates; native search output. Show missing evidence as UNAVAILABLE/UNVERIFIED, preserve limitations and compare displayed IDs, values and coordinates against structured results before delivery.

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
name: product-cost-optimization
description: "Estimate and reduce biotechnology product material and manufacturing costs with explicit scale, currency, yield and performance tradeoffs; distinguish bill of materials from price and total development cost."
license: MIT
metadata:
  version: "0.3.0"
  priority: "P2"
  provenance: "original-arf"
---

# product-cost-optimization

## Required inputs

Architecture/BOM, costing unit (kit, device, batch, dose, test or another declared unit), usage per unit, procurement scale, pack sizes, dated quotations or documented estimates, currency/date and target scope: materials, finished goods, selling price or development budget.

## Method

1. Derive the BOM from the actual architecture: biological active materials/reagents, carriers or substrates, physical parts, consumables, controls, storage barriers and packaging. For an assay this may include collection devices, reporters and membranes; omit irrelevant categories rather than assuming every product is a test cartridge. Keep unknown prices unknown and distinguish optional from required components.
2. Convert package price and usable quantity into cost per declared product unit, with minimum order, expiry/waste, overfill and process yield assumptions. Do not substitute cost per test for cost per kit. Prevent double counting waste or yield already included in a finished component price.
3. Report material BOM separately from assembly, QC/release testing, failed units, shipping, tooling amortization, overhead, development and taxes. Compare the user's materials target to the matching subtotal; disclose other cost categories without redefining the target.
4. Record currency, exchange-rate source/date when conversion is used, purchasing scale and quote date. A paper's reported dollar cost is an attributed historical estimate, not a current local quote or a shekel target pass.
5. Model low/central/high estimates and volume/yield sensitivity. Optimize high-contribution components while carrying changes in sensitivity, invalid rate, stability, manufacturability and user actions back to their acceptance gates.

## Expected outputs

Traceable BOM table; scoped subtotals; scale and uncertainty scenarios; cost drivers; proposed changes with performance tradeoffs and unresolved vendor data.

## Content audience

Choose machine, human, or separate outputs for both from the task's actual consumer.
For tools and agent handoffs, preserve typed domain data, exact IDs, evidence status,
provenance and limitations under the receiving schema; no prose wrappers or HTML requirement.
For a person, provide the requested readable deliverable, explaining findings and uncertainty.
When both are needed, derive the presentation from the machine records and link its sources;
do not replace canonical records with a polished summary. Existing native formats stay native.
Read `references/content-audiences.md` for routing, workflow schemas and migration rules.
The reporting guidance below applies only when a human presentation is needed.

## Verification and tools

Use available spreadsheet or local calculation tools, retaining source prices, equations and units. Verify current prices/rates from authorized sources when needed; no purchase is implied. Use `interactive-scientific-reporting` for comparative tables and keep machine-readable costs.

## Failure and escalation

Do not claim the cost target is met if material items, scale or yield assumptions are missing. Reject optimizations that remove necessary controls without a replacement failure-detection strategy.

## Limitations

A BOM estimate is neither a supplier commitment nor commercial viability. Research-use pricing may not describe manufacturing costs; volume pricing may not apply to prototypes.

## Test cases

Positive: a $12 enzyme-kit BOM uses the requested per-kit denominator and exposes unknown packaging cost. Negative: a historical $7 assay cost is called under 20 ILS without matched scope or dated conversion; reject the claim. Currencies and ceilings come from the request, not these examples.

These scenarios define acceptance behavior, not executed product validation.


---

---
name: protein-functional-annotation
description: "Evaluate protein function from validated sequences, curated records, domains and primary experimental evidence."
license: MIT
metadata:
  version: "0.3.0"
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

Prefer an HTML contribution for substantive results with multiple records, comparisons or evidence links. Apply `interactive-scientific-reporting` and combine related skills in one task report. Include feature annotations and evidence levels using feature table; evidence matrix. Retain JSON annotations; CSV features; native protein records. Show missing evidence as UNAVAILABLE/UNVERIFIED, preserve limitations and compare displayed IDs, values and coordinates against structured results before delivery.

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
  version: "0.3.0"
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

Prefer an HTML contribution for substantive results with multiple records, comparisons or evidence links. Apply `interactive-scientific-reporting` and combine related skills in one task report. Include frame, translation and unresolved annotation using codon/translation table. Retain JSON frame checks; source annotation; derived protein FASTA when valid. Show missing evidence as UNAVAILABLE/UNVERIFIED, preserve limitations and compare displayed IDs, values and coordinates against structured results before delivery.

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
  version: "0.3.0"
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

Prefer an HTML contribution for substantive results with multiple records, comparisons or evidence links. Apply `interactive-scientific-reporting` and combine related skills in one task report. Include reference suitability and mismatches using reference table. Retain JSON acceptance record; original GenBank/FASTA; hashes. Show missing evidence as UNAVAILABLE/UNVERIFIED, preserve limitations and compare displayed IDs, values and coordinates against structured results before delivery.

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
  version: "0.3.0"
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

Prefer an HTML contribution for substantive results with multiple records, comparisons or evidence links. Apply `interactive-scientific-reporting` and combine related skills in one task report. Include execution, discrepancies and dependencies using artifact table; discrepancy matrix. Retain JSON manifest/logs; native scripts/environment files; Markdown decision. Show missing evidence as UNAVAILABLE/UNVERIFIED, preserve limitations and compare displayed IDs, values and coordinates against structured results before delivery.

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
  version: "0.3.0"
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

Use HTML when multi-record comparison or evidence navigation adds value; a short narrative remains Markdown. Apply `interactive-scientific-reporting` and combine related skills in one task report. Include prioritized scientific and code findings using finding table; test-evidence table. Retain Markdown review; JSON findings; native test logs. Show missing evidence as UNAVAILABLE/UNVERIFIED, preserve limitations and compare displayed IDs, values and coordinates against structured results before delivery.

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
  version: "0.3.0"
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

Keep Inventory and reversible path plan in the requested native format. Preserve CSV/Excel inventory; JSON hashes/path mapping; Markdown plan. Contribute evidence or issue tables to an integrated research report only when useful; do not create a standalone HTML report for this skill by default.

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
  version: "0.3.0"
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

Prefer an HTML contribution for substantive results with multiple records, comparisons or evidence links. Apply `interactive-scientific-reporting` and combine related skills in one task report. Include research gaps and feasibility using evidence/decision table. Retain JSON gap ledger; CSV candidates; Markdown rationale. Show missing evidence as UNAVAILABLE/UNVERIFIED, preserve limitations and compare displayed IDs, values and coordinates against structured results before delivery.

## Verification and tools

Check the strongest novelty statement against current primary literature and record what was inaccessible. A missing search hit is not proof no work exists.

Consensus may generate candidate gaps or surface adjacent mechanisms; use `references/consensus-literature-discovery.md` from the ARF root when doing so. Challenge every candidate with alternative terminology, relevant subject databases and backward/forward citation searches. An empty ranked result set, sparse generated gap matrix or absent Meter cannot establish novelty. Bound statements to the searches actually executed and the studies actually screened.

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
  version: "0.3.0"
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

Prefer an HTML contribution for substantive results with multiple records, comparisons or evidence links. Apply `interactive-scientific-reporting` and combine related skills in one task report. Include verified milestones, blockers and next actions using milestone table; evidence links. Retain JSON milestone/evidence ledger; Markdown short update. Show missing evidence as UNAVAILABLE/UNVERIFIED, preserve limitations and compare displayed IDs, values and coordinates against structured results before delivery.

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
  version: "0.3.0"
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

Keep Proposal, aims and feasibility plan in the requested native format. Preserve DOCX or Markdown proposal; JSON evidence; CSV milestone criteria. Contribute evidence or issue tables to an integrated research report only when useful; do not create a standalone HTML report for this skill by default.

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
  version: "0.3.0"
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

Prefer an HTML contribution for substantive results with multiple records, comparisons or evidence links. Apply `interactive-scientific-reporting` and combine related skills in one task report. Include integrated findings, limitations and provenance using combined scientific sections; evidence matrix; methods. Retain JSON report companion; all native source artifacts; DOCX/PDF when requested. Show missing evidence as UNAVAILABLE/UNVERIFIED, preserve limitations and compare displayed IDs, values and coordinates against structured results before delivery.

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
  version: "0.3.0"
  priority: "P3"
  provenance: "original-arf"
---

# research-task-management

## Required inputs

Research objective, existing task list, evidence/status artifacts, priorities, resources, deadlines and destination constraints.

## Method

1. Use a short action list for focused tasks; do not introduce a workflow, tracker, delegation or separate report unless dependencies or the requested destination require it. Break work into concrete actions tied to questions, artifacts or decisions rather than vague activity labels.
2. Define completion evidence, dependencies, owner when known and realistic priority; distinguish experiments from administrative tasks.
3. Update status from actual evidence, retaining blocked/failed outcomes and reasons. Avoid treating an agent's promise as completion.
4. Present the next feasible actions and decisions; write to an external tracker only when the user's request authorizes that destination/action.

## Expected outputs

Task plan or authorized tracker update with dependencies, status evidence, acceptance criteria and next actions.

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

Keep Task plan and authorized tracker update in the requested native format. Preserve Markdown plan or native tracker; JSON status evidence. Contribute evidence or issue tables to an integrated research report only when useful; do not create a standalone HTML report for this skill by default.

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
  version: "0.3.0"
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

Prefer an HTML contribution for substantive results with multiple records, comparisons or evidence links. Apply `interactive-scientific-reporting` and combine related skills in one task report. Include recognition sites and documented assay limits using recognition-site map; comparison table. Retain JSON motif parameters/results; CSV sites; native digest output if executed. Show missing evidence as UNAVAILABLE/UNVERIFIED, preserve limitations and compare displayed IDs, values and coordinates against structured results before delivery.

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
  version: "0.3.0"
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

Keep Metadata, codebook and ID relationships in the requested native format. Preserve CSV/Excel metadata; JSON codebook/change ledger; Markdown issues. Contribute evidence or issue tables to an integrated research report only when useful; do not create a standalone HTML report for this skill by default.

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
  version: "0.3.0"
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

Use HTML only when actual externally produced data and a suitable viewer are available; unavailable visualization remains NOT TESTED. Apply `interactive-scientific-reporting` and combine related skills in one task report. Include trace quality, retained regions and unresolved calls using chromatogram only from decoded channels; quality and call table. Retain Original AB1; decoded trace/quality JSON; derived FASTA; trim/correction ledger. Show missing evidence as UNAVAILABLE/UNVERIFIED, preserve limitations and compare displayed IDs, values and coordinates against structured results before delivery.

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


---

---
name: scientific-peer-review
description: "Perform a skeptical scientific review of a study, analysis or research conclusion with actionable evidence-based findings."
license: MIT
metadata:
  version: "0.3.0"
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

Prefer an HTML contribution for substantive results with multiple records, comparisons or evidence links. Apply `interactive-scientific-reporting` and combine related skills in one task report. Include prioritized findings and required revisions using finding table; evidence matrix. Retain JSON findings; Markdown or DOCX review letter. Show missing evidence as UNAVAILABLE/UNVERIFIED, preserve limitations and compare displayed IDs, values and coordinates against structured results before delivery.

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
  version: "0.3.0"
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

Keep Slides, speaker notes and questions in the requested native format. Preserve PPTX or requested presentation format; notes; source bibliography. Contribute evidence or issue tables to an integrated research report only when useful; do not create a standalone HTML report for this skill by default.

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
  version: "0.3.0"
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

Keep Scientific figure and caption in the requested native format. Preserve SVG/PDF/PNG figure; source CSV/JSON; plotting code; caption. Contribute evidence or issue tables to an integrated research report only when useful; do not create a standalone HTML report for this skill by default.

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
  version: "0.3.0"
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

Prefer an HTML contribution for substantive results with multiple records, comparisons or evidence links. Apply `interactive-scientific-reporting` and combine related skills in one task report. Include alignment qc and coordinate mapping using color-coded alignment; variable-position table. Retain Alignment FASTA; JSON coordinate map/QC; CSV exclusions. Show missing evidence as UNAVAILABLE/UNVERIFIED, preserve limitations and compare displayed IDs, values and coordinates against structured results before delivery.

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
  version: "0.3.0"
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

Prefer an HTML contribution for substantive results with multiple records, comparisons or evidence links. Apply `interactive-scientific-reporting` and combine related skills in one task report. Include results, diagnostics and bounded interpretation using result table; figures from executed analysis. Retain Native analysis code; CSV results; JSON parameters/diagnostics; SVG/PDF figures. Show missing evidence as UNAVAILABLE/UNVERIFIED, preserve limitations and compare displayed IDs, values and coordinates against structured results before delivery.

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
  version: "0.3.0"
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

Prefer an HTML contribution for substantive results with multiple records, comparisons or evidence links. Apply `interactive-scientific-reporting` and combine related skills in one task report. Include assumptions, evidence and defensible alternatives using assumption matrix. Retain JSON assumption checks; Markdown analysis plan. Show missing evidence as UNAVAILABLE/UNVERIFIED, preserve limitations and compare displayed IDs, values and coordinates against structured results before delivery.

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
  version: "0.3.0"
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

When Consensus is included, prespecify it as a supplementary discovery source and read `references/consensus-literature-discovery.md` from the ARF root. Preserve query variants, modes, filters, retrieval date, returned records and ranking/export limits; keep its records in the same deduplication and screening flow. Include relevant subject databases and citation chasing according to the review question. A Consensus Deep/Pro synthesis or Meter is not a systematic-review protocol, exhaustive search export, independent reviewer or meta-analysis. If the exact result set cannot be reconstructed, disclose that limitation and do not claim complete coverage.

## Expected outputs

Protocol, complete search/screening logs, study-level extraction table, selection counts, bias assessment and qualified synthesis.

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

Prefer an HTML contribution for substantive results with multiple records, comparisons or evidence links. Apply `interactive-scientific-reporting` and combine related skills in one task report. Include screening, study evidence and synthesis using searchable extraction and bias tables. Retain JSON protocol/logs; CSV extraction/screening; RIS/BibTeX bibliography; Markdown protocol. Show missing evidence as UNAVAILABLE/UNVERIFIED, preserve limitations and compare displayed IDs, values and coordinates against structured results before delivery.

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


---

---
name: technology-feasibility-assessment
description: "Compare biotechnology product architectures against user requirements, primary evidence and quantitative biological, material, energy, time and cost budgets before selecting a platform."
license: MIT
metadata:
  version: "0.3.0"
  priority: "P2"
  provenance: "original-arf"
---

# technology-feasibility-assessment

## Required inputs

Requirement matrix; intended biological function and operating environment; candidate mechanisms; input/output ranges; accessible papers and supplements; engineering/resource constraints. Add sample/target abundance for sensing, or activity, yield and delivery parameters for other biological products. Essential identity may remain unknown for platform-level work, but not for identity-specific design.

## Method

1. Decompose each architecture into input preparation, biological function, transport/delivery, output, controls and physical interfaces. Identify which functions are actually needed. For sensing, distinguish recognition, signal generation and readout; LFA or a nanoparticle reporter alone does not establish analyte selectivity.
2. Search broadly through `scientific-literature-search` for mechanisms serving the required functions and competing solutions. Preserve a user's preferred candidate without assuming it wins. Do not inherit a preferred mechanism, home-use setting or equipment limit from an illustrative example.
3. Extract actual inputs/matrix, quantities, preparation, biological activity or analytical performance, temperatures, equipment, elapsed time, controls, storage evidence, manufacturing assumptions and cost scope. Record source locators and access. Whole-system evidence outranks combining component successes.
4. Build the relevant quantitative budget with recovery, active/accessible fraction, allocation and losses: target/signal for detection; activity, mass balance, yield or delivery for other products. Select relevant variables only, state units and do not double-count input or yield. Use bounded assumptions and identify the limiting step.
5. For molecular detection specifically, convert copies to molarity only with volume and Avogadro's constant. Keep target abundance distinct from reporter count/signal gain. Compare to detection limits measured under compatible matrix and readout conditions. Genotyping, when relevant, additionally needs ploidy, allele fraction and channel splitting; do not equate total specimen DNA with target-organism genomes. Use stochastic sampling models only with stated assumptions.
6. Compare hard constraints first; do not let a weighted score conceal a failed requirement. Label each requirement met-in-study, projected, contradicted or unknown. Include low/central/high assumptions and identify the experiment most likely to reject each candidate.
7. Return go, conditional-go, no-go or insufficient-evidence for the specified stage. Preserve independent reference/characterization testing. A failed candidate can justify a different architecture without claiming the original development target has been achieved.

Read `references/instrument-free-genotyping.md` only when working on that optional example. Its numerical targets, SNP biology and preferred AuNP/LFA mechanism are not general requirements.

## Expected outputs

Evidence-linked architecture matrix; unit-checked performance, material/energy, time and cost budgets as relevant; hard-constraint gaps; sensitivity to assumptions; prioritized falsification tests and recommendation with evidence status.

## Content audience

Choose machine, human, or separate outputs for both from the task's actual consumer.
For tools and agent handoffs, preserve typed domain data, exact IDs, evidence status,
provenance and limitations under the receiving schema; no prose wrappers or HTML requirement.
For a person, provide the requested readable deliverable, explaining findings and uncertainty.
When both are needed, derive the presentation from the machine records and link its sources;
do not replace canonical records with a polished summary. Existing native formats stay native.
Read `references/content-audiences.md` for routing, workflow schemas and migration rules.
The reporting guidance below applies only when a human presentation is needed.

## Verification and tools

Use accessible primary methods/supplements with `critical-paper-reading` and `citation-verification`. Run numerical calculations with an available local tool and retain inputs, units and output; if not run, label them proposed. Apply `interactive-scientific-reporting` when comparison tables merit it.

## Failure and escalation

Mark the affected feasibility question unresolved when a critical input, operating condition, performance measure or preparation step lacks evidence. Do not transfer performance across incompatible systems; for example a visible endpoint does not establish instrument-free operation.

## Limitations

Calculated margins and published component performance do not validate an integrated device. Novelty cannot be established from an incomplete search or absence of Consensus results.

## Test cases

Positive: an enzyme-kit concept uses activity retention, reconstitution and storage budgets without imposing genotyping or no-power requirements. Negative: claim a visible direct SNP result from high-copy pathogen data without an appropriate target budget; reject the inference. A protein sensor with an allowed pump must not be rejected for using power.

These scenarios define acceptance behavior, not executed product validation.


---

## Embedded reference: references/consensus-literature-discovery.md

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


---

## Embedded reference: references/content-audiences.md

# Content audiences and contracts

Choose the consumer before choosing a format. Machine content is for deterministic
processing, tool calls, state, agent handoffs and reuse. Human content is for understanding,
review, writing and decisions. Markdown instructions for an agent are instructions, not
a structured data API. JSON containing paragraphs is not automatically a useful data model.

## Routing

| Consumer | Required content | Delivery |
| --- | --- | --- |
| Tool, workflow or next agent | Typed fields, exact IDs, evidence status, provenance, limitations | Contracted JSON or a domain-native format |
| Researcher | Answer, significance, evidence, uncertainty and next decision in the requested language | Chat/Markdown; HTML for useful interaction; requested editable/document format |
| Both | Canonical data plus a separately identified presentation derived from it | Separate artifacts with source paths and hashes |

Do not generate two deliverables for every small answer. Pure teaching, editing and prose
requests can remain human-only. A machine-only stage does not need HTML or a polished report.
When a person requests raw JSON or a dataset, deliver that requested artifact. Respect the
receiving tool's existing schema instead of wrapping its input in this handoff format.

## Machine content

Keep stable field names and enums in English; preserve original IDs as strings, including
leading zeros. Use numbers and booleans as types, units and coordinate systems as explicit
fields, and null for unknown values with the reason/status separately recorded. Preserve
source language in quotations and free text. Never translate keys or round stored values
for presentation. Do not put Markdown fences or commentary around a parser-bound payload.

For new contracted workflow outputs, `arf-handoff-data/1` contains `schema`, `audience`
(`machine`), `artifact_id` (the exact produces key), `status`, `human_review` (`pending`),
nonempty `data` and `provenance` objects, and `limitations`/`contradictions` string arrays.
Status is PASS, FAIL, PARTIAL, NOT TESTED, UNAVAILABLE or UNVERIFIED and describes evidence,
not stage execution. A completed review may legitimately contain FAIL findings.
Put domain-specific records in `data`; retain complete existing analysis envelopes there
or reference native artifacts by path and hash. Do not flatten scientific records into
one summary paragraph. `templates/machine-handoff.json` is a synthetic structural example.
`templates/machine-handoff.schema.json` is the machine-readable interchange schema;
the workflow additionally checks artifact identity against the stage's declared output key.
To render a retained analysis, pass the original analysis file to `tools/report.py`;
do not pass the outer handoff envelope as though it were a report section.

The runtime checks envelope types, identity and finite JSON values. It does not validate
every domain field or prove the truth of supplied provenance. Use the skill's scientific
validator for sequences, citations, coordinates and other domain-specific semantics.

## Human content

Lead with the result or decision, explain its meaning, and make material limits visible.
Use accessible prose and labeled tables; keep technical logs and raw JSON in linked
artifacts or appendices. Show enough methods for review without exposing internal role
instructions or workflow plumbing as the main answer. A readable report must preserve
negative findings, uncertainty, evidence status and pending human review.

Presentations derive from canonical evidence. Record the artifact IDs and hashes used;
regenerate a presentation after source changes. Never scrape a rendered report to restore
canonical results when source records exist. A manuscript or original narrative input can
itself be primary evidence: review it directly and store review findings separately.

## Workflow enforcement and migration

New repository workflows declare `content_contract: arf-content-contract/1` and an
`output_contracts` entry for every produced artifact. Machine JSON is validated on submission;
native outputs retain their scientific formats and require the appropriate domain checks.
Human workflow outputs use Markdown, with optional HTML/DOCX/PDF presentation companions.
Receipts declare `presentation_sources` for each human output, listing required input IDs
or same-stage machine output IDs. The ledger resolves and records their hashes. This is
traceability, not proof that every sentence agrees with the sources; inspect that separately.

Existing ledger snapshots without this contract retain their previous semantics. Do not
rewrite old evidence, infer missing metadata, or retroactively call old outputs validated.
New runs use the updated workflow definitions. `templates/handoff.json` is an execution
receipt; `templates/machine-handoff.json` is a scientific data artifact, not a receipt.
Existing `arf.analyze` and `arf-report-section/1` schemas remain unchanged. Report companion
JSON is a presentation bundle; its retained analyses can be reused through their own schemas.


---

## Embedded reference: references/instrument-free-genotyping.md

# Optional illustration: instrument-free genotyping

This is an illustrative scenario for exercising general biotechnology product-engineering skills. The user clarified that the SNP project is not the actual skill-development objective. Read this file only when deliberately using that example or when a future user asks for a matching product. These are hypothetical development targets, not established performance, global skill requirements, an active product-development project or a wet-lab protocol.

## Product requirements

| Dimension | Proposed target | Verification to plan |
|---|---|---|
| User | No scientific training | Intended-user completion and interpretation |
| Sample | Cheek swab or saliva | Collection adequacy and matrix robustness |
| User actions | At most three | Explicit action counting, including hidden transfers |
| External equipment | None | Complete sample-to-answer audit |
| Electricity | None | Full energy/thermal architecture |
| Liquid measurement | None | Built-in metering or tolerance |
| Result time | 15–30 minutes | Collection/activation to interpretable result; declare clock start |
| Readout | Colored lines | All genotypes plus invalid/indeterminate interpretation |
| Storage | Room temperature | Define temperature/humidity range and duration, then validate |
| Reuse | Single use | Containment and disposal design |
| Desired material BOM | Below 20 ILS | Dated, scaled, scoped cost estimate |
| Reagents | Preloaded | Release, rehydration, compatibility and stability |

Analytical accuracy, acceptable invalid rate, shelf-life duration, ambient operating range and intended locus/reference have not been specified. Mark them unresolved, propose criteria with rationale, and do not invent an rsID from the cilantro example.

## Architecture and decision order

Start with user experience, then requirements and evidence, quantitative feasibility, architecture, target-specific design and staged prototypes. The first hypothesis is AuNP reporters plus allele-specific recognition and an LFA membrane without target amplification. It is a preference to investigate, not a demonstrated feasible architecture.

Compare direct detection, enrichment, signal amplification and internally amplified alternatives explicitly. RPA, CRISPR, strand displacement, paper transport and chemical self-heating may fill different system functions; they are not interchangeable whole-product solutions. No external instrument does not mean no internal thermal control. A laboratory reference assay (for example an appropriately validated PCR/CAPS/Sanger approach) supports accuracy assessment independently from the product route.

For a single-copy human locus, build the effective input budget through collection, human DNA fraction, recovery, genomic accessibility and channel splitting. Evaluate the weaker allele in heterozygotes and low-input invalids. Visual endpoint evidence from a pathogen or amplified synthetic target is insufficient to establish direct genomic SNP detection.

The result reports genotype. It must not promise that a person experiences cilantro as tasting like soap.

## Literature seeds and verification status

These three references were supplied by the user. Retrieval on 2026-12-02 through the available web tool encountered PMC browser checks and a publisher access error. Full methods and performance claims were **not independently verified in this update**. Retrieve original methods and supplements before using them as evidence; the notes below describe questions to check, not confirmed study findings.

| Supplied source | What to verify |
|---|---|
| [SNP identification in unamplified human genomic DNA with gold nanoparticle probes](https://pmc.ncbi.nlm.nih.gov/articles/PMC548375/) | Unamplified genomic input, purification/complexity reduction, array and reader requirements, target input, SNP discrimination and total time |
| [A gamepad-like nucleic acid testing device for rapid detection of SARS-CoV-2 via visible nested recombinase polymerase amplification](https://doi.org/10.1038/s44172-024-00229-w) | Full sample-to-answer actions, external heat/equipment, nested amplification containment, reported 30-minute/$7 scope and limits on transfer from pathogen detection to human genotyping |
| [Visualised genotyping assay with oral swabs in a closed tube by nested invasive reaction assisted with gold nanoparticle probes](https://pmc.ncbi.nlm.nih.gov/articles/PMC10190604/), supplied DOI [10.1049/nbt2.12123](https://doi.org/10.1049/nbt2.12123) | PCR/cycling and sample preparation, all genotype classes, naked-eye reading, crude matrix performance and equipment used outside the closed tube |

Log each source as supplied, discovered, metadata-verified, abstract-accessed or full-text/methods-reviewed. Do not copy the supplied numerical claims into a demonstrated-performance column until their actual support is inspected.


---

## Embedded reference: references/pcr-bench-sheet.md

# PCR bench-sheet input and execution

This utility formats an already-defined experiment, not an assay recommendation. All example
parameters are synthetic software fixtures. Python >=3.11 runs calculations without third-party
packages. PDF output additionally uses ReportLab; it is optional and not installed by ARF setup.

Run from the repository or generated plugin root:

```sh
python tools/arf.py analyze pcr-bench input.json --output fresh-plan.json
python tools/pcr_bench_pdf.py input.json --output fresh-bench.pdf
pdftoppm -png -r 120 fresh-bench.pdf fresh-bench
```

Open every rendered page; verify no clipping, substitutions, broken tables or lost handwriting
space. The PDF command creates a same-stem JSON receipt with original parameters, canonical/raw
input hashes, result hash, PDF hash, Python/ReportLab versions and command. Output paths must be fresh.
`VALIDATED_PLAN` means arithmetic/allocation validation, not experimental validation.

Small plans use a measured compact layout: mix/program panels above a strip map, then a single
two-column sample key beside gel instructions. The 8- and 12-tube fixtures fit one A4 page.
Larger or longer content falls back to flowing pages, retaining readable text and writing space.
Numeric input is bounded to at most nine decimal places, eighteen significant digits and values
below 1e10 to keep decimal arithmetic exact within the supported calculation bounds.

## JSON schema (strict fields)

Required top-level fields:

- `experiment`: nonempty title; `excess_percent`: explicit finite nonnegative decimal, at most 100.
- `programs`: object keyed by exact program IDs. Each has `total_cycles` and `blocks`.
  Each block has `name`, integer `repeats`, boolean `cycling`, and a nonempty `steps` list.
  Each step has `temperature_c` (0..110) and positive `seconds`. For a final indefinite
  hold only, use `hold: true` and omit `seconds`. Noncycling blocks repeat once.
  Total cycles equal the sum of repeats of cycling blocks, not the number of steps.
- `recipes`: object keyed by recipe IDs. Each has `primer_pair`, `gene`, `forward`, `reverse`
  (names, not inferred sequences), `reaction_ul`, `template_ul`, and `components`.
  Each component has unique `name`, positive numeric `stock_value`, nonempty `stock_unit`,
  and nonnegative `volume_ul`. For neat water use stock value 1, unit `neat`; this is an
  explicit identity convention, not a molarity. Include every dispensed component explicitly.
  Sum of component volumes plus template volume must equal reaction volume exactly.
  Decimal strings are recommended; no pipetting rounding or unit conversion is performed.
- `groups`: explicit list of objects with `recipe`, `program`, `samples`, `replicates` and
  optional `kind` (`sample`, default; or `positive`). `samples` is a list of exact string
  identifiers or null writing slots. Replicate counts are required; a group expands only its
  supplied samples. Positive controls need a label. Do not enumerate an NTC as a sample.
- `gel`: `row_capacities` is a nonempty list of actual integer well capacities. Optional
  `marker_lanes` supplies a list of 1-based reserved lane numbers for each row, accompanied
  by `marker_label` if any lanes are reserved. Every reaction is loaded once. No marker is
  inferred. Unused wells are allowed; missing capacity is an error.

The user's QIA gel convention is 12 wells per row. Both bundled examples explicitly use
`"row_capacities": [12]`. A requested marker consumes one of these 12 wells; twelve PCR
products plus a marker require another row. This does not change the eight-tube strip default.

Optional fields:

- `ntc_overrides`: list of `{primer_pair, program, count}` for used combinations. Default
  count is one per combination, irrespective of the number of groups/replicates. Zero is
  permitted only as an explicit choice. Positive controls are only the declared groups.
- `strip_size`: integer 1..24, default 8. `mix_programs`: boolean, default false.
- `share_mixes`: boolean, default true. Shared mixes require the same primer pair, names,
  volumes and stock values/units. Reordered components and equivalent decimal spellings
  compare equally. Units with different spelling do not merge. A conflicting recipe for
  one pair/program is rejected rather than choosing an arbitrary NTC recipe.
- `synthetic`: boolean, default false; true prints a prominent example notice.
- `results`: boolean, default false; adds only an empty observations table when true.
- `language`: default `en`; `labels`: optional custom display-label dictionary. The renderer
  exposes label keys in `tools/pcr_bench_pdf.py` (`LABELS`). Other languages require all
  labels translated. Non-ASCII Latin text requires `--font path/to/covering.ttf`. Identifiers
  are never translated. RTL and complex shaping are explicitly unsupported by this renderer;
  keep the validated JSON and use a suitable alternate renderer with visual review.

Tube order follows program insertion order, then group/sample/replicate order; NTCs follow
the declared reactions within each program. Null slots remain distinct physical tubes.
The two-column key is the only sample-to-tube key; reaction metadata remains in JSON.
Mix excess multiplies only pooled components. Template/water is always per tube, outside the mix.
Limits of 10,000 total reactions and 1,000 repeats per block bound accidental oversized inputs.

## Synthetic examples

`fixtures/examples/pcr-bench-single.json`: three sample slots x two repeats, one declared positive
and one automatic NTC = eight tubes. Includes a leading-zero ID and blank handwriting slots.

`fixtures/examples/pcr-bench-multiple.json`: five samples in each of two programs, plus one NTC
per program = twelve tubes. Two cycling blocks demonstrate cycle summation. Program separation
leaves two unused positions per strip. Both programs use the same compatible pooled recipe.
These fixtures are also shipped under the same paths in the generated plugin package.
