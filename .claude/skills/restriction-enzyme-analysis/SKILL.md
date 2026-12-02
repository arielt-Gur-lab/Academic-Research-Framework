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
