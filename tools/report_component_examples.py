"""Eight synthetic reporting fixtures; never evidence about real research."""
from pathlib import Path
import argparse
from report import write_report
from arf import analyze, load_json

ROOT=Path(__file__).resolve().parents[1]

def component(kind,title,data,group=None):
    c={'type':kind,'title':title,'data':data}
    if group is not None:
        c['selection_group']=group
    return c

def section(title,kind,components,limitations):
    return {'schema':'arf-report-section/1','title':title,'status':'SYNTHETIC / NOT VALIDATED',
            'kind':kind,'provenance':{'source':'Authored synthetic engineering fixture; not a real study'},
            'components':components,'limitations':limitations}

def examples():
    c=component
    variant=analyze('variant',load_json((ROOT/'fixtures/examples/variant-synonymous.json').read_bytes()))
    yield 'fungicide-variants',[variant,section('Isolate comparison','observations',[
        c('table','Isolate calls',{'rows':[{'id':'001','reference':'REF.1','allele':'A','year':2025},{'id':'002','reference':'REF.1','allele':None,'year':2026}]},'isolates'),
        c('matrix','Variant indicators',{'rows':['001','002'],'columns':['Position 1','Position 2'],'values':[[0,1],[None,0]],'units':'binary call'},'isolates'),
        c('matrix','Coverage gaps',{'rows':['001','002'],'columns':['Position 1','Position 2'],'values':[[0,1],[None,0]],'units':'binary call','mode':'missing'},'isolates'),
        c('tree','Synthetic supplied topology',{'source':'Authored topology fixture; not inferred','nodes':[{'id':'root','parent':None,'label':'Root'},{'id':'001','parent':'root','label':'001','length':0.1},{'id':'002','parent':'root','label':'002','length':0.2}]},'isolates')
    ],['No phenotypic resistance or phylogeny inferred.'])]
    yield 'sanger-review',[section('Synthetic signal fixture','observations',[
        c('trace','Decoded-channel format demonstration',{'sample_id':'001','source':'Authored synthetic channel fixture, not an AB1 record','channels':{'A':[0,2,8,2,0,1,4,1,0],'C':[0,1,2,1,0,3,8,3,0],'G':[0,0,1,0,0,0,1,0,0],'T':[0,0,0,1,0,0,0,1,0]},'calls':[{'position':2,'original':'A','proposed':None,'quality':32},{'position':6,'original':'N','proposed':'C','quality':19}]})
    ],['Synthetic signal; no AB1 decoding or call confidence established.'])]
    pcr=analyze('pcr',load_json((ROOT/'fixtures/examples/local-pcr.json').read_bytes()))
    yield 'primer-assay',[pcr,section('Synthetic primer map','predictions',[
        c('features','Supplied candidate features',{'length':120,'reference_id':'SYNTHETIC.1','coordinates':'1-based-inclusive','units':'bp','rows':[{'id':'F','label':'Forward candidate','start':10,'end':29,'strand':'+'},{'id':'R','label':'Reverse candidate','start':90,'end':109,'strand':'-'}]})
    ],['Not experimentally verified; local matching is not genome-wide specificity.'])]
    yield 'literature-review',[section('Conflicting evidence fixture','interpretation',[
        c('table','Claim-to-source comparison',{'rows':[{'id':'C01','source':'Synthetic study A','status':'supporting','effect':'positive','access':'fixture only'},{'id':'C01','source':'Synthetic study B','status':'conflicting','effect':'negative','access':'fixture only'}]})
    ],['No real publications, DOI or quotations represented.'])]
    yield 'experimental-design',[section('Proposed allocation','predictions',[
        c('layout','PCR plate proposal',{'execution':'proposed','nrows':2,'ncols':4,'rows':[{'id':'001','row':1,'column':1,'treatment':'A','control':'sample'},{'id':'002','row':1,'column':2,'treatment':'B','control':'sample'},{'id':'NTC','row':2,'column':1,'treatment':'none','control':'negative'}]})
    ],['Unexecuted design; positions not supplied are not assumed empty.'])]
    yield 'statistics',[section('Replicates and supplied model output','observations',[
        c('scatter','Replicate observations',{'x_label':'Dose (mg/L)','y_label':'Response (AU)','rows':[{'id':'001','x':0,'y':1.1},{'id':'002','x':1,'y':2.1},{'id':'003','x':2,'y':None}]},'replicates'),
        c('line','Supplied trajectory',{'x_label':'Time (h)','y_label':'Response (AU)','rows':[{'id':'001','x':0,'y':1.1},{'id':'002','x':1,'y':2.1},{'id':'003','x':2,'y':None},{'id':'004','x':3,'y':2.8}]},'replicates'),
        c('interval','Supplied effects and bounds',{'x_label':'Group index (unitless)','y_label':'Effect (AU)','interval_definition':'Authored synthetic bounds, not calculated confidence intervals','rows':[{'id':'001','x':1,'y':1.2,'low':0.4,'high':2.0},{'id':'002','x':2,'y':0.8,'low':-0.3,'high':1.9}]},'replicates')
    ],['Model values and bounds are synthetic; no statistical inference.'])]
    yield 'research-progress',[section('Milestone plan','interpretation',[
        c('timeline','Supplied milestone dates',{'units':'days from project start','rows':[{'id':'T1','label':'DNA extraction','start':0,'end':4,'status':'planned'},{'id':'T2','label':'PCR','start':4,'end':8,'status':'blocked'}]})
    ],['No inferred completion percentage.'])]
    yield 'biotechnology-feasibility',[section('Cost scenarios','predictions',[
        c('table','Scenario assumptions',{'rows':[{'id':'A','cost':12.0,'currency':'USD','status':'estimate'},{'id':'B','cost':None,'currency':'USD','status':'quotation unavailable'}]},'options'),
        c('matrix','Estimated costs',{'rows':['A','B'],'columns':['Consumables','Assembly'],'values':[[12,5],[None,7]],'units':'USD; synthetic estimates'},'options')
    ],['No measured production costs or validated product performance.'])]

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output-dir',type=Path,required=True)
    args=parser.parse_args()
    args.output_dir.mkdir(parents=True,exist_ok=False)
    for name,sections in examples():
        write_report(sections,args.output_dir/(name+'.html'),title=name.replace('-',' ').title(),synthetic=True)

if __name__=='__main__':
    main()
