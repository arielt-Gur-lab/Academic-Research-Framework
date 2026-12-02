# Architecture

## Machine data and human presentation

The [content audience policy](../references/content-audiences.md) defines two distinct purposes. Use contracted data for automation and handoffs; use readable narrative or interactive reports for people. Create separate source-linked artifacts when both are needed. New workflow runs validate declared output contracts; old ledger snapshots retain their original semantics. A report JSON companion is a presentation bundle, not a replacement for the domain data contract.

ARF is primarily a repository-scoped skill library for scientific and academic work. A skill can be discovered, read and applied independently of any agent or workflow. Local tools support specific operations; agents group skills by responsibility, and workflows are optional coordination for tasks with genuine handoffs. These additions do not define the minimum execution path. ARF does not autonomously discover scientific findings or certify novelty. Scientific decisions remain reviewable by a researcher; passing a software test does not make a scientific conclusion true. The release and benchmark reports establish which parts were actually executed.

## Components and source of truth

| Component | Canonical source | Responsibility |
| --- | --- | --- |
| Scientific policy | Root `AGENTS.md` and policy documentation | Evidence classification, raw-data protection, human review, routing |
| 52 skills | `.agents/skills/<name>/SKILL.md` and adjacent referenced resources | Task-specific activation, methodology, expected outputs, verification and failure handling |
| 13 agent roles | `agents/portable-definitions/` | Scope, inputs, outputs, assigned skills, permissions, limitations and handoffs |
| Native Codex configuration | Generated `.codex/agents/*.toml` | Render portable roles into the documented native schema |
| Eight coordinated workflows | `workflows/` | Order work, define acceptance gates and independent review boundaries |
| Deterministic analysis | `tools/` | Parse and validate data, compute reproducible results, export framework artifacts |
| Provenance registry | `registry/` | Version, origin, upstream decisions, skill/agent mappings and validation status |
| Tests and benchmarks | `tests/`, `benchmarks/`, `fixtures/` | Public or synthetic inputs, expected outcomes and executable regression checks |
| Evidence of execution | `reports/` | Actual commands, observations, failures, unresolved checks and limitations |
| ChatGPT and plugin distributions | Generated export/package directories | Derived artifacts, never separately edited source copies |

The current 52 skills span scientific integrity, molecular biology, bioinformatics, research development, reporting, operations and biotechnology product engineering. Read registry/skills.json for current priorities and mappings. Skill availability does not imply that every external engine or scientific workflow was executed. An instruction-only skill is a reusable procedure, not a substitute for the software or evidence it requires.

The Python runtime baseline is 3.11 or later. The deterministic core uses the standard library, keeping installation offline and dependency-free. Optional scientific engines must be separately inspected, version-pinned, and documented before use. Their absence must produce a disclosed limitation, not an improvised equivalent calculation.

## Execution and evidence flow

```mermaid
flowchart TD
    A[Research question and authorized inputs] --> B[Choose direct answer, skill or workflow]
    B --> C[Skills and roles when justified]
    C --> D[Local deterministic tools]
    C --> E[Opt-in public metadata retrieval]
    D --> F[Results with provenance and limits]
    E --> F
    A --> G[Independent review when justified]
    F --> H[Compare findings and resolve discrepancies]
    G --> H
    H --> I[Draft scientific report]
    I --> J[Human scientific review]
```

For a simple question, respond directly with evidence and limitations. For coordinated work, the Research Director frames the question, required inputs and acceptance criteria. It delegates only useful, separable work. An independent Evidence Validator or Scientific Reviewer receives original records and the question before seeing another agent's interpretation where practical. A reviewer must identify missing evidence and disagreements rather than choose the majority answer.

Each handoff should identify the task, exact input files or source records, checksums where available, the analysis parameters, produced artifacts, evidence class, unresolved questions and remaining acceptance checks. Use stable claim identifiers to connect report statements to evidence. A disagreement record must preserve both findings and their source basis until the discrepancy is resolved or explicitly reported as unresolved.

Useful evidence classes are direct observation, published evidence, computational prediction, interpretation, hypothesis and unresolved question. Publication metadata validation, an exact quotation match and scientific claim support are separate checks. Text presence alone does not establish that a paper supports a conclusion.

## Deterministic core boundaries

The core prioritizes explicit inputs and reproducible operations: sequence and identifier quality control, defined-coordinate variant interpretation, metadata integrity checks, structured review gates, hashes/manifests, and export generation. It must reject or label unsupported assumptions rather than silently normalize away errors. Sample identifiers stay strings, including leading zeros. Sequence transformations preserve the original record and describe orientation, coordinate convention, genetic code, reference version and frame.

Toy, synthetic and small-input computations are bounded to their documented scope. A matching primer substring is not a genome-wide assay-specificity analysis; an ambiguous codon is not a certain amino-acid substitution; an identifier with valid syntax is not a verified database record. Advanced BLAST, alignment, AB1, phylogeny and full statistical engines remain optional external tools unless the implementation and execution record explicitly say otherwise.

Raw inputs are read-only by workflow policy. Derived outputs use separate locations and retain a link to originals. Every scientific result should record input identity, software/framework version, method parameters, reference/database version or retrieval time, output identity, and limitations. A reproducibility comparison uses stable scientific payloads separately from volatile timestamps and environment paths.

## Network boundary

The narrow integration scope is opt-in HTTPS GET retrieval from Crossref, Europe PMC, and NCBI for public identifiers or authorized public search terms. No raw sequence uploads, remote BLAST submissions, unpublished manuscript uploads, credential discovery, public publication or global installation is part of this architecture. GET requests still disclose their query parameters to the service; they are not inherently private. See [service access](service-access.md).

Network failure is a distinct outcome. Timeouts, rate limiting, parsing errors and inaccessible records must not become false negative scientific findings. Store source URLs, retrieval dates and response provenance for successful lookups; use an offline fixture only when it is explicitly labeled as such. Live-service smoke checks and offline deterministic benchmarks have separate reports and conclusions.

## Host adapters and portability

Codex discovers the canonical local skill directories when the repository is opened at the appropriate root. Native role files are generated from portable agent definitions. Model and reasoning settings are inherited unless deliberately configured. Agent instructions can constrain intended actions, but all agents inherit the parent session's sandbox and permissions; role-specific read-only prose does not create an independent security boundary. See the [standards audit](../reports/standards-audit.md).

Observed CLI detail: skill discovery and trusted project configuration are separate. This fresh
repository's skills were discoverable before project trust was saved; native project configuration
was reported untrusted. Setup does not persist trust. `debug prompt-input` does not expose the
complete agent tool schema, so absent role names there are inconclusive. The native smoke test
uses a process-only registration of the reviewed Evidence Validator file; its result is recorded
separately. Open/review the project normally before accepting any host trust prompt.

The installed CLI's plugin listing does not automatically pass the current repository as a
marketplace root. ARF's package was successfully listed using temporary `marketplaces.arf-local`
source overrides. This confirms parsed package availability, not installation or activation.

The ChatGPT Project export embeds actual skill and role instructions. It must not depend on a local path, symlink, hidden Codex configuration or installed CLI. A Project user can request a named skill or role in ordinary language. A requested role is performed by the current model unless actual tool-backed delegation is observed. Uploaded files are versioned snapshots, and replacing them is a manual update unless a separately tested synchronization mechanism exists.

The plugin package is another generated distribution of the same canonical skills. Package validation, host discovery, installation, activation and scientific task execution are five distinct checks. A valid manifest proves only packaging. The portable skill format can be used in other compatible hosts, while agent configuration, permissions, connectors and tools require host-specific verification. Claude-specific configuration must not be copied into Codex without translation and testing.

## Verification and change control

Keep four validation layers separate:

1. **Structural:** metadata, reference paths, registry coverage, generated artifacts and configuration syntax.
2. **Deterministic:** executed calculations and safety invariants against explicit expected results.
3. **Behavioral:** realistic agent/skill tasks assessed from original evidence, with recorded outputs and an evaluation rubric.
4. **Integration:** live APIs and host-specific discovery/activation, recorded independently of offline tests.

Each check receives PASS, FAIL, PARTIAL or NOT TESTED. Unexecuted checks stay NOT TESTED. Behavioral agreement between agents is not independent experimental evidence. Where a with/without-skill comparison is performed, keep inputs, model and evaluation criteria comparable and preserve both outputs; do not infer improvement from file existence or configuration counts.

Edit canonical sources, regenerate derivatives, run applicable checks, inspect the changes and record them in the changelog before release. Preserve upstream commit/license provenance for any adopted material. Keep optional dependencies and public research fixtures distinguishable from private research data. The Git repository remains local until the researcher separately authorizes publication or remote setup.
