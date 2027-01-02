"""Build the Contact Us template in final/t-components from the approved components.

Every text comes from the DGA Figma file (see reference.json); the differences are
listed in contact-us.contract.md.
Run: python3 scripts/build_contact_us.py
"""
try:
    from scripts import template_frame as frame
    from scripts.breadcrumb_markup import render_breadcrumb
    from scripts.icons import icon
    from scripts.template_fields import country_code, field, select, textarea, upload
except ImportError:
    import template_frame as frame
    from breadcrumb_markup import render_breadcrumb
    from icons import icon
    from template_fields import country_code, field, select, textarea, upload

BASE = frame.TEMPLATES / 'contact-us'
NAME = 'contact-us'
e = frame.e
MAX_BYTES = 2 * 1024 * 1024
ACCEPT = '.jpg,.jpeg,.png,.pdf'
CODES = ('+966', '+971', '+965', '+973', '+974', '+968')
SOCIAL = {'x': 'new-twitter', 'linkedin': 'linkedin-02', 'instagram': 'instagram'}
PHONE, SMS, EMAIL, FAX = '9200343222', '199099', 'help@company.sa', '00966-11-434-6654'
COPY = {
    'ar': {
        'title': 'تواصل معنا',
        'text': 'مثال على وصف الخدمة لشراء قطعة أرض لبناء منزلك، يتطلب ذلك توثيق عملية البيع والشراء في مكاتب التوثيق أو خدمات كاتب العدل لتسجيل العقار باسمك.',
        'first': ('الاسم الأول', 'أدخل الاسم الأول'), 'last': ('الاسم الأخير', 'أدخل الاسم الأخير'), 'email': ('البريد الإلكتروني', 'أدخل البريد الإلكتروني'),
        'phone': ('رقم الجوال', '00 000 0000'), 'code': 'رمز الدولة', 'subject': ('موضوع', 'اكتب موضوعك'),
        'category': ('الفئة', 'اقتراحات'), 'categories': (('suggestion', 'اقتراحات'), ('inquiry', 'استفسارات'), ('complaint', 'شكاوى')),
        'message': ('كيف يمكننا المساعدة؟', 'نص تلميحي'),
        'files': ('رفع المرفقات', 'الحد الأقصى لحجم الملف المسموح به هو 2 ميجابايت، وصيغ الملفات المدعومة تشمل .jpg و .png و .pdf.', 'تصفح الملفات', 'حذف الملف'),
        'errors': ('حجم الملف أكبر من 2 ميجابايت. اختر ملفًا أصغر.', 'صيغة الملف غير مدعومة. اختر ملف JPG أو PNG أو PDF.', 'الملف فارغ. اختر ملفًا آخر.'),
        'send': 'طلب تصريح',
        'channels': 'تواصل مع آمر', 'names': ('رقم الجوال', 'رسالة قصيرة', 'البريد الإلكتروني', 'فاكس', 'الموقع'), 'place': 'الرياض',
        'social': 'تابعنا على', 'emergency': 'اتصالات الطوارئ', 'numbers': (('الدفاع المدني', '998'), ('الشرطة', '999'), ('الإسعاف', '997')), 'more': 'عرض المزيد', 'more_of': 'عرض المزيد من أرقام الطوارئ',
    },
    'en': {
        'title': 'Contact us',
        'text': 'Service description example To buy a plot to build your house, this requires documenting the sale and purchase process in the notarial offices or notary services to register the property in your name.',
        'first': ('First Name', 'Type your first name'), 'last': ('Last Name', 'Type your last name'), 'email': ('Email', 'Type your email'),
        'phone': ('Phone', '00 000 0000'), 'code': 'Country code', 'subject': ('Subject', 'Type your subject'),
        'category': ('Category', 'Suggestion'), 'categories': (('suggestion', 'Suggestion'), ('inquiry', 'Inquiry'), ('complaint', 'Complaint')),
        'message': ('How Can We Help?', 'Placeholder text'),
        'files': ('Upload files', 'Maximum file size allowed is 2MB, supported file formats include .jpg, .png, and .pdf.', 'Browse Files', 'Remove file'),
        'errors': ('The file is larger than 2MB. Choose a smaller file.', 'This file format is not supported. Choose a JPG, PNG or PDF file.', 'The file is empty. Choose another file.'),
        'send': 'Request permit',
        'channels': 'Contact Amer', 'names': ('Phone', 'SMS', 'Email', 'FAX', 'Location'), 'place': 'Riyadh',
        'social': 'Follow us', 'emergency': 'Emergency contacts', 'numbers': (('Civil defence', '998'), ('Police', '999'), ('Ambulance', '997')), 'more': 'View more', 'more_of': 'View more emergency contacts',
    },
}


glyph = lambda name, size: icon(name, size, 'focusable="false"')


def form(copy, page):
    size, kind, empty = copy['errors']
    rows = (
        field('first-name', *copy['first'], required=True, darker=True, attributes='autocomplete="given-name"'),
        field('last-name', *copy['last'], required=True, darker=True, attributes='autocomplete="family-name"'),
        field('email', *copy['email'], required=True, darker=True, kind='email', attributes='autocomplete="email"'),
        field('phone', *copy['phone'], required=True, darker=True, kind='tel', attributes='dir="ltr" autocomplete="tel-national"', lead=country_code('phone-code', copy['code'], CODES)),
        field('subject', *copy['subject'], darker=True),
        select('category', *copy['category'], copy['categories']),
        textarea('message', *copy['message']),
        upload('attachment', *copy['files'], ACCEPT, f'data-max-bytes="{MAX_BYTES}" data-error-size="{e(size)}" data-error-type="{e(kind)}" data-error-empty="{e(empty)}"'),
    )
    return (f'<form class="contact-us-form" action="{page}" method="get" aria-labelledby="contact-title">\n<div class="contact-us-fields">\n' + '\n'.join(row.strip() for row in rows)
            + f'\n</div>\n<button class="btn btn--primary" type="submit"><span class="btn__text">{e(copy["send"])}</span></button>\n</form>')


def value(label, text, href, lang):
    """A value with the button that copies it. Without an address it is plain text: a browser cannot send a fax."""
    shown = f'<a class="link link--md" href="{e(href)}" dir="ltr">{e(text)}</a>' if href else f'<span class="contact-us-plain" dir="ltr">{e(text)}</span>'
    return shown + frame.copy_button(label, text, lang)


def channels(copy, lang):
    place = f'<a class="link link--md" href="#main">{e(copy["place"])}<span class="t-icon t-icon--sm" aria-hidden="true">{glyph("link-04", 20)}</span></a>'
    phone, sms, email, fax, location = copy['names']
    rows = ((phone, 'call', value(phone, PHONE, f'tel:{PHONE}', lang)), (sms, 'message-02', value(sms, SMS, f'sms:{SMS}', lang)),
            (email, 'mail-01', value(email, EMAIL, f'mailto:{EMAIL}', lang)), (fax, 'mail-01', value(fax, FAX, '', lang)), (location, 'location-01', place))
    return '<ul class="contact-us-list" role="list">\n' + '\n'.join(
        f'<li class="contact-us-channel"><span class="t-icon" aria-hidden="true">{glyph(name, 24)}</span>'
        f'<div><p class="contact-us-name">{e(label)}</p><p class="contact-us-value">{markup}</p></div></li>' for label, name, markup in rows) + '\n</ul>'


def card(copy, lang):
    """Contact card: the channels, the social accounts and the optional emergency numbers."""
    accounts = ''.join(
        f'<li><a class="btn btn--subtle btn--md btn--icon-only" href="#main" aria-label="{e(label)}"><span class="btn__icon" aria-hidden="true">{glyph(SOCIAL[name], 20)}</span></a></li>'
        for label, name in frame.SITE[lang]['tools'][0][1])
    numbers = '\n'.join(f'<li class="contact-us-value"><strong>{e(label)}</strong>{value(label, number, f"tel:{number}", lang)}</li>' for label, number in copy['numbers'])
    return (f'<aside class="card contact-us-card" aria-labelledby="channels-title">\n<div class="contact-us-group">\n<h2 id="channels-title">{e(copy["channels"])}</h2>\n{channels(copy, lang)}\n'
            f'<div class="contact-us-social"><h2 id="social-title">{e(copy["social"])}</h2><ul role="list" aria-labelledby="social-title">{accounts}</ul></div>\n</div>\n<hr class="divider">\n'
            f'<div class="contact-us-group">\n<h2 id="emergency-title">{e(copy["emergency"])}</h2>\n<ul class="contact-us-list" role="list" aria-labelledby="emergency-title">\n{numbers}\n</ul>\n'
            f'<a class="link link--md" href="#main" aria-label="{e(copy["more_of"])}">{e(copy["more"])}</a>\n</div>\n</aside>')


def body(lang, page):
    copy = COPY[lang]
    crumbs = render_breadcrumb([{'label': frame.SITE[lang]['home'], 'href': '#main'}, {'label': copy['title'], 'current': True}], frame.render, navigation_label=frame.SITE[lang]['crumbs'])
    return (f'<div class="t-container contact-us-layout">\n<div class="contact-us-intro">{crumbs}<h1 id="contact-title">{e(copy["title"])}</h1><p>{e(copy["text"])}</p></div>\n'
            f'{form(copy, page)}\n{card(copy, lang)}\n</div>')


def main():
    frame.write_runtime()
    for lang, suffix, other in (('ar', '', '-en'), ('en', '-en', '')):
        page = f'{NAME}{suffix}.html'
        frame.write_site_page(BASE, NAME + suffix, COPY[lang]['title'], body(lang, page), lang, f'{NAME}{other}.html', updated_end=lang == 'en',
                              components=('divider', 'file-upload', 'input-affix', 'label', 'select'), composites=('card',), styles=('../contact-us.css',),
                              scripts=('final/components/file-upload/file-upload.js',), own_scripts=(frame.SHARED + 'copy.js', '../contact-us.js'), body_class=NAME)
    frame.write_gallery(BASE, 'قالب تواصل معنا')


if __name__ == '__main__':
    main()
