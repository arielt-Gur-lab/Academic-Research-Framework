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
