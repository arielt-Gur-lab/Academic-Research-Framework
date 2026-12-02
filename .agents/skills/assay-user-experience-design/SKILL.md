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
