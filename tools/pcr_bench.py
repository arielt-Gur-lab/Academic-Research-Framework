"""Deterministic preparation of an already-defined PCR experiment (stdlib only)."""
from __future__ import annotations

from collections import Counter
from decimal import Decimal, InvalidOperation, localcontext


def number(value, name, *, zero=False):
    if isinstance(value, bool) or not isinstance(value, (str, int, float)):
        raise ValueError(f"{name}: supply a finite decimal")
    try:
        out = Decimal(str(value))
    except InvalidOperation as exc:
        raise ValueError(f"{name}: invalid decimal") from exc
    if not out.is_finite() or out < 0 or (not zero and out == 0):
        raise ValueError(f"{name}: must be {'nonnegative' if zero else 'positive'} and finite")
    if out.adjusted() > 9 or out.as_tuple().exponent < -9 or len(out.as_tuple().digits) > 18:
        raise ValueError(f'{name}: supported precision is at most 9 decimal places and 18 significant digits, below 1e10')
    return out


def integer(value, name, minimum=1, maximum=10000):
    if type(value) is not int or not minimum <= value <= maximum:
        raise ValueError(f"{name}: integer {minimum}..{maximum} required")
    return value


def text(value, name):
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"{name}: nonempty text required; identifiers are not coerced")
    if len(value) > 300 or any(ord(c) < 32 for c in value):
        raise ValueError(f"{name}: single-line text of at most 300 characters required")
    return value


def boolean(value, name):
    if type(value) is not bool:
        raise ValueError(f"{name}: boolean required")
    return value


def fields(value, allowed, name):
    if not isinstance(value, dict) or set(value) - set(allowed.split()):
        raise ValueError(f"{name}: object required; unknown fields are not accepted")


def decimal_text(value):
    return format(value.normalize(), 'f')


def prepare(data):
    # Explicit context makes arithmetic independent of the embedding caller's precision.
    with localcontext() as context:
        context.prec = 64
        return _prepare(data)


def _prepare(data):
    fields(data, 'experiment synthetic programs recipes groups ntc_overrides excess_percent strip_size mix_programs share_mixes gel language labels results', 'experiment')
    title = text(data.get('experiment'), 'experiment')
    synthetic = boolean(data.get('synthetic', False), 'synthetic')
    excess = number(data.get('excess_percent'), 'excess_percent', zero=True)
    if excess > 100:
        raise ValueError('excess_percent exceeds supported 100% bound')
    size = integer(data.get('strip_size', 8), 'strip_size', maximum=24)
    mixed = boolean(data.get('mix_programs', False), 'mix_programs')
    shared = boolean(data.get('share_mixes', True), 'share_mixes')
    language = text(data.get('language', 'en'), 'language')
    labels = data.get('labels', {})
    if not isinstance(labels, dict):
        raise ValueError('labels must be an object')
    for key, value in labels.items():
        text(key, 'label key'); text(value, 'label')
    results = boolean(data.get('results', False), 'results')
    programs = data.get('programs')
    if not isinstance(programs, dict) or not programs:
        raise ValueError('programs required')
    for pid, program in programs.items():
        text(pid, 'program ID')
        fields(program, 'blocks total_cycles', 'program')
        blocks = program.get('blocks')
        if not isinstance(blocks, list) or not blocks:
            raise ValueError('thermal blocks required')
        cycles = 0
        for block in blocks:
            fields(block, 'name repeats cycling steps', 'block')
            text(block.get('name'), 'block name')
            repeats = integer(block.get('repeats'), 'block repeats', maximum=1000)
            cycling = boolean(block.get('cycling'), 'cycling')
            if cycling:
                cycles += repeats
            elif repeats != 1:
                raise ValueError('noncycling blocks must have one repeat')
            if not isinstance(block.get('steps'), list) or not block['steps']:
                raise ValueError('block steps required')
            for step in block['steps']:
                fields(step, 'temperature_c seconds hold', 'step')
                temperature = number(step.get('temperature_c'), 'temperature_c', zero=True)
                if temperature > 110:
                    raise ValueError('temperature outside supported 0..110 C range')
                hold = boolean(step.get('hold', False), 'hold')
                if hold:
                    if cycling or step.get('seconds') is not None or block is not blocks[-1] or step is not block['steps'][-1]:
                        raise ValueError('indefinite hold must be the final noncycling step, without seconds')
                else:
                    number(step.get('seconds'), 'seconds')
        if cycles != integer(program.get('total_cycles'), 'total_cycles'):
            raise ValueError('total_cycles must equal sum of cycling block repeats')
    recipes = data.get('recipes')
    if not isinstance(recipes, dict) or not recipes:
        raise ValueError('recipes required')
    parsed = {}
    pair_defs = {}
    for rid, recipe in recipes.items():
        text(rid, 'recipe ID')
        fields(recipe, 'primer_pair gene forward reverse reaction_ul template_ul components', 'recipe')
        for field in ('primer_pair', 'gene', 'forward', 'reverse'):
            text(recipe.get(field), field)
        pair = recipe['primer_pair']
        definition = (recipe['gene'], recipe['forward'], recipe['reverse'])
        if pair in pair_defs and pair_defs[pair] != definition:
            raise ValueError('conflicting definitions for one primer pair')
        pair_defs[pair] = definition
        volume = number(recipe.get('reaction_ul'), 'reaction_ul')
        template = number(recipe.get('template_ul'), 'template_ul')
        components = recipe.get('components')
        if not isinstance(components, list) or not components:
            raise ValueError('components required, including explicit water if used')
        total, seen, signature, output_components = Decimal(0), set(), [], []
        for c in components:
            fields(c, 'name stock_value stock_unit volume_ul', 'component')
            name = text(c.get('name'), 'component name')
            if name in seen:
                raise ValueError('duplicate component')
            seen.add(name)
            unit = text(c.get('stock_unit'), 'stock_unit')
            stock = number(c.get('stock_value'), 'stock_value')
            vol = number(c.get('volume_ul'), 'volume_ul', zero=True)
            total += vol
            signature.append((name, decimal_text(stock), unit, decimal_text(vol)))
            output_components.append(dict(name=name, stock_value=decimal_text(stock), stock_unit=unit, volume_ul=decimal_text(vol)))
        if total + template != volume:
            raise ValueError(f'{rid}: mix plus separately added template/water must equal reaction volume exactly')
        signature = (pair, decimal_text(volume), decimal_text(template), tuple(sorted(signature)))
        parsed[rid] = dict(signature=signature, components=output_components, mix_ul=decimal_text(total),
                           template_ul=decimal_text(template), reaction_ul=decimal_text(volume))
    groups = data.get('groups')
    if not isinstance(groups, list) or not groups:
        raise ValueError('explicit reaction groups required')
    reactions, combos, identities = [], {}, set()
    for group_index, group in enumerate(groups):
        fields(group, 'recipe program samples replicates kind', 'group')
        rid, pid = group.get('recipe'), group.get('program')
        if rid not in recipes or pid not in programs:
            raise ValueError('unknown recipe or program')
        kind = group.get('kind', 'sample')
        if kind not in ('sample', 'positive'):
            raise ValueError('group kind must be sample or positive; NTCs use ntc_overrides')
        samples = group.get('samples')
        if not isinstance(samples, list) or not samples:
            raise ValueError('samples must explicitly list codes or null writing slots')
        replicates = integer(group.get('replicates'), 'replicates')
        pair = recipes[rid]['primer_pair']
        combo = (pair, pid)
        if combo in combos and parsed[combos[combo]]['signature'] != parsed[rid]['signature']:
            raise ValueError('one primer-pair/program has conflicting recipes; separate experiments required')
        combos[combo] = rid
        for slot, sample in enumerate(samples):
            if sample is not None:
                text(sample, 'sample code')
            elif kind == 'positive':
                raise ValueError('positive control requires a label')
            for rep in range(1, replicates + 1):
                identity = (pair, pid, kind, sample if sample is not None else (group_index, slot), rep)
                if identity in identities:
                    raise ValueError('duplicate reaction identity; specify replicates explicitly')
                identities.add(identity)
                reactions.append(dict(recipe=rid, program=pid, primer_pair=pair, sample=sample, replicate=rep, kind=kind))
                if len(reactions) > 10000:
                    raise ValueError('at most 10000 reactions supported')
    overrides = {}
    if not isinstance(data.get('ntc_overrides', []), list):
        raise ValueError('ntc_overrides must be a list')
    for override in data.get('ntc_overrides', []):
        fields(override, 'primer_pair program count', 'NTC override')
        combo = (override.get('primer_pair'), override.get('program'))
        if combo not in combos or combo in overrides:
            raise ValueError('unknown or duplicate NTC override')
        overrides[combo] = integer(override.get('count'), 'NTC count', minimum=0)
    for (pair, pid), rid in combos.items():
        for rep in range(1, overrides.get((pair, pid), 1) + 1):
            reactions.append(dict(recipe=rid, program=pid, primer_pair=pair, sample='NTC', replicate=rep, kind='ntc'))
    if len(reactions) > 10000:
        raise ValueError('at most 10000 reactions including controls supported')
    # Preserve declared program order and within-program input order; controls follow samples.
    reactions.sort(key=lambda r: list(programs).index(r['program']))
    strips, mixes, mix_ids = [], [], {}
    for index, r in enumerate(reactions, 1):
        r['tube'] = index
        parsed_recipe = parsed[r['recipe']]
        signature = parsed_recipe['signature'] if shared else (r['recipe'], r['program'])
        if signature not in mix_ids:
            mix_ids[signature] = len(mixes) + 1
            mixes.append(dict(id=len(mixes) + 1, recipes=[], tubes=[], count=0, **{k:v for k,v in parsed_recipe.items() if k != 'signature'}))
        r['mix'] = mix_ids[signature]
        mix = mixes[r['mix'] - 1]
        mix['tubes'].append(index)
        if r['recipe'] not in mix['recipes']:
            mix['recipes'].append(r['recipe'])
        mix['count'] += 1
        if not strips or len(strips[-1]['positions']) == size or (not mixed and strips[-1]['programs'] != [r['program']]):
            strips.append(dict(id=len(strips) + 1, programs=[], positions=[]))
        strip = strips[-1]
        if r['program'] not in strip['programs']:
            strip['programs'].append(r['program'])
        strip['positions'].append(index)
    for strip in strips:
        strip['positions'] += ['-'] * (size - len(strip['positions']))
    for mix in mixes:
        scale = Decimal(mix['count']) * (1 + excess / 100)
        mix['reaction_equivalents'] = decimal_text(scale)
        mix['total_mix_ul'] = decimal_text(Decimal(mix['mix_ul']) * scale)
        mix['components'] = [{**c, 'total_ul': decimal_text(Decimal(c['volume_ul']) * scale)} for c in mix['components']]
    gel = data.get('gel')
    fields(gel, 'row_capacities marker_lanes marker_label', 'gel')
    capacities = gel.get('row_capacities')
    if not isinstance(capacities, list) or not capacities:
        raise ValueError('actual gel row_capacities required')
    capacities = [integer(c, 'gel row capacity', maximum=1000) for c in capacities]
    markers = gel.get('marker_lanes', [[] for _ in capacities])
    if not isinstance(markers, list) or len(markers) != len(capacities):
        raise ValueError('marker_lanes must have one list per gel row')
    if any(markers):
        text(gel.get('marker_label'), 'marker_label')
    rows, next_tube = [], 1
    for row, (capacity, lanes) in enumerate(zip(capacities, markers), 1):
        if not isinstance(lanes, list):
            raise ValueError('marker lanes must be lists')
        for lane in lanes:
            integer(lane, 'marker lane', maximum=capacity)
        if len(set(lanes)) != len(lanes):
            raise ValueError('duplicate marker lane')
        allocated = []
        tube_ids = []
        for lane in range(1, capacity + 1):
            if lane in lanes:
                allocated.append('M')
            elif next_tube <= len(reactions):
                allocated.append(next_tube); tube_ids.append(next_tube); next_tube += 1
            else:
                allocated.append('-')
        rows.append(dict(row=row, capacity=capacity, lanes=allocated, first=tube_ids[0] if tube_ids else None, last=tube_ids[-1] if tube_ids else None))
    if next_tube <= len(reactions):
        raise ValueError('gel capacity after reserved marker lanes is insufficient')
    key = [{'tube': r['tube'], 'sample': ('Positive: ' + r['sample']) if r['kind'] == 'positive' else r['sample']} for r in reactions]
    output = dict(status='VALIDATED_PLAN', experiment=title, synthetic=synthetic, language=language, labels=labels,
                  excess_percent=decimal_text(excess), reaction_count=len(reactions), counts=dict(Counter(r['kind'] for r in reactions)),
                  reactions=reactions, mixes=mixes, strips=strips, sample_key=key, gel_rows=rows,
                  marker_label=gel.get('marker_label'), results=results,
                  limitations=['Arithmetic and allocation checks only; scientific conditions are supplied, not optimized or experimentally validated.'])
    validate_mapping(output)
    return output


def validate_mapping(output):
    """Independent coverage checks; called before presenting a plan."""
    expected = list(range(1, output['reaction_count'] + 1))
    for actual in ([r['tube'] for r in output['reactions']], [r['tube'] for r in output['sample_key']],
                   [n for s in output['strips'] for n in s['positions'] if n != '-'],
                   [n for row in output['gel_rows'] for n in row['lanes'] if type(n) is int],
                   sorted(n for m in output['mixes'] for n in m['tubes'])):
        if actual != expected:
            raise ValueError('tube coverage/order mismatch')
    for mix in output['mixes']:
        if len(mix['tubes']) != mix['count'] or sum(Decimal(c['total_ul']) for c in mix['components']) != Decimal(mix['total_mix_ul']):
            raise ValueError('mix count or volume mismatch')
