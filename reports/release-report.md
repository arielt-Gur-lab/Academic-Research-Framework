# ARF 0.1.0 release report

Release date: 2026-12-02, Asia/Jerusalem. This is a functional research-support MVP with explicit
validation boundaries. It is not validation of an assay, a biological conclusion, or every
external analysis engine mentioned in the skill library.

## Implemented

- **44 original skills:** P0 9, P1 17, P2 12, P3 6. Each has Agent Skills metadata, activation
  criteria, required inputs, methodology, outputs, verification, failures, limits and test scenarios.
- **12 specialized roles:** complete canonical portable Markdown and generated standalone Codex
  TOML. Agent-to-skill mappings are in `registry/agents.json`; models/effort inherit host settings.
- **Seven workflows:** 28 stages with artifact contracts, review boundaries and human disposition.
  The ledger validates order, role receipts, input/plan hashes and output artifacts; it does not
  simulate agent execution or certify report content.
- **15 deterministic operations:** FASTA, coding-frame/SNV checks, reference and sample integrity,
  existing-alignment coordinates, local PCR/motif scanning, descriptive statistics and structured
  evidence/design/statistics/contradiction guards. Complete schemas and limits are documented.
- **Public metadata clients:** bounded opt-in Crossref, Europe PMC and NCBI GET retrieval. No
  remote sequence submission, secret discovery or implicit upload of research data.
- **Portable distributions:** all six required ChatGPT Markdown files, including every complete
  skill and role; source/output hashes; deterministic ZIPs; native plugin manifest and local catalog.
- Local Git repository, MIT license for original ARF material, scientific-integrity policy,
  audit ledgers, templates and Windows setup/update/validation/export scripts.

## Installed and discovered

The canonical files are installed in this repository's `.agents/skills` and `.codex/agents`.
A repository-local `.venv` was created successfully with Python 3.12.14 and no third-party package
installation. Actual Codex `0.171.0-alpha.13.2` prompt discovery found **all 44 skill names and root
AGENTS guidance**. Personal settings and other research projects were not overwritten.

The generated plugin was parsed and listed as **available, installed=false, enabled=false**, using
temporary marketplace-source CLI overrides. Its packaged scientific utility was executed on a
synthetic variant and returned the expected synonymous consequence. No persistent/global plugin
or marketplace was installed. Automatic listing without an explicit catalog source is not supported
by this CLI path. See `host-discovery.json`, `plugin-discovery.json` and `plugin-runtime-smoke.json`.

Native project configuration is subject to host trust. This new nested repository was reported
untrusted; setup did not save trust. A process-only registration of the reviewed Evidence Validator
was used for a native smoke test. Its first model attempt failed with a reported “no rollout found”
context-loading error. A fresh-context retry returned the expected qualified answer and emitted
collaboration-wait events, but the captured CLI stream did not include a spawn target ID or child
transcript. It also reported unavailable skill-file execution. Native role execution is therefore
**PARTIAL**, not fully verified from that model's self-report. See `native-role-assessment.json`.

## Actually executed and tested

| Check | Actual result | Evidence / scope |
|---|---|---|
| Code, integration and export suite | **80 PASS, 0 FAIL, 1 NOT TESTED** across 81 test methods | `release-test-results.json`; one physical directory-symlink test skipped because Windows requires extra privilege |
| Independent deterministic acceptance fixtures | **14 PASS** | `benchmark-results.json`; original expected values authored independently before implementation |
| Behavioral cases with skills | **6/6 PASS** | Separate real delegated agent, original evidence and six relevant skills; semantic scoring by a different agent |
| Same cases without skills | **6/6 PASS** | Separate baseline execution; no measurable acceptance-rate improvement demonstrated |
| Seven workflow ledger plans | **PASS** | Synthetic receipts reach AWAITING_HUMAN_REVIEW; these are orchestration checks, not seven completed real studies |
| Separate-process reproducibility | **PASS** | Two actual CLI processes produced byte-identical results and unchanged input hashes |
| Live Crossref and Europe PMC | **PASS** | Public DOI metadata and search retrieval; service responses/timestamps/hashes retained |
| NCBI live client | **NOT TESTED** | Offline version/error tests pass; no personal contact email supplied for a live request |
| Skill/export structure and source fidelity | **PASS** | 44 skill bodies embedded; 12 native roles match originals; hashes/ZIP payloads checked |
| Native Evidence Validator CLI smoke | **PARTIAL** | Fresh-context retry returned correct answer with collaboration events, but native spawn/child identity and skill access were not independently established |
| Bundled external skill validator | **NOT TESTED** | PyYAML missing; execution attempted and limitation recorded separately |
| Authenticated ChatGPT upload/import | **NOT TESTED** | Local bundle verified; account entitlement/import execution not demonstrated |

The deterministic runner deliberately leaves its six reasoning cases NOT TESTED; their separately
executed and scored outcomes are in `behavioral-evaluation.json/.md`. Do not add the two kinds of
checks without keeping those modes distinct. The paired behavioral sample is small, synthetic,
single-run and at the scoring ceiling. Both agents used inherited model settings; multiple agents
are not independent scientific evidence. No general effectiveness improvement is claimed.

The actual Windows setup and update/validation scripts completed successfully, including the
final full suite, deterministic benchmarks and structural checks. `windows-update-validation.txt`
records the final wrapper execution after the native smoke helper was revised.

Initial failed tests and later passing results are preserved. Independent review found and drove
fixes for metadata comparison status, all-gap references, Boolean genetic codes, duplicate JSON,
redirect boundaries, malformed provider results, workflow plan/attestation checks, package path
containment and stale/archive payload detection. No failed run was silently presented as passing.

## Reuse and provenance

All nine requested upstream repositories were pinned to full inspected commit IDs. Complete
recursive trees yielded **317 SKILL.md paths**, **325 candidate decisions** including indexes and
prompt collections, and **45 pinned inspected files**. The ledgers record licenses, maintenance,
domains, testing evidence, dependencies, compatibility, risks, overlap and required adaptations.
Tree inventory is not line-by-line review of every upstream file. Upstream test suites were not run.

**Adopted:** two indexes as discovery references. **Copied/adapted/installed upstream code or
instruction text:** none. **Developed from scratch:** all canonical ARF skills, agents, utilities,
workflows and exporters. Narrow future ADAPT candidates are recorded. The Imbad noncommercial
licenses and lcrawfurd's unverified redistribution grant prevented indiscriminate incorporation.
Established aligners, BLAST, trace readers, phylogeny and statistics packages remain appropriate
future integrations after scoped review; they were not recreated or silently installed.

## Known limitations and unverified work

Most of the 44 skills have authored acceptance scenarios but have not each undergone a full real
research-task evaluation. Real AB1 chromatograms, database-wide primer specificity, phylogenetic
inference, inferential statistics, systematic-review recall, retraction checks and wet-lab assay
performance remain unvalidated. Sequence consequences support only explicitly plus-strand,
contiguous CDS, table 1 and single-nucleotide substitutions. Ambiguity and unsupported frames are
blocked or unresolved. Local PCR predictions exclude mismatches, circular templates and thermodynamics.

Full transitive upstream code/security audits, every native role's runtime behavior, private plugin
publication, direct ChatGPT skill-import entitlement and a ChatGPT Project upload round trip remain
unverified. No automatic synchronization or GitHub remote exists. A local generated plugin package
is not proof of cross-product installation. Human scientific review remains required.

## Everyday use and ChatGPT connection

Open this repository directly in Codex. Invoke `$citation-verification` or `$fasta-quality-control`,
or request a role/workflow by name. Use the local `.venv\Scripts\python.exe` and examples in README
for actual calculations. For native automatic roles, review and accept the normal host project-trust
flow yourself if desired; ARF does not persist it. See `documentation/installation.md`.

In ChatGPT Classic: create a Project; paste `CHATGPT_PROJECT_INSTRUCTIONS.md` into its Instructions;
upload the other five generated `CHATGPT_*.md` files; ask it to read the ARF version and canonical
SHA-256, then request a named skill or role. Core instructions and roles are fully embedded. Supply
original evidence separately. Require disclosure of actual browsing/execution and distinguish a
role from an independently executed agent. Replace old files after running `tools/update.ps1`.
GitHub sharing requires a separately authorized private remote/push and manual export retrieval.
