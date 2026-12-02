<div align="center">

# Academic Research Framework
### Your research, connected.

Move from a question to a reviewable result. Find the right capability,
follow its handoffs, and keep uncertainty visible.

**Version 0.2.0 · Local research support · Python 3.11+**

[Explore the dashboard](dashboard/index.html) · [Browse skills](dashboard/skills.html) · [Quick start](#start-using-it) · [Changelog](CHANGELOG.md)

</div>

---

| 52 registered skills | 13 agent definitions | 8 research workflows | 15 local operations |
|:---:|:---:|:---:|:---:|
| Reusable scientific procedures | Roles, boundaries and handoffs | Explicit artifact contracts | Bounded deterministic utilities |

ARF connects literature, molecular biology, bioinformatics, plant pathology and related
doctoral research in one versioned framework. Use it in **Codex**, **ChatGPT Projects**,
**Claude Code** or **Claude Projects**, with canonical instructions and generated adapters.

## Explore the framework

| Start here | What you will find |
|---|---|
| [Framework overview](dashboard/index.html) | An offline HTML introduction, capability counts and recorded validation evidence |
| [Skill catalog](dashboard/skills.html) | Searchable scientific procedures and their scope |
| [Sequence, reference and variants](dashboard/sequence-reference-variants.html) | QC → reference → variants → audit → integration |
| [Scientific HTML reports](documentation/scientific-reporting.md) | Interactive evidence tables and sequence views with JSON companions |
| [Architecture](documentation/architecture.md) | How skills, roles, workflows and deterministic tools fit together |

Open `dashboard/index.html` locally after cloning to use the HTML interface. GitHub displays
the HTML source; the README provides a GitHub-compatible overview of the same project.
The dashboard is a presentation prototype: it does not launch agents or execute analyses.

> **Human judgment stays in the loop.** Review original evidence, unresolved contradictions
> and the limits of each operation before accepting a scientific conclusion. Registered
> capabilities and passing synthetic tests do not certify assays or establish scientific validity.

## Start using it

Open **this directory**, `Academic-Research-Framework`, as your Codex project. The surrounding
workspace is a different Git repository. Canonical skills are in `.agents/skills`; native agent
definitions are generated in `.codex/agents`. Use `$fasta-quality-control`, `$citation-verification`,
or another skill name. For example:

> Use $fasta-quality-control on my supplied sequences, preserve sample IDs, and write a QC report.

> Delegate an original-evidence review to evidence_validator, then ask scientific_reviewer to
> independently assess my claim. Record actual runs and any disagreement; do not simulate delegation.

Host trust/settings can affect discovery. See `reports/host-discovery.json` for observed CLI checks
and `reports/release-report.md` for what was actually run. If a role is unavailable, use its portable
definition and explicitly label a single-model review. Do not claim independent execution.

The repository has a working isolated `.venv` on this computer. From PowerShell:

```powershell
.\.venv\Scripts\python.exe tools/arf.py analyze variant fixtures/examples/variant-synonymous.json
.\.venv\Scripts\python.exe tools/arf.py analyze fasta fixtures/examples/fasta-ambiguous.json
.\tools\validate.ps1
```

For a fresh checkout with Python 3.11+:

```powershell
.\tools\setup.ps1 -Python 'C:\path\to\python.exe'
.\tools\validate.ps1
```

Setup creates only a local virtual environment, generated exports and native definitions. It
downloads no packages. If `python` resolves to a nonworking Windows Store alias, pass the path
to a working interpreter; the environment-inspection report records the runtime used here.
On other systems: `python3 -m venv --without-pip .venv`, then run the Python scripts directly.

## Choose the workflow

| Research task | Workflow definition |
|---|---|
| Literature to scientific summary | `workflows/literature-evidence-summary.json` |
| Sequence/reference/variant analysis | `workflows/sequence-reference-variants.json` |
| Primer specificity and limitations | `workflows/primer-specificity-assessment.json` |
| Hypothesis and experimental/statistical critique | `workflows/hypothesis-design-review.json` |
| Manuscript verification and revision | `workflows/manuscript-verification-revision.json` |
| Project gaps and next actions | `workflows/research-status-action-plan.json` |
| Published-study computational replication | `workflows/published-study-replication.json` |
| Biotechnology product requirements, feasibility and prototypes | `workflows/biotechnology-product-development.json` |

The workflow ledger verifies handoff artifacts and their hashes; the host performs actual agent
delegation. It does not launch models or certify the content of a report. See `workflows/README.md`
and `documentation/tool-reference.md` for state/receipt commands and schemas.

## Biotechnology products and Consensus

Use `biotechnology_product_engineer` to work backward from the intended user and biological
function to requirements, architecture, quantitative feasibility, manufacturing cost and
staged prototypes. Its seven new skills cover feasibility, biosensors, molecular assays,
fluidics, prototyping, cost and assay user experience. Select only relevant mechanisms;
SNP/home-genotyping is an optional illustration, not the agent's scope or a default brief.

> Use Biotechnology Product Engineer on my product brief. Compare feasible architectures,
> expose limiting assumptions, and plan measurable prototype gates before detailed design.

Literature Researcher and seven literature/evidence skills now support Consensus discovery
through actually available connectors, authorized browsing or supplied results. Preserve queries,
filters and access limits, and verify claims in original papers. This update does not connect
an account or add a bundled Consensus client. See `references/consensus-literature-discovery.md`.

See `reports/biotechnology-consensus-update.md` for validation and remaining limits.

## What is automated

The dependency-free Python core handles DNA FASTA/ID QC, contiguous plus-strand standard-code SNV
consequences, reading-frame arithmetic, reference consistency, alignment coordinate checks,
bounded local primer and restriction-motif scans, descriptive statistics, and structured evidence,
design and contradiction guards. Claim entailment and biological interpretation require review.

Optional explicit GET clients retrieve public Crossref metadata, Europe PMC search pages and
NCBI nucleotide records. They never submit sequences to remote BLAST. External BLAST, AB1 readers,
aligners, phylogenetic engines and inferential statistical packages are **not installed by ARF**.
Their skills provide procedures and acceptance checks; absence of an engine remains visible.

Read the limits and input fields in `documentation/tool-reference.md`. Results retain parameters
and may contain sensitive data: use a private run directory. No raw research data belongs in Git.

## Use the same framework in ChatGPT Classic

1. Create a ChatGPT Project named Academic Research Framework.
2. Paste `exports/chatgpt/CHATGPT_PROJECT_INSTRUCTIONS.md` into Project settings → Instructions.
3. Upload the other five `CHATGPT_*.md` files from `exports/chatgpt/`.
4. Ask: “Read the ARF version and canonical hash, then use the citation-verification skill.”
5. Supply the evidence you want analyzed. Require actual source/tool access to be disclosed.

The core file contains all 52 full skill instructions and shared references; the agent registry contains all 13 roles.
This works as portable context and does not require access to your Codex filesystem. It does not
install native agents, guarantee tools or synchronize automatically. See
`exports/chatgpt/CHATGPT_COMPATIBILITY.md` for file-limit fallbacks, direct-import uncertainty,
role use, and version checking. `exports/chatgpt-arf-0.2.0.zip` is a convenience bundle to extract.

After editing canonical sources, run `.\tools\update.ps1`. Replace old Project files and instructions
manually. The shared source is the
[GitHub repository](https://github.com/arielt-Gur-lab/Academic-Research-Framework).
Uploaded Project files do not synchronize automatically. `exports/plugin-arf-0.2.0.zip` and the generated local marketplace are
optional native packaging, not a published or globally installed plugin.

## Use the same framework in Claude

Claude Code: open this repository root. Generated `CLAUDE.md`, `.claude/skills` and
`.claude/agents` provide 52 skills and 13 native role definitions. Invoke
`/fasta-quality-control`, or request the `evidence-validator` subagent.

Claude Projects: extract `exports/claude-arf-0.2.0.zip`, paste
`CLAUDE_PROJECT_INSTRUCTIONS.md` into project instructions, and add the other five
`CLAUDE_*.md` files to project knowledge. These are portable context, not native agents.

See [Claude setup and verification](documentation/claude.md). Regenerate all hosts with
`python tools/export.py`; replace uploaded Project files manually. Live Claude execution
and authenticated Project upload have not been tested.

## Evidence before confidence

- [0.2.0 release checks](reports/release-0.2.0.md): checks run for this update.
- `reports/release-report.md`: historical 0.1.0 implementation and execution evidence.
- `reports/benchmark-results.md`: actual deterministic acceptance checks.
- `reports/behavioral-evaluation.md`: independent with/without-skill outputs and rubric assessment.
- `reports/upstream-audit.md`: all nine upstream repositories, pinned sources, licenses and decisions.
- `reports/security-dependency-audit.md`: runtime, network and data boundaries.
- `references/scientific-integrity.md`: scientific evidence and review policy.
- `documentation/architecture.md`: component design and portability.
- `documentation/versioning.md`: change, update and release procedure.
- `registry/skills.json` and `registry/agents.json`: provenance and agent-to-skill mapping.

All 52 canonical skills and core code were developed for ARF. No upstream executable or instruction
text was copied or installed; two public indexes were adopted as discovery references. Selected
upstream candidates remain eligible for future reviewed adaptation. Tests do not establish all
skills' effectiveness, and passing synthetic examples does not demonstrate real assay performance.

## Scientific HTML research reports

Use `interactive-scientific-reporting` for substantial research outputs where comparison,
coordinate inspection or evidence navigation helps. Keep native data and machine-readable results.
The shared renderer works offline and combines multiple analyses without creating a report per skill:

```powershell
python tools/arf.py analyze variant input.json --output result.json --html variant-report.html
python tools/report.py result.json reference-result.json --output final-report.html --title "Research findings"
```

All paths must be fresh. Each HTML has a same-stem JSON companion; analysis results use a distinct
filename. Use `--synthetic` for demonstrations and `--lang he` on `report.py` for RTL layout.
Cells expand to preserve complete words and identifiers; wide tables scroll on screen and scale
together for print. See `documentation/scientific-reporting.md` for external evidence tables,
supported components and limitations. Reproduce the labeled demonstration with
`python tools/report_examples.py NEW_RUN_DIRECTORY`. The renderer does not decode AB1, infer
trees or supply missing scientific engines. See `reports/scientific-reporting-status.md` for stages
and executed verification. The framework dashboard introduces ARF; scientific reports present analysis-specific findings.
