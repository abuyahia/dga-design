"""Build the Life Journeys template in final/t-components from the approved components.

Every text and every screen comes from the DGA Figma file (see reference.json).
Run: python3 scripts/build_life_journeys.py
"""
import re
try:
    from scripts import template_frame as frame
    from scripts.breadcrumb_markup import render_breadcrumb
    from scripts.build_site import render
    from scripts.feedback_markup import render_feedback
    from scripts.icons import icon as svg_icon
except ImportError:
    import template_frame as frame
    from breadcrumb_markup import render_breadcrumb
    from build_site import render
    from feedback_markup import render_feedback
    from icons import icon as svg_icon

BASE = frame.TEMPLATES / 'life-journeys'
ASSETS = '../assets/'
e = frame.e

COMPONENTS = ('list', 'progress-indicator', 'radial-stepper', 'rating', 'tab', 'tag')
COMPOSITES = ('card', 'carousel', 'inline-alert', 'modal', 'service-card', 'service-rating')
SCRIPTS = ('final/components/tab/tab.js', 'final/s-components/carousel/carousel.js', 'final/s-components/modal/modal.js')
MENU = ('تبويب 1', 'تبويب 2', 'تبويب 3', 'رحلات الحياة', 'تبويب 5', 'تبويب 6', 'تبويب 7')

FOREIGN, FOREIGN_PLAIN, SAUDI, INVESTOR, ANY = 'رحلة تأسيس فرع شركة أجنبية', 'رحلة تأسيس فرع شركة اجنبية', 'رحلة تأسيس فرع شركة سعودية', 'رحلة تأسيس مستثمر', 'عنوان الرحلة'
LISTING_TEXT = 'رحلات الحياة هي مجموعة من تجارب الحياة التي تقدم خدمات رقمية حول أهم لحظات حياة الانسان بشكل سلس وبسيط من منظور المستفيد.'
REQUIREMENTS = ('الهوية الوطنية', 'البريد الإلكتروني', 'رقم الجوال', 'حساب بنكي نشط')


def steps_of(kind='أجنبية'):
    return (
        ('الحصول على شهادة تسجيل الاستثمار', 'رحلة تُمكّن المستثمر من إصدار شهادة تسجيل الاستثمار التي تخوّله نظامياً لمزاولة النشاط الاستثماري داخل المملكة، وتُعد الخطوة الأولى للبدء في تأسيس الكيان القانوني.'),
        (f'قيد سجل تجاري لفرع شركة {kind}', f'خدمة تتيح تسجيل فرع لشركة {kind} في السجل التجاري، بما يمكّنها من ممارسة أعمالها بشكل نظامي داخل المملكة وفق الأنظمة واللوائح المعتمدة.'),
        ('فتح ملف منشأة', 'خدمة تُستخدم لإنشاء ملف رسمي للمنشأة لدى الجهات الحكومية المختصة، لتمكينها من إدارة بياناتها وبدء التعاملات الحكومية الخدمات التشغيلية.'),
        ('تسجيل المدير العام', 'خدمة تُمكّن من تعيين وتسجيل المدير العام للمنشأة بشكل رسمي في الأنظمة الحكومية، مع ربطه بالكيان القانوني ومنحه الصلاحيات اللازمة للإدارة.'),
        ('استكمال تفعيل تسجيلات الحسابات الإضافية مع الجهات الحكومية', 'خدمة تهدف إلى استكمال وربط حسابات المنشأة مع الجهات الحكومية المختلفة (مثل الزكاة، الموارد البشرية، وغيرها)، لضمان الامتثال والقدرة على استخدام الرحلات الحكومية المتكاملة.'),
        ('البدء في استخراج الرخص القطاعية حسب مجال الاستثمار', 'خدمة تمكّن المنشأة من التقديم على التراخيص القطاعية المطلوبة بناءً على نوع النشاط الاستثماري، بما يسمح لها بممارسة النشاط بشكل نظامي وفق اشتراطات الجهة المنظمة.'),
    )


def icon(name, size='md', extra=''):
    return f'<span class="t-icon t-icon--{size}{extra}" aria-hidden="true"><img src="{ASSETS}{name}.svg" alt=""></span>'


# ── Page frame ──────────────────────────────────────────────────────────────

def header(selected, member):
    listing_page = 'journeys-member.html' if member else 'journeys.html'
    menu = [(label, listing_page if label == MENU[3] else '#main', selected and label == MENU[3]) for label in MENU]
    account = ('اسم المستخدم', 'header-user', '#main', '') if member else ('تسجيل الدخول', 'header-user', 'journeys-member.html', '')
    return frame.header(menu, (('البحث', 'header-search', '#main', ''), ('English', 'header-translate', '#main', ' lang="en"'), account), 'home.html')


def footer(home):
    service = 'الخدمة' if home else 'الرحلة'
    groups = (
        ('ملخص', ('حول [اسم البوابة]', 'الخصوصية وشروط الاستخدام', 'كيفية استخدام [اسم البوابة]', 'الأخبار والأحداث', f'إحصائيات اتفاقية مستوى {service}')),
        ('روابط مهمة', ('بوابة الخدمة الوطنية' if home else 'بوابة الرحلات الوطنية', 'البيانات الحكومية المفتوحة', 'الاستراتيجية الوطنية للبيانات والذكاء الاصطناعي', 'بوابة البيانات المفتوحة', 'بوابة المشاركة الإلكترونية')),
        ('الاتصال والدعم', ('مركز العملاء', 'تواصل معنا', 'شارك معنا', 'تقديم شكوى', 'الإبلاغ عن الفساد')),
    )
    tools = (('تابعنا على', (('إنستغرام', 'instagram'), ('لينكد إن', 'linkedin'), ('إكس', 'x'))),
             ('أدوات الاتاحة والوصول', (('خيارات العرض', 'view'), ('تكبير النص', 'search-add'), ('لغة الإشارة', 'sign'))))
    year = f'<img class="lj-footer-year" src="{ASSETS}ai-year.svg" width="106" height="41" alt="عام الذكاء الاصطناعي">'
    return frame.footer(groups, tools, ('خريطة الموقع', 'RSS', 'تطبيق الجوال'), 'جميع الحقوق محفوظة لهيئة الحكومة الرقمية © 2026', 'تم تطويره وصيانته بواسطة [أدخل اسم الجهة]',
                        'تاريخ آخر تعديل: 04/12/2026', (year if home else frame.logo()) + frame.logo())


def updated(year=2026, end=False):
    return frame.last_modified(f'تاريخ آخر تعديل: 04/12/{year} - 4:13 م بتوقيت السعودية', end)


def page(name, title, body, *, selected=False, member=False, home=False, before='', dialogs='', updates=''):
    frame.write_page(BASE, name, title, body, styles=('../life-journeys.css',), components=COMPONENTS, composites=COMPOSITES, scripts=SCRIPTS, own_scripts=('../life-journeys.js',),
                     body_class='lj', before=before, head=header(selected, member), updates=updates, foot=footer(home), dialogs=dialogs)


# ── Shared parts ────────────────────────────────────────────────────────────

def button(label, href='#main', style='primary', extra='', aria=''):
    label_attribute = f' aria-label="{e(aria)}"' if aria else ''
    return f'<a class="btn btn--{style}{extra}" href="{href}"{label_attribute}>{label}</a>'


def crumbs(*items):
    links = {'الرئيسية': 'home.html', 'رحلات الحياة': 'journeys.html'}
    return render_breadcrumb([{'label': label, 'current': True} if i == len(items) - 1 else {'label': label, 'href': links[label]} for i, label in enumerate(items)], render)


def ring(done, total):
    arc = '<circle class="radial-stepper__arc"/>' if done else ''
    return (f'<div class="radial-stepper radial-stepper--lg" role="group" aria-label="اكتمل {done} من {total}" style="--radial-stepper-value: {done}; --radial-stepper-total: {total}"><span class="radial-stepper__circle">'
            f'<svg class="radial-stepper__ring" aria-hidden="true" focusable="false"><circle class="radial-stepper__track"/>{arc}</svg><span class="radial-stepper__count">{done} من {total}</span></span></div>')


ADD_ICON = f'<span class="service-card__icon" aria-hidden="true"><img src="{ASSETS}add-circle.svg" alt=""></span>'


def journey_card(title, progress=None):
    """progress: None for a journey that did not start, or (done, total)."""
    complete = progress and progress[0] == progress[1]
    detail = 'journey-completed.html' if complete else 'journey-detail-member.html' if progress else 'journey-detail.html'
    buttons = button('عرض التفاصيل', detail, 'secondary-outline', aria=f'عرض التفاصيل: {title}')
    if not complete:
        label = 'استكمال الرحلة' if progress else 'ابدأ الرحلة'
        buttons += button(label, 'journey-progress.html' if progress else 'journey-start.html', aria=f'{label}: {title}')
    head = f'<h3 class="card__title">{title}</h3>'
    head = f'<div class="lj-card__progress">{head}{ring(*progress)}</div>' if progress else ADD_ICON + head
    return f'<article class="card service-card">{head}<div class="card__actions">{buttons}</div></article>'


def grid(cards):
    return f'<div class="lj-cards">{"".join(cards)}</div><button class="btn btn--subtle lj-more" type="button">المزيد</button>'


def tabs(label, items, list_class=''):
    """items: (key, label, body)."""
    buttons = ''.join(f'<button class="tab tab--h" type="button" id="tab-{key}" data-panel="{key}"><span class="tab__text">{name}</span></button>' for key, name, _ in items)
    panels = ''.join(f'<section class="lj-panel" id="{key}"><h2 class="sr-only">{name}</h2>{body}</section>' for key, name, body in items)
    return f'<div class="lj-tabs" data-lj-tabs><div class="tab-list tab-list--h{list_class}" aria-label="{label}" hidden>{buttons}</div>{panels}</div>'


def carousel(label, slides, modifier='', attributes='', slide='شريحة'):
    items = ''.join(f'<div class="carousel__slide" role="group" aria-roledescription="{slide}" aria-label="{i} من {len(slides)}">{body}</div>' for i, body in enumerate(slides, 1))
    return (f'<section class="carousel{modifier}" data-carousel{attributes} aria-roledescription="عارض شرائح" aria-label="{label}" data-dot-label="الانتقال إلى {{n}}" data-status-label="{{n}} من {{total}}">'
            f'<div class="carousel__stage"><div class="carousel__track" role="group" aria-label="الشرائح" tabindex="0">{items}</div></div>'
            '<div class="carousel__controls" role="group" aria-label="اختيار الشريحة"></div></section>')


def card_carousel(label):
    card = ('<article class="card service-card">' + ADD_ICON + '<div class="card__content"><h3 class="card__title">عنوان البطاقة</h3><p class="card__body">نص إضافي لمحتوى البطاقة</p></div>'
            '<div class="service-card__tags">' + '<span class="tag tag--sm">وسم</span>' * 3 + '</div>'
            f'<div class="card__actions">{button("اجراء ثانوي", style="secondary-outline")}{button("اجراء")}</div></article>')
    return carousel(label, [card] * 8, ' carousel--peek', ' data-stops="4"', 'بطاقة')


def after_journey():
    return ('<section class="lj-section lj-section--brand" aria-labelledby="related-title"><div class="t-container lj-section__head"><div class="lj-section__title"><h2 id="related-title">رحلات مقترحة ذات صلة</h2>'
            f'{button("عرض الكل", "journeys.html", "subtle")}</div></div>{card_carousel("رحلات مقترحة ذات صلة")}</section>'
            f'<section class="lj-section" aria-labelledby="comments-title"><div class="t-container"><div class="card service-card">{ADD_ICON}<div class="card__content"><h2 class="card__title" id="comments-title">التعليقات والاقتراحات</h2>'
            f'<p class="card__body">لأي استفسار أو ملاحظات حول الرحلات الحكومية، يرجى ملء المعلومات المطلوبة.</p></div><div class="card__actions">{button("تواصل معنا")}</div></div></div></section>')


JOURNEY_RATING = {
    'section_label': 'تقييم الرحلة', 'open_label': 'قيم هذه الرحلة', 'heading': 'أخبرنا عن رأيك في هذه الرحلة',
    'question': 'كيف تقيم هذه الرحلة؟', 'comment_label': 'أخبرنا عن تجربتك في هذه الرحلة',
    'rated_label': 'لقد قيّمت هذه الرحلة بـ', 'average': 'تم تقييم هذه الرحلة بمتوسط', 'empty': 'شاركنا تقييمك لهذه الرحلة'}


def journey_feedback(subject):
    """Service Rating as it is: the button opens the form inside the page."""
    return render_feedback('service', subject, render, {'average': 3.9, 'count': 1544}, labels=JOURNEY_RATING) + frame.page_feedback(subject)


CLOSE = ('<button class="btn-close modal__close" type="button" aria-label="إغلاق" data-modal-close>' + svg_icon('multiplication-sign', 20, 'class="btn-close__icon" aria-hidden="true" focusable="false"') + '</button>')


RATING_STATUS = '<div class="t-container"><p class="lj-rating-status" data-lj-rating-status role="status"></p></div>'


def rating_dialog():
    """The Figma frame "Completed-popup": shown when the journey ends (#rating), not by the rating button."""
    star = 'final/s-components/service-rating/assets/default-imgSizeMediumStateNormalStyleBrand.svg'
    stars = lambda name: ''.join(f'<label class="rating__star"><input type="radio" name="{name}" value="{i}" aria-label="{i} من 5" required><img class="rating__star-icon" src="{star}" width="32" height="32" alt=""></label>' for i in range(1, 6))
    question = lambda name, text: f'<fieldset class="service-rating-input lj-question"><legend>{text}</legend><div class="rating rating--md rating--brand" aria-describedby="rating-scale">{stars(name)}</div></fieldset>'
    return ('<dialog class="modal lj-rating" id="rating" data-modal data-lj-rating aria-labelledby="rating-title" aria-describedby="rating-note">'
            f'<div class="modal__header"><h2 class="modal__title" id="rating-title">أخبرنا عن رأيك في هذه الرحلة</h2><p class="lj-rating__note" id="rating-note">يرجى عدم تضمين معلومات شخصية أو مالية. سيتم إرسال تعليقك وتسجيله لغرض تحسين الخدمات.</p>{CLOSE}</div>'
            '<form class="modal__body modal__body--custom service-rating lj-rating__form" novalidate>'
            f'<div class="lj-rating__first"><p class="lj-note" id="rating-scale"><span class="lj-note__icon" aria-hidden="true"><img src="{ASSETS}info-circle.svg" alt=""></span><span>قيم تجربتك من (1) ضعيف إلى (5) ممتاز</span></p>'
            f'{question("access", "كيف تقيّم سهولة الوصول إلى رحلة الحياة المناسبة؟")}</div>{question("experience", "كيف تقيّم تجربتك بشكل عام في استخدام رحلة الحياة؟")}'
            '<div class="text-input textarea lj-rating__comment"><label class="text-input__label" for="rating-comment">هل لديك أي اقتراحات لتحسين رحلة الحياة؟</label><div class="text-input__field"><textarea class="text-input__input textarea__control" id="rating-comment" name="comment" rows="3" maxlength="1000" placeholder="النص المُدخل"></textarea></div></div>'
            '<p class="lj-rating__error" role="alert" hidden></p>'
            '<p class="lj-rating__terms"><span>لمزيد من المعلومات يمكنك مراجعة</span><span><a class="link link--md link--inline" href="https://my.gov.sa/ar/content/e-participation#section-1">بيان المشاركة الإلكترونية</a> و <a class="link link--md link--inline" href="https://my.gov.sa/ar/content/subscribe#section-1">قواعد الاشتراك</a></span></p>'
            '<button class="btn btn--primary" type="submit">إرسال</button></form></dialog>')


# ── How it works and onboarding ─────────────────────────────────────────────

def how_to(tone):
    items = (('cursor', 'اختر رحلة الحياة', 'التي تناسب احتياجك'), ('view', 'استعرض جميع الخدمات', 'المرتبطة بالرحلة'), ('file-verified', 'أنجز خطواتك بالترتيب', 'حتى تصل لهدفك'))
    return f'<ol class="lj-how lj-how--{tone}" role="list">' + ''.join(
        f'<li class="lj-how__item"><span class="lj-how__icon" aria-hidden="true"><img src="{ASSETS}{name}-{tone}.svg" alt=""></span><span class="lj-how__text">{first}<br>{second}</span></li>' for name, first, second in items) + '</ol>'


def guide():
    return ('<div class="inline-alert inline-alert--info lj-guide" role="note"><div class="lj-guide__row"><div class="inline-alert__header"><div class="inline-alert__icon-wrap">'
            f'<img class="inline-alert__icon" src="{ASSETS}help-circle.svg" alt=""></div><div class="inline-alert__content"><p class="inline-alert__title">كيف يعمل مفهوم رحلات الحياة</p>'
            '<p class="inline-alert__body">جمعنا جميع الخدمات الحكومية المرتبطة بهدفك داخل رحلة واحدة لمساعدتك على إنجاز جميع الإجراءات من مكان واحد وبترتيب واضح.</p></div></div>'
            + how_to('info') + '</div><div class="inline-alert__actions"><button class="btn btn--subtle btn--md" type="button" data-modal-open="onboarding" aria-haspopup="dialog">'
            f'<span class="btn__icon" aria-hidden="true"><img src="{ASSETS}arrow.svg" alt=""></span><span class="btn__text">اعرف المزيد عن رحلات الحياة</span></button></div></div>')


def onboarding():
    bullets = lambda items, level: ''.join(f'<li class="list__item list__item--level-{level}"><span class="list__text">{text}</span></li>' for text in items)
    slide = lambda n, back, forward, title, body: (f'<section class="lj-onboarding__slide" id="onboarding-{n}" data-lj-slide data-back="{back}" data-next="{forward}"{"" if n == 1 else " hidden"}>'
                                                   f'<h2 class="lj-onboarding__title" id="onboarding-title-{n}" tabindex="-1">{title}</h2><div class="modal__body modal__body--custom">{body}</div></section>')
    platform = lambda n: f'<li>منصة ({n}) :</li>'
    return ('<dialog class="modal lj-onboarding" id="onboarding" data-modal data-lj-onboarding aria-labelledby="onboarding-title-1">' + CLOSE
            + slide(1, 'تخطي', 'التالي', 'رحلات الحياة<br>طريقة أسهل لإنجاز خدماتك',
                    '<p>أصبحت الخدمات الحكومية المرتبطة بهدف واحد مجمعة ضمن رحلات حياة، لتساعدك على الوصول إلى جميع الخدمات التي تحتاجها وإتمامها بسهولة من مكان واحد.</p>'
                    '<div class="lj-onboarding__example"><h3>مثال: رحلة تسجيل الطالب في المدرسة</h3><ul class="list list--unordered" role="list">'
                    + bullets(('بدلاً من البحث عن كل خدمة بشكل منفصل، تجمع الرحلة جميع الخدمات التي يحتاجها ولي الأمر لإتمام تسجيل ابنه، مثل:',), 'one')
                    + bullets(('إشعار ولي الأمر بأهلية الطالب للتسجيل في المدرسة.', 'اختيار المدرسة حسب العنوان الوطني.', 'تعبئة بيانات الطالب.', 'إتمام التسجيل إلكترونيًا.', 'التسجيل عن طريق ولي الأمر أو قائد المدرسة.'), 'two')
                    + f'</ul></div><div class="lj-onboarding__photo"><img src="{ASSETS}school.jpg" alt="طلاب يحملون حقائبهم في طريقهم إلى المدرسة"></div>')
            + slide(2, 'السابق', 'التالي', 'رحلة متكاملة, لإنجاز أسهل',
                    '<p>في السابق، كان إنجاز هدفك يتطلب التنقل بين عدة منصات لإتمام الخدمات. أما الآن، فتجمع رحلات الحياة جميع الخدمات المرتبطة بهدفك في رحلة واحدة، لتمنحك تجربة أكثر سلاسة من البداية وحتى الإنجاز.</p>'
                    '<div class="lj-compare"><div class="lj-compare__side lj-compare__side--current"><p class="lj-compare__label">الوضع الراهن</p>'
                    f'<ul class="lj-compare__platforms" role="list">{platform(1)}{platform(2)}{platform(3)}</ul><img src="{ASSETS}diagram-current.svg" width="275" height="153" alt="الخدمات اللازمة موزعة على ثلاث منصات، وينتقل المستفيد بينها لإنجاز هدفه"></div>'
                    f'<div class="lj-compare__side"><p class="lj-compare__label">الوضع المستهدف</p><p class="lj-compare__note">رحلة متكاملة عبر منصة واحدة</p><img src="{ASSETS}diagram-target.svg" width="282" height="39" alt="أربع خدمات متصلة بالترتيب داخل منصة واحدة"></div></div>'
                    f'<p class="lj-note"><span class="lj-note__icon" aria-hidden="true"><img src="{ASSETS}info-circle.svg" alt=""></span><span>يمثل رمز <img src="{ASSETS}diagram-service.svg" width="18" height="18" alt="الخدمة"> في الوضع الراهن والمستهدف الخدمات اللازمة لإنجاز الهدف</span></p>'
                    '<div class="lj-onboarding__benefits"><h3>ماذا ستستفيد؟</h3><ul class="list list--unordered" role="list">'
                    + bullets(('الوصول إلى جميع الخدمات المرتبطة بهدفك في مكان واحد.', 'التنقل بين خطوات الرحلة بسلاسة دون الحاجة للبحث بين المنصات.', 'معرفة الخطوة التالية في كل مرحلة حتى إتمام رحلتك.', 'تجربة مترابطة تساعدك على إنجاز هدفك بسهولة'), 'two') + '</ul></div>')
            + slide(3, 'السابق', 'إغلاق', 'كيف تستخدم رحلات الحياة؟',
                    '<p>ابدأ باختيار رحلة الحياة التي تناسب احتياجك، ثم استعرض جميع الخدمات المرتبطة بها في مكان واحد، واتبع خطوات الرحلة حتى إتمام هدفك بسهولة.</p>' + how_to('brand'))
            + '<div class="modal__actions modal__actions--fill"><button class="btn btn--secondary-outline btn--md" type="button" data-lj-back>تخطي</button><button class="btn btn--primary btn--md" type="button" data-lj-next>التالي</button></div></dialog>')


# ── Journey parts ───────────────────────────────────────────────────────────

def requirements(size):
    items = ''.join(f'<li class="list__item list__item--level-two"><span class="list__text">{text}</span></li>' for text in REQUIREMENTS[:3])
    return ('<details class="lj-requirements"><summary class="btn btn--subtle btn--menu btn--' + size + '"><span class="btn__text">متطلبات الخدمة</span>'
            + svg_icon('arrow-down-01', 12, 'class="btn__chevron" aria-hidden="true" focusable="false"') + '</summary>'
            f'<ul class="list list--unordered" role="list">{items}</ul></details>')


STATES = {'is-complete': 'مكتملة', 'is-current': 'الخطوة الحالية', 'is-upcoming': 'لم تبدأ بعد'}


def step_list(steps, modifier, state, size=None, labels=False):
    items = ''
    for index, (title, text) in enumerate(steps, 1):
        name = state(index)
        now = labels and name == 'is-current'
        items += render('final/components/progress-indicator/card-item.html', {
            'state_class': name, 'current_attribute': ' aria-current="step"' if now else '', 'index': index, 'title': title, 'description': text,
            'state_label': f'<span class="sr-only"> ({STATES[name]})</span>' if labels else '',
            'action': f'<span class="progress-indicator__action">{button("بدء الخدمة", extra=" btn--md", aria="بدء الخدمة: " + title)}</span>' if now else '',
            'details': requirements(size) if size else '',
        }, ('current_attribute', 'state_label', 'action', 'details'))
    return f'<div class="progress-indicator progress-indicator--status {modifier}"><ol class="progress-indicator__steps" role="list">{items}</ol></div>'


def fact(label, value, image):
    return f'<div class="lj-fact">{icon(image)}<div><dt>{label}</dt><dd>{value}</dd></div></div>'


def detail(member):
    facts = (fact('الفئة المستهدفة', 'المواطنين وجنسيات دول مجلس التعاون الخليجي والمستثمرين والأجانب', 'user') + fact('مدة التنفيذ المتوقعة الرحلة', '5.0 ايام', 'clock')
             + fact('قنوات الرحلة', 'تطبيق الويب والجوال', 'computer-phone') + fact('تكلفة الرحلة', 'مجانًا', 'riyal'))
    external = icon('external', 'sm')
    contact = lambda label, text, href, image: f'<div class="lj-fact">{icon(image)}<div><h3>{label}</h3><a class="link link--md" href="{href}"><bdi dir="ltr">{text}</bdi>{external}</a></div></div>'
    store = lambda key, name: f'<a href="#main"><img src="{ASSETS}badge-{key}.svg" width="120" height="40" alt="{name}"></a>'
    sidebar = (f'<aside class="card lj-sidebar" aria-label="معلومات الرحلة"><div class="lj-sidebar__group"><dl class="lj-facts">{facts}</dl><div class="lj-payment"><h2>قنوات الدفع</h2><ul role="list"><li><img src="{ASSETS}mada.svg" alt="مدى"></li><li><img src="{ASSETS}stc-pay.svg" alt="STC Pay"></li></ul></div></div>'
               f'<div class="lj-sidebar__group"><div class="lj-faq"><h2>الاسئلة الشائعة</h2><a class="link link--md" href="#main"><bdi dir="ltr">Ministry-FAQ\'s-page</bdi>{external}</a></div>'
               + contact('الهاتف', '9200343222', 'tel:9200343222', 'call') + contact('البريد الالكتروني', 'help@company.sa', 'mailto:help@company.sa', 'mail') + button('تحميل دليل المستخدم', style='secondary-solid')
               + f'</div><div class="lj-sidebar__group lj-apps"><h2>تطبيقات الجوال</h2><div>{store("google-play", "Google Play")}{store("app-store", "App Store")}{store("app-gallery", "AppGallery")}</div></div></aside>')
    alert = ('<div class="inline-alert inline-alert--info lj-parent" role="note"><div class="inline-alert__header"><div class="inline-alert__icon-wrap">'
             f'<img class="inline-alert__icon" src="{ASSETS}help-circle.svg" alt=""></div><div class="inline-alert__content"><p class="inline-alert__title">هذه الرحلة ضمن رحلة تأسيس مستثمر</p><p class="inline-alert__body">هذه الرحلة جزء من خدمات الاستثمار، وتساعدك على إكمال المتطلبات والإجراءات اللازمة للاستثمار.</p></div></div>'
             '<div class="inline-alert__actions"><a class="btn btn--subtle btn--md" href="#related-title">عرض جميع الرحلات المرتبطة</a></div></div>')
    steps = steps_of()
    panels = tabs('تفاصيل الرحلة', (
        ('steps', 'الخطوات', step_list(steps, 'progress-indicator--cards', lambda i: 'is-upcoming', 'md')),
        ('requirements', 'المتطلبات الرئيسية', '<ol class="list list--ordered list--primary">' + ''.join(f'<li class="list__item list__item--level-one"><span class="list__text">{text}</span></li>' for text in REQUIREMENTS) + '</ol>'),
        ('services', 'الخدمات المرتبطة بالرحلة', step_list(steps[2:], 'progress-indicator--linked', lambda i: 'is-current', 'sm')),
    ), ' tab-list--flush tab-list--no-divider')
    main = ('<div class="lj-journey__main"><div class="lj-intro lj-intro--detail"><div class="lj-intro__row"><div class="lj-intro__title">' + crumbs('الرئيسية', 'رحلات الحياة', FOREIGN_PLAIN) + f'<h1>{FOREIGN_PLAIN}</h1></div>{button("بدء الرحلة", "journey-start.html")}</div>'
            '<div class="service-card__tags"><span class="tag tag--sm tag--success">اسم الرحلة</span><span class="tag tag--sm">الجهة</span><span class="tag tag--sm">المنصة</span></div>'
            '<p class="lj-lead">رحلة تمكن المستثمر من افتتاح فرع شركة أجنبية مقرها الرئيسي خارج المملكة العربية السعودية. لا يتطلب حجز اسم تجاري ولا عقد تأسيس.</p>'
            f'<a class="link link--md" href="#main">اتفاقية مستوى الرحلة{icon("link", "sm")}</a></div>{alert}{panels}</div>')
    page('journey-detail-member' if member else 'journey-detail', FOREIGN_PLAIN, f'<div class="t-container lj-journey lj-journey--detail">{main}{sidebar}</div>' + after_journey(),
         member=member, updates=updated(end=True) + journey_feedback('journey-detail'))


def progress(name, done):
    complete = done == 6
    kind = 'سعودية' if complete else 'أجنبية'
    title = SAUDI if complete else FOREIGN
    text = ('تمكن المستثمر من افتتاح فرع شركة سعودية مقرها الرئيسي داخل المملكة العربية السعودية. لا يتطلب حجز اسم تجاري ولا عقد تأسيس.' if complete else
            'تمكن المستثمر من افتتاح فرع شركة أجنبية مقرها الرئيسي خارج المملكة العربية السعودية. لا يتطلب حجز اسم تجاري ولا عقد تأسيس.')
    if complete:
        facts = fact('تاريخ بدأ الرحلة', '10 يوليو 2026', 'calendar') + fact('تاريخ الإنتهاء من الرحلة', '13 يوليو 2026', 'check-circle-24') + fact('المدة المستغرقة', '3 أيام', 'clock')
    else:
        checks = '<ul class="list list--with-icon list--primary lj-checks" role="list">' + ''.join(f'<li class="list__item list__item--level-one"><span class="list__icon" aria-hidden="true"><img src="{ASSETS}check-circle.svg" alt=""></span><span class="list__text">{item}</span></li>' for item in REQUIREMENTS[:3]) + '</ul>'
        facts = (fact('الفئة المستهدفة', 'المستثمرون الأجانب (أفراد وشركات).', 'user') + fact('مدة التنفيذ المتوقعة الرحلة', '14-7 أيام عمل.', 'clock')
                 + fact('نطاق الرحلة', 'رحلة شاملة لتأسيس فرع شركة أجنبية في المملكة العربية السعودية.', 'computer-phone') + fact('المتطلبات الرئيسية', checks, 'license'))
    state = lambda index: 'is-complete' if index <= done else 'is-current' if index == done + 1 else 'is-upcoming'
    body = (f'<div class="t-container lj-journey lj-journey--progress"><div class="lj-journey__main"><div class="lj-intro lj-intro--progress"><div class="lj-intro__title">{crumbs("الرئيسية", "رحلات الحياة", title)}<h1>{title}</h1></div><p class="lj-lead">{text}</p></div>'
            '<section class="card lj-stages" aria-labelledby="stages-title"><h2 id="stages-title">المراحل التفصيلية للرحلة</h2>'
            + step_list(steps_of(kind), 'progress-indicator--cards' + ('' if complete else ' progress-indicator--raised'), state, None if complete else 'sm', labels=True)
            + f'</section></div><div class="lj-journey__side"><section class="card lj-summary" aria-labelledby="summary-title"><h2 id="summary-title">{"الرحلة مكتملة" if complete else "الرحلات المكتملة"}</h2>{ring(done, 6)}</section>'
            f'<aside class="card lj-sidebar" aria-label="معلومات الرحلة"><dl class="lj-facts">{facts}</dl></aside></div></div>')
    page(name, title, body + after_journey(), member=True, dialogs=rating_dialog() if complete else '',
         updates=updated(end=True) + (RATING_STATUS if complete else '') + journey_feedback(name))


# ── Listing and home ────────────────────────────────────────────────────────

def listing(member):
    new = [journey_card(title) for title in ((ANY, FOREIGN, ANY, ANY, ANY, ANY) if member else (ANY, FOREIGN_PLAIN, INVESTOR, ANY, ANY, ANY))]
    everything = ('all', 'جميع الرحلات', grid(new))
    if member:
        current = [(FOREIGN, (1, 6)), (ANY, (1, 4)), (INVESTOR, (1, 4))] + [(ANY, (1, 4))] * 3
        done = [(ANY, (4, 4))] * 3 + [(SAUDI, (6, 6))] + [(ANY, (4, 4))] * 2
        items = (('current', 'رحلاتي الحالية', grid(journey_card(*c) for c in current)), everything, ('completed', 'رحلاتي المكتملة', grid(journey_card(*c) for c in done)))
    else:
        items = (everything,)
    body = (f'<div class="lj-listing-intro"><div class="t-container">{crumbs("الرئيسية", "رحلات الحياة")}<div class="lj-listing-intro__text"><h1>رحلات الحياة</h1><p>{LISTING_TEXT}</p></div></div></div>'
            f'<div class="t-container lj-listing">{"" if member else guide()}{tabs("تصنيف الرحلات", items)}</div>')
    page('journeys-member' if member else 'journeys', 'رحلات الحياة', body, selected=True, member=member, dialogs='' if member else onboarding(),
         updates=updated(2020) + frame.page_feedback('journeys'))


def second_nav():
    """This file draws newer icons than the component reference; the labels stay as accessible names."""
    markup = frame.second_nav(('2026-09-03', '3-سبتمبر-2026'))
    for name in ('cloud', 'calendar', 'time', 'location'):
        markup = re.sub(r'<svg class="second-nav-header__icon"[^>]*aria-label="([^"]+)".*?</svg>', lambda m: f'<span class="second-nav-header__icon t-icon"><img src="{ASSETS}nav-{name}.svg" alt="{m[1]}"></span>', markup, count=1, flags=re.S)
    for name in ('view', 'zoom-in', 'zoom-out', 'mic'):
        markup = re.sub(r'<svg viewBox="0 0 20 20".*?</svg>', f'<img src="{ASSETS}nav-{name}.svg" alt="">', markup, count=1, flags=re.S)
    return markup


def home():
    hero = lambda tag: f'<div class="lj-hero__slide"><div class="t-container lj-hero__content"><div><{tag} class="lj-hero__title">القسم الرئيسي</{tag}><p>هنا يمكنك إضافة وصف مختصر حول الغرض من البوابة متبوعًا بزر الحث على اتخاذ إجراء وصورة أو رسم توضيحي على الجانب الأيسر.</p></div>{button("إجراء رئيسي", style="primary-on-color")}</div></div>'
    title = lambda ident, text, action='': f'<div class="lj-section__title"><h2 id="{ident}">{text}</h2>{button(action, style="secondary-outline") if action else ""}</div>'
    long_text = 'هنا يمكنك إضافة وصف مختصر حول الغرض من البوابة متبوعًا بزر الحث على اتخاذ إجراء وصورة أو رسم توضيحي على الجانب الأيسر.'
    stats = ''.join(f'<li class="lj-stat"><span class="lj-stat__icon" aria-hidden="true"><img src="{ASSETS}stat-{name}.svg" alt=""></span><strong>1.5M</strong><span>شخص</span></li>' for name in ('hand', 'star', 'plus', 'users'))
    news = ('<article class="card service-card">' + f'<img class="lj-news__image" src="{ASSETS}news.jpg" width="384" height="250" alt="">' + '<div class="card__content"><h3 class="card__title">عنوان بطاقة الأخبار في سطرين</h3><p class="card__body">هنا يمكنك تضمين وصف موجز للعنوان في أربعة أسطر. هنا يمكنك تضمين وصف موجز للعنوان في أربعة أسطر.</p></div>'
            f'<div class="card__actions">{button("قراءة المزيد")}</div></article>')
    partner = f'<li class="card lj-partner"><img src="{frame.ICONS}palm.svg" width="42" height="42" alt=""><span>شعار المنصة</span></li>'
    arrow = lambda direction, side, label: f'<button class="btn btn--secondary-solid btn--icon-only" type="button" data-lj-scroll="{direction}" aria-label="{label}"><span class="btn__icon" aria-hidden="true">{svg_icon(f"arrow-{side}-01", 24, kind="stroke")}</span></button>'
    body = (f'<div class="lj-hero">{carousel("القسم الرئيسي", [hero("h1")] + [hero("h2")] * 3)}</div>'
            f'<section class="lj-section" aria-labelledby="about-title"><div class="t-container lj-section__head">{title("about-title", "قسم من نحن", "إجراء ثانوي")}<p class="lj-section__text lj-section__text--wide">{long_text}</p></div><ul class="lj-stats" role="list">{stats}</ul></section>'
            f'<section class="lj-section lj-section--gray lj-section--services" aria-labelledby="services-title"><div class="t-container lj-section__head">{title("services-title", "قسم الخدمات", "عرض الكل")}<p class="lj-section__text">{long_text}</p></div>{card_carousel("قسم الخدمات")}</section>'
            f'<section class="lj-section" aria-labelledby="news-title"><div class="t-container lj-section__head">{title("news-title", "قسم الاخبار والمقالات", "عرض الكل")}<p class="lj-section__text">هنا يمكنك إضافة وصف مختصر حول الغرض من البوابة.</p></div><div class="t-container"><div class="lj-news">{news * 3}</div></div></section>'
            f'<section class="lj-section" aria-labelledby="partners-title"><div class="t-container lj-partners"><h2 id="partners-title">قسم الشركاء</h2><div class="lj-partners__row">{arrow("previous", "right", "الشركاء السابقون")}<ul role="list" tabindex="0" aria-label="الشركاء">{partner * 10}</ul>{arrow("next", "left", "الشركاء التالون")}</div></div></section>')
    page('home', 'الصفحة الرئيسية', body, home=True, before=second_nav(), updates=updated())


def main():
    frame.write_runtime()
    home(); listing(False); listing(True); detail(False); detail(True)
    progress('journey-start', 0); progress('journey-progress', 1); progress('journey-completed', 6)
    frame.write_gallery(BASE, 'قالب رحلات الحياة')


if __name__ == '__main__':
    main()
