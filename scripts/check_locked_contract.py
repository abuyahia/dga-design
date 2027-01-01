#!/usr/bin/env python3
"""Check that a product composes the Foundation without forking it.

Rules (see .claude/skills/category-template-builder/references/locked-contract.md):
  1. Product CSS never selects locked component classes (shell, Page Intro, Breadcrumb, Card, Button...).
     Redefining a component *token* (custom property) on the product's own containers is allowed.
  2. Product CSS declarations use tokens: no raw hex/rgb colors and no px lengths (media queries excepted).
  3. No product file is a byte copy of a Foundation file.
  4. Product templates do not hand-roll markup a Foundation component owns
     (<details>/<summary> → Accordion, <table> → Table).
  5. Locked shell files are unchanged against git HEAD (reported with --git).

Usage: python3 scripts/check_locked_contract.py <product-id> [--git]
"""
import hashlib
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LOCKED_CLASSES = (
    'nav-header', 'site-header', 'footer', 'digital-stamp', 'skip-link', 'page-intro', 'breadcrumb',
    'btn', 'card', 'service-card', 'tag', 'status-tag', 'chip', 'link', 'list', 'avatar', 'tab', 'tab-list',
    'inline-alert', 'table', 'table-wrapper', 'progress-indicator', 'text-input', 'label', 'select',
    'accordion', 'accordion-new', 'pagination', 'divider', 'table-of-contents', 'executive-profile',
)
LOCKED_SELECTOR = re.compile(r'\.(?:' + '|'.join(re.escape(x) for x in sorted(LOCKED_CLASSES, key=len, reverse=True)) + r')(?:__[a-z0-9-]+|--[a-z0-9-]+)*(?![a-z0-9_-])')
RAW_COLOR = re.compile(r'#[0-9a-fA-F]{3,8}\b|\brgba?\(|\bhsla?\(')
RAW_PX = re.compile(r'(?<![\w-])(?!0px)\d+(?:\.\d+)?px\b')
FOUNDATION_DIRS = ('final', 'styles', 'scripts', 'archive/sections', 'archive/templates', 'archive/partials')
LOCKED_SHELL = (
    'archive/templates/government/page.html', 'archive/partials/site-header', 'archive/partials/site-footer',
    'final/s-components/digital-stamp', 'final/s-components/navigation-header', 'final/s-components/footer',
    'archive/sections/page-intro', 'final/components/breadcrumb',
)


def _rules(css):
    """Yield (selector, declarations, in_media) for every rule, flattening one level of @media."""
    css = re.sub(r'/\*.*?\*/', '', css, flags=re.S)
    depth, start, stack = 0, 0, []
    for index, char in enumerate(css):
        if char == '{':
            stack.append(css[start:index].strip())
            start = index + 1
            depth += 1
        elif char == '}':
            prelude = stack.pop() if stack else ''
            body = css[start:index]
            if '{' not in body and not prelude.startswith('@'):
                yield prelude, body, any(p.startswith('@media') for p in stack)
            start = index + 1
            depth -= 1


def check_css(path):
    problems = []
    for selector, body, _ in _rules(path.read_text()):
        match = LOCKED_SELECTOR.search(selector)
        if match:
            problems.append(f'{path}: selector "{selector}" targets locked class {match.group(0)}')
        for declaration in body.split(';'):
            if ':' not in declaration:
                continue
            name, value = (part.strip() for part in declaration.split(':', 1))
            if RAW_COLOR.search(value):
                problems.append(f'{path}: raw color in "{name}: {value}" ({selector})')
            if RAW_PX.search(value):
                problems.append(f'{path}: raw px length in "{name}: {value}" ({selector})')
    return problems


def check_copies(product_root):
    foundation = {}
    for folder in FOUNDATION_DIRS:
        for file in (ROOT / folder).rglob('*'):
            if file.is_file() and file.stat().st_size > 64:
                foundation.setdefault(hashlib.sha256(file.read_bytes()).hexdigest(), file.relative_to(ROOT))
    problems = []
    for file in product_root.rglob('*'):
        if file.is_file() and file.stat().st_size > 64:
            original = foundation.get(hashlib.sha256(file.read_bytes()).hexdigest())
            if original:
                problems.append(f'{file.relative_to(ROOT)} is a copy of Foundation file {original}')
    return problems


RAW_COMPONENT_MARKUP = {
    re.compile(r'<details\b|<summary\b'): 'final/components/accordion-new (render final/components/accordion-new/item.html)',
    re.compile(r'<table\b'): 'final/components/table (scripts/table_markup.render_table)',
}


def check_markup(product_root):
    problems = []
    for file in sorted(product_root.rglob('*')):
        if file.suffix not in ('.py', '.html') or not file.is_file() or 'assets' in file.relative_to(product_root).parts:
            continue
        text = file.read_text()
        for pattern, component in RAW_COMPONENT_MARKUP.items():
            if pattern.search(text):
                problems.append(f'{file.relative_to(product_root)}: hand-rolled markup "{pattern.pattern}" — reuse {component}')
    return problems


def check_shell_git():
    result = subprocess.run(['git', 'diff', '--name-only', 'HEAD', '--', *LOCKED_SHELL], cwd=ROOT, capture_output=True, text=True)
    return [f'locked shell file changed: {line}' for line in result.stdout.split() if line]


def main(argv):
    if not argv or argv[0].startswith('-'):
        print(__doc__)
        return 2
    product_root = ROOT / 'archive/products' / argv[0]
    if not product_root.is_dir():
        print(f'Unknown product: {argv[0]}')
        return 2
    problems = []
    for css in sorted(product_root.rglob('*.css')):
        problems += check_css(css)
    problems += check_copies(product_root)
    problems += check_markup(product_root)
    if '--git' in argv:
        problems += check_shell_git()
    for problem in problems:
        print('FAIL', problem)
    print(f'{argv[0]}: {"PASS" if not problems else str(len(problems)) + " problem(s)"}')
    return 1 if problems else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
