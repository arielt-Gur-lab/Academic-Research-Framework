# Scientific research reporting

## Machine data and human presentation

The [content audience policy](../references/content-audiences.md) defines two distinct purposes. Use contracted data for automation and handoffs; use readable narrative or interactive reports for people. Create separate source-linked artifacts when both are needed. New workflow runs validate declared output contracts; old ledger snapshots retain their original semantics. A report JSON companion is a presentation bundle, not a replacement for the domain data contract.

The reporting layer presents actual research-task outputs. It does not extend the framework dashboard or supply missing scientific engines. `reports/output-format-audit.json` and its Markdown companion preserve the original Expected outputs sections of all 44 pre-upgrade skills and 12 agents, with explicit format decisions.

## Format selection

Use one integrated HTML report when filtering records, inspecting coordinates or following evidence links helps answer the research question. A short explanation stays Markdown; a manuscript stays editable DOCX/Markdown; slides stay PPTX or the requested presentation format. Keep FASTA, GenBank, Newick/Nexus, CSV/Excel, original AB1 files, scripts and publication-quality figures in their native formats. An HTML report accompanies these artifacts rather than replacing them.

The initial audit classifies 28 skills as HTML-preferred for substantial results, five as conditional, nine as native-first and two as dependent on external trace/tree capabilities. These categories guide presentation; they do not claim that an analysis engine or specialized viewer has been validated.

## Local execution

Use the repository's Python environment from the ARF root. Generate a scientific result and report together:

```powershell
.\.venv\Scripts\python.exe tools/arf.py analyze variant fixtures/examples/variant-synonymous.json --output runs/example/variant.json --html runs/example/variant-report.html --synthetic
```

Create the run directory before executing commands if it does not exist. For a combined report from existing native result envelopes:

```powershell
.\.venv\Scripts\python.exe tools/report.py runs/example/variant.json runs/example/reference.json --output runs/example/final-report.html --title "Sequence findings"
```

Each report has a same-stem JSON companion with schema `arf-scientific-report/1`. Choose fresh output paths; result and report companions must not collide. Both commands accept `--synthetic` for demonstration data; `--lang he` on the report command requests RTL layout but does not translate English interface labels. Default report language is English. Preserve original result envelopes and input files. A synthetic fixture is not biological validation. When combining native result envelopes, pass `--synthetic` if any source is a fixture; recomposing an existing report companion preserves its synthetic flag.

Scientific computation remains in `tools/arf.py` or a separately verified external engine. The renderer accepts supported native analysis envelopes, existing report companions and supplied report sections described below. Arbitrary external trace, tree or statistical output must not be passed off as a native result. Inspect current CLI help and validation evidence for the supported presentation scope.

## Supplied research sections

Use the `arf-report-section/1` schema for literature screening, design reviews, research milestones, peer-review findings and other supplied structured material. It requires no invented analysis operation or scientific-result hash. The required fields are:

| Field | Type and meaning |
|---|---|
| `schema` | The exact string `arf-report-section/1` |
| `title` | Nonempty section title |
| `status` | Nonempty supplied status, such as `UNVERIFIED`, `PARTIAL` or `REQUIRES_REVIEW` |
| `kind` | One of `observations`, `predictions`, `interpretation`, `unresolved` |
| `provenance` | Nonempty object describing actual sources, methods and access limits; unknown fields remain explicitly unavailable |

Optional `notes` and `limitations` are arrays of strings. Optional `tables` is an array of objects containing `rows` (an array of field/value objects), `caption` (a string) and optional `columns` (an ordered array of field names). Without `columns`, the renderer uses the union of row keys. Include IDs, evidence status, source locators, units and uncertainty in rows as appropriate. `null` is displayed as not supplied/unresolved; an empty table is not interpreted as successful validation. Text and nested data are escaped rather than executed as markup.

For example, this structural example explicitly describes missing evidence rather than supplying fabricated research results:

```json
{
  "schema": "arf-report-section/1",
  "title": "Evidence access limitations",
  "status": "UNVERIFIED",
  "kind": "unresolved",
  "provenance": {"source_access": "No primary evidence supplied"},
  "notes": ["No support judgment has been made."],
  "tables": [{"caption": "Unresolved checks", "rows": []}],
  "limitations": ["Obtain the original evidence before assessing claims."]
}
```

Save supplied sections as JSON and pass them to the same `tools/report.py` command, alongside native analysis results if relevant. Supplied provenance and review judgments are labeled as supplied, not independently verified. Renderer validation checks structure and native-envelope integrity; it does not verify semantic claim support.

## Current presentation boundary

The shared renderer provides searchable/sortable tables, evidence matrices, codon comparisons, a nucleotide substitution map, validated alignment views, predicted amplicon and recognition-site maps, descriptive observation plots, structured results and expandable provenance. It preserves other native results as field tables and complete structured data.

Optional `components` in `arf-report-section/1` add reusable validated tables, numeric/missingness matrices, scatter/line/interval plots, timelines, reference feature maps, proposed/executed layouts, decoded trace arrays and supplied rooted topology. See [component contracts and capability matrix](../references/scientific-reporting-components.md). No new analysis engines are included. Actual source AB1 and tree files remain native, and branch lengths are not used to scale topology. Arbitrary external images, geographic maps, decision trees and dedicated distribution viewers remain unsupported.

Generate eight labeled examples with `python tools/report_component_examples.py --output-dir runs/report-components`. The directory must not already exist. This executes bounded native variant/PCR fixtures and renders authored synthetic component data; it is not an eight-domain scientific evaluation. The HTML and JSON are self-contained. Browser validation is a separate check.

## Report contents

Never break a word or scientific identifier across lines, including long underscore-separated
sample names. Table cells grow to the intrinsic token width; prose can wrap between words.
Wide tables scroll horizontally on screen and scale as a whole for A4 printing. Very wide tables
may need larger paper or the accompanying HTML/JSON for comfortable reading; do not split IDs to fit.

- Begin with the research question, principal findings, actual execution status and material limitations.
- Preserve exact sample identifiers, accession versions, coordinate conventions, strand, reading frame, units and parameter choices.
- Present record comparisons in sortable/filterable tables, evidence in claim-source matrices and supported mapped features in coordinate views.
- Distinguish observations, predictions, interpretations and unresolved questions. A hash verifies consistency, not scientific validity.
- Carry original source locators, short supporting quotations when accessible, contradiction records, missing evidence and human-review status into the report.
- Retain methods, provenance and source-result data in expandable sections; keep all necessary content readable in print.

Do not invent chromatograms, trees, diagnostic statistics or experimental validation. AB1 trace viewers require actual decoded channel data and base-call positions; retain original and proposed calls separately. Phylogenetic figures require actual tree topology and support values. Statistical figures require documented executed analyses. Missing data or engines remain UNAVAILABLE/NOT TESTED. Recognition motifs do not establish cleavage, and local primer matching does not establish genome-wide specificity.

## Workflow handoffs

Each workflow has an additive `reporting` contract. The final integration stage assembles useful contributions and records the HTML/JSON companion paths and hashes in its existing report or manifest. Existing ledger `requires` and `produces` keys are preserved; do not replace an existing handoff artifact with an unrelated HTML file or add extra receipt keys rejected by the ledger. Multiple skills can contribute to the same report without generating intermediate HTML files.

## Verification and portability

Compare visible values and identities against machine-readable results, including missing and blocked cases. Verify coordinate mapping and reference versions. Open the actual HTML file offline, inspect browser screenshots, test interactions and examine print layout. Record what actually ran, including any NOT TESTED checks. Structural export validation and fixture passes are separate from scientific or visual validation.

Self-contained reports must not require a server, external CDN, telemetry or data transmission. A user following an external DOI/source link deliberately leaves the report; such links are not evidence that the source was retrieved or verified.

Portable ChatGPT instructions cannot install the renderer or guarantee file tools. If the environment cannot create HTML, return the available Markdown/native deliverable and state that HTML was not generated. If HTML can be created but not viewed, identify visual checks as NOT TESTED. Do not substitute a mock execution log.
