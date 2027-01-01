import json
import re
import unittest

from scripts import build_search_page as builder

BASE = builder.BASE


class SearchPageTest(unittest.TestCase):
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

    def test_results_match_figma(self):
        for name, text in self.pages().items():
            cards, links = (0, 8) if 'general' in name else (15, 0) if 'grid' in name else (6, 0)
            self.assertEqual((text.count('class="card service-card"'), text.count('class="sp-result"')), (cards, links), name)
            self.assertIn('data-sp-sort="asc"' if links else 'data-sp-sort=""', text, name)

    def test_filter_options_count_the_results_of_the_page(self):
        for name, text in self.pages().items():
            values = re.findall(r'data-sp-item="([^"]+)"', text)
            options = re.findall(r'name="type" value="([^"]+)".*?<span class="filtration__count">\((\d+)\)', text, re.S)
            self.assertEqual({value: int(count) for value, count in options}, {value: values.count(value) for value in values}, name)

    def test_search_filter_sort_and_pages_work_without_javascript(self):
        for name, text in self.pages().items():
            self.assertEqual(len(re.findall(r'<form [^>]*method="get"', text)), 2, name)
            self.assertRegex(text, r'<input type="hidden" name="q" value="[^"]+">')
            self.assertEqual(len(re.findall(r'href="\?q=[^"]+&amp;page=\d+"', text)), 10, name)
            self.assertEqual(len(re.findall(r'href="\?q=[^"]+&amp;sort=(?:asc|desc)"', text)), 1, name)

    def test_both_languages_hold_the_same_content(self):
        pages = self.pages()
        count = lambda text: [text.count(part) for part in ('<h2', '<li', 'class="tag', 'filtration__option"', 'data-sp-text', 'pagination__item', 'data-icon=')]
        for name in builder.PAGES:
            self.assertEqual(count(pages[name + '.html']), count(pages[name + '-en.html']), name)

    def test_no_text_of_the_other_language_remains(self):
        for name, text in self.pages().items():
            if name.endswith('-en.html'):
                self.assertEqual(set(re.findall(r'[\u0600-\u06ff]+', text)), {'عربي'}, name)
            else:
                main = re.search(r'<main.*?</main>', text, re.S)[0]
                words = re.findall(r'(?:aria-label|placeholder|data-remove-label|data-one|data-asc|data-desc)="([^"]*)"|>([^<>]+)<', main)
                latin = {word for pair in words for word in re.findall(r'[A-Za-z]{2,}', re.sub(r'\{\w+\}', '', ''.join(pair)))}
                self.assertEqual(latin, set(), name)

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
        self.assertEqual(re.findall(r'#[0-9a-fA-F]{3,8}\b(?![-\w])', (BASE / 'search-page.css').read_text()), [])


if __name__ == '__main__':
    unittest.main()
