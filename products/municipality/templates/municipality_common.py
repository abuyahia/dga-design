"""Shared markup helpers for Municipality renderers; composes Foundation classes only."""
import html
from datetime import date

try:
    from scripts.page_intro_markup import render_page_intro, detail_breadcrumb_items
except ImportError:
    from page_intro_markup import render_page_intro, detail_breadcrumb_items

GREGORIAN_MONTHS = ('يناير', 'فبراير', 'مارس', 'أبريل', 'مايو', 'يونيو', 'يوليو', 'أغسطس', 'سبتمبر', 'أكتوبر', 'نوفمبر', 'ديسمبر')
STATUS_COLORS = {'open': 'green', 'closing-soon': 'yellow', 'closed': 'red', 'analysing': 'blue', 'outcome': 'green'}
PROJECT_STAGES = (
    ('study', 'دراسة وتخطيط'),
    ('design', 'تصميم وترسية'),
    ('execution', 'قيد التنفيذ'),
    ('completed', 'مكتمل'),
)
PROJECT_STAGE_LABELS = dict(PROJECT_STAGES)
PROJECT_STAGE_COLORS = {'study': 'blue', 'design': 'yellow', 'execution': 'green', 'completed': 'ghost'}
EXTERNAL_NOTE = 'منصة خارجية — الرابط غير نشط في هذه المعاينة'
ASSET_PREFIX = 'assets/products/municipality/'


def esc(value):
    return html.escape(str(value), quote=True)


def gregorian(iso):
    value = date.fromisoformat(iso)
    return '{} {} {}م'.format(value.day, GREGORIAN_MONTHS[value.month - 1], value.year)


def date_markup(iso, hijri):
    """Hijri (Umm al-Qura, from hijri.json) and Gregorian together, machine-readable ISO."""
    if iso not in hijri:
        raise ValueError(f'Missing Hijri date for {iso}; regenerate hijri.json')
    return '<time datetime="{}">{} — {}</time>'.format(esc(iso), esc(hijri[iso]), gregorian(iso))


def status_tag(label, color, size='sm'):
    return '<span class="status-tag status-tag--{} status-tag--{}"><span class="status-tag__dot" aria-hidden="true"></span><span class="status-tag__text">{}</span></span>'.format(size, color, esc(label))


def tag(label):
    return '<span class="tag tag--sm">{}</span>'.format(esc(label))


def platform_url(page, platform_label):
    for platform in page.get('platforms', {}).values():
        if platform['label'] == platform_label:
            return platform.get('url')
    return None


def is_demo(page):
    return page.get('mode', 'demo') == 'demo'


def demo_note(page, text):
    """Demo-only explanatory note; production builds omit it."""
    return '<span class="municipality-demo-note">{}</span>'.format(esc(text)) if is_demo(page) else ''


def handoff_button(label, platform, url=None, page=None):
    """External hand-off. With a configured HTTPS URL it is a real link that announces the external
    destination; without one it uses the disabled link pattern from the Button/Link contract (no href)."""
    if url:
        return '<p class="municipality-handoff"><a class="btn btn--primary" href="{}" rel="external noopener">{} <span class="municipality-handoff__platform">({} — منصة خارجية)</span></a></p>'.format(
            esc(url), esc(label), esc(platform))
    note = '<span class="municipality-handoff__note">{}</span>'.format(EXTERNAL_NOTE) if page is None or is_demo(page) else ''
    return '<p class="municipality-handoff"><a class="btn btn--primary" role="link" aria-disabled="true">{} <span class="municipality-handoff__platform">({})</span></a>{}</p>'.format(
        esc(label), esc(platform), note)


def metadata(items):
    rows = ''.join('<div><dt>{}</dt><dd>{}</dd></div>'.format(esc(label), value) for label, value in items if value)
    return '<dl class="record-detail__metadata">{}</dl>'.format(rows) if rows else ''


def inline_alert(title, body, kind='info'):
    return '<div class="inline-alert inline-alert--{} inline-alert--color-bg"><div class="inline-alert__header"><div class="inline-alert__content"><p class="inline-alert__title">{}</p><p class="inline-alert__body">{}</p></div></div></div>'.format(kind, esc(title), esc(body))


def section(identifier, title, content, more=None):
    if not content:
        return ''
    if not more:
        return '<section class="municipality-section" aria-labelledby="{0}"><h2 id="{0}">{1}</h2>{2}</section>'.format(identifier, esc(title), content)
    link = '<a class="btn btn--secondary-outline" href="{}">{}</a>'.format(esc(more[0]), esc(more[1]))
    return '<section class="municipality-section" aria-labelledby="{0}"><div class="section-heading"><h2 id="{0}">{1}</h2>{2}</div>{3}</section>'.format(identifier, esc(title), link, content)


def media(image, level='h3'):
    """Decorative card image (the title carries the meaning, so alt is empty)."""
    if not image:
        return ''
    src = image if image.startswith('assets/') else ASSET_PREFIX + image
    return '<img class="municipality-card__media" src="{}" alt="" loading="lazy" width="640" height="360">'.format(esc(src))


def card_title(title, href, level='h3'):
    """Whole-card link: the title link stretches over the card; the heading keeps Card typography."""
    return '<{0} class="card__title municipality-card__title"><a class="municipality-card__link" href="{1}">{2}</a></{0}>'.format(level, esc(href), esc(title))


def record_card(title, href, body='', meta='', attrs='', image=None, level='h3'):
    return '<article class="card record-card municipality-card"{}>{}<p class="record-card__meta">{}</p>{}{}</article>'.format(
        attrs, media(image), meta, card_title(title, href, level), '<p>{}</p>'.format(esc(body)) if body else '')


def cards_grid(cards):
    return '<div class="record-collection__grid ds-grid">{}</div>'.format(''.join(cards)) if cards else ''


def list_items(values, ordered=False):
    tag_name = 'ol' if ordered else 'ul'
    kind = 'ordered' if ordered else 'unordered'
    return '<{0} class="list list--{1} list--primary" role="list">{2}</{0}>'.format(
        tag_name, kind, ''.join('<li class="list__item list__item--level-one"><span class="list__text">{}</span></li>'.format(esc(v)) for v in values))


def attachments(items, page=None):
    """Attachments with a `url` become downloads; others are listed (demo note only in demo mode)."""
    if not items:
        return ''
    rows = []
    for x in items:
        meta = '<bdi class="municipality-attachment__meta">{} · {}</bdi>'.format(esc(x['format']), esc(x['size']))
        if x.get('url'):
            rows.append('<li class="municipality-attachment"><a class="link link--md" href="{}" download>{}</a> {}</li>'.format(esc(x['url']), esc(x['title']), meta))
        else:
            note = ' <span class="municipality-attachment__note">ملف عرض غير متاح للتنزيل</span>' if page is None or is_demo(page) else ''
            rows.append('<li class="municipality-attachment"><span class="municipality-attachment__title">{}</span> {}{}</li>'.format(esc(x['title']), meta, note))
    return '<ol class="municipality-attachments">{}</ol>'.format(''.join(rows))


def municipality_names(ids, names):
    return '، '.join(names[x] for x in ids)


def intro(page, render, parent=None, title=None):
    if parent is None:
        return render_page_intro(page, render)
    return render_page_intro(page, render, breadcrumb_items=detail_breadcrumb_items(page, title or page['title'], {'label': parent[0], 'href': parent[1]}))


def filter_select(label, attribute, options):
    opts = ''.join('<option value="{}">{}</option>'.format(esc(value), esc(text)) for value, text in options)
    return '<label>{} <select {}><option value="">الكل</option>{}</select></label>'.format(esc(label), attribute, opts)


def collection(page_intro, controls, count_label, grid, empty, extra=''):
    return '<section class="record-collection municipality-collection" data-record-filter><div class="ds-container">{}<div class="record-collection__controls" hidden>{}<button class="btn btn--secondary-outline" type="button" data-filter-reset>مسح</button></div><p role="status" data-filter-status-text hidden>{}</p>{}<p class="record-collection__empty" data-filter-empty hidden>{}</p>{}</div></section>'.format(
        page_intro, controls, esc(count_label), grid, esc(empty), extra)


def detail(page_intro, body):
    return '<article class="record-detail municipality-detail"><div class="ds-container">{}{}</div></article>'.format(page_intro, body)


def phase_indicator(label, steps, current_index, render):
    """Read-only phase display via the Progress Indicator status variant."""
    items = []
    for index, (title, description) in enumerate(steps, start=1):
        state = 'is-complete' if index - 1 < current_index else 'is-current' if index - 1 == current_index else ''
        items.append(render('components/progress-indicator/item.html', {
            'state_class': state, 'index': str(index),
            'current_attribute': ' aria-current="step"' if state == 'is-current' else '',
            'title': title, 'description': description,
        }, ('current_attribute',)))
    return render('components/progress-indicator/status.html', {'label': label, 'items': '\n'.join(items)}, ('items',))


def require(page, fields, label):
    missing = [field for field in fields if field not in page]
    if missing:
        raise ValueError('{} is missing: {}'.format(label, ', '.join(missing)))
