ARF version: 0.3.0
Canonical SHA-256: 475b1bc36fb4168554c43773fdd4dac66b03310e8dfe8a352bc0f9bc87556ec7
Generated snapshot; no automatic synchronization.

# Everyday use

- Discover a skill: "Is there an ARF skill for my question? Read and apply the smallest relevant
  set of skills. If none fits, tell me. Return the requested result, not a workflow unless needed."
- Specific skill: "Use ARF skill citation-verification on the attached paper and claims.
  Separate metadata checks from whether the paper supports each claim. State access limits."
- Optional agent role: "Use the Evidence Validator role. Review the original supplied evidence before
  reading my interpretation. If you cannot delegate, label this a single-model review."
- Combined skills: "Use scientific-literature-search, doi-validation, claim-evidence-mapping,
  then critical-paper-reading for my question. Save the search terms and unresolved sources."
- Sequence task: "Use fasta-quality-control and reading-frame-validation on my uploaded data.
  Keep sample 001 distinct from 1. Ask for reference accession.version, strand and genetic code
  before interpreting substitutions. Execute calculations only if a suitable tool is available."
- Experimental review: "Use experimental-design-review and statistical-assumption-validation.
  Identify my treatment assignment unit, missing controls and biological replication."
- Biotechnology product: "Use biotechnology_product_engineer and the biotechnology-product-development
  workflow. Start with my intended user, biological function and product requirements.
  Compare architectures, quantify the limiting assumptions and plan staged prototypes.
  Apply assay, sequence or microfluidic skills only when relevant to this product."
- Consensus discovery: "Use scientific-literature-search with Consensus when accessible.
  Record actual queries, filters and access limits, then verify claims in primary papers.
  Mark Consensus NOT RUN if unavailable; do not substitute generated summaries."
- Learning: "Use Academic Mentor with critical-paper-reading. Let me propose an interpretation,
  then challenge it using the paper's evidence and suggest one concrete reading exercise."
- Version check: "Read the ARF version and canonical SHA-256 from uploaded files. Report
  conflicting versions; do not invent the hash or assume the latest local repository is loaded."

Optional workflow examples, in order: literature search → verification → critique → summary;
sequence QC → reference/variant checks → reproducibility review; primer QC → authorized
specificity analysis → limitations; hypothesis → experimental/statistical review → critique;
manuscript → citations → peer review → revision; project status → gaps → prioritized plan;
published study → authorized replication → discrepancies → reproducibility report.
For each handoff retain original evidence, methods, outputs and unresolved findings.

Updating: edit canonical repository sources, run `python tools/export.py`, validate, then remove
superseded Project files and upload the new files. Replace the Project Instructions text too.
GitHub sharing: with permission create a private remote and push a reviewed release commit.
Manually download its generated export files for this Project. A repository URL alone grants
neither automatic access nor synchronization; verify the version/hash after every update.
