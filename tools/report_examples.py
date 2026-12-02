"""Generate labeled synthetic research runs through the real analysis/report CLIs."""
from __future__ import annotations
import argparse
import json
from pathlib import Path
import subprocess
import sys
from arf import digest

ROOT=Path(__file__).resolve().parents[1]


def generate(destination):
    destination=Path(destination).resolve()
    destination.mkdir(parents=True,exist_ok=False)
    for name in ('inputs','results','reports','provenance'):
        (destination/name).mkdir()
    commands=[]
    def write(path,value):
        path.write_text(json.dumps(value,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
    def execute(args):
        command=[sys.executable,'-B',*map(str,args)]
        process=subprocess.run(command,capture_output=True,text=True,encoding='utf-8',cwd=ROOT)
        commands.append({'command':command,'exit_code':process.returncode,'stdout':process.stdout,'stderr':process.stderr})
        write(destination/'provenance/execution_log.json',commands)
        process.check_returncode()
    variant=json.loads((ROOT/'fixtures/examples/variant-synonymous.json').read_text())
    variant['reference_id']='synthetic-cds-001.1'
    datasets={
        'fasta':{'fasta':'>001 synthetic demonstration\nATGGCNTTT\n>002 synthetic demonstration\nATGGATTTT\n'},
        'variant':variant,
        'reference':{'requested_accession':'synthetic-cds-001.1','retrieved_accession':'synthetic-cds-001.1'},
        'alignment':{'reference_id':'synthetic-cds-001.1','records':{'synthetic-cds-001.1':'ATGGCT-TTT','001':'ATGGCC-TTT','002':'ATGGATATTT'},'ungapped_reference':'ATGGCTTTT'},
        'pcr':json.loads((ROOT/'fixtures/examples/local-pcr.json').read_text()),
        'restriction':{'sequence':'AAGAATTCTTGAATTC','recognition_site':'GAATTC'},
        'summary':{'values':[1.2,1.11,0.8,1.5,1.3],'units':'synthetic response units'},
        'evidence':{'sources':{'synthetic-study-001':{'doi':'10.5555/arf.fixture.001','access_level':'provided_excerpt_only','text':'Growth was reduced in agar plates. Field efficacy was not evaluated.'}},
                    'claims':[{'claim_id':'C001','claim':'The treatment prevents field infection.','source_id':'synthetic-study-001','quotation':'Field efficacy was not evaluated.','locator':'Synthetic excerpt, sentence 2','support_verdict':'unsupported'},
                              {'claim_id':'C002','claim':'An independent study replicated the effect.','source_id':'missing-source','support_verdict':'unverified'}]}}
    for op,data in datasets.items():
        inp=destination/'inputs'/f'{op}.json'; out=destination/'results'/f'{op}.json'
        write(inp,data)
        execute([ROOT/'tools/arf.py','analyze',op,inp,'--output',out])
    (destination/'inputs/original_sequences.fasta').write_text(datasets['fasta']['fasta'],encoding='utf-8')
    narrative={'schema':'arf-report-section/1','title':'Research question, interpretation and next actions',
        'status':'HUMAN_REVIEW_PENDING','kind':'interpretation',
        'provenance':{'source':'explicit synthetic demonstration scenario','execution':'analysis steps are recorded in execution_log.json'},
        'notes':['Question: what sequence changes are present, and what can the supplied literature support?',
                 'The bounded SNV check identifies a synonymous change. This does not establish phenotype. The supplied excerpt does not support field efficacy.'],
        'tables':[{'caption':'Long identifier preservation','rows':[{'sample_id':'BLABLALBA_BLALBALBA_LONG_SCIENTIFIC_SAMPLE_IDENTIFIER_001','status':'synthetic layout check'}]},
                  {'caption':'Next actions','rows':[{'priority':1,'action':'Review original trace data before accepting ambiguous base calls.','evidence_status':'UNAVAILABLE'},
                   {'priority':2,'action':'Obtain the missing study and independently review claim support.','evidence_status':'UNVERIFIED'},
                   {'priority':3,'action':'Review reference suitability and experimental controls.','evidence_status':'HUMAN_REVIEW_PENDING'}]}],
        'limitations':['All data in this run are synthetic fixtures; no real assay or publication was validated.',
                       'AB1 decoding, interactive trace/tree viewers, genome-wide primer searches and inferential model fitting were not executed.']}
    write(destination/'results/interpretation.json',narrative)
    report_sets={'sequence_findings':['fasta','reference','variant','alignment','pcr','restriction'],
                 'literature_evidence':['evidence'],
                 'integrated_research':['interpretation',*datasets],
                 'rtl_example':['interpretation','variant']}
    for name,ops in report_sets.items():
        execute([ROOT/'tools/report.py',*[destination/'results'/f'{op}.json' for op in ops],
                 '--output',destination/'reports'/f'{name}.html','--title',name.replace('_',' ').title(),
                 '--synthetic',*(['--lang','he'] if name=='rtl_example' else [])])
    files={p.relative_to(destination).as_posix():digest(p.read_bytes()) for p in destination.rglob('*') if p.is_file()}
    write(destination/'provenance/manifest.json',{'synthetic':True,'purpose':'End-to-end presentation demonstration; not biological validation','files':files})
    print(json.dumps({'output':str(destination),'analysis_commands':len(datasets),'reports':len(report_sets)}))


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('destination',type=Path,help='new directory; never overwrite an earlier run')
    generate(p.parse_args().destination)
