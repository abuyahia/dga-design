import json
import re
import unittest

from scripts import build_cookies_banner as cookies


class CookiesBannerTest(unittest.TestCase):
    def test_committed_files_match_the_builder(self):
        files = [cookies.BASE / 'template.html', cookies.BASE / 'showcases/index.html']
        before = {p: p.read_text() for p in files}
        try:
            cookies.main()
            self.assertEqual({p: p.read_text() for p in files}, before)
        finally:
            for path, text in before.items():
                path.write_text(text)

    def test_every_action_is_known_to_the_script(self):
        script = (cookies.BASE / 'cookies-banner.js').read_text()
        for name in set(re.findall(r'data-cookies-action="(\w+)"', (cookies.BASE / 'template.html').read_text())):
            self.assertRegex(script, rf'\n      {name}[(:]')

    def test_template_starts_hidden_with_one_visible_view(self):
        text = (cookies.BASE / 'template.html').read_text()
        self.assertRegex(text, r'<section [^>]*data-cookies-banner hidden')
        self.assertEqual(re.findall(r'data-cookies-view="(\w+)"( hidden)?', text), [('default', ''), ('manage', ' hidden'), ('message', ' hidden')])

    def test_ids_are_unique_and_references_resolve(self):
        text = (cookies.BASE / 'showcases/index.html').read_text()
        ids = re.findall(r'\sid="([^"]+)"', text)
        self.assertEqual(len(ids), len(set(ids)))
        for value in re.findall(r'(?:aria-labelledby|aria-describedby|data-cookies-open)="([^"]+)"', text):
            self.assertIn(value, ids)

    def test_reference_covers_all_six_variants(self):
        self.assertEqual(len(json.loads((cookies.BASE / 'reference.json').read_text())['variants']), 6)


if __name__ == '__main__':
    unittest.main()
