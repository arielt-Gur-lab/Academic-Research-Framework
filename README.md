# Academic Research Framework (ARF)

ARF 0.1.0 is a local, versioned research-support framework for molecular biology, bioinformatics,
plant pathology and related doctoral research. It combines 44 reusable skills, 12 specialized
agent definitions, seven coordinated workflows and 15 bounded deterministic analysis operations.
Scientific conclusions require human review. It does not certify assays or replace primary evidence.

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

## Use the same framework in ChatGPT Classic

1. Create a ChatGPT Project named Academic Research Framework.
2. Paste `exports/chatgpt/CHATGPT_PROJECT_INSTRUCTIONS.md` into Project settings → Instructions.
3. Upload the other five `CHATGPT_*.md` files from `exports/chatgpt/`.
4. Ask: “Read the ARF version and canonical hash, then use the citation-verification skill.”
5. Supply the evidence you want analyzed. Require actual source/tool access to be disclosed.

The core file contains all 44 full skill instructions; the agent registry contains all 12 roles.
This works as portable context and does not require access to your Codex filesystem. It does not
install native agents, guarantee tools or synchronize automatically. See
`exports/chatgpt/CHATGPT_COMPATIBILITY.md` for file-limit fallbacks, direct-import uncertainty,
role use, and version checking. `exports/chatgpt-arf-0.1.0.zip` is a convenience bundle to extract.

After editing canonical sources, run `.\tools\update.ps1`. Replace old Project files and instructions
manually. A private GitHub remote can become the shared source after you authorize publication;
this release has no remote. `exports/plugin-arf-0.1.0.zip` and the generated local marketplace are
optional native packaging, not a published or globally installed plugin.

## Evidence, audits and maintenance

- `reports/release-report.md`: implemented, installed, executed and unverified capabilities.
- `reports/benchmark-results.md`: actual deterministic acceptance checks.
- `reports/behavioral-evaluation.md`: independent with/without-skill outputs and rubric assessment.
- `reports/upstream-audit.md`: all nine upstream repositories, pinned sources, licenses and decisions.
- `reports/security-dependency-audit.md`: runtime, network and data boundaries.
- `references/scientific-integrity.md`: scientific evidence and review policy.
- `documentation/architecture.md`: component design and portability.
- `documentation/versioning.md`: change, update and release procedure.
- `registry/skills.json` and `registry/agents.json`: provenance and agent-to-skill mapping.

All 44 canonical skills and core code were developed for ARF. No upstream executable or instruction
text was copied or installed; two public indexes were adopted as discovery references. Selected
upstream candidates remain eligible for future reviewed adaptation. Tests do not establish all
skills' effectiveness, and passing synthetic examples does not demonstrate real assay performance.
