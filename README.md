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
| [Agent catalog](dashboard/agents.html) | Searchable roles, workflow assignments and direct links to assigned skills |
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

## Use in ChatGPT or Claude

**Share the repository, then ask the assistant to set it up for your project.**

1. Give the assistant [this repository link](https://github.com/arielt-Gur-lab/Academic-Research-Framework)
   through its GitHub connection, or [download the repository](https://github.com/arielt-Gur-lab/Academic-Research-Framework/archive/refs/heads/main.zip)
   and extract it. For file upload, use the Markdown files in
   [exports/chatgpt](exports/chatgpt) or [exports/claude](exports/claude).
2. Send this message:

> Set up Academic Research Framework for this project using the repository or files I supplied.
> Read README.md and the exports for this platform. Apply the project instructions and use the
> relevant skills and roles for my research tasks. If you cannot save project instructions or
> knowledge yourself, give me the exact text and files to add. Confirm the version and files
> you actually read, then ask what research task I want to work on.

A link gives access only when the assistant can open it. For continued use across project chats,
save the instructions and knowledge in the project; the assistant may need your help with that step.
See the [short manual setup and platform details](documentation/chat-project-setup.md) if needed.

**Claude Code or Codex:** download/clone the repository, open its root as your working project,
and use the same message. The repository includes the platform's local instructions and roles.
Host permissions and available tools still apply.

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
