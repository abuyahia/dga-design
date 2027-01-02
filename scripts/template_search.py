"""Search field and filter of the page templates, taken from the Search Box and Filtration components."""
import html
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
COMPONENT = {name: (ROOT / f'final/{path}/template.html').read_text() for name, path in
             (('search-box', 's-components/search-box'), ('filtration', 's-components/filtration'), ('pagination', 'components/pagination'), ('tab', 'components/tab'))}
# The same words in every official template file. many, one and remove are patterns of the Filtration script.
COPY = {
    'ar': {'search': 'بحث', 'clear': 'مسح البحث', 'voice': 'البحث بالصوت', 'empty': 'لا توجد بيانات',
           'filter': {'name': 'تصفية', 'values': 'النوع', 'many': '({n} من الاختيارات)', 'one': '(اختيار واحد)', 'search': 'بحث', 'search_label': 'البحث في الخيارات', 'option': 'خيار {}',
                      'more': ('عرض المزيد', ''), 'apply': 'تطبيق الاختيارات', 'clear': 'إزالة التصفية', 'applied': 'عوامل التصفية المطبقة', 'remove': 'إزالة {name}'}},
    'en': {'search': 'Search', 'clear': 'Clear search', 'voice': 'Search by voice', 'empty': 'No Data Found',
           'filter': {'name': 'Filter', 'values': 'Variant', 'many': '({n} selections)', 'one': '(1 selection)', 'search': 'Search', 'search_label': 'Search options', 'option': 'Option {}',
                      'more': ('Show', 'more'), 'apply': 'Apply Filters', 'clear': 'Clear Filter', 'applied': 'Applied filters', 'remove': 'Remove {name}'}},
}
e = lambda value: html.escape(str(value), quote=True)


def part(component, pattern):
    """Markup taken from the template of a component."""
    return re.search(pattern, COMPONENT[component], re.S)[0]


def search_box(copy):
    """Search field named q with the clear and voice buttons. copy: search, clear, voice."""
    box = 'search-box'
    return (f'<div class="search-box search-box--md" data-search-box><div class="search-box__field">'
            f'{part(box, r"<svg class=.search-box__icon.*?</svg>")}<input class="search-box__input" type="search" name="q" aria-label="{copy["search"]}" placeholder="{copy["search"]}" autocomplete="off">'
            f'{part(box, r"<button class=.search-box__clear.*?</button>").replace("Clear search", copy["clear"])}'
            f'{part(box, r"<span class=.divider divider--vertical search-box__divider.*?</span>")}'
            f'<span class="tooltip-anchor" data-tooltip data-placement="bottom">{part(box, r"<button class=.search-box__voice.*?</button>").replace("Search by voice", copy["voice"]).replace("site-search-voice", "search-voice")}'
            f'<span class="tooltip" role="tooltip" id="search-voice"><span class="tooltip__body"><span class="tooltip__title">{copy["voice"]}</span></span></span></span></div></div>')


def filtration(copy, options, prefix, hidden=()):
    """Filtration component with one checkbox list named type. options: (value, label, number of results).
    prefix: class prefix of the template, for <prefix>-filter and data-<prefix>-filter. hidden: (name, value) fields."""
    words, name = copy['filter'], 'filtration'
    trigger = part(name, r'<button class="btn btn--neutral filtration__trigger".*?</button>').replace('service-panel', 'search-filter').replace('>Filter<', f'>{words["name"]}<')
    chip = part(name, r'<template>.*?</template>')
    tick = part(name, r'<span class="checkbox__box".*?</span>')
    search = part(name, r'<div class="search-box search-box--md" data-search-box data-filtration-search hidden>.*?</button>\s*</div>\s*</div>')
    search = search.replace('Search options', words['search_label']).replace('placeholder="Search"', f'placeholder="{words["search"]}"').replace('Clear search', copy['clear'])
    chevron = part(name, r'<button class="btn btn--transparent btn--md" type="button" data-filtration-more.*?</button>')
    chevron = re.search(r'<span class="btn__icon".*</span>', chevron, re.S)[0]
    before, after = words['more']
    fields = ''.join(f'<input type="hidden" name="{key}" value="{value}">' for key, value in hidden)
    rows = ''.join(f'<li><label class="filtration__option"><span class="checkbox checkbox--xs checkbox--neutral"><input class="checkbox__input" type="checkbox" name="type" value="{e(value)}">{tick}</span>'
                   f'<span class="filtration__option-text">{e(label)} <span class="filtration__count">({count})</span></span></label></li>' for value, label, count in options)
    return (f'<div class="filtration filtration--overlay filtration--end {prefix}-filter" data-filtration>{trigger}'
            f'<ul class="filtration__results" aria-label="{words["applied"]}" data-remove-label="{words["remove"]}" hidden>{chip}</ul>'
            f'<form class="filtration__panel" id="search-filter" method="get" aria-label="{words["name"]}" autocomplete="off" data-{prefix}-filter>{fields}'
            f'<div class="filtration__section filtration__section--compact"><span class="label label--semibold" id="filter-type"><span class="label__text">{words["values"]} '
            f'<span class="filtration__count" data-filtration-selected="{words["many"]}" data-one="{words["one"]}" hidden></span></span></span>{search}'
            f'<ul class="filtration__options" role="group" aria-labelledby="filter-type">{rows}</ul><p class="filtration__empty {prefix}-filter__empty" role="status" hidden>{copy["empty"]}</p>'
            f'<button class="btn btn--transparent btn--md" type="button" data-filtration-more="3" hidden><span class="btn__text"><span>{before} <span data-filtration-rest></span>{" " + after if after else ""}</span></span>{chevron}</button></div>'
            f'<div class="filtration__actions"><button class="btn btn--primary" type="submit"><span class="btn__text"><span>{words["apply"]} <span data-filtration-count hidden>(0)</span></span></span></button>'
            f'<button class="btn btn--secondary-solid" type="reset"><span class="btn__text">{words["clear"]}</span></button></div></form></div>')
