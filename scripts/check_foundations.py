"""Compare token.css with the official Foundations values of Platforms Code.

The official values are a copy of the Figma variables and styles (official-values.json). The accepted
differences, each with its reason, are in accepted-differences.json. The check fails on any other difference,
and on an accepted one that is no longer there.
"""
import json
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
BASE = ROOT / 'final/t-components/foundations'
PALETTES = {'Neutral': 'gray', 'Primary-SA-Flag': 'sa', 'Secondary-Gold': 'gold', 'Tertiary-Lavendar': 'lavender',
            'Red': 'error', 'Yellow': 'warning', 'Blue': 'info', 'Green': 'success'}
ALPHAS = {'alpha-white': 'color-white-alpha', 'alpha-black': 'color-black-alpha', 'alpha-600-primary': 'sa-600-alpha',
          'alpha-yellow': 'warning-600-alpha', 'alpha-red': 'error-600-alpha', 'alpha-blue': 'info-600-alpha', 'alpha-green': 'success-600-alpha'}
WEIGHTS = {'regular': ('font-weight-body', '400'), 'medium': ('font-weight-medium', '500'), 'semibold': ('font-weight-semibold', '600'), 'bold': ('font-weight-heading', '700')}


def read_tokens(path=ROOT / 'token.css'):
    """Every token of :root with its aliases replaced by the final value."""
    css = re.sub(r'/\*.*?\*/', '', path.read_text(), flags=re.S)
    raw = {}
    for name, value in re.findall(r'(--[\w-]+)\s*:\s*([^;]+);', css):
        raw.setdefault(name, ' '.join(value.split()))

    def resolve(value, active=()):
        return re.sub(r'var\((--[\w-]+)\)', lambda m: resolve(raw[m[1]], (*active, m[1])) if m[1] in raw and m[1] not in active else m[0], value)
    return {name: resolve(value) for name, value in raw.items()}


def colour(value):
    """#rrggbb, and the alpha in percent when it is not solid."""
    value = value.strip().lower()
    short = re.fullmatch(r'#([0-9a-f]{3})', value)
    if short:
        value = '#' + ''.join(c * 2 for c in short[1])
    numbers = re.fullmatch(r'rgba?\(([^)]*)\)', value)
    if numbers:
        red, green, blue, *alpha = [float(part) for part in re.split(r'[ ,/]+', numbers[1].strip())]
        value = '#%02x%02x%02x' % (int(red), int(green), int(blue)) + ('%02x' % round(alpha[0] * 255) if alpha and alpha[0] < 1 else '')
    full = re.fullmatch(r'(#[0-9a-f]{6})([0-9a-f]{2})?', value)
    if not full:
        return value
    return full[1] + (f' {round(int(full[2], 16) / 2.55)}%' if full[2] and full[2] != 'ff' else '')


def shadow(value):
    """The layers of a box-shadow in one spelling, whatever their order."""
    layers = []
    for layer in re.split(r',(?![^(]*\))', value):
        paint = re.search(r'rgba?\([^)]*\)|#[0-9a-fA-F]+', layer)[0]
        numbers = [float(n.replace('px', '')) for n in layer.replace(paint, '').split()]
        layers.append('/'.join(f'{n:g}' for n in (numbers + [0, 0])[:4]) + ' ' + colour(paint))
    return ' + '.join(sorted(layers))


def pairs(official):
    """(group, token, official value) for everything that has one place in token.css."""
    first = {name: {key: values[0] for key, values in part['variables'].items()} for name, part in official['collections'].items()}
    px = lambda number: f'{number:g}px'
    for name, value in first['Primitives'].items():
        kind, *path = name.split('/')
        if kind == 'Colors' and path[0] in PALETTES:
            yield 'palette', f'--{PALETTES[path[0]]}-{path[1].split("-")[0]}', colour(value)
        elif kind == 'Colors' and path[0] == 'Base':
            yield 'base colour', f'--{path[1]}', colour(value)
        elif kind == 'Colors' and path[0] == 'Alpha':
            family, step = path[1].lower().rsplit('-', 1)
            if step != '100':  # a solid colour: the palette has it
                yield 'transparent colour', f'--{ALPHAS[family]}-{step}', colour(value)
        elif kind == 'Spacing' and value <= 256:  # larger steps are the widths
            yield 'spacing', f'--space-{value}', px(value)
    for name, value in first['Spacing'].items():
        if name.startswith('Global/'):
            yield 'spacing name', '--' + name.split('/')[1], px(value)
    for name, value in first['Widths'].items():
        yield 'width', '--' + name.split('/')[1], px(value)
    for name, value in first['Radius'].items():
        yield 'radius', '--' + name.split('/')[1], px(value)
    yield 'container', '--container-max-width', px(first['Containers']['container-max-width-desktop'])
    for side in ('desktop', 'mobile'):
        yield 'container', f'--container-padding-{side}', px(first['Containers'][f'container-padding-{side}'])
    for name, (size, line, tracking) in official['text_styles'].items():
        step = name.lower().replace(' ', '-')
        yield 'type', f'--fs-{step}', px(size)
        yield 'type', f'--lh-{step}', px(line)
        yield 'type', f'--trk-{step}', f'{tracking:g}em' if tracking else '0'
    for token, weight in WEIGHTS.values():
        yield 'type', '--' + token, weight
    for name, layers in official['shadows'].items():
        yield 'shadow', '--' + name, shadow(', '.join(f'{x}px {y}px {blur}px {spread}px {paint}' for x, y, blur, spread, paint in layers))
    for name, value in official['blurs'].items():
        yield 'blur', '--' + name.replace('backdrop', 'bd'), px(value)
    for angle, start, end in official['drawn_gradients']:
        yield 'gradient', f'--grad-sa-{start}-{end}-{str(angle).replace(".", "-")}', f'linear-gradient({angle}deg, {colour(first["Primitives"]["Colors/Primary-SA-Flag/" + {"600": "600-primary"}.get(start, start)])} 0%, {colour(first["Primitives"]["Colors/Primary-SA-Flag/" + {"600": "600-primary"}.get(end, end)])} 100%)'
    for device, grid in official['drawn_grids'].items():
        for part, short in (('columns', 'cols'), ('gutter', 'gutter'), ('margin', 'margin'), ('container', 'container')):
            yield 'grid', f'--grid-{device}-{short}', str(grid[part]) if part == 'columns' else px(grid[part])


def compare(tokens=None, official=None):
    """One row for each official value: (group, token, official value, our value or None)."""
    tokens = read_tokens() if tokens is None else tokens
    official = json.loads((BASE / 'official-values.json').read_text()) if official is None else official
    rows = []
    for group, token, expected in pairs(official):
        ours = tokens.get(token)
        if ours is not None:
            ours = shadow(ours) if group == 'shadow' else colour(ours) if 'colour' in group or group == 'palette' else ours
        rows.append((group, token, expected, ours))
    return rows


def problems(rows, accepted):
    """What needs a person: new differences, and accepted ones that changed or went away."""
    found = {token: {'official': expected, 'ours': ours} for _, token, expected, ours in rows if expected != ours}
    known = {token: item for item in accepted for token in item['tokens']}
    result = [f'{token}: official {value["official"]}, ours {value["ours"] or "missing"}' for token, value in found.items() if token not in known]
    result += [f'{token}: no longer differs, remove it from accepted-differences.json' for token in known if token not in found]
    for token, item in known.items():
        if token in found and item['tokens'][token] != found[token]['ours']:
            result.append(f'{token}: accepted as {item["tokens"][token] or "missing"}, now {found[token]["ours"] or "missing"}')
    return result


def not_compared(official):
    """Official variables with no single token of ours: counted, so the result never looks wider than it is."""
    parts = official['collections']
    return {
        'theme colours by role, light and dark': len(parts['Themes']['variables']),
        'spacing of single components': sum(not name.startswith('Global/') for name in parts['Spacing']['variables']),
        'tablet and mobile values of type and spacing': sum(len(set(map(str, values))) > 1 for part in ('Typography', 'Spacing') for values in parts[part]['variables'].values()),
    }


def main():
    official = json.loads((BASE / 'official-values.json').read_text())
    accepted = json.loads((BASE / 'accepted-differences.json').read_text())['differences']
    rows = compare(official=official)
    groups = {}
    for group, _, expected, ours in rows:
        count = groups.setdefault(group, [0, 0, 0])
        count[0 if expected == ours else 2 if ours is None else 1] += 1
    print(f'{"":20}same  different  missing')
    for group, (same, different, missing) in groups.items():
        print(f'{group:20}{same:4}{different:11}{missing:9}')
    print('Not compared: ' + '; '.join(f'{name} ({count})' for name, count in not_compared(official).items()))
    found = problems(rows, accepted)
    print('\n'.join(['', 'Not accepted:', *found]) if found else '\nEvery difference is an accepted one.')
    return 1 if found else 0


if __name__ == '__main__':
    sys.exit(main())
