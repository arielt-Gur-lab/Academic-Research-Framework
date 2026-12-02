# Scientific reporting component contracts

## Composition and boundaries

Use one `arf-report-section/1` object per coherent evidence class with nonempty `title`, `status`, `provenance` and `kind` (observations, predictions, interpretation, unresolved), plus optional notes, limitations, legacy tables and components. The full section is retained verbatim in `arf-scientific-report/1` JSON. Native ARF envelopes retain their original hashes. Rendering does not authenticate external data or replace native artifacts.

```json
{
  "schema": "arf-report-section/1",
  "title": "Synthetic comparison",
  "status": "SYNTHETIC",
  "kind": "observations",
  "provenance": {"source": "authored synthetic fixture"},
  "components": [
    {"type": "table", "title": "Records", "selection_group": "samples",
     "data": {"rows": [{"id": "001", "value": 4}, {"id": "002", "value": null}]}},
    {"type": "matrix", "title": "Missingness", "selection_group": "samples",
     "data": {"rows": ["001", "002"], "columns": ["measurement"],
              "values": [[4], [null]], "units": "AU", "mode": "missing"}}
  ]
}
```

Each component requires a registered type, nonempty title and data object. Optional selection_group enables highlighting only across an explicit common namespace; exact string IDs must match. No implicit sample mapping. Numeric input means finite JSON number, never numeric text or Boolean. Null means missing, not zero. Use separate sections for predicted and observed evidence. Keep source IDs, units and evidence limits in each section. Unknown type or malformed data rejects the affected report before file creation.

## Capability matrix

Status below describes code implementation; CI and browser execution are separately recorded. All new types have synthetic scenario and contract coverage; external signal/topology inputs are not independently verified.

| Component | Scientific purpose / required data | Implementation and interactions | Relevant roles / workflows | Limitations |
|---|---|---|---|---|
| table | Evidence, publications, findings, comparisons; rows; optional ordered columns | Implemented; search, sort, multi-column filter, CSV, optional linked ID | All roles/workflows | 5,000 rows / 100,000 cells budget; all source data retained |
| matrix | Numeric comparisons, heatmaps, missingness; unique row/column labels, rectangular values, units, mode=value/missing | Implemented; exact cell values, linked row and underlying CSV | Bioinformatics, data manager, evidence, statistics, product; sequence, literature, progress, replication, product | Numeric-only; 10,000 cells; color not inferential |
| scatter | Replicate, residual, dose-response observations; rows with string id, numeric x, y or null; axis labels with units | Implemented; inspect, SVG, zoom, linked IDs | Statistics, bioinformatics, product; replication/product | 2,000 records; no fitted model |
| line | Supplied trajectories/curves; scatter contract, optional series | Implemented; supplied row order, gap for null y, inspect/SVG/zoom/linked IDs | Statistics, product; replication/product | No interpolation, fitting or sorting of source order |
| interval | Supplied effect sizes/bounds; scatter contract plus low/high and interval_definition | Implemented; inspect/SVG/zoom/linked IDs | Statistics, reviewer, product; replication/product | Bounds must contain supplied estimate; no CI calculation |
| timeline | Milestones or experiment intervals; id, label, start/end, status, units | Implemented; inspect/SVG/zoom/linked IDs | Director, mentor, experimental designer, product; design/progress/product | 100 events; no inferred completion or dependency calculation |
| features | Primer, amplicon, restriction, gene/protein maps; length, reference_id, 1-based-inclusive coordinates, units; rows id, label, start/end, strand | Implemented; inspect/SVG/zoom/linked IDs | Molecular biology, bioinformatics; sequence/primer | 100 features; no coordinate conversion or cleavage inference |
| layout | Tube/plate allocation; nrows/ncols (1–48), proposed/executed, rows id, row/column, treatment, control | Implemented; exact cells and linked IDs | Experimental designer, molecular biology, product; design/primer/product | No implied randomization; unsupplied cells visibly unknown |
| trace | Actual decoded A/C/G/T arrays, sample_id, source, calls: zero-based position, original, proposed or null, quality or null | Implemented with external data requirement; actual channels, supplied calls, SVG, zoom | Bioinformatics; sequence | 12,000 indices; no decoder, peak calling, smoothing or link group |
| tree | Supplied rooted topology; source, unique node IDs, parent/null, label, optional supplied length | Implemented with external data requirement; topology/inspect/SVG/zoom/linked IDs | Bioinformatics; sequence | 250 displayed nodes (10,000 validated); cladogram, not branch-length-scaled; no inference |
| Existing native alignment, variant, PCR, restriction, BLAST, evidence and summary views | Executed native result envelopes | Existing supported behavior retained | Corresponding specialist and workflow | Existing mapping and engine boundaries apply |
| Dedicated histogram, box/violin, density, survival, forest orientation, fragment/gel, geographic, network/dependency, decision-tree viewers | Require explicit upstream results or observed artifacts | Deferred; use suitable existing primitives or native files, never claim specialized rendering | Relevant specialists | Not implemented as dedicated components |
| AB1 decoding, tree inference, genome-wide BLAST, model fitting, confidence estimation | Scientific analysis | Unsupported by renderer; requires verified external engine | Relevant specialists | No scientific inference or evidence reconstruction |

## Interactions and exports

Search and column filters combine with logical AND and display visible/total counts. Sorting changes display order only. Selecting an exact ID highlights matching marks in the same namespace, without changing filters; Reset clears filters and selection and restores zoom. SVG zoom changes display scale; scroll to pan. SVG downloads preserve the full figure, not the selected zoom. Data JSON is the lossless source companion; CSV exports all displayed table records in original source order, not just filtered rows. CSV null is empty; spreadsheet-dangerous text is prefixed with an apostrophe to avoid formula execution. Import identifier columns as text; spreadsheet auto-conversion is outside the renderer. JSON preserves exact values, types and IDs. PNG export is deferred. No remote resources or telemetry.

## Selection profiles

Sequence and assay: use native alignment/variant/PCR envelopes, record tables, matrix and features; trace/tree only with valid external inputs. Literature and review: source-linked tables and missing evidence, not invented strength. Design: allocation/layout, controls and explicit proposed status. Statistics: replicate and model-output scatter/line/interval, never calculate summaries inside the renderer. Progress: supplied milestones, blockers and acceptance criteria. Product: assumptions, measurements, quotation/estimate distinctions, cost matrices and prototype gates. Audit: original/reproduced records and discrepancies. The eight workflow JSON files specify task-specific structured inputs, conditional components, native artifacts and integration stages; the 13 portable roles specify their responsibilities.

## Verification

Run `python tools/export.py`, `python tools/validate.py`, `python -m unittest discover -s tests -v`, `python benchmarks/run.py` and `python tools/report_component_examples.py --output-dir <fresh-directory>`. See the feature-branch CI for executed results. Inspect offline browser output, filters, linked selection, exports, zoom, RTL/narrow screen and print; record separately which actually ran. A valid renderer does not establish biological or experimental validity.
