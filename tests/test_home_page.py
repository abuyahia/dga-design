import json
import re
import unittest
from html import unescape

from scripts import build_home_page as builder

BASE = builder.BASE


class HomePageTest(unittest.TestCase):
    def pages(self):
        return {p.name: p.read_text() for p in (BASE / 'pages').glob('*.html')}

    def each(self):
        """(language, suffix of the variant, name, text) of every page."""
        pages = self.pages()
        return [(lang, variant, builder.suffixed(variant, lang), pages[builder.suffixed(variant, lang)]) for variant in builder.PAGES for lang in builder.COPY]

    def main(self, text):
        return re.search('<main.*</main>', text, re.S)[0]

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
        states = [state for screen in json.loads((BASE / 'reference.json').read_text())['screens'] for state in screen['states']]
        self.assertEqual({state['page'].split('#')[0] for state in states}, set(self.pages()))
        self.assertEqual(len({state['node'] for state in states}), len(states))
        self.assertEqual({state['page'] for state in states if '#' in state['page']}, {'home-page.html#search', 'home-page-en.html#search'})

    def test_both_languages_hold_the_same_parts(self):
        ar, en = builder.COPY['ar'], builder.COPY['en']
        self.assertEqual(ar.keys(), en.keys())
        for key in ar:
            if isinstance(ar[key], tuple):
                self.assertEqual(len(ar[key]), len(en[key]), key)

    def test_second_header_first_section_and_footer_of_each_page(self):
        for _, variant, name, text in self.each():
            picture, foot = builder.PAGES[variant]
            self.assertEqual('class="second-nav-header' in text, picture == 'photo', name)
            self.assertIn(f'home-hero--{picture}"', text, name)
            self.assertEqual(text.count('home-hero__art'), picture == 'illustration', name)
            self.assertEqual(re.search(r'home-footer--(\w+)', text)[1], foot, name)
            footer = re.search('<footer.*</footer>', text, re.S)[0]
            self.assertEqual('ds-footer--dark' in footer, foot != 'light', name)
            self.assertEqual('on-color' in footer, foot != 'light', name)
            icons = re.findall(r'assets/footer-([a-z-]+)\.svg', footer)
            self.assertEqual(all(icon.endswith('-dark') for icon in icons), foot == 'light', name)
            self.assertEqual(len(icons), 7 if foot == 'long' else 6, name)
            self.assertEqual(footer.count('<h2'), 9 if foot == 'long' else 5, name)
            self.assertEqual('ai-year-color.svg' in footer, foot == 'light', name)

    def test_title_levels_and_sections(self):
        for lang, _, name, text in self.each():
            copy = builder.COPY[lang]
            found = [(level, unescape(label)) for level, label in re.findall(r'<h(\d)[^>]*>([^<]+)</h\d>', self.main(text))]
            self.assertEqual(found, [('1', copy['hero']), *[('2', copy['hero'])] * 3, ('2', copy['about']), ('2', copy['services']), *[('3', builder.service.COPY[lang]['card_title'])] * 8,
                                     ('2', copy['news']), *[('3', copy['news_title'])] * 6, ('2', copy['partners'])], name)

    def test_numbers_and_partners_follow_figma(self):
        for lang, _, name, text in self.each():
            self.assertEqual(re.findall(r'assets/stat-(\w+)\.svg', text), list(builder.COPY[lang]['stats']), name)
            self.assertEqual(self.main(text).count('class="card lj-partner"'), {'ar': 10, 'en': 9}[lang], name)
            row = text[text.index('home-partners"'):text.index('</main>')]
            self.assertEqual(re.findall('data-icon="([^"]+)"', row), ['arrow-right-01', 'arrow-left-01'] if lang == 'ar' else ['arrow-left-01', 'arrow-right-01'], name)

    def test_slides_are_named_by_their_place(self):
        for lang, _, name, text in self.each():
            position = builder.service.COPY[lang]['carousel'][4]
            labels = re.findall(r'class="carousel__slide"[^>]* aria-label="([^"]+)"', text)
            self.assertEqual(labels, [position.format(i, count) for count in (4, 8, 6) for i in range(1, count + 1)], name)

    def test_search_panel_works_without_javascript(self):
        for lang, _, name, text in self.each():
            opener = re.search('<a[^>]*data-home-search-open[^>]*>', text)[0]
            for part in ('href="#search"', 'aria-controls="search"', 'aria-expanded="false"'):
                self.assertIn(part, opener, name)
            panel = re.search('<div class="home-search".*?</header>', text, re.S)[0]
            self.assertIn('id="search"', panel, name)
            self.assertNotIn(' hidden', re.match('<div[^>]*>', panel)[0], name)
            target = f'../../search-page/pages/search-general{"" if lang == "ar" else "-en"}.html'
            self.assertIn(f'role="search" method="get" action="{target}"', panel, name)
            self.assertEqual(re.findall(r'<a class="chip chip--neutral" href="([^"]+)"', panel), [f'{target}?q={word}' for word in builder.COPY[lang]['words']], name)
            self.assertEqual(panel.count('name="q"'), 1, name)

    def test_dates_are_those_of_the_file(self):
        for _, _, name, text in self.each():
            self.assertEqual(set(re.findall(r'\b20[12]\d\b', re.sub(r'<svg.*?</svg>|<[^>]+>', ' ', text, flags=re.S))), {'2026'}, name)

    def test_icons_of_this_file_replace_the_shared_ones(self):
        for _, _, name, text in self.each():
            shared = set(re.findall(r'_shared/assets/([\w-]+)\.svg', text))
            self.assertEqual(shared, {'palm', 'chevron-white'}, name)
        used = set(re.findall(r'\.\./assets/([\w.-]+)"', ' '.join(self.pages().values())))
        self.assertEqual(used, {path.name for path in (BASE / 'assets').iterdir()})

    def test_pages_have_no_feedback(self):
        for _, _, name, text in self.each():
            self.assertNotIn('feedback', text, name)
            self.assertLess(text.index('t-updated'), text.index('<footer'), name)
            self.assertEqual('t-updated--end' in text, name.endswith('-en.html'), name)

    def test_english_pages_hold_no_arabic_but_the_language_link(self):
        for lang, _, name, text in self.each():
            if lang == 'en':
                self.assertEqual(set(re.findall(r'[\u0600-\u06ff]+', text)), {'عربي'}, name)

    def test_language_link_keeps_the_page(self):
        for lang, variant, name, text in self.each():
            other = builder.suffixed(variant, 'en' if lang == 'ar' else 'ar')
            self.assertRegex(text, f'class="nav-header__action" href="{re.escape(other)}" lang=', name)

    def test_links_files_and_ids_resolve(self):
        for name, text in self.pages().items():
            ids = re.findall(r'\sid="([^"]+)"', text)
            self.assertEqual(len(ids), len(set(ids)), name)
            pointed = {part for value in re.findall(r'aria-(?:describedby|labelledby|controls)="([^"]+)"', text) for part in value.split()}
            self.assertLessEqual(pointed | set(re.findall(r'href="#([^"]+)"', text)), set(ids), name)
            for target in re.findall(r'(?:href|src|action)="([^"#?]+)', text):
                if not re.match(r'https?:|mailto:|tel:', target):
                    self.assertTrue((BASE / 'pages' / target).is_file(), f'{name}: {target}')

    def test_layout_css_holds_no_raw_colours(self):
        self.assertEqual(re.findall(r'#[0-9a-fA-F]{3,8}\b(?![-\w])', (BASE / 'home-page.css').read_text()), [])


if __name__ == '__main__':
    unittest.main()
