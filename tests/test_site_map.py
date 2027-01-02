import json
import re
import unittest
from html.parser import HTMLParser

from scripts import build_site_map as builder

BASE = builder.BASE


class Tree(HTMLParser):
    """Level and name of every link of the tree, from the nesting of its lists."""
    def __init__(self, text):
        super().__init__()
        self.depth, self.links = 0, []
        self.feed(re.search(r'<ul class="site-map-tree".*</ul>(?=</div>\n</main>)', text, re.S)[0])

    def handle_starttag(self, tag, attributes):
        self.depth += tag == 'ul'
        if tag == 'a':
            self.links.append([self.depth, dict(attributes)['class'], ''])

    def handle_endtag(self, tag):
        self.depth -= tag == 'ul'

    def handle_data(self, data):
        if data.strip():
            self.links[-1][2] += data.strip()


class SiteMapTest(unittest.TestCase):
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

    def test_tree_holds_the_levels_and_names_of_figma(self):
        levels = '122223432221234222322221222312222122342221222122212222'
        names = {'site-map.html': ('رابط الصفحة', 'الرابط الفرعي للصفحة', 'الرابط الفرعي الثاني للصفحة', 'الرابط الفرعي الثالث للصفحة'),
                 'site-map-en.html': ('Page Link', 'Sub Page Link', 'Sub-sub Page Link', 'Sub-sub-sub Page Link')}
        for page, text in self.pages().items():
            links = Tree(text).links
            self.assertEqual(''.join(str(level) for level, _, _ in links), levels, page)
            for level, classes, name in links:
                self.assertEqual(name, names[page][level - 1], page)
                self.assertEqual('link--md' in classes.split(), level == 1, page)

    def test_a_skipped_level_is_refused(self):
        for levels in ((2,), (1, 3), (1, 2, 4), (0,)):
            with self.assertRaises(ValueError):
                builder.nest([(level, 'x', '#main') for level in levels])

    def test_only_an_external_link_gets_the_icon(self):
        for lang, label in (('ar', 'موقع خارجي'), ('en', 'external site')):
            inner, outer = re.findall(r'<a .*?</a>', builder.tree(builder.nest([(1, 'A', '/a'), (2, 'B', 'https://example.com/?a=1&b=2')]), lang), re.S)
            self.assertNotIn('<svg', inner)
            self.assertIn('data-icon="link-square-02"', outer)
            self.assertIn(f'role="img" aria-label="{label}"', outer)
            self.assertIn('href="https://example.com/?a=1&amp;b=2"', outer)

    def test_marks_are_not_written_in_the_page(self):
        for name, text in self.pages().items():
            self.assertIsNone(re.search('[•◦]', text), name)

    def test_english_page_holds_no_arabic_but_the_language_link(self):
        self.assertEqual(set(re.findall(r'[\u0600-\u06ff]+', self.pages()['site-map-en.html'])), {'عربي'})

    def test_links_files_and_ids_resolve(self):
        for name, text in self.pages().items():
            self.assertEqual(len(re.findall(r'<h1[ >]', text)), 1, name)
            ids = re.findall(r'\sid="([^"]+)"', text)
            self.assertEqual(len(ids), len(set(ids)), name)
            self.assertLessEqual(set(re.findall(r'href="#([^"]+)"', text)), set(ids), name)
            for target in re.findall(r'(?:href|src)="([^"#?]+)', text):
                if not re.match(r'https?:|mailto:|tel:', target):
                    self.assertTrue((BASE / 'pages' / target).is_file(), f'{name}: {target}')

    def test_layout_css_holds_no_raw_colours(self):
        self.assertEqual(re.findall(r'#[0-9a-fA-F]{3,8}\b(?![-\w])', (BASE / 'site-map.css').read_text()), [])


if __name__ == '__main__':
    unittest.main()
