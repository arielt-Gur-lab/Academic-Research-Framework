"""Reusable offline presentation primitives. Coordinates are display geometry, never analysis."""
from __future__ import annotations

from collections import defaultdict, deque
from html import escape
from report_contracts import validate_component

# One registry for selection, validation, documentation and rendering.
# Limits apply to display only; the report companion always retains the full component.
REGISTRY = {
    'table': {'purpose': 'Evidence, comparison, findings and action records', 'limit': 5000, 'data': 'rows; optional columns', 'interactions': 'search, sort, column filters, CSV, optional linked IDs'},
    'matrix': {'purpose': 'Numeric comparison, heatmap and missingness', 'limit': 10000, 'data': 'rows, columns, values, units; mode', 'interactions': 'exact cell values, optional linked rows'},
    'scatter': {'purpose': 'Replicate observations, residuals and numeric comparisons', 'limit': 2000, 'data': 'rows: id, x, y; axis labels', 'interactions': 'inspection, SVG, zoom, optional linked IDs'},
    'line': {'purpose': 'Ordered trajectories, model output and supplied curves', 'limit': 2000, 'data': 'scatter data; optional series', 'interactions': 'inspection, SVG, zoom, optional linked IDs'},
    'interval': {'purpose': 'Supplied effect sizes and uncertainty intervals', 'limit': 2000, 'data': 'scatter data; low, high, interval_definition', 'interactions': 'inspection, SVG, zoom, optional linked IDs'},
    'timeline': {'purpose': 'Milestones, progress, Gantt and experimental schedules', 'limit': 100, 'data': 'rows: id, label, start, end, status; units', 'interactions': 'inspection, SVG, zoom, optional linked IDs'},
    'features': {'purpose': 'Reference, primer, amplicon, restriction and protein feature maps', 'limit': 100, 'data': 'rows: id, label, start, end, strand; length, reference_id, coordinates, units', 'interactions': 'inspection, SVG, zoom, optional linked IDs'},
    'layout': {'purpose': 'Tube, plate and treatment allocation', 'limit': 2304, 'data': 'rows: id, row, column, treatment, control; nrows, ncols, execution', 'interactions': 'exact positions, optional linked IDs'},
    'trace': {'purpose': 'Decoded Sanger signal and supplied original/proposed calls', 'limit': 12000, 'data': 'sample_id, source, channels, calls', 'interactions': 'inspection, SVG, zoom; exact calls in table'},
    'tree': {'purpose': 'Supplied rooted topology (not inferred or branch-length scaled)', 'limit': 250, 'data': 'source, nodes: id, parent, label; optional length', 'interactions': 'inspection, SVG, zoom, optional linked IDs'},
}

def e(value):
    return escape(str(value), quote=True)

def attr(record_id):
    return f' data-record-id="{e(record_id)}" tabindex="0"' if isinstance(record_id, str) else ''

def scale(values, lo, hi):
    # Normalize before subtraction to avoid overflow for opposite large finite values.
    low, high = min(values), max(values)
    norm = max(abs(low), abs(high), 1)
    a, b = low / norm, high / norm
    def position(value):
        return (lo + hi) / 2 if a == b else lo + (value / norm - a) / (b - a) * (hi - lo)
    return position, low, high

def figure(body, caption, height=320, width=900):
    return (f'<figure class="component-figure"><div class="figure-tools">'
            '<button type="button" data-svg-export>Download SVG</button>'
            '<label>Zoom <input type="range" data-zoom min="100" max="400" step="25" value="100"></label>'
            '<button type="button" data-zoom-reset>Reset zoom</button></div>'
            f'<div class="plot-scroll scroll"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" '
            f'role="img" aria-label="{e(caption)}" dir="ltr">'
            '<style>text{font:13px system-ui;fill:#344c61}.plot-axis{stroke:#788b9c;fill:none}'
            '.plot-mark{fill:#176c72;stroke:#176c72}.plot-line{fill:none;stroke-width:1.8}'
            '.trace-A{stroke:#247a39}.trace-C{stroke:#235da7}.trace-G{stroke:#333}.trace-T{stroke:#b13e37}'
            '.selected{stroke:#b25300!important;stroke-width:3!important}</style>'
            f'{body}</svg></div><figcaption>{e(caption)}</figcaption></figure>')

def line(x1,y1,x2,y2,cls='plot-axis'):
    return f'<line class="{cls}" x1="{x1:.4f}" y1="{y1:.4f}" x2="{x2:.4f}" y2="{y2:.4f}"/>'

def label(x,y,value,anchor='start'):
    return f'<text x="{x:.4f}" y="{y:.4f}" text-anchor="{anchor}">{e(value)}</text>'

def exact(rows, table, caption='Exact supplied records', columns=None):
    return '<details open><summary>Underlying records</summary>' + table(rows, caption, columns) + '</details>'

def plot(t,d,table):
    rows = d['rows']
    valid = [r for r in rows if r['y'] is not None]
    if not valid:
        return '<p class="notice">No supplied numeric observations to plot.</p>' + exact(rows,table)
    x, xmin, xmax = scale([r['x'] for r in rows], 110, 845)
    ys = [r['y'] for r in valid]
    if t == 'interval':
        ys += [r[k] for r in valid for k in ('low','high')]
    y, ymin, ymax = scale(ys, 250, 30)
    body = [line(110,30,110,250),line(110,250,845,250),
            label(105,34,ymax,'end'),label(105,250,ymin,'end'),
            label(110,275,xmin),label(845,275,xmax,'end'),
            label(477,305,d['x_label'],'middle'),label(110,18,d['y_label'])]
    series = list(dict.fromkeys(r.get('series','') for r in rows))
    colors = ('#176c72','#435fa1','#a04a28','#586e31','#68488b','#555')
    previous = {}
    for r in rows:
        s = r.get('series','')
        color = colors[series.index(s) % len(colors)]
        if r['y'] is None:
            previous.pop(s,None)
            continue
        px, py = x(r['x']), y(r['y'])
        if t == 'line' and s in previous:
            qx,qy = previous[s]
            body.append(f'<line x1="{qx:.4f}" y1="{qy:.4f}" x2="{px:.4f}" y2="{py:.4f}" stroke="{color}" stroke-width="1.8"/>')
        previous[s] = px,py
        info = f"{r['id']}; x={r['x']}; y={r['y']}; series={s or 'not supplied'}"
        if t == 'interval':
            low,high = y(r['low']),y(r['high'])
            body.extend([line(px,low,px,high),line(px-4,low,px+4,low),line(px-4,high,px+4,high)])
            info += f"; low={r['low']}; high={r['high']}"
        body.append(f'<circle cx="{px:.4f}" cy="{py:.4f}" r="4" style="fill:{color};stroke:{color}"{attr(r["id"])}><title>{e(info)}</title></circle>')
    caption = ('Supplied order within each series; missing y breaks the line. ' if t == 'line' else '')
    if t == 'interval':
        caption += 'Supplied interval definition: ' + d['interval_definition'] + '. '
    caption += f'{len(valid)} of {len(rows)} supplied records have numeric y. No model fitting or imputation.'
    legend = '<p class="component-legend">' + ' · '.join(f'<span><i style="background:{colors[i%len(colors)]}"></i>{e(s or "Unspecified series")}</span>' for i,s in enumerate(series)) + '</p>'
    return legend + figure(''.join(body),caption) + exact(rows,table)

def matrix(d,table):
    rows, cols, values = d['rows'],d['columns'],d['values']
    finite = [v for row in values for v in row if v is not None]
    color = scale(finite,0,4)[0] if finite else lambda v: 0
    missing = d.get('mode','value') == 'missing'
    body = []
    for rid, row in zip(rows,values):
        cells = []
        for v in row:
            cls = 'matrix-missing' if v is None else ('matrix-present' if missing else f'matrix-level-{round(color(v))}')
            value = 'Missing' if v is None else ('Present' if missing else v)
            cells.append(f'<td class="{cls}"><span class="word">{e(value)}</span></td>')
        body.append(f'<tr{attr(rid)}><th scope="row">{e(rid)}</th>{"".join(cells)}</tr>')
    caption = 'Missingness (null is missing; zero is present)' if missing else f'Numeric matrix · {d["units"]}'
    if finite and not missing:
        caption += f' · observed range {min(finite)} to {max(finite)}; color is display-only'
    # A long-form table avoids overwriting data if a column is named id or row.
    records = [{'id':rid,'column':c,'value':v} for rid,row in zip(rows,values) for c,v in zip(cols,row)]
    return (f'<div class="scroll"><table class="scientific-matrix"><caption>{e(caption)}</caption><thead><tr><th scope="col">Row</th>'
            + ''.join(f'<th scope="col">{e(c)}</th>' for c in cols)
            + '</tr></thead><tbody>' + ''.join(body) + '</tbody></table></div>' + exact(records,table))

def spans(t,d,table):
    rows = d['rows']
    if not rows:
        return '<p class="notice">No supplied intervals.</p>'
    feature = t == 'features'
    if feature:
        x,lo,hi = scale([1,d['length']],150,855)
    else:
        x,lo,hi = scale([r[k] for r in rows for k in ('start','end')],150,855)
    width = max(900, 900 + max(0,max(len(r['label']) for r in rows)-18)*7)
    shift = width-900
    h = 75+30*len(rows)
    body = [line(150+shift,28,855+shift,28),label(150+shift,18,lo),label(855+shift,18,hi,'end')]
    for i,r in enumerate(rows):
        y = 50+i*30
        left,right = x(r['start'])+shift,x(r['end'])+shift
        context = r['strand'] if feature else r['status']
        info = f"{r['label']}: {r['start']}–{r['end']} {context}"
        body.append(label(5,y+4,r['label']))
        body.append(f'<rect x="{left:.4f}" y="{y-7}" width="{max(2,right-left):.4f}" height="14" class="plot-mark"{attr(r["id"])}><title>{e(info)}</title></rect>')
        body.append(label(min(left,width-130),y+19,f"{r['start']}–{r['end']} {context}"))
    caption = (f'{d["reference_id"]} · 1-based inclusive; ' if feature else 'Supplied event status; no inferred progress; ') + d['units']
    return figure(''.join(body),caption,h,width) + exact(rows,table)

def layout(d,table):
    cells = {(r['row'],r['column']):r for r in d['rows']}
    rows = []
    for i in range(1,d['nrows']+1):
        row = [f'<th scope="row">{i}</th>']
        for j in range(1,d['ncols']+1):
            r = cells.get((i,j))
            row.append(f'<td{attr(r["id"])}><strong class="word">{e(r["id"])}</strong><br>{e(r["treatment"])}<br>{e(r["control"])}</td>' if r else '<td class="matrix-missing">Not supplied</td>')
        rows.append('<tr>'+''.join(row)+'</tr>')
    caption = f'{d["execution"].upper()} allocation · {len(cells)} of {d["nrows"]*d["ncols"]} positions supplied'
    return (f'<div class="scroll"><table class="scientific-matrix"><caption>{e(caption)}</caption><thead><tr><th scope="col">Row</th>'
            + ''.join(f'<th scope="col">{j}</th>' for j in range(1,d['ncols']+1))
            + '</tr></thead><tbody>' + ''.join(rows) + '</tbody></table></div>' + exact(d['rows'],table))

def trace(d,table):
    channels = d['channels']
    n = len(channels['A'])
    x,_,_ = scale([0,n-1],85,865)
    y,_,hi = scale([0]+[v for c in channels.values() for v in c],230,25)
    body = [line(85,230,865,230),line(85,25,85,230),
            label(80,29,hi,'end'),label(80,230,0,'end'),label(85,255,0),label(865,255,n-1,'end'),
            label(475,290,'Decoded trace index (0-based)','middle')]
    for base in 'ACGT':
        points = ' '.join(f'{x(i):.4f},{y(v):.4f}' for i,v in enumerate(channels[base]))
        body.append(f'<polyline class="plot-line trace-{base}" points="{points}"/>')
    for r in d['calls']:
        px = x(r['position'])
        info = f"{r['position']}: original {r['original']}; proposed {r['proposed']}; Q={r.get('quality')}"
        body.append(f'<line x1="{px:.4f}" y1="10" x2="{px:.4f}" y2="230" stroke="#aab4bf" stroke-dasharray="2 4"><title>{e(info)}</title></line>')
        body.append(label(px,18,r['original'],'middle'))
    legend = '<p class="component-legend">A (green) · C (blue) · G (black) · T (red). Original calls above; proposed calls and quality below.</p>'
    caption = f'{d["sample_id"]} · supplied decoded trace: {d["source"]}; intensity in supplied units; no inferred calls or smoothing.'
    return legend + figure(''.join(body),caption,310) + exact(d['calls'],table,'Original and proposed base calls')

def tree(d,table):
    nodes = d['nodes']
    children = defaultdict(list)
    root = next(n['id'] for n in nodes if n['parent'] is None)
    for n in nodes:
        if n['parent'] is not None:
            children[n['parent']].append(n['id'])
    order, depths, queue = [], {root:0}, deque([root])
    while queue:
        current = queue.popleft()
        order.append(current)
        for child in children[current]:
            depths[child] = depths[current]+1
            queue.append(child)
    ys = {}
    # Depth-first leaf ordering keeps subtrees contiguous; no topology inferred.
    stack, leaf = [root], 0
    while stack:
        node = stack.pop()
        if children[node]:
            stack.extend(reversed(children[node]))
        else:
            ys[node] = 30+leaf*28
            leaf += 1
    for node in reversed(order):
        if children[node]:
            ys[node] = (ys[children[node][0]]+ys[children[node][-1]])/2
    maxdepth = max(depths.values())
    width = max(900, 80+maxdepth*95+max(len(n['label']) for n in nodes)*9)
    xs = {i:30+depth*95 for i,depth in depths.items()}
    body = []
    for n in nodes:
        i,p = n['id'],n['parent']
        if p is not None:
            body.extend([line(xs[p],ys[p],xs[p],ys[i]),line(xs[p],ys[i],xs[i],ys[i])])
        info = f"{n['label']}; id={i}; supplied branch length={n.get('length')}"
        body.append(f'<circle cx="{xs[i]}" cy="{ys[i]:.4f}" r="4" class="plot-mark"{attr(i)}><title>{e(info)}</title></circle>')
        body.append(label(xs[i]+7,ys[i]-7,n['label']))
    return figure(''.join(body),f'Supplied rooted topology · {d["source"]} · cladogram, not branch-length scaled',max(90,leaf*28+40),width) + exact(nodes,table)

def render_component(c,table):
    validate_component(c)
    t,d = c['type'],c['data']
    size = (len(d['rows'])*len(d['columns']) if t=='matrix' else
            len(d['channels']['A']) if t=='trace' else len(d['nodes']) if t=='tree' else len(d['rows']))
    if size > REGISTRY[t]['limit'] or (t=='table' and sum(len(r) for r in d['rows'])>100000):
        body = f'<p class="notice">Display unavailable: {size} supplied records/cells/indices exceed the display budget. Complete data retained in report JSON; no records discarded.</p>'
    elif t == 'table':
        body = table(d['rows'],c['title'],d.get('columns'))
    elif t == 'matrix':
        body = matrix(d,table)
    elif t in ('scatter','line','interval'):
        body = plot(t,d,table)
    elif t in ('features','timeline'):
        body = spans(t,d,table)
    elif t == 'layout':
        body = layout(d,table)
    elif t == 'trace':
        body = trace(d,table)
    else:
        body = tree(d,table)
    group = f' data-selection-group="{e(c["selection_group"])}"' if 'selection_group' in c else ''
    return f'<div class="scientific-component"{group}><h3>{e(c["title"])}</h3>{body}</div>'
