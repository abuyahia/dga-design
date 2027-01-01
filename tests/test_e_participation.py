import json
import re
import unittest

from scripts import build_e_participation as builder

BASE = builder.BASE


class EParticipationTest(unittest.TestCase):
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
        states = [state['page'] for screen in json.loads((BASE / 'reference.json').read_text())['screens'] for state in screen['states']]
        self.assertEqual(sorted(states), sorted(self.pages()))

    def test_landing_page_opens_every_topic_in_its_language(self):
        pages = self.pages()
        for lang, suffix in (('ar', ''), ('en', '-en')):
            links = re.findall(r'class="btn [^>]*href="([^"#]+)"|href="([^"#]+)"[^>]*class="btn ', pages[f'e-participation{suffix}.html'])
            self.assertLessEqual({builder.address(page, lang) for page in builder.PAGES}, {a or b for a, b in links})

    def test_both_languages_hold_the_same_content(self):
        pages = self.pages()
        count = lambda text: [text.count(part) for part in ('data-charts', '<table', 'role="region"', 'card service-card', 'data-panel', '<li', '<h2', '<h3')]
        for name in ('e-participation', *builder.PAGES):
            self.assertEqual(count(pages[name + '.html']), count(pages[name + '-en.html']), name)
        self.assertEqual(pages['e-participation.html'].count('card service-card'), 8)
        self.assertEqual(pages['statistics.html'].count('data-charts'), 14)
        self.assertEqual(pages['open-data.html'].count('data-panel='), 7)

    def test_links_files_and_ids_resolve(self):
        for name, text in self.pages().items():
            self.assertEqual(len(re.findall(r'<h1[ >]', text)), 1, name)
            ids = re.findall(r'\sid="([^"]+)"', text)
            self.assertEqual(len(ids), len(set(ids)), name)
            for target in re.findall(r'(?:href|src)="([^"#]+)', text):
                if not re.match(r'https?:|mailto:|tel:', target):
                    self.assertTrue((BASE / 'pages' / target).is_file(), f'{name}: {target}')
            for value in re.findall(r'aria-(?:labelledby|describedby|controls)="([^"]+)"', text):
                self.assertLessEqual(set(value.split()), set(ids), name)

    def test_layout_css_holds_no_raw_colours(self):
        self.assertEqual(re.findall(r'#[0-9a-fA-F]{3,8}\b(?![-\w])', (BASE / 'e-participation.css').read_text()), [])


if __name__ == '__main__':
    unittest.main()
