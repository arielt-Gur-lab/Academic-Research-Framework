# ChatGPT and Claude project setup

Start with the short instructions in the main README. This page provides the manual
fallback when the assistant cannot access the repository or change project settings.

A repository link is an entry point, not proof that its contents were read or saved
as persistent project knowledge. Ask the assistant to confirm which files it accessed.
Use the GitHub connector where available; for private repositories grant access first.

In Claude Projects, use project knowledge > + > GitHub, then select repository content.
In ChatGPT, a connected GitHub app can retrieve permitted repository content on demand.
For durable instructions, use the project's Instructions field and uploaded sources.
If the assistant cannot make those changes, it should provide exact text and files to add.
Uploading a repository ZIP is not a guaranteed installer: extract it and use the Markdown
files below when archive access is unavailable.

## Use the same framework in ChatGPT Classic

1. Create a ChatGPT Project named Academic Research Framework.
2. Paste `exports/chatgpt/CHATGPT_PROJECT_INSTRUCTIONS.md` into Project settings → Instructions.
3. Upload the other five `CHATGPT_*.md` files from `exports/chatgpt/`.
4. Ask: “Check whether ARF has a relevant skill for my question. Read and apply it if appropriate; otherwise tell me no skill fits.” Alternatively, request a skill by name.
5. Supply the evidence you want analyzed. Require actual source/tool access to be disclosed. Agents and workflows are optional; check version/hash at setup or after updating, not on every ordinary question.

The core file contains all 52 full skill instructions and shared references; the agent registry contains all 13 roles.
This works as portable context and does not require access to your Codex filesystem. It does not
install native agents, guarantee tools or synchronize automatically. See
`exports/chatgpt/CHATGPT_COMPATIBILITY.md` for file-limit fallbacks, direct-import uncertainty,
role use, and version checking. `exports/chatgpt-arf-0.3.0.zip` is a convenience bundle to extract.

After editing canonical sources, run `.\tools\update.ps1`. Replace old Project files and instructions
manually. The shared source is the
[GitHub repository](https://github.com/arielt-Gur-lab/Academic-Research-Framework).
Uploaded Project files do not synchronize automatically. `exports/plugin-arf-0.3.0.zip` and the generated local marketplace are
optional native packaging, not a published or globally installed plugin.

## Use the same framework in Claude

Claude Code: open this repository root. Generated `CLAUDE.md`, `.claude/skills` and
`.claude/agents` provide 52 skills and 13 native role definitions. Invoke
`/fasta-quality-control`, or request the `evidence-validator` subagent.

Claude Projects: extract `exports/claude-arf-0.3.0.zip`, paste
`CLAUDE_PROJECT_INSTRUCTIONS.md` into project instructions, and add the other five
`CLAUDE_*.md` files to project knowledge. These are portable context, not native agents.

See [Claude setup and verification](claude.md). Regenerate all hosts with
`python tools/export.py`; replace uploaded Project files manually. Live Claude execution
and authenticated Project upload have not been tested.

## Official product references

Checked 2026-12-02:

- [ChatGPT Projects](https://help.openai.com/en/articles/10169521-projects-in-chatgpt)
- [ChatGPT GitHub connection](https://help.openai.com/en/articles/11145903-connecting-github-to-chatgpt)
- [Claude GitHub integration](https://support.claude.com/en/articles/10167454-use-the-github-integration)
- [Claude Projects](https://support.claude.com/en/articles/9519177-how-can-i-create-and-manage-projects)

Account, workspace and tool availability determine which steps the assistant can perform.
