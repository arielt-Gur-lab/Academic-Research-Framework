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
   Default English output MUST use the canonical CYP51 bench-sheet visual contract in the
   reference, implemented by the renderer. Do not improvise a new layout or recreate the PDF
   manually. Full-width experiment, master mix, thermal program and strip map; sample key and gel
   loading side by side only when measured to fit. Paginate larger plans without shrinking text
   or removing writing space. Follow the language/font options and renderer limits for translations.
7. Render every PDF page to images and inspect legibility, clipping, table splits, blank writing
   space and identifier fidelity. Check the final PDF against the JSON before handing it to the bench.

## Canonical output design

The user-approved CYP51_bench-7.12.26.pdf is the visual standard, not a source of PCR conditions.
Use portrait A4, a large uppercase title and experiment subtitle, writable Date / Operator / Run ID,
a four-metric summary strip, numbered dark section bars (navy, teal, purple, navy, teal, ochre),
light alternating table rows, reagent checkboxes, eight-position strip cells, and one two-column
sample key next to gel instructions with handwritten notes when space permits. Use exact validated
values and user-supplied names; never copy example concentrations, timings, counts or controls.
Inspect the generated pages against this contract; do not claim visual verification without it.

## Expected outputs

Printable English A4 PDF and separate source-linked JSON plan/receipt with counts, mixtures,
reaction identities, strip positions, one sample key, gel allocation and explicit limitations.
Keep the source JSON unchanged. Date, operator and run identifier remain writable at the top.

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
