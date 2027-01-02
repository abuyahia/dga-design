import json
import re
import unittest

from scripts import build_faq_page as builder

BASE = builder.BASE
MAIN = re.compile(r'<main.*?</main>', re.S)


class FaqPageTest(unittest.TestCase):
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

    def test_questions_match_figma(self):
        for name, text in self.pages().items():
            copy = builder.EN if name.endswith('-en.html') else builder.AR
            titles = re.findall(r'<h2 class="accordion__heading">.*?class="accordion__title"[^>]*>([^<]+)</span>', text, re.S)
            self.assertEqual(tuple(titles), copy['questions'], name)
            self.assertEqual(text.count('data-initial-expanded="false"'), 5, name)

    def test_only_the_second_version_has_search_filter_categories_and_rating(self):
        for name, text in self.pages().items():
            main = MAIN.search(text)[0]
            expected = 1 if 'categories' in name else 0
            for part in ('data-faq-search', 'data-faq-filter', 'class="tab-list', 'data-faq-status', 'data-faq-empty', 'faq-page.js'):
                self.assertEqual((text if part.endswith('.js') else main).count(part), expected, (name, part))
            self.assertEqual(main.count('data-faq-rate='), 5 * expected, name)

    def test_every_question_has_a_category_and_a_type_that_exist(self):
        for name, text in self.pages().items():
            if 'categories' not in name:
                continue
            items = re.findall(r'data-faq-item data-faq-category="(\d+)" data-faq-type="(\d+)"', text)
            tabs = re.findall(r'class="tab [^>]*data-faq-category="(\d*)"', text)
            options = dict(re.findall(r'name="type" value="([^"]+)".*?<span class="filtration__count">\((\d+)\)', text, re.S))
            self.assertEqual(len(items), 5, name)
            self.assertEqual(tabs, ['', *sorted({category for category, _ in items})], name)
            self.assertEqual(options, {kind: str([t for _, t in items].count(kind)) for _, kind in items}, name)

    def test_search_and_filter_are_forms(self):
        for name, text in self.pages().items():
            self.assertEqual(len(re.findall(r'<form [^>]*method="get"', text)), 2 if 'categories' in name else 0, name)

    def test_both_languages_hold_the_same_content(self):
        pages = self.pages()
        count = lambda text: [text.count(part) for part in ('<h2', '<button', '<li', 'data-faq-text', 'class="tab ', 'data-icon=')]
        for name in builder.PAGES:
            self.assertEqual(count(pages[name + '.html']), count(pages[name + '-en.html']), name)

    def test_no_text_of_the_other_language_remains(self):
        for name, text in self.pages().items():
            if name.endswith('-en.html'):
                self.assertEqual(set(re.findall(r'[\u0600-\u06ff]+', text)), {'عربي'}, name)
            else:
                words = re.findall(r'(?:aria-label|placeholder|data-remove-label|data-one|data-faq-status|data-rate-\w+)="([^"]*)"|>([^<>]+)<', MAIN.search(text)[0])
                latin = {word for pair in words for word in re.findall(r'[A-Za-z]{2,}', re.sub(r'\{\w*\}', '', ''.join(pair)))}
                self.assertEqual(latin, set(), name)

    def test_links_files_and_ids_resolve(self):
        for name, text in self.pages().items():
            self.assertEqual(len(re.findall(r'<h1[ >]', text)), 1, name)
            ids = re.findall(r'\sid="([^"]+)"', text)
            self.assertEqual(len(ids), len(set(ids)), name)
            self.assertLessEqual(set(re.findall(r'href="#([^"]+)"', text)), set(ids), name)
            for attribute in ('aria-controls', 'aria-labelledby', 'aria-describedby', 'data-panel'):
                for value in re.findall(rf'{attribute}="([^"]+)"', text):
                    self.assertLessEqual(set(value.split()), set(ids), (name, attribute))
            for target in re.findall(r'(?:href|src)="([^"#?]+)', text):
                if not re.match(r'https?:|mailto:|tel:', target):
                    self.assertTrue((BASE / 'pages' / target).is_file(), f'{name}: {target}')

    def test_layout_css_holds_no_raw_colours(self):
        self.assertEqual(re.findall(r'#[0-9a-fA-F]{3,8}\b(?![-\w])', (BASE / 'faq-page.css').read_text()), [])


if __name__ == '__main__':
    unittest.main()
