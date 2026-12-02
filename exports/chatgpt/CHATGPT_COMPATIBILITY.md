ARF version: 0.3.0
Canonical SHA-256: 0c4eb881eb123286099b1bec6eff4192451d5eb122609bc9845803d15643779d
Generated snapshot; no automatic synchronization.

# ChatGPT Classic setup and compatibility

1. Open ChatGPT in your own account and create a Project, for example Academic Research Framework.
2. In Project settings → Instructions, paste CHATGPT_PROJECT_INSTRUCTIONS.md (including its version).
3. Upload the five other CHATGPT_*.md files from this bundle. CORE_SKILLS contains all 52 actual
   skill procedures and shared references, and AGENT_REGISTRY contains all 13 full role definitions. These are not links
   to inaccessible local files. File limits depend on plan; if only a smaller allowance is
   available, prioritize CORE_SKILLS, AGENT_REGISTRY and USAGE_EXAMPLES.
4. Start a new chat inside that Project. Ask for the version/hash and a named skill from the index.
5. Supply original evidence/data separately, with a deliberate privacy decision. Ask the model
   to state which sources it accessed and which tools it actually executed.

Classic Project files are context snapshots. Availability of Python, browsing, connectors,
native skill import and delegation varies. This export does not install tools, run scripts,
add native agents, modify account settings or synchronize with Codex. Tool-backed execution
must be recorded separately from advice. Uploaded context does not guarantee full retrieval
on every turn; explicitly name the relevant skill and ask the model to read its section.

Some eligible ChatGPT/Work accounts offer Plugins → Skills → Add → Upload. This account's
direct-import/private-publication entitlement was not established by available read-only tools.
Use that UI only if present; import/scan/activation and a real test remain separate checks.
The generated native plugin package is locally testable; it is not published to ChatGPT.
See https://help.openai.com/en/articles/20001066-skills-in-chatgpt and
https://help.openai.com/en/articles/10169521-projects-in-chatgpt for official current surfaces.

Codex: open the repository root, use `$skill-name`, and request an actual configured subagent
when independent execution is useful. Claude Code has separate generated .claude definitions;
see documentation/claude.md and exports/claude for Claude Projects. Native Codex TOML,
permission fields and tools are not assumed compatible with other hosts.

No authenticated ChatGPT upload or native-import round trip was performed by this release.
The exported files and source hashes can be checked locally; conduct the version check above
after upload. If source evidence or execution tools are unavailable, mark the affected work
UNVERIFIED/NOT TESTED rather than inventing results.
