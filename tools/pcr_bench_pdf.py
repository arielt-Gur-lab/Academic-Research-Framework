"""Render a validated PCR plan to English A4 PDF. Optional dependency: ReportLab."""
from __future__ import annotations

import argparse
from hashlib import sha256
from io import BytesIO
import json
from pathlib import Path
import sys
from xml.sax.saxutils import escape

from arf import analyze, canonical, load_json


LABELS = dict(title='PCR bench sheet', date='Date: ______________    Run ID: ______________',
             synthetic='SYNTHETIC EXAMPLE - not a validated experimental protocol',
             setup='Experiment', mix='Master mix', programs='Thermal programs', strips='Strip map',
             key='Sample key', gel='Gel loading', results='Results', tube='Tube number', sample='Sample / DNA code',
             component='Component', stock='Stock', per='Each (uL)', total='Total (uL)',
             block='Block', steps='Temperature / duration', repeats='Repeats',
             loading='Load tubes in numerical order, skipping reserved marker lanes.',
             separate='Add template to sample/positive tubes and the same volume of water to NTC tubes separately.',
             caps='Write only the tube number on the cap. Unused strip positions: -.',
             notes='Observations', page='Page', sample_count='sample', positive_count='positive', ntc_count='NTC',
             counts='{count} reactions ({details}) | Excess: {excess}%',
             recipe='{id}: {gene} | {pair} | F: {forward} | R: {reverse}',
             mix_caption='Mix {id} | Recipes: {recipes} | {count} tubes | Prepare {equivalents} reaction equivalents',
             mix_total='Mix total', dispense='Dispense {mix} uL mix + {template} uL template/water = {final} uL final.',
             program_caption='Program {id} | Total cycling repeats: {cycles}', hold='hold',
             strip_caption='Strip {id} | Program: {programs} | Tube:mix/program {assignments}',
             gel_row='Gel row {row} (actual row: ____): tubes {first} to {last} | {capacity} wells',
             marker=' | Marker {label}: lanes {lanes}', positive_prefix='Positive: ')


def render(envelope, font=None, compact=True):
    # Recompute to prevent rendering edited or stale allocation results.
    fresh = analyze('pcr-bench', envelope['parameters'])
    if fresh['result'] != envelope['result'] or fresh['input_sha256'] != envelope['input_sha256']:
        raise ValueError('plan differs from validated source')
    from reportlab.lib import colors
    from reportlab.lib.enums import TA_LEFT
    from reportlab.lib.pagesizes import A4
    from reportlab.lib.styles import ParagraphStyle
    from reportlab.pdfbase import pdfmetrics
    from reportlab.pdfbase.ttfonts import TTFont
    from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, KeepTogether
    data, plan = envelope['parameters'], fresh['result']
    unknown = set(plan['labels']) - LABELS.keys()
    if unknown:
        raise ValueError('unknown translated label keys: ' + ', '.join(sorted(unknown)))
    if plan['language'] != 'en' and set(plan['labels']) != LABELS.keys():
        raise ValueError('non-English rendering requires all label translations; no silent English fallback')
    labels = {**LABELS, **plan['labels']}
    face = 'Helvetica'
    visible = json.dumps(data, ensure_ascii=False)
    if font:
        face = 'BenchFont'
        pdfmetrics.registerFont(TTFont(face, str(font)))
        available = pdfmetrics.getFont(face).face.charToGlyph
        if any(ord(c) > 127 and ord(c) not in available for c in visible):
            raise ValueError('font does not cover input text')
    elif any(ord(c) > 126 for c in visible):
        raise ValueError('non-ASCII text requires --font with a covering TTF; never replace sample identifiers')
    # Complex shaping/RTL needs a separately verified renderer, not reversed text.
    if any('\u0590' <= c <= '\u08ff' for c in visible):
        raise ValueError('RTL/complex shaping is not supported by this renderer; use a verified alternate renderer')
    if plan['language'] == 'en' and not plan['labels']:
        return canonical_sheet(data, plan, face, envelope['input_sha256'], compact)
    style = ParagraphStyle('bench', fontName=face, fontSize=8.5, leading=11, alignment=TA_LEFT)
    title_style = ParagraphStyle('title', parent=style, fontSize=18, leading=21, spaceAfter=8)
    heading = ParagraphStyle('section', parent=style, fontSize=10, leading=13, spaceAfter=5)
    def p(value, chosen=style):
        return Paragraph(escape(str(value)), chosen)
    output = BytesIO()
    doc = SimpleDocTemplate(output, pagesize=A4, leftMargin=36, rightMargin=36, topMargin=32, bottomMargin=38,
                            title=labels['title'], author='Academic Research Framework', pageCompression=1)
    full_width = A4[0] - 72
    width = full_width
    compact = compact and plan['reaction_count'] <= 16 and len(data['recipes']) <= 2 and len(data['programs']) <= 2
    story = [p(labels['title'], title_style), p(labels['date']), Spacer(1, 8)]
    if plan['synthetic']:
        story += [p(labels['synthetic']), Spacer(1, 8)]
    palette = ['#E7EDF5', '#E4EFE8', '#F2EBDC', '#ECE7F2', '#E1EEF0', '#F1E5E5']
    def section(label, idx):
        banner = Table([[p(label, heading)]], colWidths=[width])
        banner.setStyle(TableStyle([('BACKGROUND', (0,0), (-1,-1), colors.HexColor(palette[idx % len(palette)])),
                                   ('TOPPADDING', (0,0), (-1,-1), 5), ('BOTTOMPADDING', (0,0), (-1,-1), 2)]))
        banner.keepWithNext = True
        story.extend([Spacer(1, 5), banner, Spacer(1, 4)])
    def table(rows, widths=None, header=True, row_height=None):
        converted = [[p('' if cell is None else cell) for cell in row] for row in rows]
        t = Table(converted, colWidths=widths, repeatRows=1 if header else 0, minRowHeights=row_height, hAlign='LEFT')
        t.setStyle(TableStyle([('GRID',(0,0),(-1,-1),0.4,colors.HexColor('#C2CAD1')),
                               ('VALIGN',(0,0),(-1,-1),'TOP'), ('LEFTPADDING',(0,0),(-1,-1),6),
                               ('RIGHTPADDING',(0,0),(-1,-1),6), ('TOPPADDING',(0,0),(-1,-1),3),
                               ('BOTTOMPADDING',(0,0),(-1,-1),3)]))
        story.append(t)
    section(labels['setup'], 0)
    story.append(p(plan['experiment']))
    counts = ', '.join(f"{count} {labels[kind + '_count']}" for kind, count in plan['counts'].items())
    story.append(p(labels['counts'].format(count=plan['reaction_count'], details=counts, excess=plan['excess_percent'])))
    for rid, recipe in data['recipes'].items():
        story.append(p(labels['recipe'].format(id=rid, gene=recipe['gene'], pair=recipe['primer_pair'], forward=recipe['forward'], reverse=recipe['reverse'])))
    mix_start = len(story)
    if compact:
        width = (full_width - 14) / 2
    section(labels['mix'], 1)
    story.append(p(labels['separate']))
    for mix in plan['mixes']:
        story.append(Spacer(1, 5))
        story.append(p(labels['mix_caption'].format(id=mix['id'], recipes=', '.join(mix['recipes']), count=mix['count'], equivalents=mix['reaction_equivalents'])))
        table([[labels['component'], labels['stock'], labels['per'], labels['total']]] +
              [[c['name'], f"{c['stock_value']} {c['stock_unit']}", c['volume_ul'], c['total_ul']] for c in mix['components']] +
              [[labels['mix_total'], '', mix['mix_ul'], mix['total_mix_ul']]], [width*.36, width*.24, width*.2, width*.2])
        story.append(p(labels['dispense'].format(mix=mix['mix_ul'], template=mix['template_ul'], final=mix['reaction_ul'])))
    program_start = len(story)
    section(labels['programs'], 2)
    for pid, program in data['programs'].items():
        story.append(p(labels['program_caption'].format(id=pid, cycles=program['total_cycles'])))
        table([[labels['block'], labels['steps'], labels['repeats']]] +
              [[b['name'], '; '.join(f"{s['temperature_c']} C / " + (labels['hold'] if s.get('hold') else f"{s['seconds']} s") for s in b['steps']), b['repeats']] for b in program['blocks']],
              [width*.24, width*.58, width*.18])
    strips_start = len(story)
    width = full_width
    section(labels['strips'], 3)
    story.append(p(labels['caps']))
    for strip in plan['strips']:
        allocations = [r for r in plan['reactions'] if r['tube'] in strip['positions']]
        assignments = ', '.join(f"{r['tube']}:M{r['mix']}/{r['program']}" for r in allocations)
        caption = p(labels['strip_caption'].format(id=strip['id'], programs=', '.join(strip['programs']), assignments=assignments))
        table([list(range(1, len(strip['positions'])+1)), strip['positions']], [width/len(strip['positions'])]*len(strip['positions']))
        t = story.pop()
        story.append(KeepTogether([caption, t, Spacer(1, 4)]))
    key_start = len(story)
    if compact:
        width = (full_width - 14) / 2
    section(labels['key'], 4)
    samples = {r['tube']: (labels['positive_prefix'] + r['sample'] if r['kind'] == 'positive' else r['sample']) for r in plan['reactions']}
    table([[labels['tube'], labels['sample']]] + [[r['tube'], samples[r['tube']]] for r in plan['sample_key']],
          [width*.23, width*.77], row_height=[19]*(len(plan['sample_key'])+1))
    gel_start = len(story)
    section(labels['gel'], 5)
    story.append(p(labels['loading']))
    for row in plan['gel_rows']:
        markers = [str(i) for i, value in enumerate(row['lanes'], 1) if value == 'M']
        marker_note = labels['marker'].format(label=plan['marker_label'], lanes=', '.join(markers)) if markers else ''
        story.append(p(labels['gel_row'].format(row=row['row'], first=row['first'] or '-', last=row['last'] or '-', capacity=row['capacity']) + marker_note))
    results_start = len(story)
    width = full_width
    if plan['results']:
        section(labels['results'], 0)
        table([[labels['tube'], labels['notes']]] + [[r['tube'], ''] for r in plan['sample_key']], [width*.2, width*.8], row_height=[24]*(len(plan['sample_key'])+1))
    if compact:
        def columns(left, right):
            t = Table([[left, '', right]], colWidths=[(full_width-14)/2, 14, (full_width-14)/2])
            t.setStyle(TableStyle([('VALIGN',(0,0),(-1,-1),'TOP'),('LEFTPADDING',(0,0),(-1,-1),0),
                                   ('RIGHTPADDING',(0,0),(-1,-1),0),('TOPPADDING',(0,0),(-1,-1),0),('BOTTOMPADDING',(0,0),(-1,-1),0)]))
            return t
        story = (story[:mix_start] + [columns(story[mix_start:program_start], story[program_start:strips_start])]
                 + story[strips_start:key_start] + [columns(story[key_start:gel_start], story[gel_start:results_start])]
                 + story[results_start:])
        # Use the compact layout only if it genuinely fits a single readable page.
        from reportlab.pdfgen.canvas import Canvas
        measuring_canvas = Canvas(BytesIO())
        def height(item):
            if isinstance(item, KeepTogether):
                return sum(height(child) for child in item._content)
            return item.wrapOn(measuring_canvas, full_width, 10000)[1] + item.getSpaceBefore() + item.getSpaceAfter()
        required = sum(height(item) for item in story)
        if required > A4[1] - 82:
            return render(envelope, font, compact=False)
    def footer(canvas, document):
        canvas.setFont(face, 7)
        canvas.drawString(36, 22, f"ARF | Input {envelope['input_sha256'][:16]} | {labels['page']} {document.page}")
    doc.build(story, onFirstPage=footer, onLaterPages=footer)
    return output.getvalue()



def canonical_sheet(data, plan, face, source_hash, compact=True):
    """Fixed CYP51 bench-sheet visual contract; values come only from the validated plan."""
    from decimal import Decimal
    from reportlab.lib import colors
    from reportlab.lib.enums import TA_CENTER
    from reportlab.lib.pagesizes import A4
    from reportlab.lib.styles import ParagraphStyle
    from reportlab.pdfgen.canvas import Canvas
    from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, KeepTogether

    navy, teal, purple, gold = '#254D61', '#256E65', '#62537F', '#806329'
    ink, grid, header, stripe = '#263E4D', '#C9D4DA', '#E5ECF0', '#F5F8FA'
    out = BytesIO()
    doc = SimpleDocTemplate(out, pagesize=A4, leftMargin=5, rightMargin=5,
                            topMargin=5, bottomMargin=24, title='PCR BENCH SHEET',
                            author='Academic Research Framework', pageCompression=1)
    width = doc.width - 12  # default frame padding
    bold = 'Helvetica-Bold' if face == 'Helvetica' else face
    def sty(name, size, leading, color=ink, font=face, align=0):
        return ParagraphStyle(name, fontName=font, fontSize=size, leading=leading,
                              textColor=colors.HexColor(color), alignment=align)
    body = sty('body', 9, 11)
    strong = sty('strong', 9, 11, font=bold)
    centered = sty('center', 9, 11, align=TA_CENTER)
    centered_bold = sty('centerbold', 9, 11, font=bold, align=TA_CENTER)
    title = sty('title', 23, 26, font=bold)
    subtitle = sty('subtitle', 14, 17, navy, bold)
    bar = sty('bar', 10, 12, '#FFFFFF', bold)
    metric = sty('metric', 15, 18, navy, bold, TA_CENTER)
    metric_label = sty('metriclabel', 8, 10, ink, face, TA_CENTER)
    def p(value, style=body):
        return Paragraph(escape('' if value is None else str(value)), style)
    def table(rows, widths, *, head=True, centers=(), min_heights=None, pad=2):
        cells = [[p(v, (centered_bold if j in centers else strong) if head and i == 0
                     else centered if j in centers else body)
                  for j, v in enumerate(row)] for i, row in enumerate(rows)]
        t = Table(cells, colWidths=widths, repeatRows=int(head), minRowHeights=min_heights, hAlign='LEFT')
        t.setStyle(TableStyle([('GRID',(0,0),(-1,-1),.45,colors.HexColor(grid)),
            ('ROWBACKGROUNDS',(0,int(head)),(-1,-1),[colors.white,colors.HexColor(stripe)]),
            ('BACKGROUND',(0,0),(-1,0),colors.HexColor(header) if head else colors.white),
            ('VALIGN',(0,0),(-1,-1),'MIDDLE'),('LEFTPADDING',(0,0),(-1,-1),6),
            ('RIGHTPADDING',(0,0),(-1,-1),6),('TOPPADDING',(0,0),(-1,-1),pad),
            ('BOTTOMPADDING',(0,0),(-1,-1),pad)]))
        return t
    def section(label, color, w=width):
        t = Table([[p(label,bar)]], colWidths=[w], hAlign='LEFT')
        t.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,-1),colors.HexColor(color)),
                               ('TOPPADDING',(0,0),(-1,-1),4),('BOTTOMPADDING',(0,0),(-1,-1),4)]))
        t.keepWithNext=True
        return t
    def gap(n=7): return Spacer(1,n)
    def joined(values): return ' / '.join(dict.fromkeys(str(v) for v in values))
    def dec(value): return format(Decimal(value), 'f')
    def vol(value): return format(Decimal(value), '.2f') if Decimal(value) == Decimal(value).quantize(Decimal('.01')) else dec(value)
    def ranges(nums):
        if not nums: return 'none'
        runs = [[nums[0]]]
        for n in nums[1:]:
            if n == runs[-1][-1]+1: runs[-1].append(n)
            else: runs.append([n])
        return ', '.join(str(run[0]) if len(run)==1 else f'{run[0]}–{run[-1]}' for run in runs)
    mixes = plan['mixes']
    counts = plan['counts']
    detail = ' + '.join(f"{counts[k]}{'' if k=='sample' else ' '+k.upper() if k=='ntc' else ' positive'}"
                        for k in ('sample','positive','ntc') if counts.get(k))
    equivalents = sum((Decimal(m['reaction_equivalents']) for m in mixes), Decimal(0))
    volumes = joined(m['reaction_ul'] for m in mixes)
    used_programs = list(dict.fromkeys(r['program'] for r in plan['reactions']))
    cycles = joined(data['programs'][pid]['total_cycles'] for pid in used_programs)
    metrics = [(plan['reaction_count'],f'reactions ({detail})'),
               (dec(equivalents),f"mix equivalents (+{plan['excess_percent']}%)"),
               (volumes+' µL','final / reaction'),(cycles,'PCR cycles')]
    kpi = Table([[[p(v,metric),p(label,metric_label)] for v,label in metrics]],colWidths=[width/4]*4)
    kpi.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,-1),colors.HexColor('#F1F6F8')),
                            ('BOX',(0,0),(-1,-1),.6,colors.HexColor(grid)),
                            ('VALIGN',(0,0),(-1,-1),'TOP'),('TOPPADDING',(0,0),(-1,-1),4),
                            ('BOTTOMPADDING',(0,0),(-1,-1),4)]))
    story = [p('PCR BENCH SHEET',title),p(plan['experiment'],subtitle),gap(4),
             p('Date: ______________    Operator: ______________    Run ID: ______________'),gap(6),kpi,gap()]
    if plan['synthetic']: story += [p(LABELS['synthetic'],strong),gap(4)]
    story.append(section('01  Experiment',navy))
    for rid in dict.fromkeys(r['recipe'] for r in plan['reactions']):
        recipe=data['recipes'][rid]
        programs=joined(r['program'] for r in plan['reactions'] if r['recipe']==rid)
        story.append(p(f"Gene: {recipe['gene']}    Primer pair: {recipe['primer_pair']}    F / R: {recipe['forward']} / {recipe['reverse']}    Program: {programs}",strong))
        stocks=[f"{c['name']}: {c['stock_value']} {c['stock_unit']}" for c in recipe['components']
                if c['name'] in (recipe['forward'],recipe['reverse'])]
        if stocks: story.append(p('Primer stocks: '+' / '.join(stocks)))
    story += [p('Master-mix lot: __________________'),gap()]
    for mix in mixes:
        eq=mix['reaction_equivalents']
        story.append(section(f"02  Master mix · M{mix['id']}",teal))
        rows=[['Reagent', '1× (µL)', f'{eq}× (µL)', 'Added']]
        for c in mix['components']:
            reagent=c['name']
            if c['stock_unit']!='neat':
                reagent+=f" ({c['stock_value']} {c['stock_unit']})"
            rows.append([reagent,vol(c['volume_ul']),vol(c['total_ul']),''])
        rows.append(['Total premix',vol(mix['mix_ul']),vol(mix['total_mix_ul']),''])
        t=table(rows,[width*.64,width*.135,width*.135,width*.09],centers=(1,2,3))
        t._cellvalues[-1] = [p(v, centered_bold if j else strong) for j,v in enumerate(rows[-1])]
        # Draw checkboxes as vector cells: not dependent on Unicode glyph coverage.
        for i in range(1,len(rows)-1):
            mark=Table([['']],colWidths=[8],rowHeights=[8])
            mark.setStyle(TableStyle([('BOX',(0,0),(-1,-1),.75,colors.HexColor(ink))]))
            t._cellvalues[i][3]=mark
        t.setStyle(TableStyle([('ALIGN',(3,1),(3,-2),'CENTER')]))
        story.append(t)
        sample=[r['tube'] for r in plan['reactions'] if r['mix']==mix['id'] and r['kind']!='ntc']
        ntc=[r['tube'] for r in plan['reactions'] if r['mix']==mix['id'] and r['kind']=='ntc']
        story += [p(f"Dispense {mix['mix_ul']} µL premix per tube; add {mix['template_ul']} µL DNA ({ranges(sample)}) or water ({ranges(ntc)}).",strong),gap()]
    for pid in used_programs:
        program=data['programs'][pid]
        story.append(section(f'03  Thermal program · {pid}',purple))
        rows=[['Stage','Repeats','Temperature / time']]
        for block in program['blocks']:
            steps=block['steps']
            def step(s):
                if s.get('hold'): return f"{s['temperature_c']}°C / hold"
                seconds=Decimal(str(s['seconds']))
                duration=f'{seconds/60:.0f} min' if seconds>=120 and seconds%60==0 else f"{s['seconds']} s"
                return f"{s['temperature_c']}°C / {duration}"
            finite=[s for s in steps if not s.get('hold')]
            if finite: rows.append([block['name'],block['repeats'],' → '.join(step(s) for s in finite)])
            if steps[-1].get('hold'): rows.append(['Final hold','—',step(steps[-1])])
        story += [table(rows,[width*.255,width*.105,width*.64],centers=(1,2)),gap()]
    story.append(section('04  PCR strip map',navy))
    by_tube={r['tube']:r for r in plan['reactions']}
    for strip in plan['strips']:
        positions=strip['positions']
        assignments=[f"M{by_tube[n]['mix']} / {by_tube[n]['program']}" for n in positions if n!='-']
        unique=list(dict.fromkeys(assignments))
        # Nonstandard long strips wrap into consecutive chunks, never shrink tube cells.
        for offset in range(0,len(positions),8):
            chunk=positions[offset:offset+8]
            caption=f"Strip {strip['id']}"+(f' ({offset+1}–{offset+len(chunk)})' if len(positions)>8 else '')
            if len(unique)==1: caption+='\n'+unique[0]
            cells=[p(caption.replace('\n',' / '),strong)]
            for n in chunk:
                cell=[p(n,centered_bold)]
                if n!='-' and len(unique)>1: cell.append(p(f"M{by_tube[n]['mix']}/{by_tube[n]['program']}",metric_label))
                cells.append(cell)
            sw=width*.14; cw=(width-sw)/8
            t=Table([cells],colWidths=[sw]+[cw]*len(chunk),hAlign='LEFT')
            cmds=[('VALIGN',(0,0),(-1,-1),'MIDDLE'),('TOPPADDING',(0,0),(-1,-1),2),('BOTTOMPADDING',(0,0),(-1,-1),2)]
            for j,n in enumerate(chunk,1):
                cmds += [('BACKGROUND',(j,0),(j,0),colors.HexColor('#E5EEF2' if n!='-' else '#F1F3F4')),
                         ('BOX',(j,0),(j,0),.5,colors.HexColor(grid))]
            t.setStyle(TableStyle(cmds)); story += [t,gap(3)]
    def key(w):
        rows=[['Tube','Sample / DNA code']]+[[r['tube'],r['sample']] for r in plan['sample_key']]
        return [section('05  Sample key',teal,w),table(rows,[w*.19,w*.81],centers=(0,),min_heights=[15]*len(rows))]
    def gel(w):
        items=[section('06  Gel loading',gold,w)]
        for row in plan['gel_rows']:
            items.append(p(f"Row {row['row']} · {row['capacity']} wells",strong))
            lanes=row['lanes']
            tubes=[n for n in lanes if type(n)==int]
            markers=[i for i,n in enumerate(lanes,1) if n=='M']
            if tubes:
                runs=[]
                for i,n in enumerate(lanes,1):
                    if type(n)!=int: continue
                    if runs and i==runs[-1][-1][0]+1: runs[-1].append((i,n))
                    else: runs.append([(i,n)])
                for run in runs:
                    items.append(p(f"Tube(s) {ranges([n for i,n in run])} in well(s) {ranges([i for i,n in run])}."))
            if markers: items.append(p(f"Marker {plan['marker_label']}: wells {ranges(markers)}."))
            else: items.append(p('No marker.'))
        items += [p('Write only tube numbers on caps.'),gap(8),p('Gel / image ID: __________________'),gap(5),
                  p('Notes: __________________________'),gap(5),p('________________________________'),gap(5),p('________________________________')]
        return items
    side=(width-13)/2
    if compact and plan['reaction_count']<=16:
        columns=Table([[key(side),'',gel(side)]],colWidths=[side,13,side])
        columns.setStyle(TableStyle([('VALIGN',(0,0),(-1,-1),'TOP'),('LEFTPADDING',(0,0),(-1,-1),0),
                                     ('RIGHTPADDING',(0,0),(-1,-1),0),('TOPPADDING',(0,0),(-1,-1),0),
                                     ('BOTTOMPADDING',(0,0),(-1,-1),0)]))
        story.append(columns)
        measure=Canvas(BytesIO())
        height=sum(f.wrapOn(measure,width,10000)[1]+f.getSpaceBefore()+f.getSpaceAfter() for f in story)
        if height>doc.height-12:
            return canonical_sheet(data,plan,face,source_hash,compact=False)
    else: story += key(width)+[gap()]+gel(width)
    if plan['results']:
        story += [gap(),section('07  Results',navy),table([['Tube','Observations']]+[[r['tube'],''] for r in plan['sample_key']],[width*.2,width*.8],min_heights=[24]*(len(plan['sample_key'])+1))]
    def footer(canvas,document):
        canvas.setStrokeColor(colors.HexColor(grid)); canvas.line(11,19,A4[0]-11,19)
        canvas.setFillColor(colors.HexColor(ink)); canvas.setFont(face,7)
        canvas.drawString(11,9,f'ARF · Validated plan (arithmetic/allocation only) · Input {source_hash[:16]} · Page {document.page}')
    doc.build(story,onFirstPage=footer,onLaterPages=footer)
    return out.getvalue()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('input', type=Path)
    parser.add_argument('--output', type=Path, required=True, help='fresh .pdf path; same-stem JSON receipt also created')
    parser.add_argument('--font', type=Path, help='TTF for supported non-ASCII Latin-language text')
    args = parser.parse_args()
    try:
        receipt = args.output.with_suffix('.json')
        if args.output.suffix.lower() != '.pdf' or args.output.exists() or receipt.exists():
            raise ValueError('use a fresh .pdf and same-stem .json path')
        raw = args.input.read_bytes()
        envelope = analyze('pcr-bench', load_json(raw))
        envelope['raw_input_sha256'] = sha256(raw).hexdigest()
        pdf = render(envelope, args.font)
        import reportlab
        envelope['rendering'] = dict(tool='reportlab', version=reportlab.Version, python=sys.version.split()[0],
                                     pdf_sha256=sha256(pdf).hexdigest(), command=sys.argv,
                                     font_sha256=sha256(args.font.read_bytes()).hexdigest() if args.font else None)
        with args.output.open('xb') as handle:
            handle.write(pdf)
        with receipt.open('x', encoding='utf-8') as handle:
            json.dump(envelope, handle, ensure_ascii=False, indent=2)
        print(json.dumps({'pdf': str(args.output), 'receipt': str(receipt), 'reactions': envelope['result']['reaction_count']}))
        return 0
    except (ValueError, KeyError, TypeError, OSError, ImportError) as exc:
        print(json.dumps({'status': 'ERROR', 'error': str(exc)}), file=sys.stderr)
        return 2


if __name__ == '__main__':
    raise SystemExit(main())
