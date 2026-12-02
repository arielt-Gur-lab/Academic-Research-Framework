"""Build the ARF research guide and catalogs from canonical local sources.

The browser does not execute analyses, dispatch agents, or access the network.
The build computes labeled public fixtures for the demonstration reports.
All registered workflows are rendered without executing their instructions.
"""
from __future__ import annotations

import argparse
import hashlib
from html import escape
import json
from pathlib import Path
import re
import textwrap
import math

from arf import analyze
from report import build_report
from urllib.parse import quote, unquote

ROOT = Path(__file__).resolve().parents[1]
ASSETS = Path("tools/dashboard_assets")
FLOW = "sequence-reference-variants"


def e(value):
    return escape(str(value), quote=True)


def human(value):
    return value.replace("_", " ").replace("-", " ").capitalize()


def skill_title(name):
    title = human(name)
    for term in ('fasta', 'doi', 'ncbi', 'pcr', 'ab1', 'blast'):
        title = re.sub(r'\b' + term + r'\b', term.upper(), title, flags=re.I)
    return title


def inline(value):
    """Restricted Markdown: escape everything, then render only literal code spans."""
    value = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", r"\1", str(value))
    value = re.sub(r"`([^`]+)`", r'<code dir="ltr">\1</code>', e(value))
    return re.sub(r"\*\*([^*]+)\*\*", r'<strong>\1</strong>', value)


class Sources:
    def __init__(self, root):
        self.root = Path(root).resolve()
        self.hashes = {}

    def text(self, name):
        path = self.root / name
        path.resolve().relative_to(self.root)
        if path.is_symlink():
            raise ValueError(f"Linked source refused: {name}")
        data = path.read_bytes()
        self.hashes[name] = hashlib.sha256(data).hexdigest()
        return data.decode("utf-8-sig").replace("\r\n", "\n")

    def json(self, name):
        return json.loads(self.text(name))


def section(text, heading):
    return text.split("## " + heading + "\n", 1)[1].split("\n## ", 1)[0].strip()


def source_link(path, label="Read source"):
    # Local repository paths only. Never turn arbitrary source content into a URL.
    if Path(path).is_absolute() or ".." in Path(path).parts or ":" in path:
        raise ValueError("Unsafe source link")
    return f'<a class="source-link" href="../{quote(path, safe="/.-")}">{e(label)} <span aria-hidden="true">↗</span></a>'


def tag(label, kind="neutral"):
    return f'<span class="tag {e(kind)}">{e(label)}</span>'


def chips(items, kind="neutral"):
    return '<ul class="chips">' + ''.join(f'<li class="{kind}" dir="auto">{e(human(x))}</li>' for x in items) + '</ul>'


def shell(title, content, version, active):
    sources = [("Skills", "registry/skills.json"), ("Agents", "registry/agents.json"),
               ("Architecture", "documentation/architecture.md"), ("Tools", "documentation/tool-reference.md"),
               ("Services", "documentation/service-access.md"), ("Validation", "reports/release-report.md"),
               ("Benchmarks", "reports/benchmark-results.md"), ("Audits", "reports/upstream-audit.md"),
               ("User guide", "README.md")]
    links = ''.join(f'<a href="../{path}"' + (' aria-current="page"' if active == label.lower() else '') + f'>{label}<span>{"Catalog" if label in {"Skills", "Agents"} else "Read →"}</span></a>' for label, path in sources)
    return f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<meta http-equiv="Content-Security-Policy" content="default-src 'none'; style-src 'self'; script-src 'self'; img-src 'self' data:; connect-src 'none'; font-src 'none'; base-uri 'none'; form-action 'none'">
<meta name="color-scheme" content="light"><title>{e(title)} · ARF</title>
<link rel="stylesheet" href="assets/dashboard.css"><link rel="stylesheet" href="assets/catalog.css"><script src="assets/dashboard.js" defer></script></head>
<body class="page-{e(active)}"><a class="skip" href="#main">Skip to content</a>
<aside class="sidebar"><a class="brand" href="index.html"><span class="brand-mark">ARF</span><span>Academic Research<br>Framework</span></a>
<div class="version">VERSION {e(version)} <span>SKILL LIBRARY</span></div>
<nav aria-label="Framework"><p class="nav-label">SKILL LIBRARY</p>
<a href="index.html" {'aria-current="page"' if active == 'overview' else ''}>Overview <span>01</span></a>
<a href="skills.html" {'aria-current="page"' if active == 'skills' else ''}>Skills <span>02</span></a>
<a href="showcase.html" {'aria-current="page"' if active == 'showcase' else ''}>Demonstrations</a><p class="nav-label">OPTIONAL COORDINATION</p><a href="agents.html" {'aria-current="page"' if active == 'agents' else ''}>Agents</a><a href="workflows.html" {'aria-current="page"' if active == 'workflow' else ''}>Workflows</a><details class="secondary-nav"><summary>Documentation &amp; evidence</summary>{links}</details></nav>
<div class="sidebar-note"><strong>Start with a skill</strong><p>Choose a procedure for your question. Use roles or workflows only when useful.</p></div></aside>
<div class="workspace"><header class="topbar"><span>ARF <span class="slash">/</span> {e(title)}</span><span>Offline · no data sent</span></header>
<main id="main" tabindex="-1">{content}</main>
<footer><span>Generated from local ARF sources · scientific conclusions require human review.</span><a href="manifest.json">Build provenance</a></footer></div>
<div id="feedback" class="feedback" role="status" aria-live="polite"></div></body></html>'''


def load(root):
    src = Sources(root)
    version = src.text("VERSION").strip()
    skills = src.json("registry/skills.json")["skills"]
    agents = src.json("registry/agents.json")["agents"]
    flows = [src.json(p.relative_to(root).as_posix()) for p in sorted((root / "workflows").glob("*.json"))]
    skill_map = {s["name"]: s for s in skills}
    agent_map = {a["name"]: a for a in agents}
    for flow in flows:
        seen, outputs = set(), set()
        for st in flow["stages"]:
            if not re.fullmatch(r"[a-z][a-z0-9_-]*", st["id"]) or st["id"] in seen:
                raise ValueError("Invalid or duplicate stage identifier")
            seen.add(st["id"])
            if st["agent"] not in agent_map or not set(st["skills"]) <= skill_map.keys():
                raise ValueError("Unknown workflow relationship")
            if outputs.intersection(st["produces"]):
                raise ValueError("Ambiguous artifact producer")
            outputs.update(st["produces"])
    flow = next(f for f in flows if f["id"] == FLOW)
    role_text = {a: src.text(agent_map[a]["source"]) for a in agent_map}
    tool_md = src.text("documentation/tool-reference.md")
    tool_rows = {}
    for line in tool_md.splitlines():
        if line.startswith("| `"):
            op, required, scope = [part.strip() for part in line.split("|")[1:4]]
            tool_rows[op.strip('`')] = (required, scope)
    for skill in skills:
        if skill["operation"] and skill["operation"] not in tool_rows:
            raise ValueError("Registry operation has no documented scope")
    return src, dict(version=version, skills=skills, agents=agents, flows=flows, flow=flow,
                     skill_map=skill_map, agent_map=agent_map, role_text=role_text, tools=tool_rows,
                     readme=src.text("README.md"), policy=src.text("workflows/README.md"),
                     benchmark=src.json("reports/benchmark-results.json"),
                     behavior=src.json("reports/behavioral-evaluation.json"),
                     release=src.json("reports/release-test-results.json"),
                     native=src.json("reports/native-role-assessment.json"))


def overview(d):
    stats = [(len(d['skills']), 'Registered skills', 'Reusable scientific procedures', 'skills'),
             (len(d['agents']), 'Agent definitions', 'Roles, boundaries & handoffs', 'agents'),
             (len(d['flows']), 'Research workflows', 'Explicit artifact contracts', 'workflows'),
             (len(d['tools']), 'Local operations', 'Bounded deterministic utilities', 'operations')]
    strip = ''.join(
        f'<div><strong>{n:02}<img class="arf-stat-icon" src="assets/{icon}.svg" width="24" height="24" alt="" aria-hidden="true"></strong>'
        f'<span>{label}</span><small>{hint}</small></div>'
        for n, label, hint, icon in stats)
    command = ("Check whether ARF has a relevant skill for my research question. Read and apply "
               "the smallest relevant set of skills. If none fits, tell me and answer normally. "
               "Briefly identify the skills used and important limitations.")
    examples = [
        ("Check a scientific claim", "claim-evidence-mapping"),
        ("Review an experimental design", "experimental-design-review"),
        ("Inspect an analysis script", "research-code-review"),
        ("Interpret a sequence variant", "nucleotide-variant-analysis"),
    ]
    steps = ''.join(f'<li><span>{i:02}</span><a href="skills.html#skill-{e(name)}">{e(label)}</a></li>'
                    for i, (label, name) in enumerate(examples, 1))
    bench, behavior, release = d['benchmark'], d['behavior'], d['release']
    counts = bench['counts']
    behavior_rows = ''.join(f'<li>{e(x)}</li>' for x in behavior['limitations'])
    rows = [
        ('Deterministic fixtures', f"{counts['PASS']} PASS · {counts['FAIL']} FAIL · {counts['PARTIAL']} PARTIAL · {counts['NOT TESTED']} NOT TESTED",
         'Offline synthetic fixtures; the runner does not score behavioral reasoning.', 'reports/benchmark-results.json'),
        ('Behavioral evaluation', ' / '.join(str(behavior['counts'][k]['PASS']) + ' of ' + str(sum(behavior['counts'][k].values())) for k in ('with_skills', 'without_skills')) + ' passed',
         'With skills / without skills, respectively. One batch per condition.', 'reports/behavioral-evaluation.json'),
        ('Recorded release tests', f"{release['counts']['PASS']} PASS · {release['counts']['FAIL']} FAIL · {release['counts']['ERROR']} ERROR · {release['counts']['NOT TESTED']} NOT TESTED",
         'Stored release evidence, not a test run performed by this dashboard.', 'reports/release-test-results.json'),
        ('Native role execution', d['native']['status'],
         'Captured evidence does not establish the native spawn target or child identity.', 'reports/native-role-assessment.json')]
    evidence = ''.join(f'<tr><th scope="row">{e(name)}</th><td><strong>{e(result)}</strong><p>{e(note)}</p></td><td>{source_link(path, "Evidence")}</td></tr>' for name, result, note, path in rows)
    return f'''<div class="eyebrow">ACADEMIC &amp; SCIENTIFIC SKILLS</div><h1>Find a skill for your research question.</h1>
<p class="lede">ARF is a reusable skill library for AI assistants. Consult the relevant method, apply it to your task, and check the result. Agents and workflows are optional.</p>
<p><a class="button primary" href="skills.html">Browse the skill library</a> · <a href="showcase.html">See worked examples</a></p><section aria-labelledby="framework-inventory"><h2 id="framework-inventory">Framework inventory</h2><div class="stats">{strip}</div></section>
<div class="overview-grid"><section class="featured"><div class="section-kicker">START WITH YOUR TASK</div>
<div class="arf-feature-heading"><h2>Skills for everyday research</h2></div><p>Open a skill to see when it applies, what evidence it needs, and how to use it.</p>
<ol class="mini-flow">{steps}</ol>
<p class="small">Use one skill or a small combination. No agent or workflow is required.</p>
<a class="button primary" href="skills.html">Explore all {len(d['skills'])} skills <span aria-hidden="true">→</span></a></section>
<section class="quick-start"><div class="section-kicker">QUICK START</div><h2>Ask in your own words</h2><p>Share ARF with your assistant, supply your research question and use this prompt. You do not need to know a skill name.</p>
<div class="command"><code id="quick-command" dir="ltr">{e(command)}</code><button type="button" data-copy="quick-command">Copy request</button></div>
<p class="small">The assistant must be able to read the actual skill instructions. This dashboard does not run the assistant.</p>{source_link('README.md', 'Setup & usage')}</section></div>
<section class="section"><div class="section-heading"><div><div class="eyebrow">WHEN A TASK NEEDS MORE</div><h2>Optional coordination</h2></div><img class="arf-sequence-art" src="assets/sequence-alignment.svg" width="96" height="64" alt="" aria-hidden="true"></div>
<p>For genuinely dependent steps or independent review, use an <a href="agents.html">agent role</a> or a <a href="workflows.html">workflow</a>. For example, <a href="sequence-reference-variants.html">sequence, reference &amp; variant analysis</a> can link several skills and checks. A focused question normally does not need this structure.</p></section>
<section class="section"><div class="section-heading"><div><div class="eyebrow">EVIDENCE BEFORE CONFIDENCE</div><h2>What has actually been checked?</h2></div>{source_link('reports/release-report.md', 'Full release record')}</div>
<p class="small">Recorded evidence · deterministic run {e(bench['executed_at_utc'])}. A registered capability is not scientific validation.</p>
<div class="table-scroll"><table><caption class="sr-only">Recorded ARF validation evidence and its limitations</caption><thead><tr><th scope="col">Check</th><th scope="col">Result &amp; scope</th><th scope="col">Source</th></tr></thead><tbody>{evidence}</tbody></table></div>
<details class="evidence-details"><summary>Behavioral comparison: conclusion &amp; evaluation limitations</summary><p>{e(behavior['conclusion'])}</p><ul>{behavior_rows}</ul></details></section>
<section class="closing-note"><strong>Human judgment stays in the loop.</strong><p>Review original evidence, unresolved contradictions and the limits of each operation before accepting a scientific conclusion.</p>{source_link('references/scientific-integrity.md', 'Scientific integrity policy')}</section>'''


def workflow_catalog(d):
    rows = []
    for flow in d['flows']:
        produced = {a for st in flow['stages'] for a in st['produces']}
        initial = sorted({a for st in flow['stages'] for a in st['requires']} - produced)
        names = sorted({s for st in flow['stages'] for s in st['skills']})
        rows.append(f'''<article class="workflow-entry" data-workflow data-search="{e(flow['name'] + ' ' + ' '.join(names))}">
<h2><a href="{e(flow['id'])}.html">{e(flow['name'])}</a></h2>
<p><strong>Bring:</strong> {e(', '.join(human(x) for x in initial))}</p>
<p><strong>Receive:</strong> {e(', '.join(human(x) for x in flow['stages'][-1]['produces']))}</p>
<details><summary>Execution requirements</summary><p>{len(flow['stages'])} defined stages. Check each skill's tools and source access before starting. Independent review requires actual host delegation; unavailable tools and single-model review must remain explicit. Human review is required before accepting conclusions.</p></details></article>''')
    return f'''<h1>Optional research workflows</h1><p class="lede">Combine skills when a task genuinely needs ordered handoffs, multiple specialties or independent review.</p>
<p>For a simple question, answer directly. For a focused analysis, start with <a href="skills.html">one skill</a>. Use a full workflow when its handoffs and review stages serve the task.</p>
<div class="filters"><label>Search tasks or skills<input id="workflow-search" type="search" aria-controls="workflow-list" placeholder="Try literature, primer, or manuscript"></label><button id="reset-workflows" type="button">Clear search</button></div>
<p id="workflow-count" role="status">{len(rows)} workflows</p><p id="no-workflows" hidden>No matching tasks. Clear the search or try a broader term.</p>
<noscript>All workflows are listed below; search requires JavaScript.</noscript><div id="workflow-list">{''.join(rows)}</div>
<section class="closing-note"><strong>Reproducible examples</strong><p>Inspect the supplied synthetic inputs and generate scientific reports locally with <code>python tools/report_examples.py NEW_RUN_DIRECTORY</code>. These demonstrations are not experimental validation.</p>{source_link('documentation/scientific-reporting.md', 'Examples and reporting instructions')}</section>'''


def workflow(d, src):
    flow, skills, agents = d['flow'], d['skill_map'], d['agent_map']
    produced = {a: st['id'] for st in flow['stages'] for a in st['produces']}
    initial = sorted({a for st in flow['stages'] for a in st['requires'] if a not in produced})
    stages = []
    details = []
    for index, st in enumerate(flow['stages'], 1):
        sid = st['id']
        role = d['role_text'][st['agent']].splitlines()[0].lstrip('# ')
        review = '<span class="review-mark">Independent review</span>' if st['independent_review'] else '<span class="stage-kind">Analysis / integration</span>'
        ops = sorted({skills[s]['operation'] for s in st['skills'] if skills[s]['operation']})
        stages.append(f'''<li class="flow-node"><a class="stage-title" href="#stage-{sid}"><span>{index:02}</span><h3>{e(human(sid))}</h3></a>
{review}<p class="agent-label"><span>AGENT</span>{e(role)}</p>
<a class="skill-count" href="#stage-{sid}">{len(st['skills'])} skills <span aria-hidden="true">↗</span></a>
<div class="node-output"><span class="tiny-label">PRODUCES</span>{chips(st['produces'], 'output')}</div></li>''')
        inputs = ''.join(f'<tr><td dir="auto">{e(human(a))}<small><code>{e(a)}</code></small></td><td>' +
                         (f'<a href="#stage-{produced[a]}">From {e(human(produced[a]))}</a>' if a in produced else '<a href="#inputs">Initial input</a>') + '</td></tr>' for a in st['requires'])
        required_skills = ''.join(f'<li><a class="skill-link" href="#skill-{e(s)}">{e(s)}</a></li>' for s in st['skills'])
        operations = ''.join(f'<li><code>{e(op)}</code> — {inline(d["tools"][op][1])}</li>' for op in ops)
        details.append(f'''<details class="stage-detail" id="stage-{sid}"><summary><span class="step-number">{index:02}</span><span>{e(human(sid))}</span><span class="summary-role">{e(role)}</span></summary>
<div class="detail-body"><p class="agent-label">AGENT · {e(role)}</p><p dir="auto">{e(section(d['role_text'][st['agent']], 'Role and scope'))}</p>{source_link(agents[st['agent']]['source'], 'Role responsibilities & boundaries')}
{'<p class="review-note">Independent review required by the plan. Actual host delegation and original-evidence review must be recorded; this diagram is not an execution record.</p>' if st['independent_review'] else ''}
<div class="detail-grid"><div><h4>Receives</h4><table><caption class="sr-only">Inputs and their producers</caption><thead><tr><th scope="col">Artifact</th><th scope="col">Origin</th></tr></thead><tbody>{inputs}</tbody></table></div>
<div><h4>Produces</h4>{chips(st['produces'], 'output')}<h4>Assigned skills</h4><ul class="skill-list">{required_skills}</ul></div></div>
<h4>Available bounded operations</h4><ul class="operation-list">{operations if operations else '<li>No computational operation mapped in the skill registry; procedural guidance.</li>'}</ul>
<p class="small">These are registry mappings, not commands already run. Skills without a mapped operation may require external tools.</p></div></details>''')
    cards = []
    names = sorted({s for st in flow['stages'] for s in st['skills']})
    for name in names:
        skill = skills[name]
        canonical = src.text(skill['path'])
        operation = skill['operation']
        related = [st['id'] for st in flow['stages'] if name in st['skills']]
        links = ' · '.join(f'<a href="#stage-{sid}">{e(human(sid))}</a>' for sid in related)
        command_id = 'invoke-' + name
        tool = ''
        if operation:
            required, scope = d['tools'][operation]
            tool = f'<div class="tool-block"><h4>TOOL · <code>{e(operation)}</code></h4><p><strong>Required inputs:</strong> {inline(required)}</p><p><strong>Scope:</strong> {inline(scope)}</p>{source_link("documentation/tool-reference.md", "Full tool schema")}</div>'
        cards.append(f'''<details class="skill-detail" id="skill-{e(name)}" data-skill data-search="{e(name + ' ' + skill['description'])}" data-priority="{e(skill['priority'])}" data-operation="{'implemented' if operation else 'procedural'}">
<summary><span class="skill-link">{e(name)}</span><span class="skill-meta">{tag(skill['priority'])}{tag('Tool + procedure' if operation else 'Procedure', 'tool' if operation else 'neutral')}</span></summary>
<div class="detail-body"><p dir="auto">{e(skill['description'])}</p><p class="small">{e(skill['validation'])}</p>
<p><strong>Workflow stages:</strong> {links}</p><p><strong>Required inputs:</strong> <span dir="auto">{e(section(canonical, 'Required inputs'))}</span></p>
{tool}<p><strong>Limitations:</strong> <span dir="auto">{e(section(canonical, 'Limitations'))}</span></p>
<div class="command compact"><code id="{command_id}" dir="ltr">${e(name)}</code><button type="button" data-copy="{command_id}">Copy invocation</button></div>{source_link(skill['path'], 'Full canonical skill')}</div></details>''')
    # Gates come from the canonical workflow policy, not extra workflow-JSON fields.
    gate_text = section(d['policy'], 'Gates and failures').split('\n\n')[0]
    return f'''<div class="breadcrumb"><a href="workflows.html">Research tasks</a><span>/</span> Workflow explorer</div>
<div class="eyebrow">RESEARCH WORKFLOW</div><h1>{e(flow["name"])}</h1>
<p class="lede">Trace the inputs, specialist responsibilities and review boundaries<br class="wide-only"> before beginning an analysis.</p>
<div class="workflow-meta">{tag(str(len(flow['stages'])) + ' stages')}{tag(str(len(names)) + ' skills', 'skill')}{tag(str(sum(s['independent_review'] for s in flow['stages'])) + ' independent reviews', 'agent')}{tag('Plan · not a live run', 'warning')}{source_link('workflows/' + flow['id'] + '.json', 'Workflow JSON')}</div>
<section class="flow-section" aria-labelledby="flow-heading"><div class="section-heading"><h2 id="flow-heading">From original inputs to human review</h2><button type="button" data-print>Print workflow</button></div>
<p class="small">Arrows show the defined stage order. Expand a stage for exact input dependencies, skills and tool limits.</p>
<div id="inputs" class="input-band"><span class="tiny-label">INITIAL INPUTS · {len(initial)}</span>{chips(initial)}</div>
<ol class="flow-diagram" aria-label="Workflow stage order">{''.join(stages)}</ol>
<div class="gate"><span class="gate-symbol" aria-hidden="true">◇</span><div><strong>Decision gate · stop the affected branch when prerequisites are unresolved</strong><details><summary>Acceptance and blocking conditions</summary><p>{e(gate_text)}</p>{source_link('workflows/README.md', 'Workflow gate policy')}</details></div></div>
<div class="human-gate"><span class="tiny-label">FINAL OUTPUTS</span>{chips(flow['stages'][-1]['produces'], 'output')}<span class="human-arrow" aria-hidden="true">→</span><div><strong>Human review {'required' if flow['human_review_required'] else 'not specified'}</strong><p>Scientific conclusions remain pending a researcher’s disposition.</p></div></div>
<div class="legend" aria-label="Entity legend">{tag('Input / artifact')}{tag('Agent', 'agent')}{tag('Skill', 'skill')}{tag('Computational tool', 'tool')}{tag('Output', 'output')}{tag('Gate / uncertainty', 'warning')}{tag('Blocked', 'blocked')}</div></section>
<section class="section" id="technical"><div class="section-heading"><div><div class="eyebrow">EXACT HANDOFFS</div><h2>Inside each stage</h2></div><button type="button" data-expand="stage-detail" aria-expanded="false">Expand all stages</button></div>
{''.join(details)}</section>
<section class="section" id="skills"><div class="section-heading"><div><div class="eyebrow">CAPABILITIES IN THIS WORKFLOW</div><h2>Skills &amp; computational boundaries</h2></div><span class="small" id="skill-count" role="status">{len(names)} skills</span></div>
<p class="small">Search this workflow’s skills. “Tool + procedure” means a bounded operation is mapped; it does not establish scientific validation.</p>
<div class="filters"><label>Find a skill<input type="search" id="skill-search" placeholder="Name or description" dir="auto"></label><label>Priority<select id="priority"><option value="">All priorities</option>{''.join(f'<option>{e(p)}</option>' for p in sorted({skills[n]['priority'] for n in names}))}</select></label>
<label>Implementation<select id="operation"><option value="">All capabilities</option><option value="implemented">Tool + procedure</option><option value="procedural">Procedure only</option></select></label><button type="button" id="reset-filters">Reset</button></div>
<noscript><p>Search and filters require JavaScript. All skills and expandable details remain readable below.</p></noscript>
<p id="no-results" hidden>No matching skills. Clear the search or reset the filters.</p>{''.join(cards)}</section>
<section class="closing-note"><strong>A workflow definition is not evidence of execution.</strong><p>Host delegation, installed engines, original evidence and actual results must be recorded for each research run.</p>{source_link('workflows/README.md', 'Execution & receipt requirements')}</section>'''


def agents_catalog(d, src):
    rows = []
    review_roles = set()
    for agent in d['agents']:
        name = agent['name']
        text = src.text(agent['source'])
        title = text.splitlines()[0].lstrip('# ')
        scope = section(text, 'Role and scope')
        scope_preview = scope.split('. ', 1)[0].rstrip('.') + '.'
        stages = [(flow, st) for flow in d['flows'] for st in flow['stages'] if st['agent'] == name]
        flows = {flow['id']: flow for flow, st in stages}
        reviews = sum(st['independent_review'] for flow, st in stages)
        if reviews:
            review_roles.add(name)
        skill_links = ''.join(f'<li><a href="skills.html#skill-{e(skill)}"><strong>{e(skill_title(skill))}</strong><span>{e(d["skill_map"][skill]["description"])}</span></a></li>' for skill in agent['skills'])
        workflow_rows = []
        for fid, flow in flows.items():
            link = f'<a href="{e(fid)}.html">{e(flow["name"])}</a>'
            assignments = ', '.join(human(st['id']) + (' (independent review)' if st['independent_review'] else '') for f, st in stages if f['id'] == fid)
            workflow_rows.append(f'<li>{link}<small>{e(assignments)}</small></li>')
        prompt = f"Use the {name} role for my supplied research task. Read its canonical role and relevant skills, check required inputs, and report limitations. Record whether actual delegation was available; do not label a single-model role pass as independent review."
        sections = ''.join(f'<details class="catalog-method"><summary>{e(heading)}</summary><p dir="auto">{e(section(text, heading))}</p></details>' for heading in ('Scientific quality', 'Tool permissions', 'Escalation', 'Handoff', 'Acceptance criteria'))
        if '## Reporting contract\n' in text:
            sections += '<details class="catalog-method"><summary>Reporting contract</summary><p>' + inline(section(text, 'Reporting contract')) + '</p></details>'
        rows.append(f'''<details class="catalog-entry agent-entry" id="agent-{e(name)}" data-role data-search="{e(name + ' ' + title + ' ' + scope + ' ' + ' '.join(agent['skills']))}" data-workflows="{e(' '.join(flows))}" data-review="{'review' if reviews else 'other'}">
<summary><span class="catalog-name"><strong>{e(title)}</strong><span class="catalog-description" dir="auto">{inline(scope_preview)}</span></span><span class="agent-assignment"><strong>{len(agent['skills'])}</strong> skills</span><span class="agent-assignment"><strong>{len(flows)}</strong> {'workflow' if len(flows) == 1 else 'workflows'}<small>{str(reviews) + (' review stage' if reviews == 1 else ' review stages') if reviews else 'No independent review stage'}</small></span><span class="catalog-chevron" aria-hidden="true">+</span></summary>
<div class="catalog-expanded"><div class="catalog-detail-main"><section><h3>Role and scope</h3><p dir="auto">{inline(scope)}</p></section><div class="catalog-io"><section><h3>What to provide</h3><p dir="auto">{e(section(text, 'Required inputs'))}</p></section><section><h3>What you receive</h3><p dir="auto">{e(section(text, 'Expected outputs'))}</p></section></div>
<section class="catalog-limits"><h3>Role boundaries</h3><p dir="auto">{e(section(text, 'Limitations'))}</p></section>{sections}
<details class="catalog-method"><summary>Copy a role request</summary><div class="catalog-invocation"><code id="request-{e(name)}">{e(prompt)}</code><button type="button" data-copy="request-{e(name)}">Copy request</button></div><p class="catalog-help">This requests a role; it does not launch an agent or grant tool permissions.</p></details>
<details class="catalog-provenance"><summary>Technical provenance</summary><dl><dt>Role identifier</dt><dd><code>{e(name)}</code></dd><dt>Canonical definition</dt><dd><code>{e(agent['source'])}</code></dd><dt>Native configuration</dt><dd><code>{e(agent['native_config'])}</code></dd><dt>Version</dt><dd>{e(agent['version'])}</dd></dl></details>
<section class="agent-workflow-section"><h3>Workflow responsibilities</h3><ul class="catalog-workflows">{''.join(workflow_rows) or '<li>No workflow stage assigned in the definitions. This role can still be requested for an individual task.</li>'}</ul></section></div>
<aside class="catalog-detail-side"><h3>Assigned skills <span>{len(agent['skills'])}</span></h3><p class="catalog-help">Open a skill to inspect its method and computational limits.</p><ul class="agent-skills">{skill_links}</ul></aside></div></details>''')
    options = ''.join(f'<option value="{e(f["id"])}">{e(human(f["id"]))}</option>' for f in d['flows'])
    return f'''<div class="catalog-heading"><div><div class="eyebrow">OPTIONAL COORDINATION</div><h1>Explore agent roles.</h1><p class="lede">Roles group related skills around a responsibility. You can use any relevant skill directly, without an agent. Actual delegation must be recorded separately.</p></div><span class="catalog-version">ARF {e(d['version'])}<br>Agent catalog</span></div>
<div class="catalog-overview"><div><strong>{len(d['agents'])}</strong> agent roles</div><div><strong>{len(d['skills'])}</strong> registered skills</div><div><strong>{len(d['flows'])}</strong> workflows</div><div><strong>{len(review_roles)}</strong> roles assigned independent review</div></div>
<div class="catalog-controls"><label class="catalog-search"><span>Search agents</span><input type="search" id="role-search" placeholder="Find a role, responsibility, or assigned skill…" aria-controls="agent-list" dir="auto"></label><div class="catalog-filter-row"><label>Workflow<select id="role-workflow"><option value="">All workflows</option>{options}</select></label><label>Review assignment<select id="role-review"><option value="">All roles</option><option value="review">Assigned independent review</option><option value="other">No independent review stage</option></select></label><button id="reset-roles" type="button">Clear filters</button></div></div>
<div class="catalog-results"><span id="role-count" role="status" aria-live="polite">{len(d['agents'])} of {len(d['agents'])} agents</span><span>Alphabetical · select a role to explore</span></div>
<div class="catalog-columns agent-columns" aria-hidden="true"><span>AGENT &amp; RESPONSIBILITY</span><span>SKILLS</span><span>WORKFLOWS</span><span></span></div><div id="agent-list">{''.join(rows)}</div>
<div id="no-roles" class="catalog-empty" hidden><h2>No agents match these filters.</h2><p>Try another responsibility, or clear the filters above.</p></div>
<noscript><p>All role details remain readable. Search and filters require JavaScript.</p></noscript>
<div class="catalog-footnote"><strong>A role is not an execution record.</strong><p>Independent review labels describe workflow requirements, not completed reviews. Actual delegation, original-evidence access and scientific findings require separate evidence. Human review remains required.</p></div>'''


def skills_catalog(d, src):
    """A task-oriented catalog; metadata stays in progressive disclosures."""
    rows = []
    priorities = sorted({s['priority'] for s in d['skills']})
    tool_count = sum(bool(s['operation']) for s in d['skills'])
    for skill in sorted(d['skills'], key=lambda s: s['name']):
        name, op = skill['name'], skill['operation']
        text = src.text(skill['path'])
        assigned = [a for a in d['agents'] if name in a['skills']]
        flows = [f for f in d['flows'] if any(name in st['skills'] for st in f['stages'])]
        role_buttons = ''.join(f'<a class="role-filter" href="agents.html#agent-{e(a["name"])}">{e(human(a["name"]))}</a>' for a in assigned)
        flow_links = ''.join('<li>' + (f'<a href="{e(f["id"])}.html#skill-{e(name)}">{e(f["name"])}</a>') + '</li>' for f in flows)
        step_count = len(re.findall(r'^\d+\.', section(text, 'Method'), re.M))
        steps = ''.join('<li>' + inline(re.sub(r'^\d+\.\s*', '', line)) + '</li>' for line in section(text, 'Method').splitlines() if line.strip())
        tool = ('<div class="catalog-tool"><span class="catalog-label">LOCAL OPERATION</span><h3><code>' + e(op) + '</code></h3><p>' + inline(d['tools'][op][1]) + '</p><details><summary>Required tool input fields</summary><p>' + inline(d['tools'][op][0]) + '</p></details></div>') if op else '<div class="catalog-procedure"><span class="catalog-label">EXECUTION BOUNDARY</span><p>This skill provides a scientific procedure. No local computational operation is mapped in the registry; external tools may be needed.</p></div>'
        searchable = ' '.join((name, skill['description'], section(text, 'Required inputs'), section(text, 'Expected outputs')))
        rows.append(f'''<details class="catalog-entry" id="skill-{e(name)}" data-skill data-search="{e(searchable)}" data-priority="{e(skill['priority'])}" data-operation="{'implemented' if op else 'procedural'}" data-agents="{e(' '.join(a['name'] for a in assigned))}">
<summary><span class="catalog-name"><strong>{e(skill_title(name))}</strong><span class="catalog-description" dir="auto">{e(skill['description'])}</span></span><span class="catalog-execution {'has-tool' if op else ''}"><span>{'Local tool + procedure' if op else 'Guided procedure'}</span><small>{'Operation: ' + e(op) if op else 'External tools may be required'}</small></span><span class="catalog-priority">{e(skill['priority'])}</span><span class="catalog-chevron" aria-hidden="true">+</span></summary>
<div class="catalog-expanded"><div class="catalog-detail-main"><div class="catalog-invocation"><div><span class="catalog-label">INVOKE THIS SKILL</span><code id="invoke-{e(name)}" dir="ltr">${e(name)}</code></div><button type="button" data-copy="invoke-{e(name)}">Copy invocation</button></div>
<div class="catalog-io"><section><h3>What to provide</h3><p dir="auto">{e(section(text, 'Required inputs'))}</p></section><section><h3>What you receive</h3><p dir="auto">{e(section(text, 'Expected outputs'))}</p></section></div>
<details class="catalog-method"><summary>Method · {step_count} steps</summary><ol>{steps}</ol></details>
<section class="catalog-limits"><h3>Scientific limitations</h3><p dir="auto">{e(section(text, 'Limitations'))}</p></section>
<details class="catalog-method"><summary>Failure and escalation</summary><p>{e(section(text, 'Failure and escalation'))}</p></details>
<p>{source_link(skill['path'], 'Read full skill instructions')}</p>
<details class="catalog-provenance"><summary>Technical provenance</summary><dl><dt>Canonical source</dt><dd><code>{e(skill['path'])}</code></dd><dt>Version</dt><dd>{e(skill['version'])}</dd><dt>SHA-256</dt><dd><code>{e(skill['sha256'])}</code></dd><dt>Origin</dt><dd>{e(skill['provenance'])}</dd></dl></details></div>
<aside class="catalog-detail-side">{tool}<section><h3>Assigned agents <span>{len(assigned)}</span></h3><p class="catalog-help">Select an agent to inspect its role and assigned skills.</p><div class="role-buttons">{role_buttons or '<p>No registry assignment.</p>'}</div></section><section><h3>Used in workflows <span>{len(flows)}</span></h3><ul class="catalog-workflows">{flow_links or '<li>No workflow assignment recorded.</li>'}</ul></section><p class="catalog-validation">{e(skill['validation'])}</p></aside></div></details>''')
    agent_options = ''.join(f'<option value="{e(a["name"])}">{e(human(a["name"]))}</option>' for a in d['agents'])
    return f'''<div class="catalog-heading"><div><div class="eyebrow">CAPABILITY LIBRARY</div><h1>Find the right research skill.</h1><p class="lede">Use the library directly: search by task keywords, inspect the skill, and apply it with your assistant. No workflow or agent is required.</p></div><span class="catalog-version">ARF {e(d['version'])}<br>Local catalog</span></div>
<div class="catalog-overview"><div><strong>{len(d['skills'])}</strong> skills</div><div><strong>{tool_count}</strong> with a local tool</div><div><strong>{len(d['skills']) - tool_count}</strong> guided procedures</div><div><strong>{len(d['agents'])}</strong> assigned agent roles</div></div>
<div class="catalog-controls"><label class="catalog-search"><span>Search skills</span><input id="skill-search" type="search" placeholder="Try citation, sample identifiers, or confidence intervals…" dir="auto" aria-controls="catalog-list"></label><div class="catalog-filter-row"><label>Priority<select id="priority"><option value="">All priorities</option>{''.join(f'<option value="{p}">{p}</option>' for p in priorities)}</select></label><label>Execution<select id="operation"><option value="">All capabilities</option><option value="implemented">Local tool + procedure</option><option value="procedural">Guided procedure</option></select></label><label>Assigned agent<select id="agent-filter"><option value="">All agents</option>{agent_options}</select></label><button id="reset-filters" type="button">Clear filters</button></div></div>
<p class="small">Keyword search covers skill names, descriptions, inputs and outputs. For a natural-language question, ask your assistant to consult the skill index.</p>
<div class="catalog-results"><span id="skill-count" role="status" aria-live="polite">{len(d['skills'])} of {len(d['skills'])} skills</span><span>Alphabetical · select a skill to explore</span></div>
<div class="catalog-columns" aria-hidden="true"><span>SKILL &amp; PURPOSE</span><span>EXECUTION</span><span>PRIORITY</span><span></span></div>
<div id="catalog-list">{''.join(rows)}</div><div id="no-results" class="catalog-empty" hidden><h2>No skills match these filters.</h2><p>Try a broader term or clear the filters above.</p></div>
<noscript><p>All skills are available below. Search and filters require JavaScript.</p></noscript>
<div class="catalog-footnote"><strong>Availability is not scientific validation.</strong><p>“Local tool” means a bounded operation is implemented. It does not certify the full skill, the workflow, or a scientific conclusion. Per-skill validation grades are not supplied by the registry.</p></div>'''


def flowchart_html(source):
    """Render the documented TD node/edge subset offline; reject unsupported syntax."""
    lines = [line.strip() for line in source.splitlines() if line.strip()]
    if not lines or lines[0] != 'flowchart TD':
        raise ValueError('Expected flowchart TD')
    labels, edges = {}, []
    node = r'([A-Za-z][A-Za-z0-9_]*)(?:\[([^\[\]]+)\])?'
    for line in lines[1:]:
        match = re.fullmatch(node + r'\s*-->\s*' + node, line)
        if not match:
            raise ValueError('Unsupported flowchart syntax: ' + line)
        a, alabel, b, blabel = match.groups()
        for key, label in ((a, alabel), (b, blabel)):
            if label:
                if key in labels and labels[key] != label:
                    raise ValueError('Conflicting node label')
                labels[key] = label
        edges.append((a, b))
    if not edges or any(key not in labels for edge in edges for key in edge):
        raise ValueError('Flowchart requires labeled nodes')
    levels = {}
    while len(levels) < len(labels):
        ready = [key for key in labels if key not in levels and all(a in levels for a,b in edges if b == key)]
        if not ready:
            raise ValueError('Cyclic flowcharts are unsupported')
        for key in ready:
            levels[key] = max((levels[a] + 1 for a,b in edges if b == key), default=0)
    width, step, box_w, box_h = 1000, 115, 280, 76
    positions = {}
    for level in sorted(set(levels.values())):
        keys = [key for key in labels if levels[key] == level]
        for i,key in enumerate(keys):
            positions[key] = (width * (i + 1) / (len(keys) + 1), 30 + level * step)
    height = max(y for x,y in positions.values()) + box_h + 30
    svg = [f'<svg class="evidence-flow" viewBox="0 0 {width} {height}" role="img" aria-label="Execution and evidence flow; equivalent connections listed below" xmlns="http://www.w3.org/2000/svg">']
    for a,b in edges:
        x1,y1 = positions[a]; x2,y2 = positions[b]
        y1 += box_h
        if levels[b] - levels[a] > 1:
            route = f'M{x1+box_w/2},{y1-box_h/2} H960 V{y2-16} H{x2} V{y2}'
            angle = math.pi / 2
        else:
            route = f'M{x1},{y1} L{x2},{y2}'
            angle = math.atan2(y2-y1,x2-x1)
        svg.append(f'<path d="{route}" fill="none" stroke="#718595" stroke-width="2"/>')
        # An explicit triangular arrowhead avoids duplicate marker IDs in multi-diagram documents.
        points = [(x2,y2)] + [(x2-10*math.cos(angle+d),y2-10*math.sin(angle+d)) for d in (-.4,.4)]
        svg.append('<polygon points="' + ' '.join(f'{x},{y}' for x,y in points) + '" fill="#718595"/>')
    for key,label in labels.items():
        x,y = positions[key]
        svg.append(f'<rect x="{x-box_w/2}" y="{y}" width="{box_w}" height="{box_h}" rx="4" fill="#f4f7f9" stroke="#9cafb9"/>')
        wrapped = textwrap.wrap(label, 30)
        for i,line in enumerate(wrapped):
            svg.append(f'<text x="{x}" y="{y+box_h/2+(i-(len(wrapped)-1)/2)*20}" text-anchor="middle" dominant-baseline="middle" fill="#233d4e" font-family="sans-serif" font-size="16">{e(line)}</text>')
    svg.append('</svg>')
    connections = ''.join('<li>' + e(labels[a]) + ' → ' + e(labels[b]) + '</li>' for a,b in edges)
    return '<figure class="flow-figure"><div class="diagram-scroll">' + ''.join(svg) + '</div><figcaption>Execution and evidence flow</figcaption><details><summary>Read diagram as text</summary><ul>' + connections + '</ul></details></figure>'


def showcase(d, src):
    """Combine explicit authored reasoning examples with computed synthetic analyses."""
    output, entries = {}, []
    source = 'fixtures/showcase.json'
    examples = src.json(source)
    for case in examples['cases']:
        name = 'demo-' + case['id']
        inputs = {'question':case['question'], 'records':case['inputs'], 'synthetic':True}
        raw = json.dumps(inputs, ensure_ascii=False, indent=2) + '\n'
        section = {'schema':'arf-report-section/1', 'title':case['title'],
            'status':'ILLUSTRATIVE_REVIEW', 'kind':'interpretation',
            'provenance':{'source':source, 'source_sha256':src.hashes[source],
                          'execution':'Authored educational walkthrough; not an independent agent run.',
                          'relevant_skills':case['skills']},
            'notes':['Research question: ' + case['question'], 'Worked deliverable: ' + case['deliverable']],
            'tables':[{'caption':'Supplied synthetic evidence', 'rows':case['inputs']},
                      {'caption':'Reasoning and consequences', 'rows':case['findings']},
                      {'caption':'Next actions and completion criteria', 'rows':case['next_actions']}],
            'limitations':case['limits']}
        page, document = build_report([section], title=case['title'], synthetic=True,
            sources=[{'file':name+'-input.json','sha256':hashlib.sha256(raw.encode()).hexdigest()}])
        output[name+'.html'] = page.replace('<main>', '<main><nav aria-label="Demonstration navigation"><a href="showcase.html">Back to demonstrations</a></nav>',1)
        output[name+'.json'] = json.dumps(document, ensure_ascii=False, indent=2)
        output[name+'-input.json'] = raw
        links = ' · '.join(f'<a href="skills.html#skill-{e(skill)}">{e(human(skill))}</a>' for skill in case['skills'])
        prompt = "Use the supplied input scenario to answer the research question. Consult ARF and apply only the relevant skills. Return a concise result with evidence and limits; do not consult the worked answer first."
        entries.append(f'''<article class="workflow-entry"><h2><a href="{name}.html">{e(case['title'])}</a></h2><p>{e(case['question'])}</p><p><strong>Relevant skills:</strong> {links}</p><p><a href="{name}-input.json">Input scenario</a> · <a href="{name}.json">Illustrative output and provenance</a></p><p class="small">Authored walkthrough · not a recorded skill or agent execution</p><details><summary>Try the task yourself</summary><p>Give the input scenario to your assistant, not the worked answer.</p><div class="command compact"><code id="try-{name}">{e(prompt)}</code><button type="button" data-copy="try-{name}">Copy request</button></div></details></article>''')
    # Retain old report URLs as focused detail views, while featuring one integrated case.
    computed = []
    for operation, fixture in [('fasta','fasta-ambiguous'),('variant','variant-synonymous'),('pcr','local-pcr')]:
        source = 'fixtures/examples/' + fixture + '.json'
        raw = src.text(source)
        envelope = analyze(operation, json.loads(raw))
        name = 'demo-' + operation
        page, document = build_report([envelope], title=human(operation)+' tool example', synthetic=True,
            sources=[{'file':source,'sha256':hashlib.sha256((raw.rstrip()+'\n').encode()).hexdigest()}])
        output[name+'.html'] = page.replace('<main>', '<main><nav><a href="showcase.html">Back to demonstrations</a></nav>',1)
        output[name+'.json'] = json.dumps(document,ensure_ascii=False,indent=2)
        output[name+'-input.json'] = raw
    # A standalone skill's bounded local check, without a role or workflow.
    name = 'demo-identifiers'
    title = 'Survey research: check participant IDs before merging records'
    inputs = {'identifier_column': 'participant_id',
              'csv': 'participant_id,site,score\\n001,A,18\\n01,A,21\\n002,B,19\\n007,B,16\\n007,C,22\\n,C,17\\n009 ,C,20\\n010,A,23\\n'.replace('\\n', '\n')}
    raw = json.dumps(inputs, ensure_ascii=False, indent=2) + '\n'
    envelope = analyze('sample-ids', inputs)
    section = {'schema':'arf-report-section/1', 'title':'Interpretation and next decision',
        'status':'HUMAN_REVIEW_PENDING', 'kind':'interpretation',
        'provenance':{'execution':'Interpretation authored for the example; preceding identifier check computed at build time.',
                      'relevant_skills':['sample-metadata-management']},
        'notes':['Question: can a one-row-per-participant survey export be joined to follow-up records?',
                 'Preserve 001 and 01 as distinct strings. Repeated 007, a blank ID and a trailing space must be investigated against original records before joining. Do not silently deduplicate, trim or infer a replacement ID.'],
        'limitations':['Synthetic survey records. The operation checks identifier integrity; it cannot establish which person a record belongs to, correct IDs or verify a real join.']}
    page, document = build_report([envelope, section], title=title, synthetic=True,
        sources=[{'file':name+'-input.json','sha256':hashlib.sha256(raw.encode()).hexdigest()}])
    output[name+'.html'] = page.replace('<main>', '<main><nav><a href="showcase.html">Back to demonstrations</a></nav>', 1)
    output[name+'.json'] = json.dumps(document, ensure_ascii=False, indent=2)
    output[name+'-input.json'] = raw
    entries.insert(0, '<article class="workflow-entry"><h2><a href="demo-identifiers.html">Survey research: check participant IDs before merging records</a></h2><p>Find missing, repeated and malformed identifiers while preserving leading zeros.</p><p><strong>Relevant skill:</strong> <a href="skills.html#skill-sample-metadata-management">Sample metadata management</a></p><p class="small">One local operation executed at build time · interpretation authored separately · no workflow required</p><p><a href="demo-identifiers-input.json">Input data</a> · <a href="demo-identifiers.json">Results and provenance</a></p></article>')
    # One coherent reference/sample pair for the combined bioinformatics demonstration.
    inputs = {'fasta':{'fasta':'>001 synthetic sample\nATGGCCTTT\n'},
              'reference':{'requested_accession':'synthetic-cds-001','retrieved_accession':'synthetic-cds-001'},
              'variant':src.json('fixtures/examples/variant-synonymous.json')}
    computed = [analyze(operation, value) for operation,value in inputs.items()]
    computed.append({'schema':'arf-report-section/1','title':'Interpretation and decision',
        'status':'HUMAN_REVIEW_PENDING','kind':'interpretation',
        'provenance':{'execution':'Interpretation authored for this example; preceding checks are computed at build time.'},
        'notes':['Question: can this supplied coding change be interpreted on the named reference?',
                 'Sample 001 is preserved. The local accession-label check agrees; it does not retrieve or authenticate a database reference.',
                 'The supplied plus-strand standard-code variant changes GCT to GCC: both encode alanine. The bounded result is synonymous, not proof of a neutral phenotype.',
                 'Next: verify reference suitability and original sequence quality before accepting a biological interpretation.'],
        'limitations':['Synthetic input only; no trace inspection, remote reference retrieval or independent scientific review was performed.']})
    raw = json.dumps(inputs,ensure_ascii=False,indent=2)+'\n'
    page, document = build_report(computed,title='Bioinformatics: sequence to a bounded variant interpretation',synthetic=True,
        sources=[{'file':'demo-bioinformatics-input.json','sha256':hashlib.sha256(raw.encode()).hexdigest()}])
    output['demo-bioinformatics.html'] = page.replace('<main>','<main><nav><a href="showcase.html">Back to demonstrations</a></nav>',1)
    output['demo-bioinformatics.json'] = json.dumps(document,ensure_ascii=False,indent=2)
    output['demo-bioinformatics-input.json'] = raw
    entries.append('<article class="workflow-entry"><h2><a href="demo-bioinformatics.html">Bioinformatics: sequence to a bounded variant interpretation</a></h2><p>Connect sample quality, reference-label consistency and codon consequences in one reviewable result.</p><p class="small">Three computations executed at build time · interpretation authored separately</p><p><a href="demo-bioinformatics-input.json">Input data</a> · <a href="demo-bioinformatics.json">Results and provenance</a></p></article>')
    for source in ('tools/arf.py','tools/report.py','tools/report_assets/report.css','tools/report_assets/report.js'):
        src.text(source)
    content = '<h1>From a research question to a useful result</h1><p class="lede">Focused research tasks show where ARF skills can help. Start with the relevant skill rather than an entire workflow.</p><p class="review-note"><strong>All examples use synthetic teaching data.</strong> Four examples are authored reasoning walkthroughs, not recorded model or agent runs. The identifier and bioinformatics examples include local computations executed during the build and separately authored interpretations. None demonstrates real-world validation or superiority over a baseline model.</p><p>Open a worked example to inspect its inputs and an illustrative or computed output. To try a skill, use the input alone and ask your assistant to read the relevant ARF instructions. The dashboard does not execute agents or upload data.</p>' + ''.join(entries) + '<section class="closing-note"><strong>Reproduce and inspect</strong><p>Run <code>python tools/build_dashboard.py</code> to rebuild these examples. For an authored walkthrough, rebuilding reproduces its presentation, not an independent scientific review. To test reasoning, give only the input scenario to an assistant and evaluate the new response separately.</p></section>'
    output['showcase.html'] = shell('Demonstrations',content,d['version'],'showcase')
    return output


def document_html(text, json_document=False):
    if json_document:
        def tree(value):
            if isinstance(value, dict):
                return '<dl>' + ''.join('<dt><strong>' + e(human(k)) + '</strong></dt><dd>' + tree(v) + '</dd>' for k, v in value.items()) + '</dl>'
            if isinstance(value, list):
                return '<ul>' + ''.join('<li>' + tree(v) + '</li>' for v in value) + '</ul>'
            return '<p dir="auto">' + e(value if value is not None else 'Not specified') + '</p>'
        return tree(json.loads(text))
    blocks, rows, code, code_language = [], [], None, None
    def flush():
        if rows:
            blocks.append('<div class="table-scroll"><table>' + ''.join('<tr>' + ''.join('<td>' + inline(c.strip()) + '</td>' for c in row.strip('|').split('|')) + '</tr>' for row in rows) + '</table></div>')
            rows.clear()
    for line in text.splitlines():
        if line.startswith('```'):
            if code is None:
                flush()
                code = []
                code_language = line[3:].strip()
            else:
                if code_language == 'mermaid':
                    blocks.append(flowchart_html('\n'.join(code)))
                else:
                    blocks.append('<pre class="command"><code>' + e('\n'.join(code)) + '</code></pre>')
                code = None
            continue
        if code is not None:
            code.append(line)
            continue
        if line.startswith('|'):
            if not re.fullmatch(r'[| :\-]+', line):
                rows.append(line)
            continue
        flush()
        heading = re.match(r'^(#{1,6}) (.*)', line)
        if heading:
            level = min(len(heading[1]) + 1, 6)
            blocks.append(f'<h{level}>' + inline(heading[2]) + f'</h{level}>')
        elif line.strip():
            blocks.append('<p dir="auto">' + inline(line) + '</p>')
    flush()
    return ''.join(blocks)


def page_name(path):
    """Stable, human-readable routes; source paths remain the canonical IDs."""
    fixed = {
        'registry/skills.json': 'skills.html',
        'registry/agents.json': 'agents.html',
        'documentation/architecture.md': 'architecture.html',
        'documentation/tool-reference.md': 'tools.html',
        'documentation/service-access.md': 'services.html',
        'reports/release-report.md': 'validation.html',
        'reports/benchmark-results.md': 'benchmarks.html',
        'reports/upstream-audit.md': 'audits.html',
        'README.md': 'user-guide.html',
        'workflows/README.md': 'workflow-guide.html',
    }
    if path in fixed:
        return fixed[path]
    for pattern, prefix in (
        (r'\.agents/skills/([^/]+)/SKILL\.md', 'skill-'),
        (r'agents/portable-definitions/([^/]+)\.md', 'agent-'),
        (r'workflows/([^/]+)\.json', 'workflow-'),
    ):
        match = re.fullmatch(pattern, path)
        if match:
            return prefix + match[1] + '.html'
    match = re.fullmatch(r'reports/([^/]+)\.(md|json)', path)
    if match:
        return 'report-' + match[1] + ('-data' if match[2] == 'json' else '') + '.html'
    return 'source-' + re.sub(r'[^a-z0-9]+', '-', path.lower()).strip('-') + '.html'


def render(root=ROOT):
    root = Path(root).resolve()
    src, data = load(root)
    catalog = shell('Skills', skills_catalog(data, src), data['version'], 'skills')
    output = {'agents.html': shell('Agents', agents_catalog(data, src), data['version'], 'agents'), 'skills.html': catalog, 'index.html': shell('Overview', overview(data), data['version'], 'overview'),
              FLOW + '.html': shell('Workflows', workflow(data, src), data['version'], 'workflow')}
    output['workflows.html'] = shell('Research tasks', workflow_catalog(data), data['version'], 'workflow')
    for flow in data['flows']:
        output[flow['id'] + '.html'] = shell(flow['name'], workflow({**data, 'flow': flow}, src), data['version'], 'workflow')
    output.update(showcase(data, src))
    # Every repository-source link gets a readable local HTML companion.
    pending = [name for name in output if name.endswith('.html')]
    route_sources = {'skills.html': 'registry/skills.json', 'agents.html': 'registry/agents.json'}
    while pending:
        name = pending.pop()
        def rewrite(match):
            path = unquote(match[1])
            destination = page_name(path)
            previous = route_sources.setdefault(destination, path)
            if previous != path or destination in {'index.html', FLOW + '.html'}:
                raise ValueError(f'Dashboard route collision: {path} -> {destination}')
            if destination not in output:
                text = src.text(path)
                title = human(Path(path).stem)
                body = '<div class="eyebrow">ARF LIBRARY</div><h1>' + e(title) + '</h1><article class="document">' + document_html(text, path.endswith('.json')) + '</article>'
                output[destination] = shell(title, body, data['version'], 'library')
                pending.append(destination)
            return 'href="' + destination + '"'
        output[name] = re.sub(r'href="\.\./([^"#]+)"', rewrite, output[name])
        output[name] = output[name].replace('Two HTML pages. Library links open existing Markdown or JSON sources.', 'Local HTML library generated from canonical sources.').replace('Source ↗', 'Read →')
    for name in ('dashboard.css', 'catalog.css', 'dashboard.js', 'skills.svg', 'agents.svg',
                 'workflows.svg', 'operations.svg', 'sequence-alignment.svg'):
        output['assets/' + name] = src.text((ASSETS / name).as_posix())
    src.text('tools/build_dashboard.py')
    output = {name: (body.rstrip() + '\n').encode('utf-8') for name, body in output.items()}
    manifest = {'scope': 'Research documentation; no scientific or execution status inferred',
                'framework_version': data['version'], 'sources': dict(sorted(src.hashes.items())),
                'outputs': {name: hashlib.sha256(body).hexdigest() for name, body in sorted(output.items())}}
    output['manifest.json'] = (json.dumps(manifest, ensure_ascii=False, indent=2) + '\n').encode('utf-8')
    return output


def build(root=ROOT, check=False):
    root = Path(root).resolve()
    output = render(root)
    stale = []
    dashboard_dir = root / 'dashboard'
    old_manifest = dashboard_dir / 'manifest.json'
    obsolete = {}
    if old_manifest.is_file():
        if old_manifest.is_symlink():
            raise ValueError('Linked dashboard manifest refused')
        previous = json.loads(old_manifest.read_text(encoding='utf-8'))
        for name, digest in previous.get('outputs', {}).items():
            if name not in output and re.fullmatch(
                r'(?:read-[0-9a-f]{16}|(?:skill|agent|workflow|report|source)-[a-z0-9-]+|architecture|tools|services|validation|benchmarks|audits|user-guide)\.html',
                name,
            ):
                obsolete[name] = digest
    # Preflight every destination before writing anything; never follow redirected outputs.
    for name in (*output, *obsolete):
        path = root / 'dashboard' / name
        path.resolve().relative_to(root)
        for parent in (path, *path.parents):
            if parent == root:
                break
            if parent.is_symlink() or (hasattr(parent, 'is_junction') and parent.is_junction()):
                raise ValueError(f'Linked dashboard destination refused: {parent}')
    # Never delete a manually edited or untracked file.
    for name, digest in obsolete.items():
        path = dashboard_dir / name
        if path.exists():
            if not path.is_file() or hashlib.sha256(path.read_bytes()).hexdigest() != digest:
                raise ValueError(f'Modified obsolete dashboard output refused: {name}')
            if check:
                stale.append(name)
    for name, body in output.items():
        path = root / 'dashboard' / name
        if check:
            if not path.is_file() or path.read_bytes() != body:
                stale.append(name)
        else:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(body)
    if not check:
        for name in obsolete:
            (dashboard_dir / name).unlink(missing_ok=True)
    return stale


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true', help='Compare sources with generated bytes without writing')
    args = parser.parse_args()
    try:
        stale = build(check=args.check)
    except (OSError, ValueError, KeyError, IndexError) as error:
        parser.exit(1, f'Dashboard build failed: {error}\n')
    print(json.dumps({'status': 'STALE' if stale else 'PASS', 'mode': 'check' if args.check else 'build', 'stale': stale}))
    return bool(stale)


if __name__ == '__main__':
    raise SystemExit(main())
