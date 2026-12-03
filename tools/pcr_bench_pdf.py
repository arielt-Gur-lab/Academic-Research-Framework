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
