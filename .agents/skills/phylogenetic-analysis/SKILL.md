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
