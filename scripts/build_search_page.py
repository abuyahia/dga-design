"""Build the Search Page template in final/t-components from the approved components.

Every text comes from the DGA Figma file (see reference.json); corrected typing mistakes
and the sample options of the filter are listed in search-page.contract.md.
Run: python3 scripts/build_search_page.py
"""
import re
try:
    from scripts import template_frame as frame
    from scripts.icons import icon
except ImportError:
    import template_frame as frame
    from icons import icon

BASE = frame.TEMPLATES / 'search-page'
e = frame.e
COMPONENT = {name: (frame.ROOT / f'final/{path}/template.html').read_text() for name, path in
             (('search-box', 's-components/search-box'), ('filtration', 's-components/filtration'), ('pagination', 'components/pagination'))}
PAGES = ('search-services', 'search-services-grid', 'search-general')
SERVICE_OPTIONS = 6
AR = {
    'query': 'السكنية', 'title': 'نتيجة البحث عن “{}”', 'count': '{} نتيجة وجدت', 'total': 50, 'empty': 'لا توجد بيانات',
    'search': 'بحث', 'clear': 'مسح البحث', 'voice': 'البحث بالصوت', 'results': 'نتائج البحث',
    'name': 'حجز الوحدات السكنية قيد الإنشاء', 'label': 'وسم', 'action': 'إجراء', 'date': '20-نوفمبر-2024',
    'text': 'وصف الخدمة مثل لشراء قطعة أرض لبناء منزلك، يتطلب ذلك توثيق عملية البيع والشراء في مكاتب التوثيق أو خدمات الكاتب العدل لتسجيل العقار باسمك.',
    'types': ('الأخبار', 'الخدمات', 'مقالات'), 'first_text': 1,
    'sort': 'ترتيب حسب', 'orders': {'asc': 'تصاعدي', 'desc': 'تنازلي'},
    'filter': {'name': 'تصفية', 'values': 'النوع', 'many': '({n} من الاختيارات)', 'one': '(اختيار واحد)', 'search': 'بحث', 'search_label': 'البحث في الخيارات', 'option': 'خيار {}',
               'more': ('عرض المزيد', ''), 'apply': 'تطبيق الاختيارات', 'clear': 'إزالة التصفية', 'applied': 'عوامل التصفية المطبقة', 'remove': 'إزالة {name}'},
    'pages': {'name': 'صفحات النتائج', 'previous': 'الصفحة السابقة', 'next': 'الصفحة التالية', 'page': 'الصفحة {}', 'more': 'صفحات أخرى'},
}
EN = {
    'query': 'housing', 'title': 'Search results “{}”', 'count': '{} Result(s) found', 'total': 50, 'empty': 'No Data Found',
    'search': 'Search', 'clear': 'Clear search', 'voice': 'Search by voice', 'results': 'Search results',
    'name': 'Reservation of housing units under construction', 'label': 'Label', 'action': 'Action', 'date': '20-Nov-2024',
    'text': 'Service description example To buy a plot to build your house, this requires documenting the sale and purchase process in the notarial offices or notary services to register the property in your name.',
    'types': ('News', 'Services', 'Articles'), 'first_text': 3,
    'sort': 'Sort', 'orders': {'asc': 'Ascending', 'desc': 'Descending'},
    'filter': {'name': 'Filter', 'values': 'Variant', 'many': '({n} selections)', 'one': '(1 selection)', 'search': 'Search', 'search_label': 'Search options', 'option': 'Option {}',
               'more': ('Show', 'more'), 'apply': 'Apply Filters', 'clear': 'Clear Filter', 'applied': 'Applied filters', 'remove': 'Remove {name}'},
    'pages': {'name': 'Pages of results', 'previous': 'Previous page', 'next': 'Next page', 'page': 'Page {}', 'more': 'More pages'},
}


def part(component, pattern):
    """Markup taken from the template of a component."""
    return re.search(pattern, COMPONENT[component], re.S)[0]


def address(**query):
    return e('?' + '&'.join(f'{key}={value}' for key, value in query.items()))


# ── Search ────────────────────────────────────────────────────────────────────

def search_form(copy):
    box = 'search-box'
    return (f'<form class="t-container sp-search" role="search" method="get" data-sp-search><div class="search-box search-box--md" data-search-box><div class="search-box__field">'
            f'{part(box, r"<svg class=.search-box__icon.*?</svg>")}<input class="search-box__input" type="search" name="q" aria-label="{copy["search"]}" placeholder="{copy["search"]}" autocomplete="off">'
            f'{part(box, r"<button class=.search-box__clear.*?</button>").replace("Clear search", copy["clear"])}'
            f'{part(box, r"<span class=.divider divider--vertical search-box__divider.*?</span>")}'
            f'<span class="tooltip-anchor" data-tooltip data-placement="bottom">{part(box, r"<button class=.search-box__voice.*?</button>").replace("Search by voice", copy["voice"]).replace("site-search-voice", "search-voice")}'
            f'<span class="tooltip" role="tooltip" id="search-voice"><span class="tooltip__body"><span class="tooltip__title">{copy["voice"]}</span></span></span></span></div></div>'
            f'<button class="btn btn--primary sp-search__submit" type="submit"><span class="btn__text">{copy["search"]}</span></button></form>')


# ── Filter and sort ───────────────────────────────────────────────────────────

def filtration(copy, options, order):
    """Filtration component with one checkbox list. options: (value, label, number of results)."""
    words, name = copy['filter'], 'filtration'
    trigger = part(name, r'<button class="btn btn--neutral filtration__trigger".*?</button>').replace('service-panel', 'search-filter').replace('>Filter<', f'>{words["name"]}<')
    chip = part(name, r'<template>.*?</template>')
    tick = part(name, r'<span class="checkbox__box".*?</span>')
    search = part(name, r'<div class="search-box search-box--md" data-search-box data-filtration-search hidden>.*?</button>\s*</div>\s*</div>')
    search = search.replace('Search options', words['search_label']).replace('placeholder="Search"', f'placeholder="{words["search"]}"').replace('Clear search', copy['clear'])
    chevron = part(name, r'<button class="btn btn--transparent btn--md" type="button" data-filtration-more.*?</button>')
    chevron = re.search(r'<span class="btn__icon".*</span>', chevron, re.S)[0]
    before, after = words['more']
    rows = ''.join(f'<li><label class="filtration__option"><span class="checkbox checkbox--xs checkbox--neutral"><input class="checkbox__input" type="checkbox" name="type" value="{e(value)}">{tick}</span>'
                   f'<span class="filtration__option-text">{e(label)} <span class="filtration__count">({count})</span></span></label></li>' for value, label, count in options)
    return (f'<div class="filtration filtration--overlay filtration--end sp-filter" data-filtration>{trigger}'
            f'<ul class="filtration__results" aria-label="{words["applied"]}" data-remove-label="{words["remove"]}" hidden>{chip}</ul>'
            f'<form class="filtration__panel" id="search-filter" method="get" aria-label="{words["name"]}" autocomplete="off" data-sp-filter><input type="hidden" name="q" value="{copy["query"]}"><input type="hidden" name="sort" value="{order}">'
            f'<div class="filtration__section filtration__section--compact"><span class="label label--semibold" id="filter-type"><span class="label__text">{words["values"]} '
            f'<span class="filtration__count" data-filtration-selected="{words["many"]}" data-one="{words["one"]}" hidden></span></span></span>{search}'
            f'<ul class="filtration__options" role="group" aria-labelledby="filter-type">{rows}</ul><p class="filtration__empty sp-filter__empty" role="status" hidden>{copy["empty"]}</p>'
            f'<button class="btn btn--transparent btn--md" type="button" data-filtration-more="3" hidden><span class="btn__text"><span>{before} <span data-filtration-rest></span>{" " + after if after else ""}</span></span>{chevron}</button></div>'
            f'<div class="filtration__actions"><button class="btn btn--primary" type="submit"><span class="btn__text"><span>{words["apply"]} <span data-filtration-count hidden>(0)</span></span></span></button>'
            f'<button class="btn btn--secondary-solid" type="reset"><span class="btn__text">{words["clear"]}</span></button></div></form></div>')


def sort(copy, order):
    """Sort button. order: '' (not sorted), 'asc' or 'desc'. The link opens the next order."""
    icons = icon('sorting-05', 24, 'class="sp-sort__none" focusable="false"') + icon('sort-by-down-02', 24, 'class="sp-sort__order" focusable="false"')
    return (f'<a class="btn btn--secondary-outline sp-sort" href="{address(q=copy["query"], sort="desc" if order == "asc" else "asc")}" data-sp-sort="{order}"><span class="btn__text">{copy["sort"]}</span>'
            f'<span class="sr-only" data-sp-order>{copy["orders"].get(order, "")}</span><span class="btn__icon" aria-hidden="true">{icons}</span></a>')


def heading(copy, lang, options, order):
    title, count = copy['title'], copy['count']
    tools = [filtration(copy, options, order), sort(copy, order)]
    return (f'<div class="sp-head"><div class="sp-head__text"><h1>{title.replace("{}", "<bdi data-sp-query>" + copy["query"] + "</bdi>")}</h1>'
            f'<p class="sp-head__count" role="status">{count.replace("{}", "<span data-sp-count>" + str(copy["total"]) + "</span>")}</p></div>'
            f'<div class="sp-tools">{"".join(tools if lang == "en" else reversed(tools))}</div></div>')


# ── Results ───────────────────────────────────────────────────────────────────

def tags(labels):
    return ''.join(f'<span class="tag tag--sm"><span class="tag__text">{e(label)}</span></span>' for label in labels)


def service(copy, value):
    return (f'<li class="card service-card" data-sp-item="{value}"><div class="card__content"><h2 class="card__title" data-sp-text>{e(copy["name"])}</h2><p class="card__body" data-sp-text>{e(copy["text"])}</p></div>'
            f'<div class="service-card__tags">{tags([copy["label"]] * 3)}</div><div class="card__actions"><a class="btn btn--primary" href="#main" aria-label="{e(copy["action"] + ": " + copy["name"])}"><span class="btn__text">{copy["action"]}</span></a></div></li>')


def result(copy, value, label, text):
    return (f'<li class="sp-result" data-sp-item="{value}"><div class="service-card__tags">{tags([label])}</div><h2 class="sp-result__title"><a class="link link--md" href="#main" data-sp-text>{e(copy["name"])}</a></h2>'
            f'<p class="sp-result__text" data-sp-text>{e(text)}</p><p class="sp-result__date"><time datetime="2024-11-20">{copy["date"]}</time></p></li>')


def results(copy, items, modifier=''):
    return f'<ul class="sp-list{modifier}" role="list" aria-label="{copy["results"]}" data-sp-list>{items}</ul><p class="sp-empty" data-sp-empty hidden>{copy["empty"]}</p>'


def pagination(copy, pages=(1, 2, 3), hidden=(4, 5, 6, 7, 8), last=999):
    """Pagination component with real links."""
    words, name = copy['pages'], 'pagination'
    arrow = lambda side: part(name, rf'<button class="pagination__nav pagination__nav--{side}".*?</button>')
    picture = lambda side: re.search(r'<svg.*</svg>', arrow(side), re.S)[0]
    check = part(name, r'<svg class="pagination__overflow-check".*?</svg>')
    link = lambda number, kind, before='': (f'<a class="pagination__{kind}" href="{address(q=copy["query"], page=number)}" data-sp-page="{number}" aria-label="{words["page"].format(number)}"'
                                            f'{" aria-current=" + chr(34) + "page" + chr(34) if number == 1 else ""}>{before}{number}</a>')
    return (f'<nav class="pagination pagination--lg" aria-label="{words["name"]}" data-sp-pages>'
            f'<a class="pagination__nav pagination__nav--prev" aria-label="{words["previous"]}" aria-disabled="true" role="link" data-sp-step="-1">{picture("prev")}</a>'
            f'{"".join(link(number, "item") for number in pages)}<span class="pagination__overflow-wrapper"><button class="pagination__item pagination__item--overflow" type="button" aria-label="{words["more"]}" aria-expanded="false" aria-controls="more-pages">...</button>'
            f'<ul class="pagination__overflow-panel" id="more-pages" role="list">{"".join("<li>" + link(number, "overflow-option", check) + "</li>" for number in hidden)}</ul></span>{link(last, "item")}'
            f'<a class="pagination__nav pagination__nav--next" href="{address(q=copy["query"], page=2)}" aria-label="{words["next"]}" data-sp-step="1">{picture("next")}</a></nav>')


# ── Pages ─────────────────────────────────────────────────────────────────────

def content(name, copy):
    """(options of the filter, list of results, first order)."""
    if name == 'search-general':
        types = ('news', 'services', 'articles')
        order = [index % 3 for index in range(8)]
        items = ''.join(result(copy, types[kind], copy['types'][kind], ' '.join([copy['text']] * (copy['first_text'] if not index else 1))) for index, kind in enumerate(order))
        return [(value, label, order.count(kind)) for kind, (value, label) in enumerate(zip(types, copy['types']))], results(copy, items, ' sp-list--links'), 'asc'
    values = [index % SERVICE_OPTIONS + 1 for index in range(15 if name.endswith('grid') else 6)]
    options = [(value, copy['filter']['option'].format(value), values.count(value)) for value in range(1, SERVICE_OPTIONS + 1)]
    return options, results(copy, ''.join(service(copy, value) for value in values), ' sp-list--grid' if name.endswith('grid') else ''), ''


def write(name, lang, copy):
    suffix, other = ('', '-en') if lang == 'ar' else ('-en', '')
    options, items, order = content(name, copy)
    words = {'asc': copy['orders']['asc'], 'desc': copy['orders']['desc']}
    body = (f'<div class="sp-page" data-sp-sample data-asc="{words["asc"]}" data-desc="{words["desc"]}">{search_form(copy)}<div class="t-container sp-body">{heading(copy, lang, options, order)}'
            f'<div class="sp-results">{items}{pagination(copy)}</div></div></div>')
    frame.write_site_page(BASE, name + suffix, copy['title'].format(copy['query']), body, lang, f'{name}{other}.html', updated_end=True, styles=('../search-page.css',), body_class='sp',
                          components=('chip', 'divider', 'label', 'pagination', 'tag', 'tooltip'), composites=('card', 'filtration', 'search-box', 'service-card'),
                          scripts=('final/components/tooltip/tooltip.js', 'final/components/pagination/pagination.js', 'final/s-components/search-box/search-box.js', 'final/s-components/filtration/filtration.js'),
                          own_scripts=('../search-page.js',))


def main():
    frame.write_runtime()
    for lang, copy in (('ar', AR), ('en', EN)):
        for name in PAGES:
            write(name, lang, copy)
    frame.write_gallery(BASE, 'قالب صفحة البحث')


if __name__ == '__main__':
    main()
