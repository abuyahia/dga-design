import json
import re
import unittest

from scripts import build_feedback_section as builder
from scripts import template_frame as frame
from scripts.feedback_markup import PAGE, render_feedback

BASE = builder.BASE
STATES = [(state, lang, f'feedback-section{part}{suffix}.html') for state, part in builder.PAGES.items() for lang, suffix in (('ar', ''), ('en', '-en'))]


class FeedbackSectionTest(unittest.TestCase):
    def pages(self):
        return {p.name: p.read_text() for p in (BASE / 'pages').glob('*.html')}

    def sections(self):
        pages = self.pages()
        return [(state, lang, name, re.search(r'</main>\n(<div class="feedback-section" id="feedback">.*?</section>\n</div>)\n<footer', pages[name], re.S)[1]) for state, lang, name in STATES]

    def test_committed_pages_match_the_builder(self):
        files = [*(BASE / 'pages').glob('*.html'), BASE / 'showcases/index.html', *(BASE.parent / '_shared/runtime').glob('*.js')]
        before = {p: p.read_text() for p in files}
        try:
            builder.main()
            self.assertEqual({p: p.read_text() for p in files}, before)
        finally:
            for path, text in before.items():
                path.write_text(text)

    def test_reference_names_every_page_and_every_frame_once(self):
        states = [state for screen in json.loads((BASE / 'reference.json').read_text())['screens'] for state in screen['states']]
        self.assertEqual({state['page'].split('#')[0] for state in states}, {name for _, _, name in STATES})
        self.assertEqual(set(self.pages()), {name for _, _, name in STATES})
        nodes = [state['node'] for state in states]
        self.assertEqual((len(nodes), len(set(nodes))), (20, 20))

    def test_section_is_the_component_unchanged(self):
        for state, lang, name, section in self.sections():
            comment = builder.ENTERED[lang] if state.startswith('open') else ''
            component = render_feedback('page', 'feedback-section', frame.render, {'percentage': 60, 'count': 2843}, state=state, lang=lang, comment=comment).strip()
            for folder in ('styles/', 'final/'):
                component = component.replace(f'="{folder}', f'="{frame.UP}{folder}')
            self.assertIn(component, section, name)
            self.assertEqual(section.count('data-feedback-component'), 1, name)

    def test_last_modified_line_stands_first_and_at_the_side_of_figma(self):
        for _, lang, name, section in self.sections():
            side = ' t-updated--end' if lang == 'en' else ''
            self.assertTrue(section.startswith(f'<div class="feedback-section" id="feedback">\n<div class="t-container t-updated{side}"><p>{frame.SITE[lang]["modified"]}</p></div>\n<section class="page-feedback'), name)

    def test_each_page_shows_its_state_only(self):
        for state, lang, name, section in self.sections():
            hidden = {part: ' hidden' in re.search(rf'<\w+[^>]*class="{part}"[^>]*>', section)[0] for part in ('feedback-summary', 'feedback-form', 'feedback-result')}
            self.assertEqual(hidden, {'feedback-summary': state == 'submitted', 'feedback-form': not state.startswith('open'), 'feedback-result': state != 'submitted'}, name)
            shown = re.findall(r'<label class="feedback-reason" data-reason-group="\w+">.*?<span>([^<]+)</span></label>', section, re.S)
            self.assertEqual(shown, list(PAGE[lang][state[5:]]) if state.startswith('open') else [], name)

    def test_language_link_keeps_the_state(self):
        pages = self.pages()
        for _, lang, name in STATES:
            other = name.replace('.html', '-en.html') if lang == 'ar' else name.replace('-en.html', '.html')
            self.assertIn(f'href="{other}" lang="{"en" if lang == "ar" else "ar"}"', pages[name], name)

    def test_page_starts_with_the_header_as_in_the_frames(self):
        for name, text in self.pages().items():
            self.assertNotRegex(text, 'digital-stamp|second-nav-header', name)
            self.assertRegex(text, r'class="skip-link"[^\n]*\n<header class="t-header">', name)
            self.assertNotIn('class="breadcrumb', text, name)

    def test_badge_has_a_name(self):
        for _, lang, name in STATES:
            self.assertIn(f'src="../assets/dga-registered.png" alt="{builder.REGISTERED[lang]}"', self.pages()[name], name)

    def test_english_pages_hold_no_arabic_but_the_language_link(self):
        for name, text in self.pages().items():
            if name.endswith('-en.html'):
                self.assertEqual(set(re.findall(r'[\u0600-\u06ff]+', text)), {'عربي'}, name)

    def test_links_files_ids_and_names_resolve(self):
        for name, text in self.pages().items():
            ids = re.findall(r'\sid="([^"]+)"', text)
            self.assertEqual(len(ids), len(set(ids)), name)
            pointed = {part for value in re.findall(r'aria-(?:describedby|labelledby|controls)="([^"]+)"', text) for part in value.split()}
            self.assertLessEqual(pointed | set(re.findall(r'href="#([^"]+)"', text)) | set(re.findall(r'<label[^>]* for="([^"]+)"', text)), set(ids), name)
            for target in re.findall(r'(?:href|src|action)="([^"#?]+)', text):
                if not re.match(r'https?:|mailto:|tel:|sms:', target):
                    self.assertTrue((BASE / 'pages' / target).is_file(), f'{name}: {target}')

    def test_gallery_shows_the_section_without_an_address_that_scrolls(self):
        gallery = (BASE / 'showcases/index.html').read_text()
        self.assertEqual(re.findall(r'<iframe src="\.\./pages/([^"]+)"', gallery), [name for _, _, name in sorted(STATES, key=lambda s: s[1])])
        self.assertEqual(gallery.count('translateY(-33%)'), 2)

    def test_css_leaves_the_section_alone_and_holds_no_raw_colours(self):
        css = re.sub(r'/\*.*?\*/', '', (BASE / 'feedback-section.css').read_text(), flags=re.S)
        self.assertNotRegex(css, r'\.(page-)?feedback(-(?!section)|\b(?!-section))|#[0-9a-fA-F]{3,8}\b')


if __name__ == '__main__':
    unittest.main()
