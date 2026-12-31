"""Shared showcase shell (sidebar menu) for generated component index pages.

The menu itself lives in final/components/_showcase/showcase.js. Reference fixtures
that tests measure at exact viewport widths must stay outside this shell.
"""

SHELL_SCRIPT = '<script src="../../../components/_showcase/showcase.js" defer></script>'
# Shell and menu only: the page keeps its own base styles.
SHELL_HEAD = '<link rel="stylesheet" href="../../../components/_showcase/shell.css">' + SHELL_SCRIPT
# Adds the reset and the .variant/.showcase helpers; link before component styles.
SHOWCASE_HEAD = '<link rel="stylesheet" href="../../../components/_showcase/showcase.css">' + SHELL_SCRIPT


def shell_body(component, content, title=''):
    """Wrap page content in the shared shell.

    Without `title`, content brings its own main and h1. With `title`, showcase.js
    adds the shared header, so content is placed inside the shell's main.
    """
    title_attribute = ' data-showcase-title="' + title + '"' if title else ''
    tag, attributes = ('main', ' class="page"') if title else ('div', '')
    return ('<body data-showcase data-current-component="' + component + '"' + title_attribute + '>'
            '<div data-showcase-shell><' + tag + ' data-showcase-content' + attributes + '>' + content + '</' + tag + '></div>')
