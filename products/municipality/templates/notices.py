"""Municipal notices register (investment, auctions, movables, grants, expropriation) and notice detail."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import municipality_common as mc  # noqa: E402

TYPES = {
    'investment': 'فرصة استثمارية', 'auction': 'مزايدة', 'movables': 'بيع منقولات',
    'grant-lottery': 'قرعة منح', 'expropriation': 'نزع ملكية', 'general': 'إعلان عام',
}
STATUS = {'open': 'مفتوح', 'closing-soon': 'يغلق قريبًا', 'closed': 'مغلق'}
ORDER = {'closing-soon': 0, 'open': 1, 'closed': 2}


def _end(item):
    return item.get('closes') or item.get('display_to')


def validate(page, asset_root):
    mc.require(page, ('view', 'hijri', 'names'), 'Notices page')
    if page['view'] == 'listing':
        mc.require(page, ('records', 'how_to'), 'Notices listing')
    elif page['view'] == 'detail':
        mc.require(page, ('record', 'how_to', 'related'), 'Notice detail')
    else:
        raise ValueError('Unknown notices view')
    for item in page.get('records', [page.get('record')]):
        if item['status'] not in STATUS or item['type'] not in TYPES:
            raise ValueError('Notice status/type is unsupported')
        mc.date_markup(_end(item), page['hijri'])


def _end_label(item):
    return 'آخر موعد للتقديم' if item.get('closes') else 'نهاية فترة الاطلاع'


def _card(item, hijri, names):
    meta = mc.status_tag(STATUS[item['status']], mc.STATUS_COLORS[item['status']]) + ' ' + mc.tag(TYPES[item['type']])
    body = '<dl class="municipality-card__facts"><div><dt>الرقم المرجعي</dt><dd><bdi>{}</bdi></dd></div><div><dt>البلدية</dt><dd>{}</dd></div><div><dt>{}</dt><dd>{}</dd></div></dl>'.format(
        mc.esc(item['reference']), mc.esc(mc.municipality_names(item['municipality_ids'], names)), _end_label(item), mc.date_markup(_end(item), hijri))
    return '<article class="card record-card municipality-card municipality-card--row" data-record data-kind="{}" data-status="{}" data-municipality="{}" data-search="{}">{}<div class="municipality-card__body"><p class="record-card__meta">{}</p>{}{}</div></article>'.format(
        item['type'], item['status'], '|'.join(item['municipality_ids']), mc.esc(item['title'] + ' ' + item['reference']),
        mc.media(item.get('image')), meta, mc.card_title(item['title'], 'notice-' + item['id'] + '.html', 'h2'), body)


def _how_to_body(block, page):
    handoff = mc.handoff_button(block['handoff']['label'], block['handoff']['platform'], mc.platform_url(page, block['handoff']['platform']), page) if block.get('handoff') else ''
    return '{}<p class="municipality-legal">السند النظامي: {}</p>{}'.format(mc.list_items(block['steps'], ordered=True), mc.esc(block['legal_basis']), handoff)


def _how_to_accordion(types, page, render):
    """One Accordion item (components/accordion-new) per notice type; enhanced by the shared FAQ runtime."""
    items = ''.join(render('components/accordion-new/item.html', {
        'id': 'how-to-' + key, 'question': page['how_to'][key]['title'], 'answer': _how_to_body(page['how_to'][key], page),
    }, ('answer',)) for key, _ in types if key in page['how_to'])
    return '<div class="municipality-accordion" data-faq>{}</div><script src="sections/faq/faq.runtime.js" defer></script>'.format(items)


def _listing(page, render):
    records = sorted(page['records'], key=lambda x: (ORDER[x['status']], _end(x)))
    types = [(k, v) for k, v in TYPES.items() if any(x['type'] == k for x in records)]
    areas = [(k, v) for k, v in page['names'].items() if any(k in x['municipality_ids'] for x in records)]
    controls = '<label>ابحث بالعنوان أو الرقم المرجعي <input type="search" data-filter-query></label>' + mc.filter_select('النوع', 'data-filter-kind', types) + mc.filter_select(
        'الحالة', 'data-filter-status', list(STATUS.items())) + mc.filter_select('البلدية', 'data-filter-municipality', areas)
    grid = '<div class="record-collection__list">{}</div>'.format(''.join(_card(x, page['hijri'], page['names']) for x in records))
    how = '<section class="municipality-section" aria-labelledby="how-to-participate"><h2 id="how-to-participate">كيف تشارك</h2>{}</section>'.format(
        _how_to_accordion(types, page, render))
    return mc.collection(mc.intro(page, render), controls, '{} إعلانات'.format(len(records)), grid,
                         'لا توجد إعلانات مطابقة للبحث أو التصفية.', how)


def _detail(page, render):
    item, hijri = page['record'], page['hijri']
    status = '<p class="municipality-status">{}</p>'.format(mc.status_tag(STATUS[item['status']], mc.STATUS_COLORS[item['status']], 'sm') + ' ' + mc.tag(TYPES[item['type']]))
    alert = mc.inline_alert('انتهت فترة التقديم', 'يبقى الإعلان منشورًا للاطلاع والشفافية، ولم يعد التقديم متاحًا.', 'warning') if item['status'] == 'closed' else ''
    if item['status'] == 'closing-soon':
        alert = mc.inline_alert('يغلق التقديم قريبًا', 'تبقّى أقل من {} أيام على آخر موعد للتقديم.'.format(3), 'warning')
    dates = [('تاريخ النشر', mc.date_markup(item['published'], hijri))]
    for field, label in (('inquiry_deadline', 'آخر موعد للاستفسارات'), ('closes', 'آخر موعد للتقديم'), ('envelope_opening', 'فتح المظاريف'),
                         ('display_from', 'بداية فترة الاطلاع'), ('display_to', 'نهاية فترة الاطلاع')):
        if item.get(field):
            dates.append((label, mc.date_markup(item[field], hijri)))
    key_dates = '<section class="municipality-key-dates card" aria-labelledby="key-dates"><h2 id="key-dates">المواعيد الرئيسية</h2>{}</section>'.format(mc.metadata(dates))
    facts = mc.metadata([
        ('الرقم المرجعي', '<bdi>{}</bdi>'.format(mc.esc(item['reference']))),
        ('البلدية', mc.esc(mc.municipality_names(item['municipality_ids'], page['names']))),
        ('الموقع', mc.esc(item.get('location', ''))),
        ('المساحة', '<bdi>{:,}</bdi> م²'.format(item['area_m2']) if item.get('area_m2') else ''),
        (item.get('value_label', ''), mc.esc(item['value']) if item.get('value') else ''),
        ('للتواصل', mc.esc(item.get('contact', ''))),
    ])
    how = mc.section('notice-how-to', 'طريقة التقديم', _how_to_body(page['how_to'], page)) if page['how_to'] and item['status'] != 'closed' else ''
    service = mc.section('notice-service', 'خدمة مرتبطة', '<p><a class="link link--inline" href="service-{}.html">{}</a></p>'.format(page['service']['id'], mc.esc(page['service']['title']))) if page.get('service') else ''
    files = mc.section('notice-files', 'المرفقات', mc.attachments(item.get('attachments', []), page))
    related = mc.section('notice-related', 'إعلانات من النوع نفسه', mc.cards_grid([
        mc.record_card(x['title'], 'notice-' + x['id'] + '.html', '', mc.status_tag(STATUS[x['status']], mc.STATUS_COLORS[x['status']]), image=x.get('image')) for x in page['related']]))
    return mc.detail(mc.intro(page, render, parent=('الإعلانات والفرص', 'notices.html'), title=item['title']),
                     status + alert + key_dates + facts + how + service + files + related)


def render(page, render_markup, asset_root, asset_prefix):
    validate(page, asset_root)
    return _listing(page, render_markup) if page['view'] == 'listing' else _detail(page, render_markup)
