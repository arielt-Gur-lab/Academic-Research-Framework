"""Regressions for the human-facing catalog and its canonical relationships."""
import hashlib
import json
from html.parser import HTMLParser
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'tools'))
import build_dashboard as dashboard


class Page(HTMLParser):
    def __init__(self, body):
        super().__init__()
        self.ids = set()
        self.links = []
        self.skills = {}
        self.feed(body)

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if 'id' in attrs:
            if attrs['id'] in self.ids:
                raise AssertionError('Duplicate page anchor: ' + attrs['id'])
            self.ids.add(attrs['id'])
        for attr in ('href', 'src'):
            if attr in attrs:
                self.links.append(attrs[attr])
        if 'data-skill' in attrs:
            self.skills[attrs['id'].removeprefix('skill-')] = attrs


class DashboardContract(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.output = dashboard.render()
        cls.pages = {name: Page(body.decode()) for name, body in cls.output.items() if name.endswith('.html')}

    def test_all_links_and_fragments_resolve_inside_generated_bundle(self):
        for name, page in self.pages.items():
            for link in page.links:
                target = urlsplit(link)
                self.assertFalse(target.scheme, (name, link))
                filename = unquote(target.path) or name
                self.assertIn(filename, self.output, (name, link))
                if target.fragment:
                    self.assertIn(unquote(target.fragment), self.pages[filename].ids, (name, link))

    def test_catalog_coverage_and_reverse_agent_assignments(self):
        skills = json.loads((ROOT / 'registry/skills.json').read_text())['skills']
        agents = json.loads((ROOT / 'registry/agents.json').read_text())['agents']
        got = self.pages['skills.html'].skills
        self.assertEqual(set(got), {s['name'] for s in skills})
        for skill in skills:
            row = got[skill['name']]
            self.assertEqual(row['data-priority'], skill['priority'])
            self.assertEqual(set(row['data-agents'].split()), {a['name'] for a in agents if skill['name'] in a['skills']})
            self.assertEqual(row['data-operation'], 'implemented' if skill['operation'] else 'procedural')

    def test_changed_registry_description_is_escaped_and_regenerated(self):
        original = dashboard.Sources.json
        def changed(source, path):
            data = original(source, path)
            if path == 'registry/skills.json':
                data['skills'][0]['description'] = 'Revised <script>alert(1)</script> & evidence'
            return data
        with patch.object(dashboard.Sources, 'json', changed):
            new = dashboard.render()['skills.html'].decode()
        self.assertIn('Revised &lt;script&gt;alert(1)&lt;/script&gt; &amp; evidence', new)
        self.assertNotIn('<script>alert(1)</script>', new)
        self.assertNotEqual(new.encode(), self.output['skills.html'])

    def test_every_workflow_has_a_complete_explorer(self):
        index = self.pages['workflows.html']
        for path in (ROOT / 'workflows').glob('*.json'):
            flow = json.loads(path.read_text())
            name = flow['id'] + '.html'
            self.assertIn(name, index.links)
            page = self.pages[name]
            for stage in flow['stages']:
                self.assertIn('stage-' + stage['id'], page.ids)
                for skill in stage['skills']:
                    self.assertIn('skill-' + skill, page.ids)
            self.assertIn('workflows.html', page.links)

    def test_crlf_source_normalization(self):
        import tempfile
        with tempfile.TemporaryDirectory() as directory:
            Path(directory, 'input.md').write_bytes(b'## Method\r\nDo the check.\r\n')
            source = dashboard.Sources(directory)
            self.assertEqual(dashboard.section(source.text('input.md'), 'Method'), 'Do the check.')

    def test_showcase_contains_executed_results_and_downloads(self):
        import hashlib
        from arf import analyze
        for op in ('fasta', 'variant', 'pcr'):
            name = 'demo-' + op
            raw = self.output[name + '-input.json']
            inputs = json.loads(raw)
            document = json.loads(self.output[name + '.json'])
            self.assertTrue(document['synthetic'])
            self.assertEqual(document['analyses'], [analyze(op, inputs)])
            self.assertEqual(document['sources'][0]['sha256'], hashlib.sha256(raw).hexdigest())
            self.assertIn('SYNTHETIC DEMONSTRATION DATA', self.output[name + '.html'].decode())
            self.assertIn('showcase.html', self.pages[name + '.html'].links)

    def test_showcase_spans_research_domains_and_labels_authored_work(self):
        from arf import analyze
        for domain in ('literature','design','writing','planning','bioinformatics'):
            name = 'demo-' + domain
            self.assertIn(name + '.html', self.pages['showcase.html'].links)
            document = json.loads(self.output[name + '.json'])
            self.assertTrue(document['synthetic'])
            if domain != 'bioinformatics':
                self.assertEqual(document['analyses'][0]['status'], 'ILLUSTRATIVE_REVIEW')
                self.assertIn('not an independent agent run', document['analyses'][0]['provenance']['execution'])
        inputs = json.loads(self.output['demo-bioinformatics-input.json'])
        analyses = json.loads(self.output['demo-bioinformatics.json'])['analyses']
        self.assertEqual(analyses[:3], [analyze(op, value) for op,value in inputs.items()])
        self.assertEqual(inputs['variant']['sample_id'], '001')
        self.assertEqual(analyses[2]['result']['consequence'], 'synonymous')

    def test_mermaid_is_rendered_offline_with_accessible_edges(self):
        import hashlib
        name = 'architecture.html'
        body = self.output[name].decode()
        self.assertIn('<svg', body)
        self.assertIn('Read diagram as text', body)
        self.assertNotIn('flowchart TD', body)
        self.assertIn('Human scientific review', body)
        escaped = dashboard.flowchart_html('flowchart TD\nA[<script>] --> B[Done]')
        self.assertNotIn('<script>', escaped)
        for invalid in ('flowchart LR\nA[a] --> B[b]', 'flowchart TD\nA[a] --> B[b]\nB --> A'):
            with self.assertRaises(ValueError):
                dashboard.flowchart_html(invalid)

    def test_standalone_identifier_example_is_computed(self):
        from arf import analyze
        inputs = json.loads(self.output['demo-identifiers-input.json'])
        doc = json.loads(self.output['demo-identifiers.json'])
        self.assertTrue(doc['synthetic'])
        self.assertEqual(doc['analyses'][0], analyze('sample-ids', inputs))
        result = doc['analyses'][0]['result']
        self.assertEqual(result['status'], 'INVALID')
        self.assertEqual(set(result['findings']), {'MISSING_SAMPLE_ID',
                         'DUPLICATE_SAMPLE_ID', 'IDENTIFIER_WHITESPACE'})
        self.assertEqual(result['sample_ids'][:2], ['001', '01'])
        self.assertIn('demo-identifiers.html', self.pages['showcase.html'].links)

    def test_skill_first_navigation_and_permanent_inventory(self):
        overview = self.output['index.html'].decode()
        self.assertIn('href="skills.html">Browse the skill library', overview)
        self.assertIn('id="framework-inventory"', overview)
        self.assertNotIn('<summary>Framework inventory</summary>', overview)
        self.assertIn('No agent or workflow is required.', overview)
        for skill in ('claim-evidence-mapping', 'experimental-design-review',
                      'research-code-review', 'nucleotide-variant-analysis'):
            self.assertIn('skills.html#skill-' + skill, self.pages['index.html'].links)
        catalog = self.output['skills.html'].decode()
        self.assertIn('Read full skill instructions', catalog)
        self.assertIn('Keyword search covers skill names, descriptions, inputs and outputs', catalog)
        self.assertIn('Try the task yourself', self.output['showcase.html'].decode())

    def test_overview_assets_are_local_and_generated_from_canonical_sources(self):
        for name in ('skills', 'agents', 'workflows', 'operations', 'sequence-alignment'):
            filename = 'assets/' + name + '.svg'
            self.assertIn(filename, self.pages['index.html'].links)
            self.assertEqual(self.output[filename], (ROOT / 'tools/dashboard_assets' / (name + '.svg')).read_bytes())
        self.assertEqual(self.output['index.html'].count(b'class="arf-stat-icon"'), 4)
        self.assertEqual(self.output['index.html'].count(b'class="arf-sequence-art"'), 1)

    def test_readable_routes_and_no_legacy_aliases(self):
        self.assertIn('architecture.html', self.output)
        self.assertIn('tools.html', self.output)
        self.assertIn('user-guide.html', self.output)
        self.assertFalse(any(name.startswith('read-') for name in self.output))
        self.assertEqual(dashboard.page_name('.agents/skills/doi-validation/SKILL.md'), 'skill-doi-validation.html')
        self.assertEqual(dashboard.page_name('agents/portable-definitions/evidence-validator.md'), 'agent-evidence-validator.html')

    def test_obsolete_managed_page_cleanup(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            folder = root / 'dashboard'
            folder.mkdir()
            old_name = 'read-0123456789abcdef.html'
            old = folder / old_name
            old.write_bytes(b'old generated page')
            (folder / 'personal.html').write_text('keep')
            manifest = folder / 'manifest.json'
            manifest.write_text(json.dumps({'outputs': {old_name: hashlib.sha256(old.read_bytes()).hexdigest()}}))
            outputs = {'index.html': b'new', 'manifest.json': b'{"outputs": {}}'}
            with patch.object(dashboard, 'render', return_value=outputs):
                self.assertIn(old_name, dashboard.build(root, check=True))
                old.write_bytes(b'manually modified')
                with self.assertRaisesRegex(ValueError, 'Modified obsolete'):
                    dashboard.build(root)
                self.assertFalse((folder / 'index.html').exists())
                old.write_bytes(b'old generated page')
                self.assertEqual(dashboard.build(root), [])
            self.assertFalse(old.exists())
            self.assertTrue((folder / 'personal.html').exists())

    def test_generation_is_byte_reproducible(self):
        self.assertEqual(self.output, dashboard.render())

    def test_agent_coverage_and_assigned_skills_have_direct_links(self):
        agents = json.loads((ROOT / 'registry/agents.json').read_text())['agents']
        page = self.pages['agents.html']
        self.assertEqual({x for x in page.ids if x.startswith('agent-') and x != 'agent-list'}, {'agent-' + a['name'] for a in agents})
        for agent in agents:
            for skill in agent['skills']:
                self.assertIn('skills.html#skill-' + skill, page.links)
            self.assertIn('agents.html#agent-' + agent['name'], self.pages['skills.html'].links)


if __name__ == '__main__':
    unittest.main()
