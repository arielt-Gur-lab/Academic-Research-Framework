"""Scientific input -> executed result -> offline presentation; no biological validation claim."""
from __future__ import annotations
import copy
from html.parser import HTMLParser
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'tools'))
import arf
import report


class Page(HTMLParser):
    def __init__(self,page):
        super().__init__()
        self.in_data=False
        self.data=''
        self.resources=[]
        self.feed(page)
    def handle_starttag(self,tag,attrs):
        attrs=dict(attrs)
        if tag=='script' and attrs.get('id')=='report-data': self.in_data=True
        if tag in {'script','img','link','iframe'}:
            self.resources.append(attrs.get('src',attrs.get('href')))
    def handle_endtag(self,tag):
        if tag=='script': self.in_data=False
    def handle_data(self,data):
        if self.in_data: self.data+=data


class Reporting(unittest.TestCase):
    def variant(self):
        return arf.analyze('variant',arf.load_json((ROOT/'fixtures/examples/variant-synonymous.json').read_bytes()))

    def test_input_to_html_to_json_round_trip(self):
        envelope=self.variant()
        page,doc=report.build_report([envelope],synthetic=True)
        self.assertEqual(json.loads(Page(page).data),doc)
        self.assertEqual(doc['analyses'],[envelope])
        for value in ('001','GCT','GCC','synonymous','SYNTHETIC DEMONSTRATION'):
            self.assertIn(value,page)
        self.assertEqual(envelope['result']['codon_number'],2)

    def test_hash_mismatch_rejected_before_files_created(self):
        e=self.variant(); e['result']['position']=100
        with tempfile.TemporaryDirectory() as tmp:
            p=Path(tmp)/'report.html'
            with self.assertRaises(ValueError): report.write_report([e],p)
            self.assertEqual(list(Path(tmp).iterdir()),[])

    def test_changed_parameters_rejected(self):
        e=self.variant(); e['parameters']['sample_id']='1'
        with self.assertRaises(ValueError): report.build_report([e])

    def test_blocked_analysis_stays_blocked_without_feature_map(self):
        p=self.variant()['parameters']; p['reference_allele']='A'
        e=arf.analyze('variant',p)
        page,_=report.build_report([e])
        self.assertIn('BLOCKED',page)
        self.assertIn('REFERENCE_ALLELE_MISMATCH',page)
        self.assertNotIn('<rect ',page)
        self.assertIn('Not supplied / unresolved',page)

    def test_alignment_gap_mapping_preserved(self):
        e=arf.analyze('alignment',{'records':{'REF.1':'AC-G','001':'ACTG'},'reference_id':'REF.1','ungapped_reference':'ACG'})
        page,doc=report.build_report([e])
        self.assertEqual(doc['analyses'][0]['result']['reference_coordinate_map'],[1,2,None,3])
        self.assertIn('Alignment 3; reference gap / no reference coordinate',page)
        self.assertIn('REF.1',page)

    def test_missing_source_and_quotation_remain_unverified(self):
        e=arf.analyze('evidence',{'claims':[{'claim_id':'C1','claim':'No evidence supplied','source_id':'absent','support_verdict':'unverified'}],'sources':{}})
        page,_=report.build_report([e])
        for value in ('SOURCE_MISSING','INCOMPLETE','unverified','Not supplied / unresolved'): self.assertIn(value,page)

    def test_null_source_from_real_engine_is_missing_not_renderer_failure(self):
        e=arf.analyze('evidence',{'claims':[{'claim_id':'C1','claim':'Missing evidence','source_id':'S1','support_verdict':'unverified'}],'sources':{'S1':None}})
        page,doc=report.build_report([e])
        self.assertIn('SOURCE_MISSING',page)
        self.assertEqual(doc['analyses'][0]['result']['status'],'INCOMPLETE')

    def test_untrusted_coordinates_cannot_inject_markup_despite_matching_hash(self):
        e=arf.analyze('alignment',{'records':{'REF.1':'A','001':'T'},'reference_id':'REF.1'})
        for bad in ('<img src=x onerror="alert(1)">',True,0,2):
            with self.subTest(bad=bad):
                e['result']['reference_coordinate_map']=[bad]
                e['result_sha256']=arf.digest(arf.canonical(e['result']))
                with self.assertRaises(ValueError): report.build_report([e])

    def test_no_external_resources_or_active_input_markup(self):
        e=self.variant()
        e['parameters']['sample_id']='</script><img src="https://example.org/leak" onerror="alert(1)">'
        e=arf.analyze('variant',e['parameters'])
        page,doc=report.build_report([e],title='<script>alert(1)</script>')
        parsed=Page(page)
        self.assertTrue(all(value is None for value in parsed.resources))
        self.assertEqual(json.loads(parsed.data),doc)
        self.assertNotIn('<img ',page)
        self.assertIn("connect-src 'none'",page)

    def test_fasta_never_generates_trace(self):
        e=arf.analyze('fasta',{'fasta':'>001\nACGN\n'})
        page,_=report.build_report([e])
        self.assertIn('unavailable from FASTA',page)
        self.assertNotIn('<svg',page)

    def test_pcr_and_restriction_keep_prediction_limits(self):
        pcr=arf.analyze('pcr',arf.load_json((ROOT/'fixtures/examples/local-pcr.json').read_bytes()))
        restriction=arf.analyze('restriction',{'sequence':'AGAATTCT','recognition_site':'GAATTC'})
        page,doc=report.build_report([pcr,restriction])
        self.assertIn('cleavage not established',page)
        self.assertIn('No mismatches, thermodynamics, genome-wide specificity or experimental validation',page)
        self.assertEqual(doc['analyses'][1]['result']['sites'][0]['start'],2)

    def test_overwrite_refused_for_each_destination(self):
        for name in ('report.html','report.json'):
            with self.subTest(name=name),tempfile.TemporaryDirectory() as tmp:
                p=Path(tmp)/name; p.write_text('untouched')
                with self.assertRaises(FileExistsError): report.write_report([self.variant()],Path(tmp)/'report.html')
                self.assertEqual(p.read_text(),'untouched')

    def test_external_section_keeps_review_and_provenance(self):
        section={'schema':'arf-report-section/1','title':'Review findings','kind':'interpretation','status':'UNVERIFIED',
                 'provenance':{'source':'supplied excerpt','access':'excerpt_only'},
                 'tables':[{'caption':'Findings','rows':[{'claim_id':'001','doi':'10.5555/fixture','priority':'high','evidence':None}]}],
                 'limitations':['Full text unavailable']}
        page,doc=report.build_report([section],lang='he',synthetic=True)
        self.assertIn('dir="rtl"',page)
        self.assertIn('https://doi.org/10.5555/fixture',page)
        self.assertIn('Full text unavailable',page)
        self.assertEqual(doc['analyses'][0],section)

    def test_external_section_requires_evidence_kind_and_provenance(self):
        section={'schema':'arf-report-section/1','title':'review','status':'VALID','kind':'truth','provenance':{}}
        with self.assertRaises(ValueError): report.build_report([section])

    def test_all_existing_deterministic_fixtures_render_without_result_change(self):
        cases=arf.load_json((ROOT/'fixtures/acceptance.json').read_bytes())['cases']
        # Same category routing used by the existing acceptance runner.
        mapping={'doi_lookup':'doi','variant':'variant','frame':'frame','reference':'reference',
                 'sample_ids':'sample-ids','fasta':'fasta','statistics':'statistics','contradictions':'contradictions',
                 'alignment':'alignment','pcr':'pcr','restriction':'restriction','design':'design','blast':'blast'}
        count=0
        for case in cases:
            op=mapping.get(case['category'])
            if case['mode']!='deterministic' or op is None: continue
            with self.subTest(case=case['id']):
                e=arf.analyze(op,case['input']); before=copy.deepcopy(e)
                page,doc=report.build_report([e],synthetic=True)
                self.assertEqual(e,before)
                self.assertEqual(json.loads(Page(page).data)['analyses'],[before])
                count+=1
        self.assertGreaterEqual(count,10)

    def test_cli_analysis_and_report_integration_and_collision(self):
        with tempfile.TemporaryDirectory() as tmp:
            result=Path(tmp)/'result.json'; output=Path(tmp)/'report.html'
            args=[sys.executable,'-B',str(ROOT/'tools/arf.py'),'analyze','variant',str(ROOT/'fixtures/examples/variant-synonymous.json'),'--output',str(result),'--html',str(output),'--synthetic']
            run=subprocess.run(args,capture_output=True,text=True)
            self.assertEqual(run.returncode,0,run.stderr)
            doc=json.loads(output.with_suffix('.json').read_text())
            self.assertEqual(doc['analyses'],[json.loads(result.read_text())])
            run=subprocess.run(args,capture_output=True,text=True)
            self.assertNotEqual(run.returncode,0)

    def test_cli_report_can_combine_and_preserve_synthetic_label(self):
        with tempfile.TemporaryDirectory() as tmp:
            p=Path(tmp)
            report.write_report([self.variant()],p/'one.html',synthetic=True)
            run=subprocess.run([sys.executable,'-B',str(ROOT/'tools/report.py'),str(p/'one.json'),'--output',str(p/'two.html')],capture_output=True,text=True)
            self.assertEqual(run.returncode,0,run.stderr)
            self.assertTrue(json.loads((p/'two.json').read_text())['synthetic'])

    def test_report_assets_and_workflow_contracts_are_packaged(self):
        package=ROOT/'plugins/academic-research-framework'
        for path in ('tools/report.py','tools/report_assets/report.css','tools/report_assets/report.js'):
            self.assertEqual((ROOT/path).read_bytes(),(package/path).read_bytes())
        for path in (ROOT/'workflows').glob('*.json'):
            spec=json.loads(path.read_text())
            self.assertIn(spec['reporting']['integration_stage'],[s['id'] for s in spec['stages']])


if __name__=='__main__': unittest.main()
