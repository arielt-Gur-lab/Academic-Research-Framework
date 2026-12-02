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
