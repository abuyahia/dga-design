"""Build the Home Page template in final/t-components from the approved components.

Every text comes from the DGA Figma file (see reference.json); the contract lists what is ours.
The sections are those of the Life Journeys home page, the service cards those of the Service Page.
Run: python3 scripts/build_home_page.py
"""
import re
try:
    from scripts import build_service_page as service
    from scripts import template_frame as frame
    from scripts.icons import icon
    from scripts.template_search import COPY as SEARCH_COPY, search_box
except ImportError:
    import build_service_page as service
    import template_frame as frame
    from icons import icon
    from template_search import COPY as SEARCH_COPY, search_box

BASE = frame.TEMPLATES / 'home-page'
NAME = 'home-page'
ASSETS = '../assets/'
JOURNEYS = '../../life-journeys/'
PICTURES = JOURNEYS + 'assets/'
SEARCH_PAGE = '../../search-page/pages/search-general{}.html'
AI_YEAR = 'https://sdaia.gov.sa/ar/default.aspx'
e, button = frame.e, service.button

COMPONENTS = ('chip', 'divider', 'tag', 'tooltip')
COMPOSITES = ('card', 'carousel', 'search-box', 'service-card')
SCRIPTS = ('final/components/tooltip/tooltip.js', 'final/s-components/search-box/search-box.js', 'final/s-components/carousel/carousel.js')
# Page name suffix: the picture of the first section and the footer. Only the photo pages have the second header.
PAGES = {'': ('photo', 'compact'), '-gradient': ('gradient', 'compact'), '-illustration': ('illustration', 'light'), '-long-footer': ('photo', 'long')}

LONG_TEXT = {
    'ar': 'هنا يمكنك إضافة وصف مختصر حول الغرض من البوابة متبوعًا بزر الحث على اتخاذ إجراء وصورة أو رسم توضيحي على الجانب الأيسر.',
    'en': 'Here you can add a brief description about the purpose of the portal followed with a call to action button and an image or an illustration on the left hand side.',
}
COPY = {
    'ar': {
        'title': 'الصفحة الرئيسية', 'hero': 'القسم الرئيسي', 'hero_action': 'إجراء رئيسي', 'slides': ('شريحة', 'الشرائح', 'اختيار الشريحة'),
        'about': 'قسم من نحن', 'about_action': 'إجراء ثانوي', 'number': '1.5M', 'unit': 'شخص', 'stats': ('hand', 'star', 'plus', 'users'),
        'services': 'قسم الخدمات', 'all': 'عرض الكل',
        'news': 'قسم الأخبار والمقالات', 'news_text': 'هنا يمكنك إضافة وصف مختصر حول الغرض من البوابة.', 'news_slides': ('خبر', 'الأخبار', 'اختيار الخبر'),
        'news_title': 'عنوان بطاقة الأخبار في سطرين', 'news_body': 'هنا يمكنك تضمين وصف موجز للعنوان في أربعة أسطر. هنا يمكنك تضمين وصف موجز للعنوان في أربعة أسطر.', 'more': 'قراءة المزيد',
        'partners': 'قسم الشركاء', 'partners_list': 'الشركاء', 'partners_arrows': ('الشركاء السابقون', 'الشركاء التالون'), 'partner': 'شعار المنصة', 'partner_count': 10,
        'close': 'إغلاق البحث', 'suggestions': 'اقتراحات', 'words': ('التدريب', 'الخدمات', 'المقالات'),
        'ai_year': 'عام الذكاء الاصطناعي',
        'long': {'group': 'عنوان مجموعة', 'link': 'رابط الجزء السفلي', 'contact': 'تواصل معنا', 'megaphone': 'الإعلانات الصوتية'},
    },
    'en': {
        'title': 'Home Page', 'hero': 'Hero Section', 'hero_action': 'Primary Button', 'slides': ('slide', 'Slides', 'Choose a slide'),
        'about': 'About us Section', 'about_action': 'Secondary', 'number': '1.5M', 'unit': 'Person', 'stats': ('users', 'plus', 'star', 'hand'),
        'services': 'Services Section', 'all': 'View all',
        'news': 'Articles and News Section', 'news_text': 'Here you can add a brief description about the purpose of the portal.', 'news_slides': ('article', 'News', 'Choose an article'),
        'news_title': 'The Title of the News Card in two Lines', 'news_body': 'Here you can include a brief description of the headline in four lines. Here you can include a brief description of the headline in four lines.', 'more': 'Read More',
        'partners': 'Partner Section', 'partners_list': 'Partners', 'partners_arrows': ('Previous partners', 'Next partners'), 'partner': 'Platform Logo', 'partner_count': 9,
        'close': 'Close search', 'suggestions': 'Suggestions for you', 'words': ('Training', 'Services', 'Articles'),
        'ai_year': 'Year of Artificial Intelligence',
        'long': {'group': 'Group Label', 'link': 'Footer Link', 'contact': 'Contact Us', 'megaphone': 'Audio announcements'},
    },
}


def this_year(text):
    """The sample texts of this file are those of the shared frame with the dates of 2026."""
    return text.replace('2024', '2026').replace('2020', '2026')


def suffixed(variant, lang):
    return f'{NAME}{variant}{"" if lang == "ar" else "-en"}.html'


# ── Header ──────────────────────────────────────────────────────────────────

def second_nav(lang):
    """This file draws newer icons than the component reference, the ones of Life Journeys; the labels stay as accessible names."""
    markup = frame.second_nav(('2026-09-03', this_year(frame.SITE[lang]['date'])), lang)
    for name in ('cloud', 'calendar', 'time', 'location'):
        markup = re.sub(r'<svg class="second-nav-header__icon"[^>]*aria-label="([^"]+)".*?</svg>', lambda m: f'<span class="second-nav-header__icon t-icon"><img src="{PICTURES}nav-{name}.svg" alt="{m[1]}"></span>', markup, count=1, flags=re.S)
    tools = ('view', 'zoom-in', 'zoom-out', 'mic')
    for name in tools if lang == 'ar' else reversed(tools):
        markup = re.sub(r'<svg viewBox="0 0 20 20".*?</svg>', f'<img src="{PICTURES}nav-{name}.svg" alt="">', markup, count=1, flags=re.S)
    return markup


def search_panel(copy, lang):
    """Opened by the search action of the header; without JavaScript by its link (#search)."""
    target = SEARCH_PAGE.format('' if lang == 'ar' else '-en')
    words = SEARCH_COPY[lang]
    plus = f'<span class="home-search__plus" aria-hidden="true"><img src="{ASSETS}plus.svg" alt=""></span>'
    chips = ''.join(f'<li><a class="chip chip--neutral" href="{target}?q={e(word)}">{plus}<span class="chip__label">{e(word)}</span></a></li>' for word in copy['words'])
    return (f'<div class="home-search" id="search" data-home-search><div class="t-container home-search__content">'
            f'<button class="btn-close home-search__close" type="button" aria-label="{copy["close"]}" hidden><span class="btn-close__icon t-icon t-icon--sm" aria-hidden="true"><img src="{ASSETS}close.svg" alt=""></span></button>'
            f'<form class="home-search__form" role="search" method="get" action="{target}">{search_box(words)}<button class="btn btn--primary" type="submit">{words["search"]}</button></form>'
            f'<div class="home-search__suggestions"><h2>{copy["suggestions"]}</h2><ul role="list">{chips}</ul></div></div></div>')


def header(copy, variant, lang):
    site = frame.SITE[lang]
    other, switch = ('en', ' lang="en" hreflang="en"') if lang == 'ar' else ('ar', ' lang="ar" hreflang="ar"')
    actions = ((site['search'], 'header-search', '#search', ' aria-expanded="false" aria-controls="search" data-home-search-open'), (site['other'], 'header-translate', suffixed(variant, other), switch), (site['login'], 'header-user', '#main', ''))
    markup = frame.header([(site['menu'].format(i), '#main', False) for i in range(1, 8)], actions, lang=lang)
    search = '<span class="nav-header__icon" aria-hidden="true"><img class="nav-header__glyph--{}" src="{}header-search{}.svg" alt=""><img class="nav-header__glyph--{}" src="{}header-search{}.svg" alt=""></span>'
    for old, new in ((f'<span class="nav-header__icon t-flip" aria-hidden="true"><img src="{frame.ICONS}header-search.svg" alt=""></span>', search.format('default', ASSETS, '', 'white', ASSETS, '-white')),
                     (f'<img src="{frame.ICONS}header-translate.svg" alt="">', f'<img class="home-translate" src="{ASSETS}header-translate.svg" alt="">'),
                     (f'{frame.ICONS}header-user.svg', f'{ASSETS}header-user.svg'), (f'{frame.ICONS}chevron.svg', f'{ASSETS}header-chevron.svg')):
        assert old in markup, old
        markup = markup.replace(old, new)
    return markup.replace('</header>', search_panel(copy, lang) + '</header>')


# ── Sections ────────────────────────────────────────────────────────────────

def title(ident, text, action=''):
    return f'<div class="lj-section__title"><h2 id="{ident}">{e(text)}</h2>{button(action, style="secondary-outline") if action else ""}</div>'


def head(ident, text, action, lead, modifier=''):
    return f'<div class="t-container lj-section__head">{title(ident, text, action)}<p class="lj-section__text{modifier}">{e(lead)}</p></div>'


def carousel(label, slides, words, lang, modifier='', attributes=''):
    """words: the name of one slide, of the row and of the dots."""
    slide, row, choose = words
    kind, *_, position, go, status = service.COPY[lang]['carousel']
    items = ''.join(f'<div class="carousel__slide" role="group" aria-roledescription="{slide}" aria-label="{position.format(i, len(slides))}">{body}</div>\n' for i, body in enumerate(slides, 1))
    return (f'<section class="carousel{modifier}" data-carousel{attributes} aria-roledescription="{kind}" aria-label="{e(label)}" data-dot-label="{go}" data-status-label="{status}">'
            f'<div class="carousel__stage"><div class="carousel__track" role="group" aria-label="{row}" tabindex="0">\n{items}</div></div><div class="carousel__controls" role="group" aria-label="{choose}"></div></section>')


def hero(copy, picture, lang):
    style = 'primary' if picture == 'illustration' else 'primary-on-color'
    slide = lambda tag: (f'<div class="lj-hero__slide"><div class="t-container lj-hero__content"><div><{tag} class="lj-hero__title">{copy["hero"]}</{tag}><p>{LONG_TEXT[lang]}</p></div>{button(copy["hero_action"], style=style)}</div></div>')
    drawing = f'<img class="home-hero__art" src="{ASSETS}hero-illustration.png" width="1656" height="932" alt="">' if picture == 'illustration' else ''
    return f'<div class="lj-hero home-hero home-hero--{picture}">{drawing}{carousel(copy["hero"], [slide("h1")] + [slide("h2")] * 3, copy["slides"], lang)}</div>'


def about(copy, lang):
    stats = ''.join(f'<li class="lj-stat"><span class="lj-stat__icon" aria-hidden="true"><img src="{PICTURES}stat-{name}.svg" alt=""></span><strong>{copy["number"]}</strong><span>{copy["unit"]}</span></li>' for name in copy['stats'])
    return f'<section class="lj-section" aria-labelledby="about-title">{head("about-title", copy["about"], copy["about_action"], LONG_TEXT[lang], " home-about__text")}<ul class="lj-stats" role="list">{stats}</ul></section>'


def services(copy, lang):
    return f'<section class="lj-section lj-section--gray" aria-labelledby="services-title">{head("services-title", copy["services"], copy["all"], LONG_TEXT[lang])}{service.cards(service.COPY[lang], copy["services"])}</section>'


def news(copy, lang):
    """Three cards side by side; on phones a row of six, so that its four dots and both edges of the frame are there."""
    card = (f'<article class="card service-card"><img class="lj-news__image" src="{PICTURES}news.jpg" width="384" height="250" alt=""><div class="card__content"><h3 class="card__title">{e(copy["news_title"])}</h3>'
            f'<p class="card__body">{e(copy["news_body"])}</p></div><div class="card__actions">{button(copy["more"])}</div></article>')
    return (f'<section class="lj-section" aria-labelledby="news-title">{head("news-title", copy["news"], copy["all"], copy["news_text"])}'
            f'{carousel(copy["news"], [card] * 6, copy["news_slides"], lang, " carousel--peek home-news", " data-stops=" + chr(34) + "4" + chr(34))}</section>')


def partners(copy, lang):
    previous, following = copy['partners_arrows']
    start, end = ('right', 'left') if lang == 'ar' else ('left', 'right')
    partner = f'<li class="card lj-partner"><img src="{frame.ICONS}palm.svg" width="42" height="42" alt=""><span>{copy["partner"]}</span></li>'
    arrow = lambda direction, side, label: (f'<button class="btn btn--secondary-solid btn--icon-only" type="button" data-lj-scroll="{direction}" aria-label="{label}"><span class="btn__icon" aria-hidden="true">'
                                            + icon(f'arrow-{side}-01', 24, kind='stroke') + '</span></button>')
    return (f'<section class="lj-section" aria-labelledby="partners-title"><div class="t-container lj-partners"><h2 id="partners-title">{copy["partners"]}</h2><div class="lj-partners__row home-partners">'
            f'{arrow("previous", start, previous)}<ul role="list" tabindex="0" aria-label="{copy["partners_list"]}">{partner * copy["partner_count"]}</ul>{arrow("next", end, following)}</div></div></section>')


# ── Footer ──────────────────────────────────────────────────────────────────

def logos(copy, lang, kind):
    colour = '-color' if kind == 'light' else ''
    width = 106 if lang == 'ar' and kind != 'long' else 125  # As in the frames.
    year = f'<a class="home-year" href="{AI_YEAR}"><img src="{ASSETS}ai-year{colour}.svg" width="{width}" height="42" alt="{copy["ai_year"]}"></a>'
    return year + frame.logo(lang)


def footer(copy, lang, kind):
    site, long = frame.SITE[lang], copy['long']
    groups, tools, legal = site['groups'], site['tools'], site['legal']
    if kind == 'long':
        groups = ((long['group'], (long['link'],) * 10),) * 6
        social, (access_title, access) = (tools[0], tools[1])
        at = access.index(next(item for item in access if item[1] == 'search-add'))
        at += lang == 'en'  # Beside the view button in both languages.
        tools = ((access_title, (*access[:at], (long['megaphone'], 'megaphone'), *access[at:])), social)
        legal = legal[:2]
    markup = frame.footer(groups, tools, legal, this_year(site['rights']), site['developed'], this_year(site['updated']), logos(copy, lang, kind), lang)
    markup = markup.replace(f'{frame.ICONS}footer-', f'{ASSETS}footer-').replace('t-footer"', f't-footer home-footer home-footer--{kind}"', 1)
    if kind == 'light':
        for old, new in (('ds-footer--dark ', ''), ('link--on-color', 'link--neutral'), ('btn--secondary-outline-on-color', 'btn--secondary-outline')):
            assert old in markup, old
            markup = markup.replace(old, new)
        markup = re.sub(r'(assets/footer-[a-z-]+)\.svg', r'\1-dark.svg', markup)
    if kind == 'long':
        link = '<a class="link link--sm link--on-color" href="tel:199099"><bdi dir="ltr">199099</bdi></a>'
        row = '<div class="ds-footer__group ds-footer__tools">'
        assert row in markup
        markup = markup.replace(row, f'{row}<div class="ds-footer__tool-group"><h2 class="ds-footer__heading">{long["contact"]}</h2><div class="ds-footer__controls">{link}</div></div>')
    return markup


# ── Page ────────────────────────────────────────────────────────────────────

def page(variant, lang):
    copy, (picture, foot) = COPY[lang], PAGES[variant]
    body = '\n'.join((hero(copy, picture, lang), about(copy, lang), services(copy, lang), news(copy, lang), partners(copy, lang)))
    frame.write_page(BASE, suffixed(variant, lang).removesuffix('.html'), copy['title'], body, lang=lang, before=second_nav(lang) if picture == 'photo' else '', head=header(copy, variant, lang),
                     foot=frame.last_modified(this_year(frame.SITE[lang]['modified']), end=lang == 'en') + '\n' + footer(copy, lang, foot),
                     components=COMPONENTS, composites=COMPOSITES, styles=(JOURNEYS + 'life-journeys.css', '../home-page.css'), scripts=SCRIPTS,
                     own_scripts=(JOURNEYS + 'life-journeys.js', '../home-page.js'), body_class='lj home-page')


def main():
    frame.write_runtime()
    for variant in PAGES:
        for lang in COPY:
            page(variant, lang)
    frame.write_gallery(BASE, 'قالب الصفحة الرئيسية')


if __name__ == '__main__':
    main()
