import json
import re
import unittest

from scripts import build_about_entity as about

BASE = about.BASE


class AboutEntityTest(unittest.TestCase):
    def pages(self):
        return {p.name: p.read_text() for p in (BASE / 'pages').glob('*.html')}

    def test_committed_pages_match_the_builder(self):
        files = [*(BASE / 'pages').glob('*.html'), BASE / 'showcases/index.html', *(BASE.parent / '_shared/runtime').glob('*.js')]
        before = {p: p.read_text() for p in files}
        try:
            about.main()
            self.assertEqual({p: p.read_text() for p in files}, before)
        finally:
            for path, text in before.items():
                path.write_text(text)

    def test_every_screen_of_the_reference_exists(self):
        pages = self.pages()
        for screen in json.loads((BASE / 'reference.json').read_text())['screens']:
            for state in screen['states']:
                self.assertIn(state['page'], pages)

    def test_both_languages_hold_the_same_named_topics(self):
        self.assertEqual(len(about.AR['cards']), len(about.ICONS))
        self.assertEqual(len(about.EN['cards']), len(about.ICONS))
        for name, text in self.pages().items():
            self.assertEqual(text.count('t-card__actions'), len(about.ICONS), name)
            self.assertEqual(len(re.findall(r't-card__actions"><a [^>]*aria-label="[^"]+"', text)), len(about.ICONS), name)

    def test_links_and_files_resolve(self):
        for name, text in self.pages().items():
            self.assertEqual(len(re.findall(r'<h1[ >]', text)), 1, name)
            ids = re.findall(r'\sid="([^"]+)"', text)
            self.assertEqual(len(ids), len(set(ids)), name)
            for target in re.findall(r'(?:href|src)="([^"#]+)', text):
                if not re.match(r'https?:|mailto:|tel:', target):
                    self.assertTrue((BASE / 'pages' / target).is_file(), f'{name}: {target}')

    def test_layout_css_holds_no_raw_colours(self):
        self.assertEqual(re.findall(r'#[0-9a-fA-F]{3,8}\b(?![-\w])', (BASE / 'about-entity.css').read_text()), [])


if __name__ == '__main__':
    unittest.main()
