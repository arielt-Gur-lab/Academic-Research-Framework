"""Offline scientific presentation. Consumes results; never runs scientific inference."""
from __future__ import annotations

import argparse
import html
import json
import re
from pathlib import Path
from urllib.parse import quote

from arf import canonical, digest, load_json
from report_contracts import validate_component
from report_components import render_component

ASSETS = Path(__file__).with_name("report_assets")
SCHEMA = "arf-scientific-report/1"


def esc(value):
    return html.escape(str(value), quote=True)


def display(value):
    if value is None:
        return '<span class="missing">Not supplied / unresolved</span>'
    if isinstance(value, (dict, list)):
        value = json.dumps(value, ensure_ascii=False, allow_nan=False)
    # Permit wrapping only between whitespace-delimited tokens, never inside scientific IDs.
    return ''.join(esc(token) if token.isspace() else f'<span class="word">{esc(token)}</span>'
                   for token in re.split(r'(\s+)',str(value)) if token)


def table(rows, caption, columns=None):
    if not rows:
        return f'<p class="empty">{esc(caption)}: no records supplied or returned. See analysis status.</p>'
    columns = columns or list(dict.fromkeys(k for row in rows for k in row))
    headings = ''.join(f'<th scope="col"><button type="button" data-sort="{i}">{esc(k.replace("_", " "))}<span aria-hidden="true"> ↕</span></button></th>' for i, k in enumerate(columns))
    def cell(key, value):
        if key == 'doi' and isinstance(value,str) and value.startswith('10.') and '/' in value:
            return f'<a href="https://doi.org/{quote(value,safe="/")}" target="_blank" rel="noopener noreferrer">{esc(value)}</a>'
        return display(value)
    def row_markup(row):
        rid = row.get('id')
        identity = f' data-record-id="{esc(rid)}"' if isinstance(rid, str) else ''
        return f'<tr{identity}>' + ''.join(f'<td>{cell(k,row.get(k))}</td>' for k in columns) + '</tr>'
    body = ''.join(row_markup(row) for row in rows)
    export = esc(json.dumps({'columns':columns,'rows':[[row.get(k) for k in columns] for row in rows]},ensure_ascii=False,allow_nan=False))
    return (f'<div class="table-block" data-export="{export}"><label class="filter">Filter {esc(caption)} '
            '<input type="search" placeholder="Search all columns" /></label>'
            '<span class="row-count" aria-live="polite"></span><button class="csv-export" type="button" data-csv-export>Download all rows CSV</button><div class="column-filters"></div><div class="scroll">'
            f'<table><caption>{esc(caption)}</caption><thead><tr>{headings}</tr></thead><tbody>{body}</tbody></table></div></div>')


def details(value, title):
    return f'<details><summary>{esc(title)}</summary><pre dir="ltr">{esc(json.dumps(value, indent=2, ensure_ascii=False, allow_nan=False))}</pre></details>'


def field_table(value, caption):
    return table([{"field": key, "value": val} for key, val in value.items()], caption)


def feature_map(length, features, caption):
    """Positions are passed through from analysis, not recomputed from motifs."""
    if type(length) is not int or length < 1 or not features:
        return ''
    if len(features) > 100:
        return '<p>Map omitted: more than 100 features. Complete coordinates remain in the table and JSON.</p>'
    height = 65 + 29 * len(features)
    parts = [f'<figure><svg viewBox="0 0 900 {height}" role="img" aria-label="{esc(caption)}">',
             '<line x1="170" x2="870" y1="28" y2="28" class="axis"/>',
             '<text x="170" y="18">1</text>', f'<text x="870" y="18" text-anchor="end">{length}</text>']
    for i, item in enumerate(features):
        start, end = item['start'], item['end']
        if type(start) is not int or type(end) is not int or not 1 <= start <= end <= length:
            raise ValueError("feature coordinates outside supplied sequence")
        left, right = 170 + (start-1)/length*700, 170 + end/length*700
        y = 50 + i*29
        label = item.get('label', str(i+1))
        parts += [f'<text x="4" y="{y+5}">{esc(label)}</text>',
                  f'<rect x="{left:.3f}" y="{y-7}" width="{max(2,right-left):.3f}" height="13" class="feature"><title>{esc(label)}: {start}–{end}; {esc(item.get("strand", ""))}</title></rect>',
                  f'<text x="{min(left,790):.3f}" y="{y+19}" class="small">{start}–{end} {esc(item.get("strand", ""))}</text>']
    return ''.join(parts) + f'</svg><figcaption>{esc(caption)} · 1-based inclusive coordinates</figcaption></figure>'


def alignment_view(parameters, result):
    records, mapping = parameters.get('records', {}), result.get('reference_coordinate_map')
    if result.get('status') != 'VALID' or not mapping:
        return '<p class="notice">Alignment visualization unavailable: validation did not establish a coordinate map.</p>'
    if any(len(sequence)!=len(mapping) for sequence in records.values()):
        raise ValueError('alignment display and coordinate map lengths differ')
    if not isinstance(mapping,list) or any(p is not None and (type(p) is not int or p < 1) for p in mapping):
        raise ValueError('reference coordinates must be positive integers or null')
    mapped = [p for p in mapping if p is not None]
    if mapped != list(range(1,len(mapped)+1)):
        raise ValueError('reference coordinates must be consecutive in the supplied alignment')
    if len(mapping)*len(records) > 100_000:
        return '<p>Alignment visualization omitted above 100,000 cells; full records and coordinate map are retained in JSON.</p>'
    reference = records[parameters['reference_id']]
    rows = []
    for sid, sequence in records.items():
        cells = ''.join(f'<span class="base base-{base.upper() if base.upper() in "ACGT" else "other"}{" variable" if base.upper()!=reference[i].upper() else ""}" title="Alignment {i+1}; reference {mapping[i] if mapping[i] is not None else "gap / no reference coordinate"}">{esc(base)}</span>' for i,base in enumerate(sequence))
        rows.append(f'<div><strong>{esc(sid)}</strong><code>{cells}</code></div>')
    coords = ''.join(f'<span title="Alignment column {i+1}">{p if p is not None else "–"}</span>' for i,p in enumerate(mapping))
    return ('<figure class="alignment scroll" dir="ltr"><div><strong>Reference pos.</strong><code class="coordinates">'+coords+'</code></div>'+''.join(rows)+
            '<figcaption>Supplied alignment; color denotes base, underline marks difference from reference. A dash in the coordinate row has no reference position. Hover for coordinates.</figcaption></figure>')


def evidence_view(parameters, result):
    checks = result.get('claims', [])
    rows = []
    for i, claim in enumerate(parameters.get('claims', [])):
        source = parameters.get('sources', {}).get(claim.get('source_id'), {})
        if not isinstance(source,dict):
            source = {}
        rows.append({**claim, "source_access": source.get('access_level'), "doi": source.get('doi'),
                     "completeness_findings": checks[i].get('findings') if i < len(checks) else None})
    return table(rows, 'Claim-to-source evidence matrix') + '<p class="notice">Support verdicts are supplied review judgments. Quotation presence and metadata checks do not prove claim support.</p>'


def native_view(envelope):
    op, p, r = envelope['operation'], envelope['parameters'], envelope['result']
    body = ''
    shown = set()
    if op == 'variant':
        if r.get('status') == 'VALID':
            body += (f'<p class="codon" dir="ltr"><code>{esc(r["reference_codon"])}</code> → <code>{esc(r["alternate_codon"])}</code>'
                     f' <span>{esc(r["reference_amino_acid"])} → {esc(r["alternate_amino_acid"])} · {esc(r["consequence"])}</span></p>')
            body += feature_map(len(p['reference_sequence']), [{'start':r['position'], 'end':r['position'], 'label':r['sample_id']}], 'Nucleotide substitution on supplied reference')
        body += field_table({k:r.get(k, p.get(k)) for k in ('sample_id','reference_id','position','reference_allele','alternate_allele','reference_codon','alternate_codon','reference_amino_acid','alternate_amino_acid','consequence','cds_start','cds_end','strand','genetic_code')}, 'Variant evidence')
        shown = {'sample_id','reference_id','position','reference_codon','alternate_codon','reference_amino_acid','alternate_amino_acid','consequence','cds_start','cds_end','strand','genetic_code'}
    elif op == 'alignment':
        body += alignment_view(p,r) + table(r.get('differences',[]), 'Alignment differences')
    elif op == 'evidence':
        body += evidence_view(p,r)
    elif op in {'pcr','restriction'}:
        rows = r.get('products' if op == 'pcr' else 'sites',[])
        features = [{**v, 'label':f'{"Amplicon" if op=="pcr" else "Site"} {i+1}'} for i,v in enumerate(rows)]
        body += feature_map(len(p['sequence']),features,'Predicted amplicons' if op=='pcr' else 'Recognition sites; cleavage not established')
        body += table(rows,'Predicted amplicons' if op=='pcr' else 'Recognition-site candidates')
        if op == 'pcr':
            body += field_table({k:p.get(k) for k in ('forward_primer','reverse_primer','min_product_length','max_product_length')}, 'Supplied primer parameters (unsupplied defaults are described in analysis methods)')
    elif op == 'fasta':
        body += table([{'sample_id':v['id'], 'length':len(v['sequence']), 'header':v['header']} for v in r.get('records',[])], 'Sequence QC')
        body += '<p class="notice">FASTA provides base calls only. Chromatograms, trace peak quality and mixed-peak evidence are unavailable from FASTA.</p>'
    elif op == 'blast':
        body += table([p.get('hit',{})], 'Supplied BLAST hit; no search performed by this renderer')
    elif op == 'summary':
        values = p.get('values', [])
        if values:
            lo, hi = min(values), max(values)
            span = hi-lo or 1
            dots = ''.join(f'<circle cx="{45+(v-lo)/span*800:.3f}" cy="{45+(i%5)*9}" r="3"><title>Observation {i+1}: {v}</title></circle>' for i,v in enumerate(values[:1000]))
            body += f'<figure><svg viewBox="0 0 900 110" role="img" aria-label="Supplied observations"><line class="axis" x1="45" x2="845" y1="85" y2="85"/>{dots}<text x="45" y="105">{esc(lo)}</text><text x="845" y="105" text-anchor="end">{esc(hi)}</text></svg><figcaption>Supplied observations (first 1,000 if larger); vertical offsets separate overlapping points. Units: {esc(p.get("units", "not supplied"))}. No inferential statistics implied.</figcaption></figure>'
    scalar = {k:v for k,v in r.items() if k not in {'findings','status'} | shown and not isinstance(v,(dict,list))}
    body += field_table(scalar, 'Analysis results and limitations') if scalar else ''
    # Preserve less common outputs visibly, including nested diagnostics and conflicts.
    body += details(r, 'Complete structured result')
    return body


def validate_envelope(value):
    if not isinstance(value,dict):
        raise ValueError('report input must be an object')
    if value.get('schema') == 'arf-report-section/1':
        for key in ('title','status','kind'):
            if not isinstance(value.get(key),str) or not value[key]:
                raise ValueError(f'external section requires {key}')
        if value['kind'] not in {'observations','predictions','interpretation','unresolved'}:
            raise ValueError('section kind must distinguish evidence from interpretation')
        if not isinstance(value.get('provenance'),dict) or not value['provenance']:
            raise ValueError('external section requires nonempty provenance; record unavailable fields explicitly')
        for entry in value.get('tables',[]):
            if not isinstance(entry.get('rows'),list) or any(not isinstance(row,dict) for row in entry['rows']):
                raise ValueError('table rows must be objects')
        for key in ('notes','limitations'):
            if not isinstance(value.get(key,[]),list) or any(not isinstance(x,str) for x in value.get(key,[])):
                raise ValueError(f'{key} must be a list of strings')
        components = value.get('components', [])
        if not isinstance(components, list):
            raise ValueError('components must be a list')
        for component in components:
            validate_component(component)
        canonical(value)
        return
    if not isinstance(value.get('parameters'),dict) or not isinstance(value.get('result'),dict) or not isinstance(value.get('operation'),str):
        raise ValueError('expected an ARF analysis envelope or arf-report-section/1')
    if not isinstance(value['result'].get('status'),str):
        raise ValueError('analysis status missing')
    for key, data in (('input_sha256',value['parameters']),('result_sha256',value['result'])):
        if value.get(key) != digest(canonical(data)):
            raise ValueError(f'{key} mismatch; report refuses altered results')


def build_report(envelopes, title='Scientific research report', synthetic=False, lang='en', sources=None):
    if not envelopes:
        raise ValueError('at least one result required')
    if lang not in {'en','he'}:
        raise ValueError('supported document languages: en, he')
    for envelope in envelopes:
        validate_envelope(envelope)
    document = {'schema':SCHEMA, 'title':title, 'synthetic':synthetic, 'language':lang,
                'human_review':'pending', 'sources':sources or [], 'analyses':envelopes}
    sections, overview = [], []
    for i,e in enumerate(envelopes,1):
        external = e.get('schema') == 'arf-report-section/1'
        name = e['title'] if external else e['operation'].replace('-',' ').title()
        status = e['status'] if external else e['result']['status']
        kind = e['kind'] if external else 'deterministic check / prediction; see limitations'
        overview.append({'analysis':name,'status':status,'evidence_kind':kind,'human_review':'pending'})
        if external:
            content = ''.join(f'<p>{esc(n)}</p>' for n in e.get('notes',[]))
            content += ''.join(table(t['rows'],t.get('caption','Supplied records'),t.get('columns')) for t in e.get('tables',[]))
            content += ''.join(render_component(c, table) for c in e.get('components', []))
            content += ''.join(f'<p class="notice">{esc(n)}</p>' for n in e.get('limitations',[]))
            content += details(e['provenance'],'Methods and provenance (supplied, not independently verified)')
        else:
            findings = e['result'].get('findings',[])
            content = ('<ul class="findings">'+''.join(f'<li>{esc(x)}</li>' for x in findings)+'</ul>') if findings else ''
            content += native_view(e)
            content += details({k:v for k,v in e.items() if k!='result'}, 'Methods, parameters and provenance')
        sections.append(f'<section id="analysis-{i}"><header><p class="eyebrow">{esc(kind)}</p><h2>{i:02d} · {esc(name)}</h2><p class="status">{esc(status)}</p></header>{content}</section>')
    navigation = '<nav class="report-nav" aria-label="Report sections"><h2>Report sections</h2><ol>' + ''.join(f'<li><a href="#analysis-{i}">{esc(item["analysis"])}</a></li>' for i,item in enumerate(overview,1)) + '</ol></nav>'
    raw = json.dumps(document,ensure_ascii=False,allow_nan=False).replace('&','\\u0026').replace('<','\\u003c').replace('>','\\u003e')
    css = (ASSETS/'report.css').read_text(encoding='utf-8')
    js = (ASSETS/'report.js').read_text(encoding='utf-8')
    csp = "default-src 'none'; script-src 'unsafe-inline'; style-src 'unsafe-inline'; img-src data:; connect-src 'none'; base-uri 'none'; form-action 'none'"
    notice = '<p class="synthetic">SYNTHETIC DEMONSTRATION DATA · Not evidence about real samples, publications or assays.</p>' if synthetic else ''
    page = (f'<!doctype html><html lang="{lang}" dir="{"rtl" if lang=="he" else "ltr"}"><head><meta charset="utf-8">'
            f'<meta name="viewport" content="width=device-width,initial-scale=1"><meta http-equiv="Content-Security-Policy" content="{csp}">'
            f'<title>{esc(title)}</title><style>{css}</style></head><body><main><header class="report-header"><p class="eyebrow">ARF · Scientific research output</p>'
            f'<h1>{esc(title)}</h1>{notice}<p>Human scientific review pending. Analysis status describes the bounded check; it does not certify biological validity.</p>'
            '<div class="actions"><button id="print" type="button">Print report</button><button id="reset" type="button">Reset filters</button><button id="download" type="button">Download report JSON</button></div></header>'
            '<section><h2>Findings at a glance</h2>'+table(overview,'Analysis status')+'</section>'+navigation+''.join(sections)+
            '<footer>Offline report · All records are included when printing, including filtered rows and methods. Original scientific artifacts must be retained alongside this report.</footer></main>'
            f'<script type="application/json" id="report-data">{raw}</script><script>{js}</script></body></html>')
    return page, document


def write_report(envelopes, output, **kwargs):
    output = Path(output)
    if output.suffix.lower() != '.html':
        raise ValueError('report output must end in .html')
    companion = output.with_suffix('.json')
    if output.exists() or companion.exists():
        raise FileExistsError('report or JSON companion already exists; choose a fresh output')
    page, document = build_report(envelopes, **kwargs)
    # Exclusive creation; never replace research files. A failed second write retains the JSON evidence.
    with companion.open('x',encoding='utf-8',newline='\n') as handle:
        handle.write(json.dumps(document,indent=2,ensure_ascii=False,allow_nan=False)+'\n')
    with output.open('x',encoding='utf-8',newline='\n') as handle:
        handle.write(page)
    return {'html':str(output),'json':str(companion),'html_sha256':digest(page.encode('utf-8'))}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('inputs',type=Path,nargs='+')
    parser.add_argument('--output',type=Path,required=True)
    parser.add_argument('--title',default='Scientific research report')
    parser.add_argument('--synthetic',action='store_true')
    parser.add_argument('--lang',choices=['en','he'],default='en')
    args = parser.parse_args()
    try:
        envelopes, sources = [], []
        for path in args.inputs:
            raw = path.read_bytes()
            value = load_json(raw)
            if not isinstance(value,dict):
                raise ValueError('report input must be an object')
            if value.get('schema') == SCHEMA:
                envelopes.extend(value['analyses'])
                # Never lose a synthetic warning when recomposing a report.
                args.synthetic = args.synthetic or value.get('synthetic',False)
            else:
                envelopes.append(value)
            sources.append({'file':path.name,'sha256':digest(raw)})
        print(json.dumps(write_report(envelopes,args.output,title=args.title,synthetic=args.synthetic,lang=args.lang,sources=sources)))
        return 0
    except (ValueError,KeyError,TypeError,OSError) as exc:
        parser.error(str(exc))


if __name__ == '__main__':
    raise SystemExit(main())
