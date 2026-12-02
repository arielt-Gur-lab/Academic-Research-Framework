# Official standards and installed-capability audit

Audit date: 2026-12-02 (Asia/Jerusalem). Scope: standards and read-only local capability inspection. No personal settings were changed, plugins installed, upstream programs executed, or account credentials inspected.

## Findings and implementation decisions

### Agent Skills and discovery

The portable format is a directory containing YAML-frontmatter `SKILL.md`. Required fields are `name` (1–64 characters, lowercase letters/digits/hyphens, no leading/trailing or consecutive hyphens, matching directory name) and `description` (1–1024 characters). Optional fields include `license`, `compatibility` (maximum 500 characters), string-valued `metadata`, and experimental `allowed-tools`. Optional resources include `scripts`, `references`, and `assets`. The format specifies packaging, not scientific correctness or execution permissions. [Agent Skills specification](https://agentskills.io/specification)

Use `.agents/skills/<name>/SKILL.md` as ARF's canonical repository source. Codex scans these directories from its current working directory up to the Git root; a nested repository must therefore be opened directly. Current documented user scope is `~/.agents/skills`; bundled or legacy installations can also appear elsewhere. Names need concise triggers because the initial skill catalog has a context budget. CLI/IDE explicit invocation uses `$skill-name` or `/skills`; eligible ChatGPT surfaces use `@`. Implicit selection follows descriptions. Restart if changed skills do not appear. `agents/openai.yaml` is optional host-specific metadata. [Build skills](https://learn.chatgpt.com/docs/build-skills)

### Native Codex custom agents

The current standalone format is `.codex/agents/<name>.toml` (personal scope: `~/.codex/agents`). Example ARF authoring pattern:

```toml
name = "evidence_validator"
description = "Independently assess sources and claim support."
developer_instructions = """
Read original evidence before another agent's conclusion.
Report verifiable findings, unresolved claims, and source access limits.
"""
```

These three fields are required. Omit model/effort to inherit. Optional reductions include `features.shell_tool`, `features.apps`, `features.plugins`, `features.memories`, and `features.request_permissions_tool` set to false; `skills.config` disables individual inherited skills. Agent files cannot replace parent sandbox, approvals, provider, or MCP settings. A read-only role instruction is not an independent sandbox. [Subagents](https://learn.chatgpt.com/docs/agent-configuration/subagents)

Project-level `[agents]` supports `enabled`, `max_concurrent_threads_per_session`, `default_subagent_model`, `default_subagent_reasoning_effort`, and `interrupt_message`. The public configuration schema also describes role entries with `description`, `config_file`, and `nickname_candidates`; `config_file` resolves relative to the defining configuration file. ARF should use standalone role files and avoid unnecessary duplicate registration. The public schema is not proof that the installed alpha binary accepts every newest feature. [Configuration schema](https://learn.chatgpt.com/docs/config-schema.json)

### Project instructions and permission boundary

Codex reads global guidance, then project guidance from the Git root toward the working directory. Per directory, `AGENTS.override.md` precedes `AGENTS.md`; configured fallback names follow. More specific instructions occur later. The default combined limit is 32 KiB. ARF should place scientific invariants and routing in root `AGENTS.md`, with detailed methodology in individual skills. [AGENTS.md documentation](https://learn.chatgpt.com/docs/agent-configuration/agents-md)

Project `.codex/config.toml` is loaded for trusted projects. CLI overrides have higher precedence; enforced managed requirements constrain configuration. Untrusted project layers are skipped. ARF must not mark itself trusted by changing the user's configuration, weaken managed requirements, or infer that a role grants permission to upload data. [Configuration basics](https://learn.chatgpt.com/docs/config-file/config-basic)

### Plugin package and local marketplace

Current portable packages use root `plugin.json`, schema `https://agent-plugins.org/schemas/1.0.0/plugin.schema.json`, and a root `skills/` directory. Manifest identity fields are `name`, `version`, and `description`. OpenAI extensions belong under `extensions.com.openai`; `.codex-plugin/plugin.json` remains a compatibility fallback.

A repository catalog lives at `.agents/plugins/marketplace.json`. Each local entry uses `source: {"source":"local","path":"./plugins/academic-research-framework"}`; this path resolves from the repository/marketplace root, not the catalog directory. Discovery does not establish installation or execution. Enablement can be configured under `[plugins."plugin-name@marketplace-name"]` in trusted project config. Avoid enabling a generated duplicate of every locally discoverable skill by default. Generate the package from canonical skills instead of independently maintaining it. [Plugin packaging](https://developers.openai.com/plugins/build/plugins)

Public plugin availability spans supported Chat/Work surfaces, Codex desktop, and CLI; IDE plugin support differs from standalone skill support. Local marketplace behavior is surface-specific. [Plugins](https://learn.chatgpt.com/docs/plugins)

Plugin creation on the web requires the relevant workspace permission and available Plugin Creator; editing also requires access. A published description of this feature does not establish this account's entitlement. [Build plugins](https://learn.chatgpt.com/docs/build-plugins)

### ChatGPT Classic / Work interoperability

Eligible accounts can use Plugins → Skills → Add → Upload from your computer. Uploaded skills are scanned and can require review or be blocked. Availability and syncing differ by account, workspace, and surface. This audit did not inspect the authenticated ChatGPT Skills UI; direct import entitlement is **NOT VERIFIED**. [Skills in ChatGPT](https://help.openai.com/en/articles/20001066-skills-in-chatgpt)

The mandatory fallback is a self-contained Project upload bundle. In the classic experience, create a Project from the sidebar, upload the generated Markdown sources, and put the generated project instructions in Project settings → Instructions. File limits are plan-dependent. Remove superseded versions before uploading updates; same-name uploads can coexist. Local filesystem paths are not sources that ChatGPT can automatically read. [Projects in ChatGPT](https://help.openai.com/en/articles/10169521-projects-in-chatgpt)

ARF design decision: portable Markdown roles are instructions for the current model unless an actual subagent tool executes a separately recorded run. Role-playing must not be counted as independent validation. Native configuration translation to Claude Code is not established by Agent Skills compatibility; use the portable instructions and verify that host's current configuration separately.

## Read-only local execution evidence

The following commands actually executed in this audit:

| Check | Observed result | Scope |
| --- | --- | --- |
| `codex --version` | `codex-cli 0.171.0-alpha.13.2` | Installed CLI identity |
| Executable location | Windows package `OpenAI.Codex_26.1120.6357.0_x64__2p2nqsd0c76g0` | Package folder identity, not account tier |
| `codex --help` | `--strict-config`, project `--cd`, sandbox and approval controls, `plugin`, `features`, `debug` supported | CLI option availability |
| `codex features list` | `plugins`, `plugin_sharing`, `remote_plugin`, `apps` true; `multi_agent` deprecated/true; `multi_agent_v2` stable/false | Current flag report, not proof of every workflow |
| `codex plugin --help` | `add`, `list`, `marketplace`, `remove` | CLI plugin commands available |
| `codex plugin marketplace list --json` | Existing `openai-primary-runtime`, `openai-bundled`, `openai-curated` catalogs | Read-only listing; no ARF catalog existed then |
| `codex debug prompt-input --help` | Model-visible prompt inspection command exists | Potential discovery check; full prompt not dumped |

Commands returned exit code 0 but emitted access-denied warnings while attempting routine stale temporary-directory cleanup/PATH alias setup under the user's Codex directory. No security control was disabled to suppress these warnings.

The current session exposes actual collaboration tools and this audit itself runs as a delegated agent. That establishes delegation capability in this session; it does not establish execution of the future ARF native role files. No fresh model session was started by this audit. Native role loading, plugin package validation, scientific benchmarks, and ChatGPT upload round-trip need separate execution records.

## Machine-readable source notes

```json
{
  "audit_date": "2026-12-02",
  "installed_codex_cli": "0.171.0-alpha.13.2",
  "account_skill_import": "NOT VERIFIED",
  "account_private_plugin_publication": "NOT VERIFIED",
  "native_arf_role_execution": "NOT TESTED BY THIS AUDIT",
  "sources": [
    {"url":"https://learn.chatgpt.com/docs/build-skills","read":true,"topic":"skill discovery and invocation"},
    {"url":"https://learn.chatgpt.com/docs/agent-configuration/subagents","read":true,"topic":"native agent schema and inheritance"},
    {"url":"https://learn.chatgpt.com/docs/agent-configuration/agents-md","read":true,"topic":"project guidance"},
    {"url":"https://learn.chatgpt.com/docs/build-plugins","read":true,"topic":"workspace plugin creation"},
    {"url":"https://learn.chatgpt.com/docs/plugins","read":true,"topic":"plugin surfaces"},
    {"url":"https://developers.openai.com/plugins/build/plugins","read":true,"topic":"portable manifest and local marketplace"},
    {"url":"https://help.openai.com/en/articles/20001066-skills-in-chatgpt","read":true,"topic":"eligible skill upload"},
    {"url":"https://help.openai.com/en/articles/10169521-projects-in-chatgpt","read":true,"topic":"portable project context"},
    {"url":"https://agentskills.io/specification","read":true,"topic":"portable skill metadata"},
    {"url":"https://github.com/agentskills/agentskills","read":true,"topic":"specification repository; upstream Apache-2.0 shown; no code executed"},
    {"url":"https://learn.chatgpt.com/docs/config-schema.json","read":true,"topic":"current public config schema"},
    {"url":"https://learn.chatgpt.com/docs/config-file/config-basic","read":true,"topic":"trusted-project configuration"}
  ]
}
```
