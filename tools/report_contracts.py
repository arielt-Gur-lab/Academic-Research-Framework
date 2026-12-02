"""Presentation contracts; never infer scientific measurements."""
from __future__ import annotations
import math

def require(ok, message):
    if not ok:
        raise ValueError(message)

def number(value):
    try:
        return type(value) in (int, float) and math.isfinite(value)
    except OverflowError:
        return False

def text(value):
    return isinstance(value, str) and bool(value.strip())

def records(value):
    require(isinstance(value, list) and all(isinstance(r, dict) for r in value), 'rows must be objects')

def labels(value):
    return isinstance(value, list) and bool(value) and all(text(v) for v in value) and len(set(value)) == len(value)

def validate_component(c):
    from report_components import REGISTRY
    require(isinstance(c, dict), 'component must be an object')
    require(text(c.get('type')) and c['type'] in REGISTRY, 'unsupported component; preserve native evidence and use a table')
    require(text(c.get('title')), 'component title required')
    d = c.get('data')
    require(isinstance(d, dict), 'component data must be an object')
    t = c['type']
    if t == 'matrix':
        for key in ('rows', 'columns'):
            require(labels(d.get(key)), 'matrix labels must be nonempty unique strings')
        v = d.get('values')
        require(isinstance(v, list) and len(v) == len(d['rows']), 'matrix row count mismatch')
        require(all(isinstance(r, list) and len(r) == len(d['columns']) for r in v), 'matrix column count mismatch')
        require(all(x is None or number(x) for r in v for x in r), 'matrix values must be finite numbers or null')
        require(text(d.get('units')), 'matrix units required')
        require(d.get('mode', 'value') in ('value', 'missing'), 'matrix mode must be value or missing')
    elif t in ('scatter', 'line', 'interval', 'timeline', 'features', 'layout', 'table'):
        records(d.get('rows'))
        if t == 'table':
            cols = d.get('columns')
            require(cols is None or labels(cols), 'table columns must be unique strings')
            require(not d['rows'] or all(r for r in d['rows']), 'table rows cannot be empty objects')
        if t in ('scatter', 'line', 'interval'):
            require(text(d.get('x_label')) and text(d.get('y_label')), 'axis labels including units required')
            if t == 'interval':
                require(text(d.get('interval_definition')), 'interval definition required; supplied bounds only')
            for r in d['rows']:
                require(text(r.get('id')), 'plot record id must be a nonempty string')
                require('y' in r and number(r.get('x')) and (r['y'] is None or number(r['y'])), 'plot x must be finite; y finite or null')
                require('series' not in r or text(r['series']), 'series must be a nonempty string')
                if t == 'interval':
                    if r['y'] is not None:
                        require(number(r.get('low')) and number(r.get('high')) and r['low'] <= r['y'] <= r['high'], 'invalid supplied interval bounds')
                    else:
                        require(r.get('low') is None and r.get('high') is None, 'bounds without estimate are unsupported; use table')
        if t in ('features', 'timeline'):
            require(text(d.get('units')), 'coordinate/time units required')
            if t == 'features':
                require(type(d.get('length')) is int and number(d['length']) and d['length'] > 0, 'positive finite sequence length required')
                require(text(d.get('reference_id')) and d.get('coordinates') == '1-based-inclusive', 'reference ID and 1-based-inclusive coordinates required')
            for r in d['rows']:
                require(text(r.get('id')) and text(r.get('label')), 'feature/event id and label required')
                require(number(r.get('start')) and number(r.get('end')) and r['start'] <= r['end'], 'invalid interval coordinates')
                if t == 'features':
                    require(type(r['start']) is int and type(r['end']) is int and 1 <= r['start'] <= r['end'] <= d['length'], 'feature outside reference')
                    require(r.get('strand') in ('+', '-', 'unknown'), 'explicit feature strand required')
                else:
                    require(text(r.get('status')), 'timeline status required; no inferred completion')
        if t == 'layout':
            require(d.get('execution') in ('proposed', 'executed'), 'layout must distinguish proposed/executed')
            require(all(type(d.get(k)) is int and 1 <= d[k] <= 48 for k in ('nrows', 'ncols')), 'layout dimensions must be 1..48')
            positions = []
            for r in d['rows']:
                require(text(r.get('id')) and text(r.get('treatment')) and text(r.get('control')), 'layout requires id, treatment and explicit control role')
                require(all(type(r.get(k)) is int and 1 <= r[k] <= d[n] for k,n in (('row','nrows'),('column','ncols'))), 'layout position out of bounds')
                positions.append((r['row'], r['column']))
            require(len(set(positions)) == len(positions), 'duplicate layout position')
    elif t == 'trace':
        require(text(d.get('sample_id')) and text(d.get('source')), 'trace sample ID and decoded source required')
        channels = d.get('channels')
        require(isinstance(channels, dict) and set(channels) == set('ACGT'), 'actual decoded A/C/G/T channels required')
        require(all(isinstance(v, list) and v and all(number(x) and x >= 0 for x in v) for v in channels.values()), 'trace channels must be nonnegative finite arrays')
        require(len({len(v) for v in channels.values()}) == 1, 'trace channel lengths differ')
        records(d.get('calls'))
        previous = -1
        for r in d['calls']:
            require(type(r.get('position')) is int and previous < r['position'] < len(channels['A']), 'trace positions must increase and lie within channels (0-based)')
            previous = r['position']
            require(r.get('original') in list('ACGTRYSWKMBDHVN') and 'proposed' in r and r['proposed'] in [None,*'ACGTRYSWKMBDHVN'], 'invalid or missing original/proposed base call')
            require(r.get('quality') is None or (number(r['quality']) and r['quality'] >= 0), 'quality must be nonnegative or null')
    elif t == 'tree':
        records(d.get('nodes'))
        require(text(d.get('source')), 'supplied topology source required')
        nodes = d['nodes']
        require(nodes and len(nodes) <= 10000, 'tree needs 1..10000 nodes')
        ids = [n.get('id') for n in nodes]
        require(all(text(i) for i in ids) and len(set(ids)) == len(ids), 'tree IDs must be unique strings')
        parents = {n['id']: n.get('parent') for n in nodes}
        require(all('parent' in n for n in nodes) and sum(p is None for p in parents.values()) == 1, 'tree requires exactly one explicit root')
        for n in nodes:
            require(text(n.get('label')), 'tree label required')
            require(n['parent'] is None or (text(n['parent']) and n['parent'] in parents), 'tree parent absent')
            require(n.get('length') is None or (number(n['length']) and n['length'] >= 0), 'branch length must be nonnegative or null')
        done = set()
        for node in ids:
            seen, key = set(), node
            while key is not None and key not in done:
                require(key not in seen, 'cyclic tree topology')
                seen.add(key)
                key = parents[key]
            done.update(seen)
    require('selection_group' not in c or text(c['selection_group']), 'selection_group must be a string')
    if 'selection_group' in c:
        if t == 'table':
            require(all(text(r.get('id')) for r in d['rows']) and (d.get('columns') is None or 'id' in d['columns']), 'linked table requires displayed string IDs')
        require(t != 'trace', 'trace selection group is unsupported; link using a separate sample table')
    return c
