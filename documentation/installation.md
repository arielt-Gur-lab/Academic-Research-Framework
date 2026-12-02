# Installation, discovery and removal

The canonical repository is `Academic-Research-Framework`, nested inside the original workspace.
Open that child directory directly in Codex. Its `.agents/skills` are already installed as
repository files; no global copy is necessary. The actual CLI discovered all 44 names and root
guidance. Changes may require a new chat/restart to refresh the host's skill catalog.

Run `tools/setup.ps1 -Python <working-executable>` to create `.venv` without downloads and generate
all distributions. On this computer setup was executed with the bundled Python 3.12.14. Validate
with `tools/validate.ps1`; update reviewed edits with `tools/update.ps1`. Neither script pulls Git,
changes user settings, installs plugins globally, saves project trust or uploads anything.

Native roles are generated `.codex/agents/*.toml`. This CLI requires trusted project configuration
for automatic loading. The fresh nested project was reported untrusted during the smoke attempt;
do not interpret skill discovery as proof of native role loading. Review `.codex/config.toml` and
the role definitions, then use the normal Codex trust flow if you want automatic role discovery.
Trust can affect other project capabilities; ARF setup does not grant it on your behalf. A bounded
test can instead register the one reviewed role using temporary CLI overrides, as
`tools/native_smoke.py` does. Its recorded result does not certify all twelve roles.

## Native plugin package

`tools/export.py` produces `plugins/academic-research-framework`, its ZIP under `exports`, and
`.agents/plugins/marketplace.json`. This is a skills distribution with local scientific utilities
and portable role text; native Codex agent files remain the repository adapter. Installing this
plugin alongside canonical skills can duplicate skill discovery, so it is not enabled by default.

Read-only discovery, substituting the absolute path to your checkout:

```powershell
codex -c 'marketplaces.arf-local.source_type="local"' -c 'marketplaces.arf-local.source="C:/path/to/Academic-Research-Framework"' plugin list --marketplace arf-local --available --json
```

This process-only configuration was tested and listed version 0.1.0 as available, installed=false,
enabled=false. The plain CLI listing uses configured/built-in sources, so an empty result without
the override is not a malformed manifest. Persistent plugin installation/global marketplace
registration is outside this release and requires a separate deliberate decision.

## ChatGPT and other hosts

Follow the six-file bundle instructions in `exports/chatgpt/CHATGPT_COMPATIBILITY.md`. Paste the
Project instructions, upload the other five files, then verify version/hash in a Project chat.
Direct import/private publication rights for the current account were not exposed by the available
read-only tools, and no authenticated upload was performed. These remain unverified.
For Claude Code, use portable skill/role content and verify that host's native configuration
separately; do not copy Codex TOML and assume compatibility.

## Removal and rollback

Close chats using this project. To remove generated environments/distributions, first inspect the
resolved paths and remove only this repository's `.venv`, `plugins` and generated ZIPs if desired.
Canonical sources and versioned exports remain recoverable in Git. No global skill, agent,
marketplace or trust setting needs undoing because none was installed by setup. Restore source
changes with reviewed Git operations; never discard private research or uncommitted work blindly.
