"""Build the Feedback Section template in final/t-components from the approved components.

The section is the Page Feedback component under the last-modified line. The page around it is the
sample of Figma: the Contact Us page, shortened. See reference.json and feedback-section.contract.md.
Run: python3 scripts/build_feedback_section.py
"""
import re
try:
    from scripts import build_contact_us as sample
    from scripts import template_frame as frame
    from scripts.feedback_markup import render_feedback
except ImportError:
    import build_contact_us as sample
    import template_frame as frame
    from feedback_markup import render_feedback

BASE = frame.TEMPLATES / 'feedback-section'
NAME = 'feedback-section'
STATISTICS = {'percentage': 60, 'count': 2843}
PAGES = {'default': '', 'open-yes': '-yes', 'open-no': '-no', 'submitted': '-submitted'}
ENTERED = {'ar': 'النص المُدخل', 'en': 'Entered text'}
REGISTERED = {'ar': 'مسجلة لدى هيئة الحكومة الرقمية', 'en': 'Registered with the Digital Government Authority'}
e = frame.e


def section(lang, state='default'):
    """The template itself: the last-modified line, then the feedback. In English the line stands at the end edge."""
    feedback = render_feedback('page', NAME, frame.render, STATISTICS, state=state, lang=lang, comment=ENTERED[lang] if state.startswith('open') else '').strip()
    return f'<div class="feedback-section" id="feedback">\n{frame.last_modified(frame.SITE[lang]["modified"], end=lang == "en")}\n{feedback}\n</div>'


def content(lang, page):
    """Sample content: title, form and card of the Contact Us template, without the breadcrumb."""
    copy = sample.COPY[lang]
    return (f'<div class="t-container contact-us-layout">\n<div class="contact-us-intro"><h1 id="contact-title">{e(copy["title"])}</h1><p>{e(copy["text"])}</p></div>\n'
            f'{sample.form(copy, page)}\n{sample.card(copy, lang)}\n</div>')


def header(lang, other):
    copy = frame.SITE[lang]
    there = 'en' if lang == 'ar' else 'ar'
    actions = ((copy['search'], 'header-search', '#main', ''), (copy['other'], 'header-translate', other, f' lang="{there}" hreflang="{there}"'), (copy['login'], 'header-user', '#main', ''))
    return frame.header([(copy['menu'].format(i), '#main', False) for i in range(1, 8)], actions, lang=lang)


def footer(lang):
    """Short footer of the frames: no groups of links, and the registration badge beside the logo."""
    copy = frame.SITE[lang]
    badge = f'<img class="feedback-section-badge" src="../assets/dga-registered.png" alt="{e(REGISTERED[lang])}">'
    return frame.footer((), copy['tools'], copy['legal'], copy['rights'], copy['developed'], copy['updated'], frame.logo(lang) + badge, lang)


def start_with_header(path):
    """The frames start with the header. The shared frame always writes the Digital Stamp, so it is taken out here."""
    text = path.read_text()
    for pattern in (r'<details class="digital-stamp".*?</details>\s*(?=<header )', r'<link [^>]*/(?:digital-stamp|second-nav-header)\.css">\n', r'<script src="[^"]*/digital-stamp\.js" defer></script>\n'):
        text, found = re.subn(pattern, '', text, flags=re.S)
        assert found, pattern
    path.write_text(text)


def show_section(gallery):
    """Move the previews down to the section, at the end of the page. An address with #feedback would scroll the gallery too."""
    shift = 'block-size: {}%; transform: scale({}) translateY(-33%);'
    style = (f'<style>.t-gallery__frame iframe {{ {shift.format(800, .25)} }}\n'
             f'@media (min-width: 768px) {{ .t-gallery__frame iframe {{ {shift.format(320, .625)} }} }}</style>')
    text = gallery.read_text()
    assert text.count('</head>') == 1
    gallery.write_text(text.replace('</head>', style + '</head>'))


def main():
    frame.write_runtime()
    for state, part in PAGES.items():
        for lang, suffix, other in (('ar', '', '-en'), ('en', '-en', '')):
            name = NAME + part + suffix
            frame.write_page(BASE, name, sample.COPY[lang]['title'], content(lang, f'{name}.html'), lang=lang, head=header(lang, f'{NAME}{part}{other}.html'), updates=section(lang, state), foot=footer(lang),
                             components=('divider', 'file-upload', 'input-affix', 'label', 'select'), composites=('card',), styles=('../../contact-us/contact-us.css', '../feedback-section.css'),
                             scripts=('final/components/file-upload/file-upload.js',), own_scripts=(frame.SHARED + 'copy.js', '../../contact-us/contact-us.js'), body_class='feedback-section-page')
            start_with_header(BASE / 'pages' / f'{name}.html')
    frame.write_gallery(BASE, 'قالب قسم التعليقات')
    show_section(BASE / 'showcases/index.html')


if __name__ == '__main__':
    main()
