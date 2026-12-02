ARF version: 0.2.0
Canonical SHA-256: ce3336c8a713a6f8ba1e906563f1a7c89445f851180a329c7b2c5682afcbb2bf
Generated snapshot; no automatic synchronization.

# Use ARF in Claude

## Claude Code

Open the complete Academic-Research-Framework repository as the working directory.
Run `python tools/export.py` after updating canonical sources. The exporter generates
CLAUDE.md, 52 project skills in .claude/skills and 13 subagents in .claude/agents.
Keep the complete repository: copying only .claude omits the tools and references.
No global installation, model selection, permission overrides or hooks are required.

Start a fresh Claude Code session. Check `/agents` for `evidence-validator` and invoke
`/fasta-quality-control` with supplied data. Ask it to state the ARF version/hash from
CLAUDE.md and read the skill before running a documented local calculation.
Use the repository .venv interpreter if present, otherwise a working Python 3.11+.
Host trust, settings and available tools still govern discovery and execution.

Workflow JSON uses role IDs such as `evidence_validator`; Claude names use hyphens,
such as `evidence-validator`. Retain the workflow ID in ledgers and record the actual
Claude agent identity separately. Native agents preload their assigned skills.
Only actual delegated runs count as independent execution; preserve evidence and receipts.

## Claude Projects

1. Extract exports/claude-arf-0.2.0.zip, or open exports/claude in the repository.
2. Create a private Claude Project named Academic Research Framework.
3. Paste CLAUDE_PROJECT_INSTRUCTIONS.md into the project's instructions.
4. Add the other five CLAUDE_*.md files to project knowledge. Do not upload the ZIP
   as if it were a native skill installer. MANIFEST.json is an optional audit record.
5. Start a chat: "Read the ARF version and canonical hash. Use ARF skill
   citation-verification on my supplied claims and sources. State access limitations."

CORE_SKILLS contains every full skill; AGENT_REGISTRY contains all portable roles.
These files provide context, not installed subagents or access to your local repository.
Use natural-language skill names in Projects; Code slash commands are not assumed.
File limits and retrieval vary by account. If constrained, prioritize CORE_SKILLS and
AGENT_REGISTRY, and explicitly request the relevant section. Do not assume all uploaded
content was retrieved. Local Python scripts named in the instructions are unavailable
unless separately supplied with their dependencies and actually executed by a tool.
If HTML generation/viewing is unavailable, provide Markdown and disclose the limitation.
Supply research data separately only after choosing its sharing/privacy scope.

## Updates and verification

Edit .agents/skills and agents/portable-definitions, then run tools/update.ps1 or
`python tools/export.py` followed by `python tools/validate.py`. Replace old Project
knowledge and instructions manually. All hosts carry the same version and canonical
hash; no automatic synchronization with a Claude account is implied.

Local tests verify content fidelity, source hashes and archive payloads. Native Claude
discovery, authenticated execution, delegation and Project retrieval remain NOT TESTED
until performed in the user's Claude environment. A generated role is not proof of a run.

Official host specifications consulted 2026-12-02:

- Skills: https://code.claude.com/docs/en/skills
- Subagents: https://code.claude.com/docs/en/sub-agents
- Project instructions and knowledge: https://support.claude.com/en/articles/9519177-how-can-i-create-and-manage-projects
