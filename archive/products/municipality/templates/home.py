"""Municipality Home: search and top tasks first, then records; one renderer for regional and city profiles."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import municipality_common as mc  # noqa: E402

try:
    from scripts.service_markup import service_card
except ImportError:
    from service_markup import service_card

PROFILES = {
    'regional': ('tasks', 'municipalities', 'services', 'notices', 'projects', 'consult', 'news', 'indicators'),
    'city': ('tasks', 'audiences', 'projects', 'notices', 'planning', 'consult', 'news', 'indicators'),
}
AUDIENCES = (('أفراد', 'للأفراد', 'رخص البناء، المخالفات، المواعيد، المنح'), ('أعمال', 'لقطاع الأعمال', 'الرخص التجارية، الفرص الاستثمارية، تصاريح الحفر'), ('جهات حكومية', 'للجهات الحكومية', 'تصاريح الحفر وتنسيق الأعمال'))


def section_order(profile):
    if profile not in PROFILES:
        raise ValueError('Municipality Home profile is unsupported')
    return PROFILES[profile]


def validate(page, asset_root):
    mc.require(page, ('title', 'description', 'profile', 'tasks', 'featured_service_ids', 'collections', 'hijri'), 'Municipality Home')
    section_order(page['profile'])
    services = {s['id'] for s in page['collections']['services']}
    if any(x not in services for x in page['featured_service_ids']):
        raise ValueError('Municipality Home featured services must resolve')
    if not 1 <= len(page['tasks']) <= 8:
        raise ValueError('Municipality Home shows between one and eight top tasks')
    for task in page['tasks']:
        if set(task) != {'label', 'href'}:
            raise ValueError('Top tasks require label and href')


def _band(identifier, title, content, more=None, muted=False):
    link = '<a class="btn btn--secondary-outline" href="{}">{}</a>'.format(mc.esc(more[0]), mc.esc(more[1])) if more else ''
    return '<section class="home-section municipality-home-band{}" aria-labelledby="home-{}"><div class="ds-container ds-stack"><div class="section-heading"><h2 id="home-{}">{}</h2>{}</div>{}</div></section>'.format(
        ' home-section--muted' if muted else '', identifier, identifier, mc.esc(title), link, content)


def _hero(page):
    return '<section class="home-hero municipality-home-hero" aria-labelledby="page-title"><div class="ds-container home-hero__content"><p class="municipality-home-hero__eyebrow">{}</p><h1 id="page-title">{}</h1><p class="home-hero__description">{}</p><form class="municipality-home-search" method="get" action="search.html" role="search"><label class="sr-only" for="home-search">ابحث عن خدمة أو إعلان أو مشروع</label><div class="municipality-home-search__field"><div class="text-input"><div class="text-input__field"><div class="text-input__inner"><input class="text-input__input" id="home-search" name="q" type="search" placeholder="ابحث عن خدمة أو إعلان أو مشروع" autocomplete="off"></div></div></div></div><button class="btn btn--primary-on-color" type="submit"><span class="btn__text">بحث</span></button></form></div></section>'.format(
        mc.esc(page.get('eyebrow', '')), mc.esc(page['title']), mc.esc(page['description']))


def render(page, render_markup, asset_root, asset_prefix):
    validate(page, asset_root)
    c, hijri, names = page['collections'], page['hijri'], page['names']
    services = {s['id']: s for s in c['services']}
    pieces = {}
    pieces['tasks'] = _band('tasks', 'الأكثر طلبًا', '<ul class="municipality-task-grid ds-grid ds-grid--quarters" role="list">{}</ul>'.format(''.join(
        '<li><a class="card municipality-task" href="{}">{}</a></li>'.format(mc.esc(t['href']), mc.esc(t['label'])) for t in page['tasks'])), ('services.html', 'جميع الخدمات'))
    pieces['municipalities'] = _band('municipalities', 'البلديات التابعة', mc.cards_grid([
        mc.record_card(m['name'], 'municipality-' + m['id'].removeprefix('m-') + '.html', '، '.join(m['districts'][:3]), mc.tag({'headquarters': 'مقر الأمانة', 'governorate': 'بلدية محافظة', 'sub': 'بلدية فرعية'}[m['kind']]), image=m.get('image'))
        for m in c['municipalities']]), ('municipalities.html', 'دليل البلديات'), muted=True)
    pieces['services'] = _band('services', 'خدمات مميزة', '<div class="ds-grid">{}</div>'.format(''.join(
        service_card(services[x], render_markup, 'home-') for x in page['featured_service_ids'])), ('services.html', 'جميع الخدمات'))
    pieces['audiences'] = _band('audiences', 'الخدمات حسب الفئة', mc.cards_grid([
        mc.record_card(title, 'services.html?audience=' + key, hint) for key, title, hint in AUDIENCES]), ('services.html', 'جميع الخدمات'))
    pieces['notices'] = _band('notices', 'إعلانات مفتوحة', mc.cards_grid([
        mc.record_card(x['title'], 'notice-' + x['id'] + '.html', mc.municipality_names(x['municipality_ids'], names),
                       mc.status_tag({'open': 'مفتوح', 'closing-soon': 'يغلق قريبًا'}[x['status']], mc.STATUS_COLORS[x['status']]) + ' ' + mc.date_markup(x.get('closes') or x['display_to'], hijri), image=x.get('image'))
        for x in c['notices'][:3]]), ('notices.html', 'كل الإعلانات'), muted=True)
    pieces['projects'] = _band('projects', 'مشاريع في منطقتك', mc.cards_grid([
        mc.record_card(x['title'], 'project-' + x['id'] + '.html', mc.municipality_names(x['municipality_ids'], names),
                       mc.status_tag(mc.PROJECT_STAGE_LABELS[x['stage']], mc.PROJECT_STAGE_COLORS[x['stage']]), image=x.get('image'))
        for x in [p for p in c['projects'] if p['stage'] != 'completed'][:3]]), ('projects.html', 'كل المشاريع'))
    pieces['planning'] = _band('planning', 'التخطيط والبناء', '<ul class="municipality-links"><li><a class="link link--inline" href="service-construction-permit.html">أصدر رخصة بناء</a></li><li><a class="link link--inline" href="resource-setback-rules.html">اشتراطات الارتدادات والأدوار</a></li><li><a class="link link--inline" href="service-building-compliance.html">شهادة امتثال المبنى</a></li><li><a class="link link--inline" href="regulations.html">كل اللوائح والأدلة</a></li></ul>', muted=True)
    consult = mc.cards_grid([mc.record_card(x['title'], 'consultation-' + x['id'] + '.html', x['summary'], mc.status_tag('مفتوحة', 'green') + ' تغلق ' + mc.date_markup(x['closes'], hijri), image=x.get('image')) for x in c['consultations']]) \
        or mc.inline_alert('لا توجد استشارات مفتوحة الآن', 'اطّلع على نتائج الاستشارات السابقة.')
    pieces['consult'] = _band('consult', 'شارك برأيك', consult, ('consultations.html', 'كل الاستشارات'))
    pieces['news'] = _band('news', 'أخبار الأمانة', mc.cards_grid([
        mc.record_card(x['title'], 'news-' + x['id'] + '.html', x['summary'], mc.date_markup(x['published'], hijri), image=x.get('image')) for x in c['news'][:3]]), ('news.html', 'كل الأخبار'), muted=True)
    indicators = ''.join('<div class="municipality-home-stat"><dt>{}</dt><dd><bdi>{}</bdi> {}</dd></div>'.format(mc.esc(i['label']), mc.esc(i['value']), mc.esc(i['unit'])) for i in c['indicators'][:4])
    pieces['indicators'] = _band('indicators', 'الأمانة في أرقام', '<dl class="municipality-home-stats ds-grid ds-grid--quarters">{}</dl><p class="municipality-source">{}التفاصيل والمصادر في <a class="link link--inline" href="transparency.html">الشفافية والأداء</a></p>'.format(indicators, 'بيانات تجريبية — ' if mc.is_demo(page) else ''))
    return _hero(page) + '\n'.join(pieces[x] for x in section_order(page['profile']))
