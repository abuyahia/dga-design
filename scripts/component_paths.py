"""Locate component packages: single components and composites live side by side in final/."""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
COMPONENT_ROOTS = ('final/components', 'final/s-components')
ARCHIVE = ROOT / 'archive'
ARCHIVED_FOLDERS = ('partials', 'products', 'sections', 'templates')


def source_path(name):
    """Return the source file of a repository path. Archived folders keep their old names in built sites."""
    return (ARCHIVE if Path(name).parts[0] in ARCHIVED_FOLDERS else ROOT) / name


def component_path(name):
    """Return the package path from the repository root. Built sites use the same path."""
    for folder in COMPONENT_ROOTS:
        if (ROOT / folder / name).is_dir():
            return f'{folder}/{name}'
    raise ValueError(f'Unknown component: {name}')


def runtime_source(name, initializer):
    """Wrap an ES module component as one classic script, so pages also work from file://."""
    source = (ROOT / component_path(name) / f'{name}.js').read_text()
    return '(function () {\n' + source.replace('export function ' + initializer, 'function ' + initializer) + '\n' + initializer + '();\n})();\n'
