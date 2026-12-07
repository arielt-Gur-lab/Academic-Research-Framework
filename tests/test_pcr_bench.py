"""Synthetic PCR planning regressions; no assay-validity claims."""
import copy
from decimal import Decimal
import importlib.util
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT/'tools'))
from arf import analyze
from pcr_bench import prepare, validate_mapping


def fixture(name='single'):
    return json.loads((ROOT/f'fixtures/examples/pcr-bench-{name}.json').read_text())


class PCRBench(unittest.TestCase):
    def test_counts_replicates_controls_and_preserved_ids(self):
        p=fixture(); original=copy.deepcopy(p); r=prepare(p)
        self.assertEqual(p, original)
        self.assertEqual(r['counts'], {'sample':6,'positive':1,'ntc':1})
        self.assertEqual(r['reaction_count'], 8)
        self.assertEqual(r['sample_key'][0], {'tube':1,'sample':'001'})
        self.assertEqual([x['sample'] for x in r['sample_key']].count(None), 2)
        self.assertEqual(r['sample_key'][-2]['sample'], 'Positive: POS-REF')
        self.assertEqual(r['strips'][0]['positions'], list(range(1,9)))

    def test_multiple_programs_and_mix_arithmetic(self):
        r=prepare(fixture('multiple'))
        self.assertEqual(r['reaction_count'],12)
        self.assertEqual([s['positions'] for s in r['strips']], [list(range(1,7))+['-','-'],list(range(7,13))+['-','-']])
        self.assertEqual(len(r['mixes']),1)
        m=r['mixes'][0]
        self.assertEqual(m['reaction_equivalents'],'13.2')
        self.assertEqual(m['total_mix_ul'],'250.8')
        self.assertEqual(Decimal(m['mix_ul'])+Decimal(m['template_ul']),Decimal(m['reaction_ul']))
        self.assertEqual([c['total_ul'] for c in m['components']], ['132','6.6','6.6','105.6'])
        self.assertEqual([(r['first'],r['last']) for r in r['gel_rows']],[(1,12)])

    def test_stock_changes_prevent_sharing(self):
        p=fixture('multiple'); p['recipes']['R2']=copy.deepcopy(p['recipes']['R1'])
        p['groups'][1]['recipe']='R2'; p['recipes']['R2']['components'][1]['stock_value']='20'
        self.assertEqual(len(prepare(p)['mixes']),2)
        p['recipes']['R2']['components'][1]['stock_value']='10.0'
        p['recipes']['R2']['components'].reverse()
        self.assertEqual(len(prepare(p)['mixes']),1)
        p['share_mixes']=False
        self.assertEqual(len(prepare(p)['mixes']),2)

    def test_ntc_override_and_per_pair_program(self):
        p=fixture('multiple'); p['ntc_overrides']=[dict(primer_pair='PAIR-1',program='B',count=0)]
        self.assertEqual(prepare(p)['counts']['ntc'],1)
        p['recipes']['R2']=copy.deepcopy(p['recipes']['R1']); p['recipes']['R2']['primer_pair']='PAIR-2'
        p['groups'][1]['recipe']='R2'; p.pop('ntc_overrides')
        self.assertEqual(prepare(p)['counts']['ntc'],2)
        p['groups'][1]['program']='A'
        self.assertEqual(prepare(p)['counts']['ntc'],2)

    def test_gel_markers_reserve_real_capacity(self):
        p=fixture(); p['gel']={'row_capacities':[5,5],'marker_lanes':[[1],[5]],'marker_label':'User ladder'}
        r=prepare(p)
        self.assertEqual(r['gel_rows'][0]['lanes'],['M',1,2,3,4])
        self.assertEqual(r['gel_rows'][1]['lanes'],[5,6,7,8,'M'])
        p['gel']['row_capacities']=[5,4]; p['gel']['marker_lanes']=[[1],[4]]
        with self.assertRaisesRegex(ValueError,'capacity'): prepare(p)

    def test_strip_preferences_and_mapping_corruption(self):
        p=fixture('multiple'); p['strip_size']=4
        r=prepare(p)
        self.assertEqual(len(r['strips']),4)
        p['mix_programs']=True
        self.assertEqual(len(prepare(p)['strips']),3)
        for path in ('sample_key','strips','mixes','gel_rows'):
            changed=copy.deepcopy(r)
            if path=='sample_key': changed[path][0]['tube']=2
            if path=='strips': changed[path][0]['positions'][0]=2
            if path=='mixes': changed[path][0]['tubes'][0]=2
            if path=='gel_rows': changed[path][0]['lanes'][0]=2
            with self.subTest(path=path), self.assertRaises(ValueError): validate_mapping(changed)

    def test_invalid_or_missing_scientific_parameters_fail(self):
        cases=[lambda p:p.pop('excess_percent'),
               lambda p:p['recipes']['R1'].pop('template_ul'),
               lambda p:p['recipes']['R1']['components'][0].pop('stock_value'),
               lambda p:p['recipes']['R1'].__setitem__('reaction_ul','21'),
               lambda p:p['recipes']['R1']['components'][0].__setitem__('volume_ul','-1'),
               lambda p:p['programs']['A'].__setitem__('total_cycles',31),
               lambda p:p['programs']['A']['blocks'][1]['steps'][0].pop('seconds'),
               lambda p:p['groups'][0].__setitem__('replicates',True),
               lambda p:p['groups'][0].__setitem__('samples',[1]),
               lambda p:p['groups'].append(copy.deepcopy(p['groups'][0])),
               lambda p:p['gel'].__setitem__('row_capacities',[7]),
               lambda p:p.__setitem__('excess_percent','NaN'),
               lambda p:p.__setitem__('exces_percent',10),
               lambda p:p.__setitem__('results','false')]
        for mutate in cases:
            p=fixture(); mutate(p)
            with self.subTest(mutation=cases.index(mutate)), self.assertRaises(ValueError): prepare(p)

    def test_conflicting_combo_recipe_is_rejected(self):
        p=fixture(); p['recipes']['R2']=copy.deepcopy(p['recipes']['R1'])
        p['recipes']['R2']['components'][0]['stock_value']=3
        p['groups'][1]['recipe']='R2'
        with self.assertRaisesRegex(ValueError,'conflicting'): prepare(p)

    def test_cli_provenance_and_no_overwrite(self):
        with tempfile.TemporaryDirectory() as td:
            dest=Path(td)/'plan.json'
            command=[sys.executable,'-B',str(ROOT/'tools/arf.py'),'analyze','pcr-bench',str(ROOT/'fixtures/examples/pcr-bench-single.json'),'--output',str(dest)]
            self.assertEqual(subprocess.run(command,capture_output=True).returncode,0)
            result=json.loads(dest.read_text())
            self.assertEqual(result['result']['reaction_count'],8)
            self.assertEqual(len(result['raw_input_sha256']),64)
            self.assertEqual(subprocess.run(command,capture_output=True).returncode,2)

    @unittest.skipUnless(importlib.util.find_spec('reportlab'), 'optional ReportLab not installed')
    def test_pdf_render_and_stale_plan_rejection(self):
        from pcr_bench_pdf import render
        e=analyze('pcr-bench',fixture())
        self.assertTrue(render(e).startswith(b'%PDF-'))
        e['result']['sample_key'][0]['sample']='WRONG'
        with self.assertRaises(ValueError): render(e)

    @unittest.skipUnless(importlib.util.find_spec('reportlab') and importlib.util.find_spec('pypdf'), 'optional PDF inspection packages unavailable')
    def test_small_plans_one_a4_page_and_large_plan_paginates(self):
        from io import BytesIO
        from pypdf import PdfReader
        from pcr_bench_pdf import render
        for name in ('single','multiple'):
            with self.subTest(name=name):
                reader=PdfReader(BytesIO(render(analyze('pcr-bench',fixture(name)))))
                self.assertEqual(len(reader.pages),1)
                self.assertAlmostEqual(float(reader.pages[0].mediabox.width),595.276,places=2)
                self.assertAlmostEqual(float(reader.pages[0].mediabox.height),841.89,places=2)
                body=reader.pages[0].extract_text()
                self.assertIn('Gel loading',body)
                self.assertIn('001',body)
                self.assertNotIn('Results',body)
                self.assertNotIn('Marker ',body)
        p=fixture(); p['groups'][0]['samples']=[f'S{i:03}' for i in range(20)]; p['gel']['row_capacities']=[15,15,15]
        reader=PdfReader(BytesIO(render(analyze('pcr-bench',p))))
        self.assertGreater(len(reader.pages),1)
        self.assertIn('Gel loading','\n'.join(page.extract_text() for page in reader.pages))


    @unittest.skipUnless(importlib.util.find_spec('reportlab') and importlib.util.find_spec('pypdf'), 'optional PDF inspection packages unavailable')
    def test_canonical_design_section_order_and_reference_case(self):
        from io import BytesIO
        from pypdf import PdfReader
        from pcr_bench_pdf import render
        p=fixture()
        p['experiment']='Synthetic reference-layout case'
        p['groups']=[dict(recipe='R1',program='A',samples=[None]*11,replicates=1)]
        reader=PdfReader(BytesIO(render(analyze('pcr-bench',p))))
        self.assertEqual(len(reader.pages),1)
        body=reader.pages[0].extract_text()
        sections=['01  Experiment','02  Master mix','03  Thermal program','04  PCR strip map',
                  '05  Sample key','06  Gel loading']
        # Normalize whitespace; some PDF extractors combine adjacent runs.
        body=' '.join(body.split())
        indexes=[body.index(' '.join(label.split())) for label in sections]
        self.assertEqual(indexes,sorted(indexes))
        for label in ('PCR BENCH SHEET','Operator:','13.2','Added','Total premix',
                      'NTC','Gel / image ID:','No marker.','Notes:'):
            self.assertIn(label,body)
        self.assertNotIn('07 Results',body)
        # Verify the full-width sections and side-by-side bottom panels geometrically.
        positions={}
        def visitor(txt,cm,tm,font,size):
            for label in sections:
                if ' '.join(label.split()) in ' '.join(txt.split()):
                    positions[label]=(tm[4]*cm[0]+tm[5]*cm[2]+cm[4],
                                      tm[4]*cm[1]+tm[5]*cm[3]+cm[5])
        reader.pages[0].extract_text(visitor_text=visitor)
        self.assertEqual(set(positions),set(sections))
        xs=[positions[label][0] for label in sections[:4]]
        self.assertLess(max(xs)-min(xs),2)
        self.assertGreater(positions[sections[5]][0]-positions[sections[4]][0],200)
        self.assertAlmostEqual(positions[sections[4]][1],positions[sections[5]][1],delta=2)

    @unittest.skipUnless(importlib.util.find_spec('reportlab'), 'optional ReportLab not installed')
    def test_language_configuration_requires_complete_labels(self):
        from pcr_bench_pdf import LABELS, render
        p=fixture(); p['language']='fr'
        with self.assertRaisesRegex(ValueError,'translations'): render(analyze('pcr-bench',p))
        p['labels']={**LABELS,'title':'Fiche PCR','key':'Echantillons'}
        self.assertTrue(render(analyze('pcr-bench',p)).startswith(b'%PDF-'))


if __name__=='__main__':
    unittest.main()
