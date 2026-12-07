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

## Canonical visual contract (default English)

Reference: user-approved `CYP51_bench-7.12.26.pdf` (7 December 2026), portrait A4.
This defines visual layout only, not scientific parameters. Use the deterministic renderer;
do not redraw a one-off PDF. The layout is:

- Large uppercase PCR BENCH SHEET title; experiment subtitle; Date, Operator, Run ID blanks.
- Four-metric pale-blue strip: total reactions with control breakdown, mix equivalents with excess,
  final reaction volume(s), total PCR cycles (per-program values if different).
- 01 Experiment (navy #254D61): gene, primer pair, stock information, program, master-mix lot blank.
- 02 Master mix (teal #256E65): full-width Reagent / 1× / actual equivalents × / Added table,
  checkboxes per reagent, total premix and exact separate DNA/water dispensing instructions.
- 03 Thermal program (purple #62537F): full-width Stage / Repeats / Temperature / time table.
- 04 PCR strip map (navy): labeled strip and mix/program assignment, numeric tube cells only,
  dash-marked unused positions; mixed strips explicitly label per-tube assignment.
- 05 Sample key (teal) and 06 Gel loading (ochre #806329) side by side when measured to fit;
  one key row per tube, blank handwriting cells, actual gel well ranges, marker only if requested,
  gel/image ID and notes lines. Results only on explicit request.
- Restrained dark ink, pale blue-gray header and alternating white/pale rows; readable sans serif,
  thin grid, modest margins; footer identifies plan validation and source hash.

Keep 01–04 full width, including on large or multi-program plans. If the measured compact
layout does not fit, flow onto additional A4 pages without shrinking writing space or dropping
reactions. Translated/custom-label output retains the existing translation-compatible renderer.
Use exact validated values, never import scientific values from the reference. Visual inspection
of every output page is required separately from arithmetic validation.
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
