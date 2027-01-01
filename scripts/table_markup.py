"""Render the shared Table component from structured, escaped data."""
import html
import re

ID = re.compile(r'[a-z][a-z0-9-]*')
OPTIONS = ('row_headers', 'contained', 'striped', 'equal', 'caption_hidden')


def validate_table(table):
    if not isinstance(table, dict) or set(table) - {'id', 'caption', 'columns', 'rows', *OPTIONS}:
        raise ValueError('Table accepts only id, caption, columns, rows and ' + ', '.join(OPTIONS))
    if not isinstance(table.get('id'), str) or not ID.fullmatch(table['id']):
        raise ValueError('Table id must be a slug')
    if not isinstance(table.get('caption'), str) or not table['caption'].strip():
        raise ValueError('Table caption is required')
    columns = table.get('columns')
    if not isinstance(columns, list) or not columns or any(not isinstance(c, str) or not c.strip() for c in columns):
        raise ValueError('Table columns must be nonempty text')
    rows = table.get('rows')
    if not isinstance(rows, list) or not rows:
        raise ValueError('Table rows are required')
    for row in rows:
        if not isinstance(row, list) or len(row) != len(columns) or any(not isinstance(c, str) for c in row):
            raise ValueError('Every table row must have one text cell per column')
    for option in OPTIONS:
        if not isinstance(table.get(option, False), bool):
            raise ValueError('Table ' + option + ' must be a boolean')


def render_table(table, render):
    """row_headers marks the first cell of every row as th[scope=row]. caption_hidden keeps
    the caption for assistive technology when a heading above the table shows the same name."""
    validate_table(table)
    row_headers = table.get('row_headers', False)
    header_cells = ''.join(
        '<th class="table__header-cell" scope="col">{}</th>'.format(html.escape(c)) for c in table['columns']
    )
    rows = []
    for row in table['rows']:
        cells = []
        for index, value in enumerate(row):
            text = html.escape(value)
            if row_headers and index == 0:
                cells.append('<th class="table__cell table__cell--row-header" scope="row">{}</th>'.format(text))
            else:
                cells.append('<td class="table__cell"><bdi>{}</bdi></td>'.format(text))
        rows.append('      <tr class="table__row">{}</tr>'.format(''.join(cells)))
    return render('final/components/table/template.html', {
        'caption_id': table['id'] + '-caption',
        'caption': table['caption'],
        'caption_modifiers': ' sr-only' if table.get('caption_hidden') else '',
        'wrapper_modifiers': ' table-wrapper--contained' if table.get('contained') else '',
        'modifiers': (' table--striped' if table.get('striped') else '') + (' table--equal' if table.get('equal') else ''),
        'columns': ' style="--table-columns:{}"'.format(len(table['columns'])) if table.get('equal') else '',
        'header_cells': header_cells,
        'rows': '\n'.join(rows),
    }, ('header_cells', 'rows', 'columns'))
