"""Build the Page Not Found template in final/t-components from the approved components.

Every text comes from the DGA Figma file (see reference.json), except the title of the browser tab.
Run: python3 scripts/build_page_not_found.py
"""
try:
    from scripts import template_frame as frame
    from scripts.icons import icon
except ImportError:
    import template_frame as frame
    from icons import icon

BASE = frame.TEMPLATES / 'page-not-found'
NAME = 'page-not-found'
e = frame.e
# The icons around the number, in the order of Figma. Their places are in page-not-found.css.
ICONS = (('alert-02', 16), ('alert-02', 16), ('cancel-01', 24), ('cancel-01', 16), ('cancel-circle', 24), ('cancel-circle', 16), ('cancel-square', 24), ('cancel-square', 24),
         ('cancel-02', 16), ('cancel-02', 24), ('unavailable', 24), ('unavailable', 24), ('unavailable', 16), ('search-remove', 24), ('search-remove', 16))
COPY = {
    'ar': {'page': '404 - الصفحة غير موجودة', 'title': 'حدث خطأ', 'text': 'عذراً، لم نستطع إيجاد الصفحة التي تبحث عنها', 'home': 'الرجوع للرئيسية'},
    'en': {'page': '404 - Page Not Found', 'title': 'Something went wrong', 'text': 'Sorry, we can’t find the page you’re looking for.', 'home': 'Back To Home'},
}


def content(copy):
    icons = ''.join(icon(name, size, f'class="nf-art__icon{" nf-art__icon--sm" if size == 16 else ""}" aria-hidden="true" focusable="false"') for name, size in ICONS)
    return (f'<div class="t-container nf"><div class="nf-art"><p class="nf-art__code">404</p>{icons}</div>'
            f'<div class="nf-content"><div class="nf-message"><h1>{e(copy["title"])}</h1><p>{e(copy["text"])}</p></div>'
            f'<div class="nf-actions"><a class="btn btn--primary" href="#main"><span class="btn__text">{e(copy["home"])}</span></a></div></div></div>')


def main():
    frame.write_runtime()
    for lang, suffix, other in (('ar', '', '-en'), ('en', '-en', '')):
        frame.write_site_page(BASE, NAME + suffix, COPY[lang]['page'], content(COPY[lang]), lang, f'{NAME}{other}.html', updated_end=None, styles=('../page-not-found.css',))
    frame.write_gallery(BASE, 'قالب صفحة الخطأ')


if __name__ == '__main__':
    main()
