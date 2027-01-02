"""Build the Help & Support template in final/t-components from the approved components.

Every text comes from the DGA Figma file (see reference.json); the differences are
listed in help-support.contract.md.
Run: python3 scripts/build_help_support.py
"""
try:
    from scripts import template_frame as frame
    from scripts.icons import icon
except ImportError:
    import template_frame as frame
    from icons import icon

BASE = frame.TEMPLATES / 'help-support'
NAME = 'help-support'
AR = {
    'title': 'المساعدة والدعم', 'text': 'نحن نعمل بشكل مستمر لجعل تجربتك مع الخدمات الحكومية أسهل، تعرف على قناة الدعم التي تناسب احتياجاتك بشكل أفضل.',
    'contact': 'اتصل بنا', 'faq': 'الأسئلة الشائعة', 'sample': 'هنا يمكنك تضمين وصف في أربعة أسطر. هنا يمكنك تضمين وصف في أربعة أسطر. هنا يمكنك تضمين وصف.',
    'facts': (('توفر الخدمة', 'طوال الأسبوع.'), ('زمن الاستجابة', 'خلال 5 أيام.')),
}
EN = {
    'title': 'Help & Support', 'text': 'We work continuously to make your experience through government services easier, see what support channel suits better your necessities.',
    'contact': 'Contact us', 'faq': 'FAQs', 'sample': 'Here you can include a description in four lines. Here you can include a description in four lines. Here you can include a description.',
    'facts': (('Service availability', 'all week.'), ('Response time', 'within 5 days.')),
}


def channels(items):
    """Cards of the support channels. items: (title, icon name, text, facts, address)."""
    return '<ul class="help-support-cards" role="list">\n' + '\n'.join(
        frame.topic_card(title, href, icon=icon(name, 24, 'width="24" height="24" focusable="false"'), text=text, facts=facts) for title, name, text, facts, href in items) + '\n</ul>'


def main():
    frame.write_runtime()
    for lang, copy, suffix, other in (('ar', AR, '', '-en'), ('en', EN, '-en', '')):
        contact = (copy['contact'], 'mail-02', copy['sample'], copy['facts'], '#main')
        faq = (copy['faq'], 'message-question', copy['sample'], (), '#main')
        body = (frame.hero(copy['title'], ((frame.SITE[lang]['home'], '#main'),), copy['text'], lang, NAME)
                + f'\n<div class="t-container help-support-body">{channels((contact, faq, contact) * 2)}</div>')
        frame.write_site_page(BASE, NAME + suffix, copy['title'], body, lang, f'{NAME}{other}.html', updated_end=lang == 'en', styles=('../help-support.css',), composites=('card', 'service-card'), body_class=NAME)
    frame.write_gallery(BASE, 'قالب المساعدة والدعم')


if __name__ == '__main__':
    main()
