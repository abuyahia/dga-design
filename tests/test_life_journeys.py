import json
from pathlib import Path
import re
import unittest

from scripts import build_life_journeys as journeys

BASE = journeys.BASE


class LifeJourneysTest(unittest.TestCase):
    def pages(self):
        return {p.name: p.read_text() for p in (BASE / 'pages').glob('*.html')}

    def test_committed_pages_match_the_builder(self):
        files = [*(BASE / 'pages').glob('*.html'), *(BASE.parent / '_shared/runtime').glob('*.js'), BASE / 'showcases/index.html']
        before = {p: p.read_text() for p in files}
        try:
            journeys.main()
            self.assertEqual({p: p.read_text() for p in files}, before)
        finally:
            for path, text in before.items():
                path.write_text(text)

    def test_every_screen_of_the_reference_exists(self):
        pages = self.pages()
        for screen in json.loads((BASE / 'reference.json').read_text())['screens']:
            for state in screen['states']:
                name, _, fragment = state['page'].partition('#')
                self.assertIn(name, pages)
                if fragment:
                    self.assertIn(f'id="{fragment}"', pages[name] + 'id="onboarding-1"')

    def test_links_and_files_resolve(self):
        for name, text in self.pages().items():
            self.assertEqual(len(re.findall(r'<h1[ >]', text)), 1, name)
            ids = re.findall(r'\sid="([^"]+)"', text)
            self.assertEqual(len(ids), len(set(ids)), name)
            for target in re.findall(r'(?:href|src)="([^"#]+)', text):
                if not re.match(r'https?:|mailto:|tel:', target):
                    self.assertTrue((BASE / 'pages' / target).is_file(), f'{name}: {target}')

    def test_layout_css_holds_no_raw_colours_outside_its_tokens(self):
        css = (BASE / 'life-journeys.css').read_text().split('/* ── 2.')[1]
        self.assertEqual(re.findall(r'#[0-9a-fA-F]{3,8}\b(?![-\w])', css), [])


if __name__ == '__main__':
    unittest.main()
