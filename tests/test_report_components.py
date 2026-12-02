"""Component contract, source fidelity and backwards compatibility checks."""
import copy
import json
import sys
import unittest
from pathlib import Path
from html.parser import HTMLParser

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'tools'))
from report import build_report
from report_contracts import validate_component
from report_components import REGISTRY
from report_component_examples import examples,component,section

class Payload(HTMLParser):
    def __init__(self,page):
        super().__init__()
        self.active=False
        self.raw=''
        self.feed(page)
    def handle_starttag(self,tag,attrs):
        if tag=='script' and dict(attrs).get('id')=='report-data':
            self.active=True
    def handle_endtag(self,tag):
        if tag=='script': self.active=False
    def handle_data(self,data):
        if self.active: self.raw+=data

class Components(unittest.TestCase):
    def test_eight_scenarios_cover_registry(self):
        seen=set()
        scenarios=list(examples())
        self.assertEqual(len(scenarios),8)
        for name,records in scenarios:
            with self.subTest(name=name):
                original=copy.deepcopy(records)
                page,doc=build_report(records,synthetic=True)
                self.assertEqual(records,original)
                self.assertEqual(json.loads(Payload(page).raw),doc)
                self.assertEqual(doc['analyses'],original)
                self.assertIn('SYNTHETIC DEMONSTRATION DATA',page)
                for record in records:
                    for c in record.get('components',[]):
                        seen.add(c['type'])
                        self.assertIn(c['title'],page)
                        self.assertNotIn('exceed the display budget',page)
        self.assertEqual(seen,set(REGISTRY))
    def test_malformed_values(self):
        plot={'x_label':'X','y_label':'Y','rows':[{'id':'001','x':1,'y':2}]}
        for bad in [True,float('nan'),float('inf'),10**500]:
            d=copy.deepcopy(plot);d['rows'][0]['y']=bad
            with self.assertRaises(ValueError): validate_component(component('scatter','Plot',d))
        for c in [
            component('unknown','Unknown',{}),
            component('matrix','Bad',{'rows':['001'],'columns':['a','a'],'values':[[1,2]],'units':'x'}),
            component('interval','Bad',{**plot,'interval_definition':'CI','rows':[{'id':'001','x':1,'y':2,'low':3,'high':4}]}),
            component('features','Bad',{'length':10,'reference_id':'REF.1','units':'bp','coordinates':'1-based-inclusive','rows':[{'id':'F','label':'F','start':0,'end':2,'strand':'+'}]}),
            component('tree','Bad',{'source':'fixture','nodes':[{'id':'root','parent':None,'label':'r'},{'id':'a','parent':'b','label':'a'},{'id':'b','parent':'a','label':'b'}]}),
            component('trace','Bad',{'sample_id':'001','source':'FASTA','channels':{},'calls':[]}),
            component('table','Bad',{'rows':[{'id':1}]},'group'),
            component('layout','Bad',{'execution':'proposed','nrows':1,'ncols':1,'rows':[{'id':'1','row':1,'column':1,'treatment':'x','control':'sample'},{'id':'2','row':1,'column':1,'treatment':'x','control':'sample'}]})
        ]:
            with self.subTest(kind=c['type']),self.assertRaises(ValueError): validate_component(c)
    def test_missing_and_exact_ids(self):
        c=component('matrix','Missing',{'rows':['001','1'],'columns':['pos'],'values':[[None],[0]],'units':'calls','mode':'missing'},'ids')
        page,doc=build_report([section('Fixture','observations',[c],[])])
        self.assertIn('data-record-id="001"',page)
        self.assertIn('data-record-id="1"',page)
        self.assertIn('null is missing; zero is present',page)
        self.assertEqual(doc['analyses'][0]['components'][0],c)
    def test_markup_is_escaped(self):
        attack='</script><img src="https://example.invalid/leak" onerror="alert(1)">'
        c=component('scatter',attack,{'x_label':attack,'y_label':'Y','rows':[{'id':attack,'x':1,'y':2}]},attack)
        page,doc=build_report([section('Fixture','observations',[c],[])])
        self.assertNotIn('<img ',page)
        self.assertEqual(json.loads(Payload(page).raw),doc)
        self.assertIn("connect-src 'none'",page)
    def test_display_budget_preserves_all_data(self):
        c=component('scatter','Large',{'x_label':'X','y_label':'Y','rows':[{'id':str(i),'x':i,'y':i} for i in range(2001)]})
        page,doc=build_report([section('Fixture','observations',[c],[])])
        self.assertIn('Complete data retained',page)
        self.assertEqual(len(doc['analyses'][0]['components'][0]['data']['rows']),2001)
        self.assertNotIn('<svg',page)
    def test_large_finite_coordinates(self):
        c=component('scatter','Extreme',{'x_label':'X','y_label':'Y','rows':[{'id':'001','x':-1e308,'y':1e308},{'id':'002','x':1e308,'y':-1e308}]})
        page,_=build_report([section('Fixture','observations',[c],[])])
        self.assertNotIn('cx="nan"',page)
        self.assertNotIn('cy="inf"',page)
    def test_packaged_modules_match(self):
        for path in ('tools/report_components.py','tools/report_contracts.py'):
            self.assertEqual((ROOT/path).read_bytes(),(ROOT/'plugins/academic-research-framework'/path).read_bytes())

    def test_all_roles_and_workflows_adopt_component_profiles(self):
        roles=json.loads((ROOT/'registry/agents.json').read_text())['agents']
        self.assertEqual(len(roles),13)
        for role in roles:
            self.assertIn('interactive-scientific-reporting',role['skills'],role['name'])
        flows=list((ROOT/'workflows').glob('*.json'))
        self.assertEqual(len(flows),8)
        for path in flows:
            flow=json.loads(path.read_text())
            profile=flow['reporting']['component_profile']
            self.assertTrue(set(profile['families'])<=set(REGISTRY),path.name)
            for field in ('inputs','conditional','native','selection','artifacts','verification'):
                self.assertTrue(profile[field],(path.name,field))
            self.assertTrue(flow['reporting']['preserve_existing_artifact_contracts'])
