"""Build the e-Participation template in final/t-components from the approved components.

Every text comes from the DGA Figma file (see reference.json); corrected typing mistakes
are listed in e-participation.contract.md.
Run: python3 scripts/build_e_participation.py
"""
import re
try:
    from scripts import template_frame as frame
    from scripts.build_site import render
    from scripts.table_markup import render_table
except ImportError:
    import template_frame as frame
    from build_site import render
    from table_markup import render_table

BASE = frame.TEMPLATES / 'e-participation'
ASSETS = '../assets/'
e = frame.e
PAGES = ('policy', 'consultations', 'co-creation', 'open-data', 'complaints', 'voice-reports', 'statistics', 'social-media')
TABS = ('open-data', 'open-data-policy', 'open-data-library', 'open-data-use-cases', 'geospatial-data', 'real-time-data', 'open-data-events')
CHART_SCRIPTS = ('final/s-components/charts/charts.js', 'final/s-components/filtration/filtration.js')
# The drawings of Figma hold no numbers; these are read from their shapes.
PIE, DONUT, REASONS = (45, 25, 12.5, 17.5), (31, 25, 12.5, 17.5, 14), (44.65, 25, 12, 17)
LINES = ((520, 330, 90), (538, 342, 121), (555, 352, 149), (590, 375, 208), (604, 384, 232), (619, 394, 258), (642, 408, 296), (633, 402, 281), (711, 452, 413))
BARS = ((141, 125, 109), (297, 264, 231), (47, 42, 36), (109, 97, 85), (250, 222, 195), (203, 181, 158))

AR = {
    'title': 'المشاركة الإلكترونية', 'entity': 'عن الجهة',
    'text': ' '.join(['هذا مثال على وصف الصفحة لنظام التصميم الموحد، حيث يتم الحفاظ على نفس النمط المتسق عبر جميع الصفحات الأخرى.'] * 3),
    'topics': 'مواضيع المشاركة',
    'topics_text': ' '.join(['هذا مثال على وصف القسم في نظام التصميم، حيث يتم الحفاظ على نفس النمط المتسق عبر جميع الأقسام الأخرى.'] * 2),
    'cards': ('سياسة المشاركة الإلكترونية', 'الإستشارات الإلكترونية', 'التطوير المشترك والافكار', 'البيانات المفتوحة', 'الشكاوى والمقترحات', 'تقارير صوت المستفيد', 'إحصائيات الموقع والخدمات', 'وسائل التواصل الاجتماعي'),
    'titles': {'statistics': 'إحصائيات أداء البوابة والخدمات'},
    'policy': (
        'وصف واضح ومختصر وعام عن سياسة المشاركة الإلكترونية، مع إمكانية إضافة الأهداف أو الأهمية.',
        'شروط وضوابط المشاركة المجتمعية:', 'مثال لأحد الشروط والضوابط للمشاركة المجتمعية.',
        'نص يشرح بشكل واضح الأدوار والمسؤوليات المرتبطة بالمشاركة الإلكترونية ضمن سياق تطوير اللوائح والتشريعات.',
        'وصف مختصر للوائح المشاركة الإلكترونية مع رابط لتوجيه المستخدم الى صفحة اللوائح لدى', 'هيئة الحكومة الرقمية'),
    'consultations': (
        ('وصف نصي يتضمن زرًا أو رابطًا يُوجّه المستخدم إلى المنصة الإلكترونية الموحدة "استطلاع".', 'المنصة الإلكترونية الموحدة - استطلاع'),
        ('وصف نصي يتضمن زرًا أو رابطًا يُوجّه المستخدم إلى منصة تفاعل.', 'منصة تفاعل')),
    'co-creation': ('وصف يشرح التطوير المشترك والافكار وأهميتها مع رابط يُوجّه المستخدم الى منصة تفاعل.', 'منصة تفاعل'),
    'tabs': ('البيانات المفتوحة', 'سياسة البيانات المفتوحة', 'مكتبة البيانات المفتوحة', 'حالات الاستخدام للبيانات المفتوحة', 'البيانات الجيومكانية', 'البيانات اللحظية', 'احداث البيانات المفتوحة'),
    'tabs_label': 'أقسام البيانات المفتوحة', 'tab_text': 'وصف واضح ومختصر وعام عن {}.',
    'open-data': (
        'وصف واضح ومختصر وعام عن البيانات المفتوحة، مع إمكانية إضافة الأهداف أو الأهمية.', 'مثال لهدف من أهداف البيانات المفتوحة.',
        ('وصف مختصر عن كيفية طلب البيانات المفتوحة مع وجود رابط يُوجّه المستخدم الى', 'طلب البيانات المفتوحة'),
        ('وصف مختصر عن كيفية عرض البيانات عبر بوابة البيانات المفتوحة السعودية مع وجود رابط يُوجّه المستخدم الى', 'بوابة البيانات المفتوحة السعودية')),
    'complaints': ('الشكاوى', 'تقديم بلاغ', 'الطلبات', 'استفسارات', 'التصعيد على منصة'),
    'report': 'تقرير صوت المستفيد لعام {}', 'download': 'تحميل الملف',
    'social': (('منصة اكس', 'x'), ('يوتيوب', 'youtube'), ('فيسبوك', 'facebook'), ('سناب شات', 'snapchat'), ('لنكد ان', 'linkedin'), ('انستقرام', 'instagram')),
    'social_note': ('لضوابط استخدام وسائل التواصل الاجتماعية', 'اضغط هنا'),
    'portal': 'إحصائيات أداء البوابة (100% | 100,000)', 'services': 'إحصائيات أداء الخدمات (100% | 100,000)',
    'portal_stats': (('users', '000,000', 'المستخدمين'), ('visits', '000,000', 'الزيارات'), ('page-views', '000,000', 'عدد مرات عرض الصفحة'), ('bounce', '00%', 'معدل الارتداد Bounce Rate')),
    'service_stats': (('satisfaction', '00%', 'رضى المستخدمين'), ('completion', '00%', 'نسبة الاتمام'), ('digital', '00%', 'نسبة الرقمية'), ('transactions', '000,000', 'إجمالي التعاملات')),
    'pies': (('أنظمة التشغيل', ''), ('أنواع الاجهزة', ''), ('اجهزة الجوال', ''), ('نوع المتصفح', ''), ('أكثر كلمات البحث استخداما', '(حتى 10 كلمات بحث)')),
    'series': 'قيمة {}', 'value': 'القيمة', 'cell': 'خلية', 'share': 'النسبة', 'visits': 'الزيارات',
    'places': (('الزيارات حسب الدول', 'الدولة'), ('الزيارات حسب المدن', 'المدينة')),
    'pages': ('أكثر الصفحات زيارة', '(حتى 10 صفحات)'), 'month': 'الشهر', 'active': 'المستخدمين النشطين',
    'months': ('محرم', 'صفر', 'ربيع |', 'ربيع ||', 'جماد |', 'جماد ||', 'رجب', 'شعبان', 'رمضان'),
    'bar_months': ('محرم', 'صفر', 'ربيع أول', 'ربيع ثاني', 'جماد الأول', 'جماد الثاني'),
    'feedback': ('التغذية الراجعة لرضى الزوار مستخدمين المنصة', '000,000 إجمالي الإجابات من الزوار خلال العام المنصرم (ابتداءا من 1 يناير)'),
    'useful': (('كانت الصفحة مفيدة (59.26% | 24,313)', ('المحتوى ذو صلة', 'لقد كانت مكتوبة بشكل جيد', 'جعل التخطيط من السهل القراءة', 'شيء آخر')),
               ('لم تكن الصفحة مفيدة (59.26% | 24,313)', ('المحتوى غير ذي صلة', 'المحتوى غير دقيق', 'المحتوى طويل جدًا', 'شيء آخر'))),
    'rated': (('أعلى المحتوى تقييما', '(حتى 5 صفحات)'), ('أقل المحتوى تقييما', '(حتى 5 صفحات)')),
    'filter': {'name': 'تصفية', 'values': 'القيم', 'apply': 'تطبيق التصفية', 'clear': 'مسح التصفية', 'applied': 'عوامل التصفية المطبقة', 'remove': 'إزالة {name}'},
    'entity_name': 'اسم الجهة الحكومية', 'count': 'عدد الخدمات',
    'channels': ('قناة الخدمة', ('إجمالي عدد الخدمات الحكومية', 'عدد الخدمات الحكومية الالكترونية')),
    'maturity': ('مدى نضج الخدمات الالكترونية', ('الخدمات التكاملية', 'الخدمات الإجرائية', 'الخدمات التفاعلية', 'الخدمات المعلوماتية', 'الإجمالي')),
    'completion': 'نسبة الإتمام (59.26% | 24,313)', 'transactions': 'التعاملات (59.26% | 24,313)', 'satisfaction': 'رضى المستخدمين (59.26% | 24,313)', 'digital': 'الاستحواذ الرقمي (59.26% | 24,313)',
    'table': ('اسم الخدمة', 'إجمالي التعاملات', 'الاستحواذ الرقمي', 'نسبة الاتمام', 'رضى المستخدمين', 'التكلفة لكل تعامل (ان أمكن)', 'البصمة الكربونية (ان أمكن)'),
    'table_name': 'إحصائيات كل خدمة',
}
EN = {
    'title': 'e-Participation', 'entity': 'About The Entity',
    'text': ' '.join(['This is an example of a page description for the Unified Design System, where the same consistent style is maintained across all other pages.'] * 2),
    'topics': 'Engagement Topics',
    'topics_text': ' '.join(['This is an example of a section description in the Design System, where the same consistent style is maintained across all other sections.'] * 2),
    'cards': ('e-Participation Policy', 'Consultations', 'Co-Creation and Ideas', 'Open Data', 'Complaints and Suggestions', 'Beneficiary Voice Reports', 'Website and Services Statistics', 'Social Media'),
    'titles': {'policy': 'E-Participation Policy', 'complaints': 'Feedback and Ideas', 'statistics': 'Portal and Service Performance Statistics'},
    'policy': (
        'A clear, concise, and general description of the e-participation policy, with the option to include goals or importance.',
        'Conditions and Controls for Community Participation:', 'An example of one of the terms and conditions for community participation.',
        'A text that clearly explains the roles and responsibilities related to e-participation within the context of developing regulations and legislation.',
        'A brief description of the e-participation regulations, with a link directing the user to the regulations page.', 'Digital Government Authority'),
    'consultations': (
        ('A textual description that includes a button or link directing the user to the Unified Electronic Platform "The Unified Online Platform - Poll".', 'The Unified Online Platform - Poll'),
        ('A textual description that includes a button or link directing the user to the "Tafaul" platform.', 'Tafaul Platform')),
    'co-creation': ('A description explaining co-development and ideas, highlighting their importance, along with a link directing the user to the "Tafaul" platform.', 'Tafaul Platform'),
    'tabs': ('Open Data', 'Open Data Policy', 'Open Data Library', 'Open Data Use Cases', 'Geospatial Data', 'Real-Time Data', 'Open Data Events'),
    'tabs_label': 'Open data sections', 'tab_text': 'A clear, concise, and general description of {}.',
    'open-data': (
        'A clear, concise, and general description of open data, with the option to include goals or importance.', 'An example of an open data goal.',
        ('A brief description of how to request open data, with a link directing the user to the platform.', 'Request Open Data'),
        ('A brief description of how to view data through the Saudi Open Data Portal, with a link directing the user to the platform', 'Saudi Open Data Portal')),
    'complaints': ('Complaints', 'Filing a Report', 'Requests', 'Inquiries', 'Escalation on the Platform'),
    'report': 'Beneficiary Voice Report {}', 'download': 'Download File',
    'social': (('Facebook', 'facebook'), ('YouTube', 'youtube'), ('X Platform', 'x'), ('Instagram', 'instagram'), ('LinkedIn', 'linkedin'), ('Snapchat', 'snapchat')),
    'social_note': ('Social Media Usage Guidelines', 'Click here'),
    'portal': 'Portal Performance Statistics (100% | 100,000)', 'services': 'Service Performance Statistics (100% | 100,000)',
    'portal_stats': (('users', '000,000', 'Users'), ('visits', '000,000', 'Visits'), ('page-views', '000,000', 'Page Views Count'), ('bounce', '00%', 'Bounce Rate')),
    'service_stats': (('satisfaction', '00%', 'User Satisfaction'), ('completion', '00%', 'Completion Rate'), ('digital', '00%', 'Digital Percentage'), ('transactions', '000,000', 'Total Transactions')),
    'pies': (('Operating Systems', ''), ('Device Types', ''), ('Mobile Devices', ''), ('Browser Type', ''), ('Most Used Search Terms', '(up to 10 search terms)')),
    'series': 'Series {}', 'value': 'Value', 'cell': 'Cell', 'share': 'Percentage', 'visits': 'Visits',
    'places': (('Visits by Country', 'Country'), ('Visits by City', 'City')),
    'pages': ('Most Visited Pages', '(up to 10 pages)'), 'month': 'Month', 'active': 'Active users',
    'months': ('Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep'),
    'bar_months': ('Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun'),
    'feedback': ('Visitor Feedback for Platform User Satisfaction', '000,000 total responses from visitors during the past year (starting from January 1st).'),
    'useful': (('The page was useful (59.26% | 24,313)', ('Content is relevant', 'It was well written', 'The layout made it easy to read', 'Something else')),
               ('The page was not useful (59.26% | 24,313)', ('Content is not relevant', 'Content is not accurate', 'Content is too long', 'Something else'))),
    'rated': (('Highest Rated Content', '(up to 5 pages)'), ('Lowest Rated Content', '(up to 5 pages)')),
    'filter': {'name': 'Filter', 'values': 'Series', 'apply': 'Apply Filters', 'clear': 'Clear Filter', 'applied': 'Applied filters', 'remove': 'Remove {name}'},
    'entity_name': 'Government Entity Name', 'count': 'Number of Services',
    'channels': ('Service Channel', ('Total Number of Government Services', 'Number of E-Government Services')),
    'maturity': ('E-Government Services Maturity', ('Integrative Services', 'Procedural Services', 'Interactive Services', 'Informational Services', 'Total')),
    'completion': 'Completion Rate (59.26% | 24,313)', 'transactions': 'Transactions (59.26% | 24,313)', 'satisfaction': 'User Satisfaction (59.26% | 24,313)', 'digital': 'Digital Acquisition (59.26% | 24,313)',
    'table': ('Service Name', 'Total Transactions', 'Digital Acquisition', 'Completion Rate', 'User Satisfaction', 'Cost per Transaction (if available)', 'Carbon Footprint (if available)'),
    'table_name': 'Statistics of each service',
}


def address(page, lang):
    return page + ('' if lang == 'ar' else '-en') + '.html'


def link(label, href='#main'):
    return f'<a class="link link--md" href="{href}">{e(label)}</a>'


def with_link(text, label):
    return f'<p>{e(text)} {link(label)}</p>'


def bullets(text, count):
    return '<ul class="list list--unordered list--neutral ep-list" role="list">' + f'<li class="list__item list__item--level-one"><span class="list__text">{e(text)}</span></li>' * count + '</ul>'


def cards(items, columns, modifier='', **options):
    """items: (title, href, icon)."""
    return f'<ul class="ep-cards ep-cards--{columns}{modifier}" role="list">' + ''.join(
        frame.topic_card(title, href, icon=f'{ASSETS}{icon}.svg' if icon else '', modifier='card--shadow', **options) for title, href, icon in items) + '</ul>'


# ── Statistics ────────────────────────────────────────────────────────────────

def figures(title):
    """The numbers in brackets stay on one line."""
    return re.sub(r'(\([^()]*\d[^()]*\))$', r'<span class="ep-figures">\1</span>', e(title))


def heading(identifier, title, note='', level=3):
    small = f' <small>{e(note)}</small>' if note else ''
    return f'<h{level} class="ep-panel__title" id="{identifier}">{figures(title)}{small}</h{level}>'


def chart(kind, caption, corner, columns, rows, attributes=''):
    """Charts component: the drawing comes from this table. rows: (name, numbers)."""
    cell = lambda name, scope, kind: f'<th class="{kind}" scope="{scope}">{e(name)}</th>'
    head = ''.join(cell(name, 'col', 'table__header-cell') for name in (corner, *columns))
    body = ''.join('<tr class="table__row">' + cell(name, 'row', 'table__cell table__cell--row-header') + ''.join(f'<td class="table__cell">{number}</td>' for number in numbers) + '</tr>' for name, numbers in rows)
    return (f'<figure class="charts {kind}" data-charts{attributes}><div class="charts__data"><table class="table"><caption class="table__caption">{e(caption)}</caption>'
            f'<thead class="table__head"><tr class="table__row">{head}</tr></thead><tbody class="table__body">{body}</tbody></table></div></figure>')


def pie(copy, caption, numbers, kind='charts--pie', names=None):
    names = names or [copy['series'].format(i) for i in range(1, len(numbers) + 1)]
    return chart(kind, caption, copy['series'].format('').strip(), (copy['value'],), [(name, (number,)) for name, number in zip(names, numbers)])


def columns_chart(copy, lang, kind, caption, months, values):
    """Figma draws the same shape in both directions, so the Arabic months take the values from the other end."""
    numbers = values if lang == 'en' else values[::-1]
    return chart(kind, caption, copy['month'], [copy['series'].format(i) for i in (1, 2, 3)], zip(months, numbers), f' data-y-title="{e(copy["active"])}"')


def panel(identifier, title, content, note='', modifier=''):
    return f'<div class="ep-panel{modifier}">{heading(identifier, title, note)}{content}</div>'


def stats(items):
    return '<ul class="ep-stats" role="list">' + ''.join(
        f'<li class="ep-stat"><span class="ep-stat__icon" aria-hidden="true"><img src="{ASSETS}{icon}.svg" alt=""></span><p class="ep-stat__value"><bdi dir="ltr">{value}</bdi></p><p class="ep-stat__label">{e(label)}</p></li>'
        for icon, value, label in items) + '</ul>'


def table(identifier, caption, columns, rows):
    return render_table({'id': identifier, 'caption': caption, 'columns': list(columns), 'rows': [list(row) for row in rows], 'row_headers': True,
                         'contained': True, 'striped': True, 'equal': True, 'caption_hidden': True}, render)


def filtration(name, title, copy, count):
    """Filtration component with one checkbox list: the values of the chart."""
    source = (frame.ROOT / 'final/s-components/filtration/template.html').read_text()
    words = copy['filter']
    trigger = re.search(r'<button class="btn btn--neutral filtration__trigger".*?</button>', source, re.S)[0]
    trigger = trigger.replace('btn--neutral', 'btn--secondary-solid btn--sm').replace('service-panel', f'{name}-filter').replace('<span class="btn__text">Filter</span>', f'<span class="btn__text">{words["name"]}</span>').replace(' hidden>', f' aria-describedby="{name}-title" hidden>', 1)
    chip = re.search(r'<template>.*?</template>', source, re.S)[0]
    tick = re.search(r'<span class="checkbox__box".*?</span>', source, re.S)[0]
    options = ''.join(f'<li><label class="filtration__option"><span class="checkbox checkbox--xs checkbox--neutral"><input class="checkbox__input" type="checkbox" name="{name}" value="{i}">{tick}</span>'
                      f'<span class="filtration__option-text">{e(copy["series"].format(i))}</span></label></li>' for i in range(1, count + 1))
    return (f'<div class="filtration filtration--overlay filtration--end" data-filtration data-ep-filter hidden>{trigger}'
            f'<ul class="filtration__results" aria-label="{words["applied"]}" data-remove-label="{words["remove"]}" hidden>{chip}</ul>'
            f'<form class="filtration__panel" id="{name}-filter" method="get" aria-label="{e(words["name"] + ": " + title)}" autocomplete="off">'
            f'<div class="filtration__section filtration__section--compact"><span class="label label--semibold" id="{name}-values"><span class="label__text">{words["values"]}</span></span>'
            f'<ul class="filtration__options" role="group" aria-labelledby="{name}-values">{options}</ul></div>'
            f'<div class="filtration__actions"><button class="btn btn--primary" type="submit"><span class="btn__text"><span>{words["apply"]} <span data-filtration-count hidden>(0)</span></span></span></button>'
            f'<button class="btn btn--secondary-solid" type="reset"><span class="btn__text">{words["clear"]}</span></button></div></form></div>')


def rated(name, title, note, copy):
    return (f'<div class="ep-panel"><div class="ep-panel__head">{heading(name + "-title", title, note)}{filtration(name, title, copy, len(DONUT))}</div>'
            f'{pie(copy, title, DONUT, "charts--pie charts--donut")}</div>')


def statistics(copy, lang):
    cell = copy['cell']
    pies = ''.join(panel(f'pie-{i}', title, pie(copy, title, PIE), note) for i, (title, note) in enumerate(copy['pies'], 1))
    places = ''.join(panel(f'place-{i}', title, table(f'place-table-{i}', title, (first, copy['visits'], copy['share']), [(cell,) * 3] * 6)) for i, (title, first) in enumerate(copy['places'], 1))
    visited = panel('visited', copy['pages'][0], columns_chart(copy, lang, 'charts--line', copy['pages'][0], copy['months'], LINES), copy['pages'][1], ' ep-panel--chart ep-panel--visited')
    useful = ''.join(panel(f'useful-{i}', title, pie(copy, title, REASONS, 'charts--pie charts--donut', [f'{name} | {number}%' for name, number in zip(names, REASONS)]), modifier=' ep-panel--reasons')
                     for i, (title, names) in enumerate(copy['useful'], 1))
    content = ''.join(rated(name, title, note, copy) for name, (title, note) in zip(('highest', 'lowest'), copy['rated']))
    channels = ''.join(table(identifier, first, (first, copy['count'], copy['share']), [(row, cell, cell) for row in rows])
                       for identifier, (first, rows) in (('channels', copy['channels']), ('maturity', copy['maturity'])))
    completion = panel('completion', copy['completion'], columns_chart(copy, lang, 'charts--bar', copy['completion'], copy['bar_months'], BARS), modifier=' ep-panel--chart')
    transactions = panel('transactions', copy['transactions'], columns_chart(copy, lang, 'charts--line', copy['transactions'], copy['months'], LINES), modifier=' ep-panel--chart')
    satisfaction = panel('satisfaction', copy['satisfaction'], pie(copy, copy['satisfaction'], DONUT, 'charts--pie charts--donut'))
    digital = panel('digital', copy['digital'], columns_chart(copy, lang, 'charts--line', copy['digital'], copy['months'], LINES), modifier=' ep-panel--chart')
    first = (transactions + completion) if lang == 'ar' else (completion + transactions)  # each language has its own order in Figma
    return ('<div class="t-container ep-statistics">'
            f'<section class="ep-section" aria-labelledby="portal"><h2 id="portal">{figures(copy["portal"])}</h2>{stats(copy["portal_stats"])}<div class="ep-grid">{pies}</div><div class="ep-grid">{places}</div><div class="ep-grid">{visited}</div>'
            f'<div class="ep-feedback"><h3>{e(copy["feedback"][0])}</h3><p>{e(copy["feedback"][1])}</p></div><div class="ep-grid">{useful}{content}</div></section>'
            f'<section class="ep-section" aria-labelledby="services"><h2 id="services">{figures(copy["services"])}</h2>{stats(copy["service_stats"])}'
            f'<div class="ep-panel">{heading("entity-name", copy["entity_name"])}<div class="ep-tables">{channels}</div></div>'
            f'<div class="ep-grid">{first}{satisfaction}{digital}</div>{table("each-service", copy["table_name"], copy["table"], [(cell,) * 7] * 6)}</section></div>')


# ── Pages ─────────────────────────────────────────────────────────────────────

def home(copy, lang):
    items = [(title, address(page, lang), '') for title, page in zip(copy['cards'], PAGES)]
    return (f'<section class="t-container ep-content" aria-labelledby="topics"><div class="ep-intro"><h2 id="topics">{e(copy["topics"])}</h2><p>{e(copy["topics_text"])}</p></div>'
            f'{cards(items, 4, level=3)}</section>')


def policy(copy, lang):
    lead, title, rule, roles, text, label = copy['policy']
    return f'<div class="t-container ep-content ep-text"><p>{e(lead)}</p><h2>{e(title)}</h2>{bullets(rule, 4)}<p>{e(roles)}</p>{with_link(text, label)}</div>'


def consultations(copy, lang):
    return '<div class="t-container ep-content">' + ''.join(f'<p>{e(text)}</p>' + cards([(title, '#main', '')], 1) for text, title in copy['consultations']) + '</div>'


def co_creation(copy, lang):
    return f'<div class="t-container ep-content ep-text ep-content--short">{with_link(*copy["co-creation"])}</div>'


def open_data(copy, lang):
    lead, goal, request, portal = copy['open-data']
    bodies = [f'<div class="ep-text"><p>{e(lead)}</p>{bullets(goal, 3)}{with_link(*request)}</div>{with_link(*portal)}']
    bodies += [f'<p>{e(copy["tab_text"].format(name.lower() if lang == "en" else name))}</p>' for name in copy['tabs'][1:]]
    buttons = ''.join(f'<button class="tab tab--h" type="button" id="tab-{key}" data-panel="{key}"><span class="tab__text">{e(name)}</span></button>' for key, name in zip(TABS, copy['tabs']))
    panels = ''.join(f'<section class="ep-tab-panel" id="{key}"><h2>{e(name)}</h2>{body}</section>' for key, name, body in zip(TABS, copy['tabs'], bodies))
    return f'<div class="t-container ep-content" data-ep-tabs><div class="tab-list tab-list--h ep-tabs" aria-label="{copy["tabs_label"]}" hidden>{buttons}</div>{panels}</div>'


def complaints(copy, lang):
    return f'<div class="t-container ep-content">{cards([(title, "#main", "") for title in copy["complaints"]], 3)}</div>'


def voice_reports(copy, lang):
    return f'<div class="t-container ep-content">{cards([(copy["report"].format(year), "#main", "") for year in range(2024, 2018, -1)], 3, action=copy["download"])}</div>'


def social_media(copy, lang):
    return f'<div class="t-container ep-content ep-social">{cards([(title, "#main", icon) for title, icon in copy["social"]], 3, " ep-cards--fixed")}{with_link(*copy["social_note"])}</div>'


CONTENT = {'policy': policy, 'consultations': consultations, 'co-creation': co_creation, 'open-data': open_data, 'complaints': complaints,
           'voice-reports': voice_reports, 'statistics': statistics, 'social-media': social_media}
CARD = {'composites': ('card', 'service-card')}
NEEDS = {  # component files of each page
    'policy': {'components': ('list',)}, 'consultations': CARD, 'co-creation': {}, 'complaints': CARD, 'voice-reports': CARD, 'social-media': CARD,
    'open-data': {'components': ('list', 'tab'), 'scripts': ('final/components/tab/tab.js',), 'own_scripts': ('../e-participation.js',)},
    'statistics': {'components': ('chip', 'label', 'table'), 'composites': ('charts', 'filtration'), 'scripts': CHART_SCRIPTS, 'own_scripts': ('../e-participation.js',)},
}


def write(lang, copy):
    suffix, other = ('', 'en') if lang == 'ar' else ('-en', 'ar')
    page = lambda name, title, body, needs: frame.write_site_page(BASE, name + suffix, title, body, lang, address(name, other), styles=('../e-participation.css',), body_class='ep', updated_end=True, **needs)
    page('e-participation', copy['title'], frame.hero(copy['title'], ((frame.SITE[lang]['home'], '#main'), (copy['entity'], '#main')), copy['text'], lang, 'ep') + home(copy, lang), CARD)
    for name, card in zip(PAGES, copy['cards']):
        title = copy['titles'].get(name, card)
        page(name, title, frame.hero(title, ((copy['title'], address('e-participation', lang)),), lang=lang, name='ep') + CONTENT[name](copy, lang), NEEDS[name])


def main():
    frame.write_runtime()
    write('ar', AR)
    write('en', EN)
    frame.write_gallery(BASE, 'قالب المشاركة الإلكترونية')


if __name__ == '__main__':
    main()
