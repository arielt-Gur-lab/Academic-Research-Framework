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
