"""Inline icons. final/icons holds the Figma export of every icon the components use (see docs/icons.md)."""
import re
from pathlib import Path

ICONS = Path(__file__).resolve().parents[1] / 'final/icons'


def icon(name, size, attributes='', kind='stroke-rounded'):
    """SVG of final/icons/<name>-<size>.svg, tagged with its Figma name; `attributes` go on the svg element.
    `kind` is the Style and Type stated in Figma: 'stroke' where the file states no Type."""
    body = re.sub(r'^<svg[^>]*>|</svg>\s*$', '', (ICONS / f'{name}-{size}.svg').read_text())
    kind = '' if name.startswith(('feedback-', 'checkbox-')) else f' data-icon-type="{kind}"'
    return f'<svg{" " + attributes if attributes else ""} data-icon="{name}"{kind} viewBox="0 0 {size} {size}" fill="none">{body}</svg>'
