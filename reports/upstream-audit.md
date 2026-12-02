# Upstream repository audit

Date: 2026-12-02. **All nine requested repositories are pinned and inventoried. Source-code review is sampled; no third-party executable material was installed or run.**

The initial web-only screening informed the MVP architecture before implementation. A subsequent GitHub connector pass resolved the earlier source-access gaps: all nine main-branch commits, complete recursive Git trees, pinned README files, and all eight existing root license files were retrieved. This report supersedes the earlier partial-pinning report.

## Evidence and scope

- [upstream-audit.json](../registry/upstream-audit.json): per-repository license, maintenance, domain, methodology, tests, compatibility, dependencies, security, adaptation, overlap and decisions.
- [upstream-inventory.json](../registry/upstream-inventory.json): full skill-path inventory, Git blob IDs, root-file inventory, hook paths, file counts, and 45 retrieved pinned files.
- [upstream-candidates.json](../registry/upstream-candidates.json): 325 path-level candidate decisions plus decisions for all 44 requested ARF skills.

Every content request used the full resolved commit SHA. All recursive trees returned `truncated=false`. “Inspected commit” means selected files from that fixed tree were inspected; it does **not** mean every line of that commit was reviewed. Read-only GitHub Actions summaries are recorded separately from local execution.

| Repository | Inspected commit | Commit date | SKILL.md paths | Release decision |
|---|---|---|---:|---|
| [K-Dense-AI/scientific-agent-skills](https://github.com/K-Dense-AI/scientific-agent-skills) | [4c84072e38c381581b8217a314211d24cc20a4d3](https://github.com/K-Dense-AI/scientific-agent-skills/commit/4c84072e38c381581b8217a314211d24cc20a4d3) | 2026-11-30 | 177 | ADAPT |
| [ClawBio/ClawBio](https://github.com/ClawBio/ClawBio) | [cdd7cbc3fd90f4f3c91273a81e3297b5c9545cb5](https://github.com/ClawBio/ClawBio/commit/cdd7cbc3fd90f4f3c91273a81e3297b5c9545cb5) | 2026-12-02 | 113 | ADAPT |
| [GoekeLab/awesome-genomic-skills](https://github.com/GoekeLab/awesome-genomic-skills) | [281f0b83d0063538f69b954180a8628681989573](https://github.com/GoekeLab/awesome-genomic-skills/commit/281f0b83d0063538f69b954180a8628681989573) | 2026-09-22 | 0 | ADOPT |
| [Imbad0202/academic-research-skills-codex](https://github.com/Imbad0202/academic-research-skills-codex) | [d300ddcccb3d0de6ea76c27b41b1c3da775e3d4b](https://github.com/Imbad0202/academic-research-skills-codex/commit/d300ddcccb3d0de6ea76c27b41b1c3da775e3d4b) | 2026-11-26 | 2 | REJECT |
| [Imbad0202/academic-research-skills](https://github.com/Imbad0202/academic-research-skills) | [2adf26d3dd86e79daee0cf2df49b85bb8e5ae7dc](https://github.com/Imbad0202/academic-research-skills/commit/2adf26d3dd86e79daee0cf2df49b85bb8e5ae7dc) | 2026-12-02 | 5 | REJECT |
| [lcrawfurd/claude-skills](https://github.com/lcrawfurd/claude-skills) | [5d4bcbbec7e8702d550ebbea9d9df01860e3b9c6](https://github.com/lcrawfurd/claude-skills/commit/5d4bcbbec7e8702d550ebbea9d9df01860e3b9c6) | 2026-09-02 | 0 | REJECT |
| [chgagne/claude-skills-research](https://github.com/chgagne/claude-skills-research) | [dcec1ae0c9184adc04ce040013b90f78364f527a](https://github.com/chgagne/claude-skills-research/commit/dcec1ae0c9184adc04ce040013b90f78364f527a) | 2026-12-01 | 12 | ADAPT |
| [voidful/academic-skills](https://github.com/voidful/academic-skills) | [71e9c42c60636602e87985f4306d134a3b63809e](https://github.com/voidful/academic-skills/commit/71e9c42c60636602e87985f4306d134a3b63809e) | 2026-04-04 | 8 | ADAPT |
| [O0000-code/awesome-academic-skills](https://github.com/O0000-code/awesome-academic-skills) | [5975c4ee37f01a8e20362d83a2ab3e92198c59ab](https://github.com/O0000-code/awesome-academic-skills/commit/5975c4ee37f01a8e20362d83a2ab3e92198c59ab) | 2026-11-03 | 0 | ADOPT |

Counts include examples, evaluation fixtures and packaged duplicates. The candidate ledger marks these separately; they are not represented as independent production capabilities. The two indexes contain links, not native skill implementations. lcrawfurd supplies six Markdown prompts using website metadata instead of Agent Skills frontmatter.

## Scientific and bioinformatics repositories

### K-Dense-AI/scientific-agent-skills

The pinned tree contains 177 skill entrypoints spanning laboratory and computational science, citations, statistics and writing. Future adaptation candidates include Biopython, citation management, primer design, phylogenetics and statistical review; the ledger lists each candidate separately.

The [Biopython skill](https://github.com/K-Dense-AI/scientific-agent-skills/blob/4c84072e38c381581b8217a314211d24cc20a4d3/skills/biopython/SKILL.md) describes versioned examples and distinguishes exercised checks from illustrative external-program examples. It declares a Biopython license field while the repository root is MIT; reconcile per-file licensing before copying. Network examples require explicit handling of sequence-transfer permission.

The [DOI converter](https://github.com/K-Dense-AI/scientific-agent-skills/blob/4c84072e38c381581b8217a314211d24cc20a4d3/skills/citation-management/scripts/doi_to_bibtex.py) depends on requests and shared BibTeX code, contacts doi.org, and can write an output path. Conversion is not claim-support validation. Root development dependencies include broad version bounds and an unpinned Git reference. The [test workflow](https://github.com/K-Dense-AI/scientific-agent-skills/blob/4c84072e38c381581b8217a314211d24cc20a4d3/.github/workflows/skill-tests.yml) includes structural and script-coverage checks. No local upstream suite was executed; the pinned head is a security-report update without a matching Actions run in the queried collection.

### ClawBio/ClawBio

The tree contains 112 top-level skill entrypoints and one nested demonstration skill. Coverage includes sequence QC, archive retrieval, omics and substantial human-genomics workflows. The [analyze-fasta implementation](https://github.com/ClawBio/ClawBio/blob/cdd7cbc3fd90f4f3c91273a81e3297b5c9545cb5/skills/analyze-fasta/analyze_fasta.py) and its test file provide concrete implementation evidence. It imports shared reproducibility helpers and Biopython. Generated HTML includes an external Google Fonts import, so viewing that report can make a network request.

The [repro-enforcer skill](https://github.com/ClawBio/ClawBio/blob/cdd7cbc3fd90f4f3c91273a81e3297b5c9545cb5/skills/repro-enforcer/SKILL.md) explicitly marks itself planned, and its folder contains no implementation. It is not an existing tested replacement for ARF provenance tooling.

The [dependency manifest](https://github.com/ClawBio/ClawBio/blob/cdd7cbc3fd90f4f3c91273a81e3297b5c9545cb5/pyproject.toml) is much broader than minimal sequence QC. [Data-handling documentation](https://github.com/ClawBio/ClawBio/blob/cdd7cbc3fd90f4f3c91273a81e3297b5c9545cb5/docs/data-handling.md) documents external services and optional audit export that may include paths or identifiers. The connector reported successful [CI](https://github.com/ClawBio/ClawBio/actions/runs/46856031407) and CodeQL runs at the inspected SHA; these are upstream results, not independently repeated tests.

### GoekeLab/awesome-genomic-skills

The complete three-file tree contains README, contribution guidance and a CC0 license. Adopt its [pinned index](https://github.com/GoekeLab/awesome-genomic-skills/blob/281f0b83d0063538f69b954180a8628681989573/README.md) as a discovery reference. It overlaps the named scientific repositories and points to additional skills, MCP servers and benchmarks. It does not supply an analysis engine, certify linked implementations or transfer its license to them.

## Academic research repositories

### Imbad0202/academic-research-skills-codex

The [pinned README](https://github.com/Imbad0202/academic-research-skills-codex/blob/d300ddcccb3d0de6ea76c27b41b1c3da775e3d4b/README.md) identifies a native Codex distribution of the upstream workflow suite, with a router, vendored runtime and packaged copy. The two SKILL.md paths are duplicate distribution entrypoints, not two independent skills.

The [license](https://github.com/Imbad0202/academic-research-skills-codex/blob/d300ddcccb3d0de6ea76c27b41b1c3da775e3d4b/LICENSE) is CC-BY-NC-4.0. Do not relicense copied content as MIT. The [hook manifest](https://github.com/Imbad0202/academic-research-skills-codex/blob/d300ddcccb3d0de6ea76c27b41b1c3da775e3d4b/skills/academic-research-suite/codex/hooks/hooks.json) describes an optional manual hook, disabled by default. Manifest declarations are not execution verification. Wholesale import is rejected for this MVP because of licensing, duplicated runtime scope and incomplete transitive review.

### Imbad0202/academic-research-skills

The five native skill entrypoints cover paper preparation, paper review, pipeline orchestration, deep research and systematic screening. It overlaps its Codex adapter directly and overlaps the other academic suites thematically. The [license](https://github.com/Imbad0202/academic-research-skills/blob/2adf26d3dd86e79daee0cf2df49b85bb8e5ae7dc/LICENSE) is CC-BY-NC-4.0.

The [hook manifest](https://github.com/Imbad0202/academic-research-skills/blob/2adf26d3dd86e79daee0cf2df49b85bb8e5ae7dc/hooks/hooks.json) invokes Bash scripts at session start and before certain tools. Claude hook semantics cannot be assumed to work in Codex. [Data-flow documentation](https://github.com/Imbad0202/academic-research-skills/blob/2adf26d3dd86e79daee0cf2df49b85bb8e5ae7dc/docs/DATA_FLOWS.md) describes bibliographic and optional model-service traffic. [pytest](https://github.com/Imbad0202/academic-research-skills/actions/runs/46847518323) and three other inspected-head checks reported success. No third-party hooks, scripts or tests were executed here. Reject wholesale import for the present permissive MVP; this does not imply that the upstream project is defective.

### lcrawfurd/claude-skills

The complete nine-file tree has no LICENSE, COPYING or NOTICE file, and the [README](https://github.com/lcrawfurd/claude-skills/blob/5d4bcbbec7e8702d550ebbea9d9df01860e3b9c6/README.md) provides no redistribution grant. Reject copying pending permission.

Its six prompts cover economics-oriented paper/code review, replication and visualization. [Code review](https://github.com/lcrawfurd/claude-skills/blob/5d4bcbbec7e8702d550ebbea9d9df01860e3b9c6/code-review.md) cites external replication standards; [referee2](https://github.com/lcrawfurd/claude-skills/blob/5d4bcbbec7e8702d550ebbea9d9df01860e3b9c6/referee2.md) asks agents to run author code. Such code must be inspected independently before execution. Its argument that cross-language AI errors are orthogonal is not evidence of independent scientific validation. A successful website deployment does not test research behavior.

### chgagne/claude-skills-research

The pinned tree contains ten production skills and two evaluation copies. The bibliography verifier is a focused future adapter candidate: it resolves identifiers before checking metadata and separates metadata validity from citation support. It depends on shared scholarly modules despite the small runner. Preserve MIT notices for any later integration.

The [retrieval layer](https://github.com/chgagne/claude-skills-research/blob/dcec1ae0c9184adc04ce040013b90f78364f527a/_shared/scholarly/retrieval.py) uses home-directory caches/configuration, public bibliographic endpoints and an HTTP arXiv URL. Repository-scoped caches, HTTPS and explicit data-transfer boundaries require adaptation. The [stdlib guard](https://github.com/chgagne/claude-skills-research/blob/dcec1ae0c9184adc04ce040013b90f78364f527a/verifying-bibliography/assets/tests/test_stdlib_only.py) points its shared-module check at a fixed Claude installation path; a different installation needs corrected coverage.

Reported skill evaluations were not reproduced. [CALIBRATION.md](https://github.com/chgagne/claude-skills-research/blob/dcec1ae0c9184adc04ce040013b90f78364f527a/CALIBRATION.md) explicitly says the prescribed replicated protocol has not yet been completed and its gold sets are outside the repository. Do not describe these skills as independently validated by ARF.

### voidful/academic-skills

The tree contains a root router and seven topical skills. MIT permits reuse with notices. The [experimental-design instructions](https://github.com/voidful/academic-skills/blob/71e9c42c60636602e87985f4306d134a3b63809e/experiment-design/SKILL.md) primarily target ML baselines, ablations and computational budgets. Biology requires additional controls, biological/technical replication distinctions, sample provenance and factorial-design considerations.

The [README](https://github.com/voidful/academic-skills/blob/71e9c42c60636602e87985f4306d134a3b63809e/README.md) groups ChatGPT and Codex CLI installation claims together. Those claims do not establish local-filesystem access in ChatGPT Classic. Adapt selected concepts only after host/language/domain corrections. No automated scientific test execution was verified.

### O0000-code/awesome-academic-skills

Adopt the [CC0 index](https://github.com/O0000-code/awesome-academic-skills/blob/5975c4ee37f01a8e20362d83a2ab3e92198c59ab/README.md) as a reference link. Its generated catalog describes licenses and runtime features of linked sources; those remain separate projects requiring review. Metadata/link checks are useful curation evidence, not scientific benchmarks. The queried first page of 37 Actions runs contains successful metadata and maintenance jobs; full run history was not reviewed.

## Implementation selection and security boundary

**Adopted:** discovery-index links only.  
**Copied/adapted/installed upstream code or prose:** none.  
**Developed in ARF:** original evidence contracts, narrow deterministic checks, biology-specific workflows, orchestration and portable exports.  
**Future adaptation:** 49 targeted paths in the candidate ledger; all require additional review and testing before installation.

Existing scientific engines should remain preferred for advanced alignments, BLAST, chromatogram parsing, phylogenetic inference and statistical modeling. Original ARF checks provide the surrounding evidence and provenance contracts; they should not be presented as replacements for those engines. The scoped MVP avoids importing large runtimes merely to perform small offline integrity checks.

Before installing a candidate, inspect its entire reachable instruction/script/hook graph, pin transitive dependencies, document outbound hosts and payloads, preserve licenses, and run upstream plus domain-specific ARF fixtures in isolation. Never infer execution permission from an ADAPT classification. No sensitive research material or credentials were sent during this audit.

## Verification accounting

| Check | Result |
|---|---|
| Nine repositories resolved to full current main commit IDs | PASS |
| Nine complete recursive trees retrieved | PASS |
| Available SKILL.md paths inventoried and classified | PASS |
| README and eight existing license files retrieved at pins | PASS |
| Selected instructions/scripts/dependency/hook/data-flow review | PARTIAL |
| Upstream CI metadata inspected | PASS; separate from independent testing |
| Every upstream script and transitive dependency reviewed | NOT TESTED |
| Upstream suites executed locally | NOT TESTED |
| Scientific performance independently reproduced | NOT TESTED |
| Third-party installation/execution | None |

The source-access limitation is resolved. The remaining limits are review depth and lack of independent upstream execution, not missing commit pins.

