import json
import re
import unittest

from scripts import build_page_not_found as builder

BASE = builder.BASE


class PageNotFoundTest(unittest.TestCase):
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

    def test_decorative_icons_are_those_of_figma_and_hidden_from_screen_readers(self):
        figma = ['alert-02 16', 'alert-02 16', 'cancel-01 24', 'cancel-01 16', 'cancel-circle 24', 'cancel-circle 16', 'cancel-square 24', 'cancel-square 24',
                 'cancel-02 16', 'cancel-02 24', 'unavailable 24', 'unavailable 24', 'unavailable 16', 'search-remove 24', 'search-remove 16']
        for name, text in self.pages().items():
            icons = re.findall(r'<svg[^>]*nf-art__icon[^>]*>', text)
            found = [f'{re.search(r"data-icon=.([a-z0-9-]+)", icon)[1]} {re.search(r"viewBox=.0 0 ([0-9]+)", icon)[1]}' for icon in icons]
            self.assertEqual(found, figma, name)
            self.assertEqual([icon.count('nf-art__icon--sm') for icon in icons], [int(i.endswith(' 16')) for i in figma], name)
            self.assertTrue(all('aria-hidden="true"' in icon for icon in icons), name)

    def test_page_has_neither_last_modified_line_nor_feedback(self):
        for name, text in self.pages().items():
            self.assertNotIn('page-feedback', text, name)
            self.assertNotIn('t-updates', text, name)

    def test_message_matches_figma(self):
        pages = self.pages()
        for name, texts in (('page-not-found.html', ('حدث خطأ', 'عذراً، لم نستطع إيجاد الصفحة التي تبحث عنها', 'الرجوع للرئيسية')),
                            ('page-not-found-en.html', ('Something went wrong', 'Sorry, we can’t find the page you’re looking for.', 'Back To Home'))):
            main = re.search(r'<main.*?</main>', pages[name], re.S)[0]
            self.assertEqual(tuple(t.strip() for t in re.findall(r'>([^<>]+)<', main) if t.strip()), ('404', *texts))

    def test_links_files_and_ids_resolve(self):
        for name, text in self.pages().items():
            self.assertEqual(len(re.findall(r'<h1[ >]', text)), 1, name)
            ids = re.findall(r'\sid="([^"]+)"', text)
            self.assertEqual(len(ids), len(set(ids)), name)
            self.assertLessEqual(set(re.findall(r'href="#([^"]+)"', text)), set(ids), name)
            for attribute in ('aria-controls', 'aria-labelledby', 'aria-describedby'):
                for value in re.findall(rf'{attribute}="([^"]+)"', text):
                    self.assertLessEqual(set(value.split()), set(ids), (name, attribute))
            for target in re.findall(r'(?:href|src)="([^"#?]+)', text):
                if not re.match(r'https?:|mailto:|tel:', target):
                    self.assertTrue((BASE / 'pages' / target).is_file(), f'{name}: {target}')

    def test_layout_css_holds_no_raw_colours(self):
        self.assertEqual(re.findall(r'#[0-9a-fA-F]{3,8}\b(?![-\w])', (BASE / 'page-not-found.css').read_text()), [])


if __name__ == '__main__':
    unittest.main()
