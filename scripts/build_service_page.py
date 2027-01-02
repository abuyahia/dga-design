"""Build the Service Page template in final/t-components from the approved components.

Every text comes from the DGA Figma file (see reference.json); the contract lists what is ours.
The layout of the introduction, the tabs and the information card is that of the Life Journeys template.
Run: python3 scripts/build_service_page.py
"""
try:
    from scripts import build_life_journeys as journeys
    from scripts import template_frame as frame
    from scripts.breadcrumb_markup import render_breadcrumb
    from scripts.build_feedback_section import header
    from scripts.feedback_markup import render_feedback
    from scripts.icons import icon
except ImportError:
    import build_life_journeys as journeys
    import template_frame as frame
    from breadcrumb_markup import render_breadcrumb
    from build_feedback_section import header
    from feedback_markup import render_feedback
    from icons import icon

BASE = frame.TEMPLATES / 'service-page'
NAME = 'service-page'
JOURNEYS = '../../life-journeys/'
LOGOS = JOURNEYS + 'assets/'
FAQ_PAGE = "Ministry-FAQ's-page"
RATING = {'average': 3.9, 'count': 1544}
e, button = frame.e, journeys.button

COMPONENTS = ('list', 'rating', 'tab', 'tag')
COMPOSITES = ('card', 'carousel', 'service-card', 'service-rating')
SCRIPTS = ('final/components/tab/tab.js', 'final/s-components/carousel/carousel.js')

COPY = {
    'ar': {
        'title': 'رخصة بناء', 'start': 'بدء الخدمة', 'agreement': 'اتفاقية مستوى الخدمة',
        'text': 'مثال على وصف الخدمة لشراء قطعة أرض لبناء منزلك، يتطلب ذلك توثيق عملية البيع والشراء في مكاتب التوثيق أو خدمات كاتب العدل لتسجيل العقار باسمك.',
        'tags': (('الجهة', 'info'), ('رحلة الحياة', 'success'), ('المنصة', '')),
        'details': 'تفاصيل الخدمة', 'tabs': ('الخطوات', 'شروط الاستخدام', 'المستندات المطلوبة'),
        'steps': ('قم بالدخول إلى البوابة الوطنية للتسجيل الموحد عبر منصة بلدي.', 'اختيار خدمات تراخيص البناء، ثم إصدار البناء.', 'خدمات الترخيص ثم البلدية المطلوبة.',
                  'اختيار المكتب الهندسي، ثم إدخال رقم وسنة إصدار مسح البناء، وإرفاق نسخة من السند.',
                  'تقديم الطلب إلى المكتب الهندسي المحدد، ثم استكمال المعلومات والمرفقات في المكتب الهندسي وإرسالها إلى البلدية.',
                  'التأكد من بيانات الطلب والمرفقات والموافقات من قبل البلدية.', 'الموافقة على الطلب وإصدار دفعة سداد. دفع الرسوم وطباعة الرخصة.'),
        # Figma draws the first tab only: these are placeholders of ours.
        'conditions': ('الشرط الأول', 'الشرط الثاني', 'الشرط الثالث'), 'documents': ('المستند الأول', 'المستند الثاني', 'المستند الثالث'),
        'video': 'فيديو خطوات الخدمة', 'play': 'تشغيل فيديو خطوات الخدمة', 'no_video': 'معاينة محلية: لم يُضف فيديو بعد.', 'failed': 'تعذر تشغيل الفيديو. حاول مرة أخرى.',
        'information': 'معلومات الخدمة',
        'facts': (('user', 'الفئة المستهدفة', 'المواطنين وجنسيات دول مجلس التعاون الخليجي والمستثمرين والأجانب'), ('clock-01', 'مدة الخدمة', '5.0 أيام'),
                  ('computer-phone-sync', 'قنوات الخدمة', 'تطبيق الويب والجوال'), ('riyal-circular', 'تكلفة الخدمة', 'مجانًا')),
        'payment': 'قنوات الدفع', 'payments': (('mada', 'مدى'), ('stc-pay', 'STC Pay')),
        'faq': 'الأسئلة الشائعة', 'phone': 'الهاتف', 'email': 'البريد الإلكتروني', 'manual': 'تحميل دليل المستخدم',
        'apps': 'تطبيقات الجوال', 'stores': (('google-play', 'Google Play'), ('app-store', 'App Store'), ('app-gallery', 'AppGallery')),
        'related': 'خدمات ذات صلة', 'all': 'عرض الكل', 'card_title': 'عنوان البطاقة', 'card_text': 'نص إضافي لمحتوى البطاقة',
        'card_tags': (('وسم', ''), ('وسم', 'info'), ('وسم', 'success')), 'card_actions': ('إجراء ثانوي', 'إجراء'),
        'carousel': ('عارض شرائح', 'بطاقة', 'البطاقات', 'اختيار البطاقة', '{} من {}', 'الانتقال إلى {n}', '{n} من {total}'),
        'comments': 'التعليقات والاقتراحات', 'comments_text': 'لأي استفسار أو ملاحظات حول الخدمات الحكومية، يرجى ملء المعلومات المطلوبة.', 'contact': 'تواصل معنا',
    },
    'en': {
        'title': 'Building permit', 'start': 'Get Started', 'agreement': 'Service Level Agreement',
        'text': 'Service description example To buy a plot to build your house, this requires documenting the sale and purchase process in the notarial offices or notary services to register the property in your name.',
        'tags': (('Ministry', 'info'), ('Life experience', 'success'), ('Related platform', '')),
        'details': 'Service details', 'tabs': ('Steps', 'Conditions', 'Required Documents'),
        'steps': ('Login to the National Single Sign-on portal via the Balady platform.', 'Select Construction License Services, then Issue Construction.', 'License Services, then the required municipality.',
                  'Select the engineering office, then enter the number and year of issuance of the building survey, and attach a copy of the deed.',
                  'Submit the request to the identified engineering office, then complete the information and attachments in the engineering office and send it to the municipality.',
                  'Verify the information of the request, attachments and approvals by the municipality.', 'Approve the request and issue a SADAD payment. Pay the fees and print the license.'),
        'conditions': ('First condition', 'Second condition', 'Third condition'), 'documents': ('First document', 'Second document', 'Third document'),
        'video': 'Video of the service steps', 'play': 'Play the video of the service steps', 'no_video': 'Local preview: no video is added yet.', 'failed': 'The video could not be played. Try again.',
        'information': 'Service information',
        'facts': (('user', 'Target audience', 'Citizens, GCC countries nationalities, investors and foreigners'), ('clock-01', 'Service duration', '5.0 Day(s)'),
                  ('computer-phone-sync', 'Service channels', 'Web and mobile app'), ('riyal-circular', 'Service cost', 'Free')),
        'payment': 'Payment channels', 'payments': (('stc-pay', 'STC Pay'), ('mada', 'mada')),
        'faq': 'Frequently Asked Questions', 'phone': 'Phone', 'email': 'Email', 'manual': 'Download user manual',
        'apps': 'Mobile Application', 'stores': (('app-store', 'App Store'), ('google-play', 'Google Play'), ('app-gallery', 'AppGallery')),
        'related': 'Related Services', 'all': 'View all', 'card_title': 'Card Title', 'card_text': 'Card content placeholder text goes here',
        'card_tags': (('Tag 1', 'success'), ('Tag 2', 'info'), ('Tag 3', '')), 'card_actions': ('Action', 'Action'),
        'carousel': ('carousel', 'card', 'Cards', 'Choose a card', '{} of {}', 'Go to {n}', '{n} of {total}'),
        'comments': 'Comments & suggestions', 'comments_text': 'For any inquiry or feedback on Government Services, please fill the required information.', 'contact': 'Contact us',
    },
}


def glyph(name, size=24, modifier='', kind='stroke-rounded'):
    return f'<span class="t-icon{modifier}" aria-hidden="true">' + icon(name, size, 'focusable="false"', kind) + '</span>'


def tags(items):
    return '<div class="service-card__tags">' + ''.join(f'<span class="tag tag--sm{" tag--" + style if style else ""}">{e(label)}</span>' for label, style in items) + '</div>'


def ordered(items):
    return ('<ol class="list list--ordered list--neutral service-page-list" role="list">'
            + ''.join(f'<li class="list__item list__item--level-one"><span class="list__text">{e(item)}</span></li>' for item in items) + '</ol>')


def video(copy):
    """The sample has no video file. Without JavaScript the browser shows its own controls."""
    return (f'<div class="service-video" data-service-video data-empty="{e(copy["no_video"])}" data-failed="{e(copy["failed"])}">'
            f'<video class="service-video__player" aria-label="{e(copy["video"])}" preload="none" controls playsinline></video>'
            f'<button class="service-video__play" type="button" aria-label="{e(copy["play"])}" hidden>{glyph("play", kind="solid-sharp")}</button><p class="service-video__note" role="status"></p></div>')


def introduction(copy, lang):
    trail = render_breadcrumb([{'label': frame.SITE[lang]['home'], 'href': '#main'}, {'label': copy['title'], 'current': True}], frame.render, navigation_label=frame.SITE[lang]['crumbs'])
    return (f'<div class="lj-intro lj-intro--detail"><div class="lj-intro__row"><div class="lj-intro__title">{trail}<h1>{e(copy["title"])}</h1></div>{button(copy["start"])}</div>'
            f'{tags(copy["tags"])}<p class="lj-lead">{e(copy["text"])}</p><a class="link link--md" href="#main">{e(copy["agreement"])}{glyph("link-04", 20, " t-icon--sm")}</a></div>')


def details(copy):
    steps, conditions, documents = copy['tabs']
    return journeys.tabs(copy['details'], (('steps', steps, video(copy) + ordered(copy['steps'])), ('conditions', conditions, ordered(copy['conditions'])), ('documents', documents, ordered(copy['documents']))),
                         ' tab-list--flush tab-list--no-divider')


def information(copy):
    """The card beside the service: facts, payment, contact and applications."""
    external = glyph('link-square-02', 20, ' t-icon--sm')
    link = lambda text, href: f'<a class="link link--md" href="{href}"><bdi dir="ltr">{e(text)}</bdi>{external}</a>'
    contact = lambda name, label, text, href: f'<div class="lj-fact">{glyph(name)}<div><h3>{e(label)}</h3>{link(text, href)}</div></div>'
    facts = ''.join(f'<div class="lj-fact">{glyph(name)}<div><dt>{e(label)}</dt><dd>{e(value)}</dd></div></div>' for name, label, value in copy['facts'])
    payments = ''.join(f'<li><img src="{LOGOS}{file}.svg" alt="{name}"></li>' for file, name in copy['payments'])
    stores = ''.join(f'<a href="#main"><img src="{LOGOS}badge-{file}.svg" width="120" height="40" alt="{name}"></a>' for file, name in copy['stores'])
    return (f'<aside class="card lj-sidebar" aria-label="{e(copy["information"])}">\n'
            f'<div class="lj-sidebar__group"><dl class="lj-facts">{facts}</dl><div class="lj-payment"><h2>{e(copy["payment"])}</h2><ul role="list">{payments}</ul></div></div>\n'
            f'<div class="lj-sidebar__group"><div class="lj-faq"><h2>{e(copy["faq"])}</h2>{link(FAQ_PAGE, "#main")}</div>'
            f'{contact("call", copy["phone"], "9200343222", "tel:9200343222")}{contact("mail-01", copy["email"], "help@company.sa", "mailto:help@company.sa")}{button(copy["manual"], style="secondary-solid")}</div>\n'
            f'<div class="lj-sidebar__group lj-apps"><h2>{e(copy["apps"])}</h2><div>{stores}</div></div>\n</aside>')


def cards(copy, label):
    """Carousel of eight sample cards, so that both edges of the widest row stay filled."""
    kind, slide, row, choose, position, go, status = copy['carousel']
    secondary, primary = copy['card_actions']
    card = (f'<article class="card service-card"><span class="service-card__icon" aria-hidden="true">{icon("checkmark-circle-02", 24)}</span><div class="card__content"><h3 class="card__title">{e(copy["card_title"])}</h3>'
            f'<p class="card__body">{e(copy["card_text"])}</p></div>{tags(copy["card_tags"])}<div class="card__actions">{button(secondary, style="secondary-outline")}{button(primary)}</div></article>')
    slides = ''.join(f'<div class="carousel__slide" role="group" aria-roledescription="{slide}" aria-label="{position.format(i, 8)}">{card}</div>\n' for i in range(1, 9))
    return (f'<section class="carousel carousel--peek" data-carousel data-stops="4" aria-roledescription="{kind}" aria-label="{e(label)}" data-dot-label="{go}" data-status-label="{status}">'
            f'<div class="carousel__stage"><div class="carousel__track" role="group" aria-label="{row}" tabindex="0">\n{slides}</div></div><div class="carousel__controls" role="group" aria-label="{choose}"></div></section>')


def related(copy):
    return (f'<section class="lj-section lj-section--brand" aria-labelledby="related-title"><div class="t-container service-page-head"><div class="lj-section__title"><h2 id="related-title">{e(copy["related"])}</h2>{button(copy["all"], style="subtle")}</div>'
            f'<p class="lj-section__text">{e(copy["text"])}</p></div>\n{cards(copy, copy["related"])}</section>')


def comments(copy):
    return (f'<section class="lj-section" aria-labelledby="comments-title"><div class="t-container"><div class="card service-card"><span class="service-card__icon" aria-hidden="true">{icon("checkmark-circle-02", 24)}</span>'
            f'<div class="card__content"><h2 class="card__title" id="comments-title">{e(copy["comments"])}</h2><p class="card__body">{e(copy["comments_text"])}</p></div><div class="card__actions">{button(copy["contact"])}</div></div></div></section>')


def body(lang):
    copy = COPY[lang]
    return (f'<div class="t-container lj-journey lj-journey--detail">\n<div class="lj-journey__main">\n{introduction(copy, lang)}\n{details(copy)}\n</div>\n{information(copy)}\n</div>\n'
            f'{related(copy)}\n{comments(copy)}')


def page(lang):
    suffix, other = ('', '-en') if lang == 'ar' else ('-en', '')
    site = frame.SITE[lang]
    updates = frame.last_modified(site['modified'], end=True) + render_feedback('service', NAME, frame.render, RATING, lang=lang) + frame.page_feedback(NAME, lang)
    frame.write_page(BASE, NAME + suffix, COPY[lang]['title'], body(lang), lang=lang, before=frame.second_nav(('2024-09-03', site['date']), lang), head=header(lang, f'{NAME}{other}.html'), updates=updates,
                     foot=frame.footer(site['groups'], site['tools'], site['legal'], site['rights'], site['developed'], site['updated'], frame.logo(lang) * 2, lang),
                     components=COMPONENTS, composites=COMPOSITES, styles=(JOURNEYS + 'life-journeys.css', '../service-page.css'), scripts=SCRIPTS,
                     own_scripts=(JOURNEYS + 'life-journeys.js', '../service-page.js'), body_class='lj service-page')


def main():
    frame.write_runtime()
    for lang in COPY:
        page(lang)
    frame.write_gallery(BASE, 'قالب صفحة الخدمة')


if __name__ == '__main__':
    main()
