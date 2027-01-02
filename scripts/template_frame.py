"""Page frame shared by the templates of final/t-components: header, footer, document and gallery.

A template passes its own texts from Figma; the markup comes from the components.
"""
import html
import json
from pathlib import Path
import re
try:
    from scripts.breadcrumb_markup import render_breadcrumb
    from scripts.build_site import render
    from scripts.component_paths import runtime_source
    from scripts.digital_stamp_markup import render_stamp
    from scripts.feedback_markup import render_feedback
    from scripts.icons import icon
except ImportError:
    from breadcrumb_markup import render_breadcrumb
    from build_site import render
    from component_paths import runtime_source
    from digital_stamp_markup import render_stamp
    from feedback_markup import render_feedback
    from icons import icon

ROOT = Path(__file__).resolve().parents[1]
TEMPLATES = ROOT / 'final/t-components'
UP = '../../../../'
SHARED = '../../_shared/'
ICONS = SHARED + 'assets/'
e = lambda value: html.escape(str(value), quote=True)

ARROW = '<span class="btn__icon t-arrow" aria-hidden="true">' + icon('arrow-right-02', 24, 'focusable="false"') + '</span>'

# Always loaded; a template adds the components of its own content.
FRAME_COMPONENTS = ('breadcrumb', 'button', 'link', 'radio', 'text-input', 'textarea')
# The page feedback and the breadcrumb need these. A page without updates leaves them out, unless it names them.
UPDATES_ONLY = {'breadcrumb', 'radio', 'text-input', 'textarea', 'page-feedback'}
FRAME_COMPOSITES = ('digital-stamp', 'footer', 'navigation-header', 'page-feedback', 'second-nav-header')
COPY = {
    'ar': {'skip': 'تخطي إلى المحتوى الرئيسي', 'brand': 'شعار المنصة', 'menu': 'القائمة', 'navigation': 'التنقل الرئيسي', 'footer': 'روابط التذييل'},
    'en': {'skip': 'Skip to main content', 'brand': 'Platform Logo', 'menu': 'Menu', 'navigation': 'Main navigation', 'footer': 'Footer links'},
}
# Sample texts of the header and footer, the same in every official template file.
SITE = {
    'ar': {
        'home': 'الرئيسية', 'crumbs': 'مسار التنقل',
        'menu': 'تبويب {}', 'date': '3-سبتمبر-2024',
        'search': 'البحث', 'other': 'English', 'login': 'تسجيل الدخول',
        'groups': (
            ('ملخص', ('حول [اسم البوابة]', 'الخصوصية وشروط الاستخدام', 'كيفية استخدام [اسم البوابة]', 'الأخبار والأحداث', 'إحصائيات اتفاقية مستوى الخدمة')),
            ('روابط مهمة', ('بوابة الخدمة الوطنية', 'البيانات الحكومية المفتوحة', 'الاستراتيجية الوطنية للبيانات والذكاء الاصطناعي', 'بوابة البيانات المفتوحة', 'بوابة المشاركة الإلكترونية')),
            ('الاتصال والدعم', ('مركز العملاء', 'تواصل معنا', 'شارك معنا', 'تقديم شكوى', 'الإبلاغ عن الفساد'))),
        'tools': (('تابعنا على', (('إنستغرام', 'instagram'), ('لينكد إن', 'linkedin'), ('إكس', 'x'))),
                  ('أدوات الاتاحة والوصول', (('خيارات العرض', 'view'), ('تكبير النص', 'search-add'), ('لغة الإشارة', 'sign')))),
        'legal': ('خريطة الموقع', 'RSS', 'تطبيق الجوال'), 'rights': 'جميع الحقوق محفوظة لهيئة الحكومة الرقمية © 2024',
        'developed': 'تم تطويره وصيانته بواسطة [أدخل اسم الجهة]', 'updated': 'تاريخ آخر تعديل: 04/12/2020', 'modified': 'تاريخ آخر تعديل: 04/12/2020 - 4:13 م بتوقيت السعودية',
    },
    'en': {
        'home': 'Home', 'crumbs': 'Breadcrumb',
        'menu': 'Item {}', 'date': '3-Sep-2024',
        'search': 'Search', 'other': 'عربي', 'login': 'Login',
        'groups': (
            ('Overview', ('About [name of the portal]', 'Privacy and terms of use', 'How to use [name of the portal]', 'News and events', 'Service level agreement statistics')),
            ('Important links', ('National service portal', 'Open government data', 'National strategy for data & Artificial intelligence', 'Open data portal', 'E-Participation portal')),
            ('Contact & support', ('Customer hub', 'Contact us', 'Engage with Us', 'Submit complaint', 'Report corruption'))),
        'tools': (('Social Media', (('X', 'x'), ('LinkedIn', 'linkedin'), ('Instagram', 'instagram'))),
                  ('Accessibility Tools', (('Sign language', 'sign'), ('Enlarge text', 'search-add'), ('View options', 'view')))),
        'legal': ('Sitemap', 'RSS', 'Mobile App'), 'rights': 'All Right Reserved For Digital Government Authority © 2024',
        'developed': 'Developed and Maintained by [insert the name of the entity]', 'updated': 'Last Modified Date: 04/12/2020', 'modified': 'Last Modified Date: 04/12/2020 - 4:13 PM Saudi Arabia Time',
    },
}
SECOND_NAV_AR = (('Local information', 'معلومات محلية'), ('Weather', 'الطقس'), ('"Date"', '"التاريخ"'), ('"Time"', '"الوقت"'), ('"Location"', '"الموقع"'), ('Cloudy', 'غائم'),
                 ('2:30 PM', '2:30 مساءً'), ('Al-Riyadh', 'الرياض'), ('Page tools', 'أدوات الصفحة'), ('Voice input', 'الإدخال الصوتي'), ('Zoom out', 'تصغير'), ('Zoom in', 'تكبير'), ('View options', 'خيارات العرض'))


def header(menu, actions, brand='#main', lang='ar'):
    """menu: (label, href, current). actions: (label, icon, href, attributes)."""
    copy = COPY[lang]
    chevron = (f'<span class="nav-header__chevron" aria-hidden="true"><img class="nav-header__glyph--default" src="{ICONS}chevron.svg" alt="">'
               f'<img class="nav-header__glyph--white" src="{ICONS}chevron-white.svg" alt=""></span>')
    items = ''.join(f'<li class="nav-header__entry"><a class="nav-header__item" href="{href}"{" aria-current=" + chr(34) + "page" + chr(34) if current else ""}>'
                    f'<span class="nav-header__label">{label}</span>{chevron}</a></li>' for label, href, current in menu)
    tools = ''.join(f'<a class="nav-header__action" href="{href}"{attributes}><span class="nav-header__icon{" t-flip" if icon == "header-search" else ""}" aria-hidden="true"><img src="{ICONS}{icon}.svg" alt=""></span>'
                    f'<span class="nav-header__label">{label}</span></a>' for label, icon, href, attributes in actions)
    return (f'<header class="t-header"><div class="nav-header nav-header--centered"><div class="nav-header__bar">'
            f'<a class="nav-header__brand t-brand" href="{brand}"><img src="{ICONS}palm.svg" width="48" height="48" alt=""><span>{copy["brand"]}</span></a>'
            f'<button class="nav-header__toggle" type="button" aria-expanded="true" aria-controls="t-navigation" aria-label="{copy["menu"]}" hidden><span class="nav-header__toggle-face"><span class="nav-header__icon" aria-hidden="true">'
            '<img src="final/s-components/navigation-header/assets/header-imgElements6.svg" alt=""></span></span></button>'
            f'<nav class="nav-header__navigation" id="t-navigation" aria-label="{copy["navigation"]}"><ul class="nav-header__menu">{items}</ul></nav>'
            f'<div class="nav-header__actions">{tools}</div></div></div></header>')


def second_nav(date, lang='ar'):
    """The gray Second Nav Header of the component. date: (ISO date, text)."""
    source = (ROOT / 'final/s-components/second-nav-header/template.html').read_text()
    markup = re.search(r'<section class="second-nav-header" .*?</section>', source, re.S)[0]
    for old, new in (('2024-09-03', date[0]), ('3-Sep-2024', date[1]), *(SECOND_NAV_AR if lang == 'ar' else ())):
        assert old in markup, old
        markup = markup.replace(old, new)
    if lang == 'ar':  # Figma (RTL) starts the tools with the view button and ends with the microphone.
        head, tools, tail = re.match(r'(.*<div class="second-nav-header__actions"[^>]*>)(.*)(</div>\s*</section>)', markup, re.S).groups()
        markup = head + ''.join(reversed(re.findall(r'<button.*?</button>', tools, re.S))) + tail
    return markup + '\n'


def logo(lang='ar'):
    return f'<span class="ds-footer__logo"><img src="{ICONS}palm.svg" alt="">{COPY[lang]["brand"]}</span>'


def footer(groups, tools, legal, rights, developed, updated, logos, lang='ar'):
    """groups: (title, labels). tools: (title, ((label, icon), …)). The links of the sample go to #main."""
    link = lambda label, inline='': render('final/s-components/footer/link.html', {'label': label, 'href': '#main', 'link_theme': 'link--on-color', 'inline_class': inline})
    navigation = ''.join(render('final/s-components/footer/group.html', {'title': title, 'links': ''.join(link(label) for label in labels)}, ('links',)) for title, labels in groups)
    navigation += '<div class="ds-footer__group ds-footer__tools">' + ''.join(
        f'<div class="ds-footer__tool-group"><h2 class="ds-footer__heading">{title}</h2><div class="ds-footer__controls">' + ''.join(
            f'<a class="btn btn--md btn--icon-only btn--secondary-outline-on-color" href="#main" aria-label="{label}"><span class="ds-footer__control-icon ds-footer__control-icon--glyph" aria-hidden="true"><img src="{ICONS}footer-{icon}.svg" alt=""></span></a>'
            for label, icon in controls) + '</div></div>' for title, controls in tools) + '</div>'
    return render('final/s-components/footer/template.html', {
        'theme_class': 'ds-footer--dark ds-footer--stacked t-footer', 'navigation': f'<nav class="ds-footer__navigation" aria-label="{COPY[lang]["footer"]}">{navigation}</nav>',
        'legal_links': '<ul class="ds-footer__legal-links">' + ''.join(link(label, 'link--inline') for label in legal) + '</ul>',
        'copyright': rights, 'extra_links': f'<p class="ds-footer__updated">{developed}</p>',
        'updated': f'<p class="ds-footer__updated t-footer__date">{updated}</p>', 'logos': logos,
    }, ('navigation', 'legal_links', 'extra_links', 'updated', 'logos'))


def last_modified(text, end=False):
    return f'<div class="t-container t-updated{" t-updated--end" if end else ""}"><p>{text}</p></div>'


def page_feedback(subject, lang='ar'):
    return render_feedback('page', subject, render, {'percentage': 60, 'count': 2843}, lang=lang)


def write_page(base, name, title, body, *, lang='ar', styles, components=(), composites=(), scripts=(), own_scripts=(), body_class='', before='', head='', updates='', foot='', dialogs=''):
    """Write base/pages/<name>.html. styles and own_scripts belong to the template; scripts to components."""
    direction = 'rtl' if lang == 'ar' else 'ltr'
    left_out = set() if updates else UPDATES_ONLY
    form = ('final/components/checkbox/checkbox-2.css', 'styles/composites/feedback.css') if updates else ()
    paths = ['token.css', 'styles/base/global.css', 'styles/base/accessibility.css', 'assets/fonts/fonts.css',
             *(f'final/components/{n}/{n}.css' for n in sorted({*FRAME_COMPONENTS, *components} - left_out.difference(components))), *form,
             *(f'final/s-components/{n}/{n}.css' for n in sorted({*FRAME_COMPOSITES, *composites} - left_out.difference(composites))), SHARED + 'template.css', *styles]
    stamp = render_stamp({}, render, direction, reference=True).replace('href="#reference-registration"', 'href="#main"')
    document = (f'<!doctype html>\n<html lang="{lang}" dir="{direction}">\n<head>\n<meta charset="utf-8">\n<meta name="viewport" content="width=device-width, initial-scale=1">\n'
                f'<title>{e(title)}</title>\n' + ''.join(f'<link rel="stylesheet" href="{path}">\n' for path in paths) + f'</head>\n<body class="t-page{" " + body_class if body_class else ""}">\n'
                f'<a class="skip-link" href="#main">{COPY[lang]["skip"]}</a>\n{stamp}\n{before}{head}\n<main id="main" tabindex="-1">\n{body}\n</main>\n{updates}\n{foot}\n{dialogs}\n'
                + ''.join(f'<script src="{path}" defer></script>\n' for path in (*scripts, *(('styles/composites/feedback.js',) if updates else ()), SHARED + 'runtime/navigation-header.js', SHARED + 'runtime/digital-stamp.js', *own_scripts)) + '</body>\n</html>\n')
    for folder in ('token.css', 'styles/', 'assets/fonts/', 'final/'):
        document = document.replace(f'="{folder}', f'="{UP}{folder}')
    (base / 'pages').mkdir(parents=True, exist_ok=True)
    (base / 'pages' / (name + '.html')).write_text('\n'.join(line.rstrip() for line in document.splitlines()) + '\n')


def hero(title, crumbs, text='', lang='ar', name='t'):
    """Breadcrumb, page title and optional text. crumbs: ((label, href), …) without the current page, or None for no breadcrumb.
    text: one paragraph or a tuple of paragraphs."""
    trail = '' if crumbs is None else render_breadcrumb([{'label': label, 'href': href} for label, href in crumbs] + [{'label': title, 'current': True}], render, navigation_label=SITE[lang]["crumbs"])
    lead = ''.join(f'<p>{e(part)}</p>' for part in ((text,) if isinstance(text, str) else text) if part)
    return f'<div class="{name}-hero"><div class="t-container {name}-hero__content">{trail}<h1>{e(title)}</h1>{lead}</div></div>'


def topic_card(title, href='#main', *, icon='', action='', level=2, modifier='', text='', facts=()):
    """Service Card with one action: an arrow, or the text of action. The title names both.
    icon: address of an image, or the inline icon itself. facts: ((label, value), …) under the text."""
    drawing = icon if icon.startswith('<svg') else f'<img src="{icon}" alt="">'
    picture = f'<span class="service-card__icon" aria-hidden="true">{drawing}</span>' if icon else ''
    body = (f'<p class="card__body">{e(text)}</p>' if text else '') + ''.join(f'<p class="card__body t-card__fact"><strong>{e(label)}:</strong> {e(value)}</p>' for label, value in facts)
    name = f'{action}: {title}' if action else title
    face = f'<span class="btn__text">{e(action)}</span>' if action else ARROW
    return (f'<li class="card service-card{" " + modifier if modifier else ""}">{picture}<div class="card__content"><h{level} class="card__title">{e(title)}</h{level}>{body}</div>'
            f'<div class="card__actions t-card__actions"><a class="btn btn--secondary-solid" href="{e(href)}" aria-label="{e(name)}">{face}</a></div></li>')


COPY_WORDS = {'ar': ('نسخ {}: {}', 'تم النسخ', 'تعذّر النسخ'), 'en': ('Copy {}: {}', 'Copied', 'Could not copy')}


def copy_button(label, value, lang='ar'):
    """Button that copies value; label says what it is. The page needs SHARED + 'copy.js' in own_scripts."""
    name, copied, failed = COPY_WORDS[lang]
    drawing = lambda file, extra='': f'<span class="btn__icon{extra}" aria-hidden="true">' + icon(file, 20, 'focusable="false"') + '</span>'
    return (f'<button class="btn btn--subtle btn--sm btn--icon-only t-copy" type="button" aria-label="{e(name.format(label, value))}" data-copy="{e(value)}" data-copied="{copied}" data-failed="{failed}" hidden>'
            f'{drawing("copy-01")}{drawing("tick-02", " t-copy__done")}</button>')


def write_site_page(base, name, title, body, lang, other, *, updated_end=False, modified=True, **options):
    """write_page with the sample header and footer. other: the same page in the other language.
    updated_end: the last-modified line stands at the end edge; the Figma templates differ.
    None: the page has no last-modified line and no page feedback.
    modified=False: only the page feedback, without the line above it."""
    copy = SITE[lang]
    switch = ' lang="en" hreflang="en"' if lang == 'ar' else ' lang="ar" hreflang="ar"'
    actions = ((copy['search'], 'header-search', '#main', ''), (copy['other'], 'header-translate', other, switch), (copy['login'], 'header-user', '#main', ''))
    write_page(base, name, title, body, lang=lang, before=second_nav(('2024-09-03', copy['date']), lang),
               head=header([(copy['menu'].format(i), '#main', False) for i in range(1, 8)], actions, lang=lang),
               updates='' if updated_end is None else (last_modified(copy['modified'], end=updated_end) if modified else '') + page_feedback(name.removesuffix('-en'), lang),
               foot=footer(copy['groups'], copy['tools'], copy['legal'], copy['rights'], copy['developed'], copy['updated'], logo(lang) * 2, lang), **options)


def write_runtime():
    """Module components as classic scripts, so the pages also open from file://."""
    folder = TEMPLATES / '_shared/runtime'
    folder.mkdir(parents=True, exist_ok=True)
    (folder / 'navigation-header.js').write_text(runtime_source('navigation-header', 'initNavigationHeaders'))
    (folder / 'digital-stamp.js').write_text(runtime_source('digital-stamp', 'initDigitalStamps'))
    core = (ROOT / 'scripts/core/index.js').read_text().replace('export function initCore', 'function initCore')
    (folder / 'core.js').write_text('(function () {\n' + core + '\ninitCore();\n})();\n')


def write_gallery(base, title):
    """List every screen of reference.json with a live preview and its Figma node."""
    reference = json.loads((base / 'reference.json').read_text())
    sections = ''
    for screen in reference['screens']:
        states = ''.join(f'<li><a class="link link--md" href="../pages/{e(state["page"])}">{e(state["name"])}</a> <bdi dir="ltr">{e(state["node"])}</bdi></li>' for state in screen['states'])
        target = '../pages/' + screen['states'][0]['page'].split('#')[0]
        sections += (f'<section class="variant"><h2 class="variant__title">{e(screen["name"])}</h2><ul class="t-gallery__states">{states}</ul>'
                     f'<div class="t-gallery__frame"><iframe src="{e(target)}" title="{e("معاينة: " + screen["name"])}" loading="lazy" tabindex="-1" inert></iframe></div></section>\n')
    links = ''.join(f'<link rel="stylesheet" href="{path}">' for path in (
        '../../../components/_showcase/showcase.css', UP + 'token.css', UP + 'styles/base/global.css', UP + 'assets/fonts/fonts.css', UP + 'final/components/link/link.css', SHARED + 'gallery.css'))
    label = reference['component']['name'].replace('-', ' ').title()
    (base / 'showcases').mkdir(parents=True, exist_ok=True)
    (base / 'showcases/index.html').write_text(
        f'<!doctype html>\n<html lang="ar" dir="rtl"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>{e(title)}</title>'
        + links + '<script src="../../../components/_showcase/showcase.js" defer></script></head>\n'
        f'<body data-showcase data-current-component="{e(reference["component"]["name"])}" data-showcase-title="{e(label)} Template"><div data-showcase-shell><main data-showcase-content class="page">\n'
        + sections + '</main></div></body></html>\n')
