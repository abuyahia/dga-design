"""Build the About The Entity template in final/t-components from the approved components.

Every text comes from the DGA Figma file (see reference.json).
Run: python3 scripts/build_about_entity.py
"""
try:
    from scripts import template_frame as frame
except ImportError:
    import template_frame as frame

BASE = frame.TEMPLATES / 'about-entity'
ICONS = ('about', 'structure', 'strategy', 'budget', 'tenders', 'participation', 'partners', 'sustainability', 'careers', 'news', 'contact')
AR = {
    'title': 'عن الجهة',
    'text': 'صفحة "عن الجهة" يجب ان تكون صفحة وصول، حيث يمكن للمستخدم النقر على زر "عن الجهة" في الصفحة الرئيسية بدلا من اختيار أحد موضوعات التي تظهر في القائمة المنسدلة.',
    'cards': ('من نحن', 'الهيكل التنظيمي', 'الاستراتيجية والسياسات والانظمة', 'الميزانية والمصروفات', 'المنافسات والمشتريات', 'المشاركة الالكترونية',
              'شركاؤنا \\ الشراكات', 'التنمية المستدامة', 'التوظيف', 'الأخبار والفعاليات', 'تواصل معنا'),
}
EN = {
    'title': 'About The Entity',
    'text': 'The "About the Entity" page should serve as a landing page, allowing users to click on the "About the Entity" button on the homepage instead of selecting one of the topics displayed in the dropdown menu.',
    'cards': ('About us', 'Organizational Structure', 'Strategy, Policies, and Regulations', 'Budget and Expenditures', 'Tenders and Procurements', 'E-Participation',
              'Our Partners / Partnerships', 'Sustainable Development', 'Careers', 'News and Events', 'Contact Us'),
}


def about(name, lang, copy, other):
    cards = ''.join(frame.topic_card(title, icon=f'../assets/{icon}.svg') for title, icon in zip(copy['cards'], ICONS))
    body = (frame.hero(copy['title'], ((frame.SITE[lang]['home'], '#main'),), copy['text'], lang, 'ae')
            + f'<div class="t-container ae-topics"><ul class="ae-cards" role="list">{cards}</ul></div>')
    frame.write_site_page(BASE, name, copy['title'], body, lang, other, styles=('../about-entity.css',), composites=('card', 'service-card'), body_class='ae', updated_end=lang == 'en')


def main():
    frame.write_runtime()
    about('about', 'ar', AR, 'about-en.html')
    about('about-en', 'en', EN, 'about.html')
    frame.write_gallery(BASE, 'قالب عن الجهة')


if __name__ == '__main__':
    main()
