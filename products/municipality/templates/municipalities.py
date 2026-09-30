"""Municipalities directory and per-municipality area hub."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import municipality_common as mc  # noqa: E402

KINDS = {'headquarters': 'مقر الأمانة', 'governorate': 'بلدية محافظة', 'sub': 'بلدية فرعية'}


def route(item_id):
    return 'municipality-' + item_id.removeprefix('m-') + '.html'


def validate(page, asset_root):
    mc.require(page, ('view', 'hijri', 'names', 'facts_source'), 'Municipality page')
    if page['view'] == 'directory':
        mc.require(page, ('records',), 'Municipalities directory')
    elif page['view'] == 'detail':
        mc.require(page, ('record', 'projects', 'notices', 'consultations', 'news', 'services'), 'Municipality hub')
    else:
        raise ValueError('Unknown municipality view')


def _card(item):
    meta = mc.tag(KINDS[item['kind']])
    body = '<p>{}</p><p class="municipality-card__districts"><span>الأحياء والمراكز:</span> {}</p><p class="municipality-card__contact"><a class="link link--inline" href="tel:{}" dir="ltr">{}</a> · {}</p>'.format(
        mc.esc(item['summary']), mc.esc('، '.join(item['districts'])), mc.esc(item['phone'].replace('-', '')), mc.esc(item['phone']), mc.esc(item['hours']))
    search = ' '.join([item['name'], *item['districts']])
    return '<article class="card record-card municipality-card" data-record data-kind="{}" data-search="{}">{}<p class="record-card__meta">{}</p>{}{}</article>'.format(
        item['kind'], mc.esc(search), mc.media(item.get('image')), meta, mc.card_title(item['name'], route(item['id']), 'h2'), body)


def _directory(page, render):
    controls = '<label>ابحث باسم البلدية أو الحي <input type="search" data-filter-query></label>' + mc.filter_select(
        'النوع', 'data-filter-kind', [(k, v) for k, v in KINDS.items() if any(x['kind'] == k for x in page['records'])])
    grid = mc.cards_grid([_card(x) for x in page['records']])
    note = '<p class="municipality-source">الأرقام السكانية والمساحات: {}</p>'.format(mc.esc(page['facts_source']))
    return mc.collection(mc.intro(page, render), controls, '{} بلديات'.format(len(page['records'])), grid,
                         'لا توجد بلدية مطابقة. جرّب اسم حي آخر.', note)


def _detail(page, render):
    item, hijri, names = page['record'], page['hijri'], page['names']
    hero = '<img class="municipality-detail__media" src="{}{}" alt="" width="640" height="360">'.format(mc.ASSET_PREFIX, mc.esc(item['image'])) if item.get('image') else ''
    facts = mc.metadata([
        ('النوع', mc.esc(KINDS[item['kind']])),
        ('السكان', '<bdi>{:,}</bdi> نسمة'.format(item['population']) if item.get('population') else ''),
        ('المساحة', '<bdi>{:,}</bdi> كم²'.format(item['area_km2']) if item.get('area_km2') else ''),
        ('الأحياء والمراكز', '<bdi>{}</bdi>'.format(len(item['districts']))),
    ])
    source = '<p class="municipality-source">المصدر: {}</p>'.format(mc.esc(page['facts_source']))
    about = mc.section('about-area', 'نبذة', '<p>{}</p><h3>الأحياء والمراكز المشمولة</h3>{}'.format(mc.esc(item['summary']), mc.list_items(item['districts'])))
    projects = mc.section('area-projects', 'مشاريع النطاق', mc.cards_grid([
        mc.record_card(x['title'], 'project-' + x['id'] + '.html', x['summary'], mc.status_tag(mc.PROJECT_STAGE_LABELS[x['stage']], mc.PROJECT_STAGE_COLORS[x['stage']]), image=x.get('image'))
        for x in page['projects'][:3]]), ('projects.html?municipality=' + item['id'], 'كل مشاريع البلدية'))
    notices = mc.section('area-notices', 'إعلانات مفتوحة', mc.cards_grid([
        mc.record_card(x['title'], 'notice-' + x['id'] + '.html', '', mc.status_tag({'open': 'مفتوح', 'closing-soon': 'يغلق قريبًا'}[x['status']], mc.STATUS_COLORS[x['status']]) + ' <bdi>' + mc.esc(x['reference']) + '</bdi>')
        for x in page['notices']]), ('notices.html?municipality=' + item['id'], 'كل إعلانات البلدية'))
    consultations = mc.section('area-consultations', 'شارك برأيك', mc.cards_grid([
        mc.record_card(x['title'], 'consultation-' + x['id'] + '.html', x['summary'], mc.status_tag('مفتوحة', 'green') + ' يغلق ' + mc.date_markup(x['closes'], hijri))
        for x in page['consultations']]))
    news = mc.section('area-news', 'أخبار البلدية', mc.cards_grid([
        mc.record_card(x['title'], 'news-' + x['id'] + '.html', x['summary'], mc.date_markup(x['published'], hijri), image=x.get('image'))
        for x in page['news'][:3]]), ('news.html', 'كل الأخبار'))
    services = mc.section('area-services', 'خدمات متاحة في المقر', '<ul class="municipality-links">{}</ul>'.format(''.join(
        '<li><a class="link link--inline" href="service-{}.html">{}</a></li>'.format(s['id'], mc.esc(s['title'])) for s in page['services'])))
    contact = mc.section('area-contact', 'المقر والتواصل', mc.metadata([
        ('العنوان', mc.esc(item['address'])),
        ('ساعات العمل', mc.esc(item['hours'])),
        ('الهاتف', '<a class="link link--inline" href="tel:{}" dir="ltr">{}</a>'.format(mc.esc(item['phone'].replace('-', '')), mc.esc(item['phone']))),
        ('البلاغات', 'مركز البلاغات 940 أو <a class="link link--inline" href="report.html">أبلغ عن ملاحظة</a>'),
    ]))
    return mc.detail(mc.intro(page, render, parent=('البلديات التابعة', 'municipalities.html'), title=item['name']),
                     hero + facts + source + about + projects + notices + consultations + news + services + contact)


def render(page, render_markup, asset_root, asset_prefix):
    validate(page, asset_root)
    return _directory(page, render_markup) if page['view'] == 'directory' else _detail(page, render_markup)
