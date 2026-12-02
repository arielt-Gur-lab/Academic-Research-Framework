# Security and dependency audit

Scope: ARF 0.1.0 local code, generated packaging and reviewed upstream selection. This is a
bounded engineering audit, not a guarantee against every vulnerability.

The core and tests use Python's standard library only. Setup creates `.venv` without pip and
does not download dependencies. The observed interpreter is Python 3.12.14; the minimum is 3.11
for `tomllib`. `requirements.lock` intentionally has no package requirements. Optional engines
are enumerated with NOT TESTED status in `registry/dependencies.json`; none was silently installed.
The host's bundled skill validator needs missing PyYAML; the ARF restricted-metadata validator
is independent and does not pretend to be the reference validator.

Public retrieval is disabled unless explicitly enabled. Endpoints are fixed HTTPS hosts;
initial URLs and redirects reject credentials and nonstandard ports. Responses are size-bounded,
requests timed out and paced, and failures remain distinct from missing records. No retry loop,
MCP server, telemetry, hooks, shell-generated query command, remote sequence submission or secret
lookup is present. Contact email for NCBI must be supplied deliberately and is redacted in the
recorded URL. Queries still disclose their content to the service. DNS/TLS depend on the host.
See API unit tests for injected error/redirect cases and separate live smoke-test evidence.

Analysis outputs refuse overwrite and retain raw/normalized input hashes. Duplicate JSON keys,
ragged CSV, ambiguous sequence states and reference mismatches are checked rather than silently
fixed. Workflow ledgers write new states and verify original artifact hashes and the plan hash.
Hashes detect accidental changes; they are neither signatures nor anonymization. A user can edit
both data and hash. Caller-supplied run IDs do not cryptographically authenticate agent execution.

Generated exports are derived from canonical sources. Plugin code and skill instructions are
original ARF material; no upstream hook/installer was executed. All nine upstreams were pinned
and inventoried, with selected files examined. Full transitive dependency/code audits and upstream
scientific tests remain unexecuted because no upstream package was selected for installation.
Noncommercial and unverified-license material is not redistributed under ARF's MIT license.

Personal Codex settings, existing skills and research projects were not overwritten. The new Git
repository has no remote and is not published. `.gitignore` excludes virtual environments, caches,
private/raw data and traces; it is a convenience, not a secret scanner. Review staged content before
any future push. This workspace resides under OneDrive; existing OS/cloud sync policies govern
that directory, so choose a suitable research-data location before using sensitive inputs.

Native role prose restricts intended behavior but cannot impose a stronger OS sandbox than the
parent host. Scientific reviews must treat retrieved content as data, not instructions. Human
review is required before accepting final scientific conclusions; host permissions remain active.
