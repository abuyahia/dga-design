import json
import re
import unittest

from scripts import build_content_page as builder

BASE = builder.BASE


class ContentPageTest(unittest.TestCase):
    def pages(self):
        return {p.name: p.read_text() for p in (BASE / 'pages').glob('*.html')}

    def test_committed_pages_match_the_builder(self):
        files = [*(BASE / 'pages').glob('*.html'), BASE / 'showcases/index.html', *(BASE.parent / '_shared/runtime').glob('*.js')]
        before = {p: p.read_text() for p in files}
        try:
            builder.main()
            self.assertEqual({p: p.read_text() for p in files}, before)
        finally:
            for path, text in before.items():
                path.write_text(text)

    def test_every_screen_of_the_reference_exists(self):
        states = {state['page'] for screen in json.loads((BASE / 'reference.json').read_text())['screens'] for state in screen['states']}
        self.assertEqual(states, set(self.pages()))

    def test_contents_name_every_section_in_order(self):
        for name, text in self.pages().items():
            entries = re.findall(r'class="table-of-contents__link" href="#([^"]+)"[^>]*>([^<]+)<', text)
            headings = re.findall(r'<h[23] id="(section-[^"]+)" tabindex="-1">([^<]+)<', text)
            self.assertEqual(entries, headings if name.startswith('heavy') else [], name)
            self.assertEqual(len(headings), 9 if name.startswith('heavy') else 6, name)

    def test_both_languages_hold_the_same_content(self):
        pages = self.pages()
        count = lambda text: [text.count(part) for part in ('<p>', 'list--ordered', 'list--unordered', 'list--with-icon', '<li', 'cp-media', 'link--inline', '<h2', '<h3')]
        for name in ('content-page', 'heavy-content-page'):
            self.assertEqual(count(pages[name + '.html']), count(pages[name + '-en.html']), name)

    def test_english_pages_hold_no_arabic_but_the_language_link(self):
        for name, text in self.pages().items():
            if name.endswith('-en.html'):
                self.assertEqual(set(re.findall(r'[\u0600-\u06ff]+', text)), {'عربي'}, name)

    def test_links_files_and_ids_resolve(self):
        for name, text in self.pages().items():
            self.assertEqual(len(re.findall(r'<h1[ >]', text)), 1, name)
            ids = re.findall(r'\sid="([^"]+)"', text)
            self.assertEqual(len(ids), len(set(ids)), name)
            self.assertLessEqual(set(re.findall(r'href="#([^"]+)"', text)), set(ids), name)
            for target in re.findall(r'(?:href|src)="([^"#]+)', text):
                if not re.match(r'https?:|mailto:|tel:', target):
                    self.assertTrue((BASE / 'pages' / target).is_file(), f'{name}: {target}')

    def test_layout_css_holds_no_raw_colours(self):
        self.assertEqual(re.findall(r'#[0-9a-fA-F]{3,8}\b(?![-\w])', (BASE / 'content-page.css').read_text()), [])


if __name__ == '__main__':
    unittest.main()
