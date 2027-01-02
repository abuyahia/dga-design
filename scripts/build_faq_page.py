"""Build the FAQ template in final/t-components from the approved components.

Every text comes from the DGA Figma file (see reference.json); corrected typing mistakes
and the numbers after the sample names are listed in faq-page.contract.md.
Run: python3 scripts/build_faq_page.py
"""
try:
    from scripts import template_frame as frame
    from scripts.icons import icon
    from scripts.template_search import COPY, filtration, part, search_box
except ImportError:
    import template_frame as frame
    from icons import icon
    from template_search import COPY, filtration, part, search_box

BASE = frame.TEMPLATES / 'faq-page'
e = frame.e
PAGES = ('faq', 'faq-categories')
AR = {
    **COPY['ar'], 'title': 'الأسئلة الشائعة', 'text': 'اعثر على إجابات للأسئلة الشائعة حول منتجاتنا، خدماتنا، وسياساتنا.',
    'questions': ('ما الهدف من قسم الأسئلة الشائعة؟', 'كيف أبدأ باستخدام هذا النظام؟', 'أين أجد المزيد من المعلومات؟', 'هل يمكنني تخصيص إعدادات النظام؟', 'كيف يمكنني التواصل مع فريق الدعم الفني؟'),
    'answer': 'المرجع الوطني الأول للمعلومات والخدمات الحكومية الرقمية كافة في المملكة العربية السعودية والمصدر المتخصص في التسهيل على المواطنين والمقيمين ورجال الأعمال والزوار للبحث والوصول بكل سهولة ويسر.',
    'all': 'الكل', 'category': 'تصنيف {}', 'categories': 'تصنيفات الأسئلة', 'more': 'المزيد من التصنيفات', 'count': 'عدد الأسئلة: {}',
    'rate': 'هل كانت هذه الإجابة مناسبة؟', 'yes': 'نعم', 'no': 'لا', 'done': 'تم إرسال ردك بنجاح', 'preview': 'اكتملت المعاينة محليًا؛ لم تُرسل بيانات.', 'failed': 'تعذر إرسال التقييم. حاول مرة أخرى.',
    'contact': ('التعليقات والاقتراحات', 'لأي استفسار أو ملاحظات حول الخدمات الحكومية، يرجى ملء المعلومات المطلوبة.', 'تواصل معنا'),
}
EN = {
    **COPY['en'], 'title': 'FAQs', 'text': 'Find answers to common questions about our products, services, and policies.',
    'questions': ('What is this FAQ section for?', 'How do I get started?', 'Where can I find more information?', 'Can I customize this platform?', 'How do I contact support?'),
    'answer': 'The accordion component delivers large amounts of content in a small space through progressive disclosure. The user gets key details about the underlying content and can choose to expand that content within the constraints of the accordion.',
    'all': 'All', 'category': 'Category {}', 'categories': 'Question categories', 'more': 'More categories', 'count': 'Number of questions: {}',
    'rate': 'Was this answer useful?', 'yes': 'Yes', 'no': 'No', 'done': 'Your feedback is submitted!', 'preview': 'The local preview is complete; nothing was sent.', 'failed': 'Your feedback was not sent. Try again.',
    'contact': ('Comments & suggestions', 'For any inquiry or feedback on Government Services, please fill the required information.', 'Contact us'),
}
SUCCESS = '<img src="final/s-components/service-rating/assets/submitted-imgElements.svg" width="22" height="22" alt="">'


# ── Questions ─────────────────────────────────────────────────────────────────

def rating(copy, identifier):
    """Was the answer useful? Hidden until the script runs."""
    buttons = ''.join(f'<button class="btn btn--secondary-outline" type="button" value="{value}"><span class="btn__text">{copy[value]}</span></button>' for value in ('yes', 'no'))
    return (f'<div class="faq-rate" data-faq-rate="{identifier}" hidden><div class="faq-rate__ask" role="group" aria-labelledby="{identifier}-rate"><p id="{identifier}-rate">{copy["rate"]}</p><div class="faq-rate__choices">{buttons}</div></div>'
            f'<p class="feedback-status faq-rate__done" tabindex="-1" hidden>{SUCCESS}<span role="status"></span></p><p class="feedback-error" role="alert" hidden></p></div>')


def questions(copy, entries, rated=False):
    """Accordion for each question. entries: (question, answer, attributes of the item)."""
    items = ''
    for number, (question, answer, attributes) in enumerate(entries, 1):
        identifier = f'faq-{number}'
        text = f'<p data-faq-text>{e(answer)}</p>' + (rating(copy, identifier) if rated else '')
        item = frame.render('final/components/accordion-new/item.html', {'id': identifier, 'question': question, 'answer': text}, ('answer',))
        items += (item.replace('<div class="accordion">', f'<div class="accordion"{attributes}>', 1).replace('<h3 ', '<h2 ').replace('</h3>', '</h2>')
                  .replace('class="accordion__title">', 'class="accordion__title" data-faq-text>'))
    return f'<div class="faq-list">{items}</div>'


def tools(copy, types):
    """Search field and filter. Both are GET forms (q, type)."""
    options = [(value, copy['filter']['option'].format(value), types.count(value)) for value in sorted(set(types))]
    return (f'<div class="faq-tools"><form class="faq-search" role="search" method="get" data-faq-search>{search_box(copy)}</form>{filtration(copy, options, "faq")}</div>')


def tabs(copy, categories):
    """Tabs of one panel: each one filters the same list."""
    names = [('', copy['all']), *((value, copy['category'].format(value)) for value in categories)]
    buttons = ''.join(f'<button class="tab tab--h tab--lg" type="button" id="faq-tab-{value or "all"}" data-panel="faq-panel" data-faq-category="{value}"><span class="tab__text">{e(name)}</span></button>' for value, name in names)
    more = part('tab', r'<button class="btn btn--subtle btn--md btn--icon-only" type="button" aria-label="More tabs".*?</button>').replace('More tabs', copy['more'])
    return (f'<div class="tab-bar tab-bar--fit faq-tabs"><div class="tab-list tab-list--h" aria-label="{copy["categories"]}" hidden>{buttons}</div>'
            f'<div class="tab-more menu-anchor" data-menu data-align="end" hidden>{more}<div class="menu" role="menu" aria-label="{copy["more"]}"><div class="menu__section" role="none"><div class="menu__group" role="none"></div></div></div></div></div>')


def contact(copy):
    title, text, action = copy['contact']
    return (f'<section class="t-container faq-contact" aria-labelledby="faq-contact"><div class="card service-card"><span class="service-card__icon" aria-hidden="true">{icon("mail-02", 24, "width=" + chr(34) + "24" + chr(34) + " height=" + chr(34) + "24" + chr(34) + " focusable=" + chr(34) + "false" + chr(34))}</span>'
            f'<div class="card__content"><h2 class="card__title" id="faq-contact">{e(title)}</h2><p class="card__body">{e(text)}</p></div>'
            f'<div class="card__actions"><a class="btn btn--primary" href="#main"><span class="btn__text">{action}</span></a></div></div></section>')


# ── Pages ─────────────────────────────────────────────────────────────────────

def write(name, lang, copy):
    suffix, other = ('', '-en') if lang == 'ar' else ('-en', '')
    options = {'components': ('accordion-new',), 'composites': ('card', 'service-card'), 'own_scripts': (frame.SHARED + 'runtime/core.js',)}
    if name == 'faq':
        body = f'<div class="t-container faq-body">{questions(copy, [(question, copy["answer"], "") for question in copy["questions"]])}</div>'
    else:
        numbers = [str(number) for number in range(1, len(copy['questions']) + 1)]  # each sample question has its own category and type
        entries = [(question, copy['answer'], f' data-faq-item data-faq-category="{number}" data-faq-type="{number}"') for question, number in zip(copy['questions'], numbers)]
        body = (f'<div class="t-container faq-body" data-faq data-rate-done="{copy["done"]}" data-rate-preview="{copy["preview"]}" data-rate-failed="{copy["failed"]}">{tools(copy, numbers)}{tabs(copy, numbers)}'
                f'<p class="sr-only" role="status" data-faq-status="{copy["count"]}"></p><div class="tab-panel" id="faq-panel">{questions(copy, entries, rated=True)}<p class="faq-empty" data-faq-empty hidden>{copy["empty"]}</p></div></div>')
        options = {'components': ('accordion-new', 'chip', 'divider', 'label', 'tab', 'tooltip'), 'composites': ('card', 'filtration', 'menu', 'search-box', 'service-card'),
                   'scripts': ('final/components/tooltip/tooltip.js', 'final/s-components/search-box/search-box.js', 'final/s-components/filtration/filtration.js', 'final/s-components/menu/menu.js', 'final/components/tab/tab.js'),
                   'own_scripts': (frame.SHARED + 'runtime/core.js', frame.SHARED + 'highlight.js', '../faq-page.js')}
    body = f'{frame.hero(copy["title"], None, copy["text"], lang, "faq")}\n{body}\n{contact(copy)}'
    frame.write_site_page(BASE, name + suffix, copy['title'], body, lang, f'{name}{other}.html', updated_end=lang == 'en', styles=('../faq-page.css',), body_class='faq-page', **options)


def main():
    frame.write_runtime()
    for lang, copy in (('ar', AR), ('en', EN)):
        for name in PAGES:
            write(name, lang, copy)
    frame.write_gallery(BASE, 'قالب الأسئلة الشائعة')


if __name__ == '__main__':
    main()
