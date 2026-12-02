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
