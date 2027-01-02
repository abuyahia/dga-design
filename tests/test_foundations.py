import json
import re
import unittest

from scripts import build_foundations as builder
from scripts import check_foundations as check

BASE = builder.BASE
NAMES = [(name, lang, builder.file_name(name, lang)) for name, *_ in builder.PAGES for lang in ('ar', 'en')]


def parts(text):
    return re.findall(r'<section class="fd-part" id="([^"]+)"', text)


class FoundationsValuesTest(unittest.TestCase):
    def setUp(self):
        self.official = json.loads((BASE / 'official-values.json').read_text())
        self.accepted = json.loads((BASE / 'accepted-differences.json').read_text())['differences']
        self.tokens = check.read_tokens()

    def found(self, **changed):
        tokens = {**self.tokens, **{'--' + name.replace('_', '-'): value for name, value in changed.items()}}
        return check.problems(check.compare(tokens, self.official), self.accepted)

    def test_tokens_match_the_official_values(self):
        self.assertEqual(self.found(), [])

    def test_every_group_of_values_is_compared(self):
        groups = {}
        for group, *_ in check.compare(self.tokens, self.official):
            groups[group] = groups.get(group, 0) + 1
        self.assertEqual(groups['palette'], 96)
        self.assertEqual((groups['shadow'], groups['blur'], groups['radius'], groups['width'], groups['gradient'], groups['grid']), (7, 4, 8, 12, 6, 12))

    def test_a_wrong_value_is_caught(self):
        one_row_off = '0px 4px 6px -2px rgba(16, 24, 40, 0.03), 0px 20px 24px -4px rgba(16, 24, 40, 0.08)'
        self.assertEqual(len(self.found(shadow_lg=one_row_off)), 1)
        self.assertEqual(len(self.found(sa_600='#1b8355')), 1)
        self.assertEqual(len(self.found(fs_text_md='15px')), 1)
        self.assertEqual(len(self.found(space_12='13px')), 1)

    def test_an_accepted_difference_stays_true(self):
        self.assertIn('accepted as', self.found(black='#111111')[0])
        self.assertIn('no longer differs', self.found(black='#161616')[0])

    def test_every_accepted_difference_has_a_state_and_a_reason(self):
        for item in self.accepted:
            self.assertIn(item['state'], ('open', 'kept'))
            self.assertGreater(len(item['reason']), 20)
        names = [token for item in self.accepted for token in item['tokens']]
        self.assertEqual(len(names), len(set(names)))

    def test_order_and_spelling_of_a_shadow_do_not_matter(self):
        self.assertEqual(check.shadow('0 1px 2px #1018280d, 0px 1px 3px 0px rgba(16, 24, 40, 0.1)'),
                         check.shadow('0px 1px 3px 0px rgb(16 24 40 / 0.1), 0px 1px 2px 0px rgba(16,24,40,.05)'))


class FoundationsPagesTest(unittest.TestCase):
    def pages(self):
        return {p.name: p.read_text() for p in (BASE / 'pages').glob('*.html')}

    def test_committed_pages_match_the_builder(self):
        files = [*(BASE / 'pages').glob('*.html'), BASE / 'showcases/index.html']
        before = {p: p.read_text() for p in files}
        try:
            builder.main()
            self.assertEqual({p: p.read_text() for p in files}, before)
        finally:
            for path, text in before.items():
                path.write_text(text)

    def test_reference_points_to_real_sections(self):
        states = [state for screen in json.loads((BASE / 'reference.json').read_text())['screens'] for state in screen['states']]
        pages = self.pages()
        self.assertEqual(set(pages), {name for *_, name in NAMES})
        shown = {f'{name}#{part}' for name, text in pages.items() for part in parts(text)}
        listed = {state['page'] for state in states}
        # Figma has no frame for these: they come from its variables and styles.
        self.assertEqual({part.split('#')[1] for part in shown - listed}, {'weights', 'transparent'})
        self.assertLessEqual(listed, shown)
        for state in states:
            self.assertRegex(state['node'], r'^\d+:\d+$')

    def test_both_languages_show_the_same_values(self):
        pages = self.pages()
        for name, *_ in builder.PAGES:
            arabic, english = pages[f'{name}.html'], pages[f'{name}-en.html']
            self.assertEqual(parts(arabic), parts(english), name)
            for pattern in (r'<code[^>]*>([^<]*)', r'style="([^"]*)"'):
                self.assertEqual(re.findall(pattern, arabic), re.findall(pattern, english), name)

    def test_every_value_shown_is_a_token(self):
        for name, text in self.pages().items():
            used = set(re.findall(r'var\((--[\w-]+)\)', text)) | set(re.findall(r'<code[^>]*>(--[\w-]+)</code>', text))
            self.assertEqual(used - set(builder.TOKENS), set(), name)
            self.assertNotRegex(text, r'style="[^"]*#[0-9a-fA-F]{3}', name)

    def test_contrast_notes(self):
        self.assertAlmostEqual(builder.contrast('#000000', '#ffffff'), 21, places=6)
        self.assertEqual(builder.mixed('rgba(255, 255, 255, 0.5)', '#000000'), '#808080')
        text = self.pages()['colors-en.html']
        for card in re.findall(r'<li class="fd-ink".*?</li>', text, re.S):
            ratio = float(re.search(r'([\d.]+):1', card)[1])
            self.assertEqual('For all text' in card, ratio >= 4.5, card)
            self.assertGreaterEqual(ratio, 3)

    def test_css_has_no_raw_colours_and_no_physical_sides(self):
        css = re.sub(r'/\*.*?\*/', '', (BASE / 'foundations.css').read_text(), flags=re.S)
        self.assertNotRegex(css, r'#[0-9a-fA-F]{3,8}\b|rgba?\(')
        self.assertNotRegex(css, r'(?<![\w-])(?:margin-|padding-|border-)?(?:left|right|top|bottom)\s*:|text-align:\s*(?:left|right)')
        for selector in re.findall(r'([^{}]+)\{', re.sub(r'@media[^{]*\{', '', css)):
            self.assertRegex(selector, r'\.fd-', selector.strip())

    def test_english_pages_hold_no_arabic_but_the_language_link(self):
        for _, lang, name in NAMES:
            if lang == 'en':
                self.assertEqual(set(re.findall(r'[\u0600-\u06ff]+', self.pages()[name])), {'عربي'}, name)

    def test_links_files_and_ids_resolve(self):
        for name, text in self.pages().items():
            ids = re.findall(r'\sid="([^"]+)"', text)
            self.assertEqual(len(ids), len(set(ids)), name)
            self.assertLessEqual(set(re.findall(r'(?:aria-labelledby="|href="#)([^"]+)"', text)), set(ids), name)
            for target in re.findall(r'(?:href|src)="([^"#?]+)', text):
                self.assertTrue((BASE / 'pages' / target).is_file(), f'{name}: {target}')

    def test_gallery_shows_every_page(self):
        gallery = (BASE / 'showcases/index.html').read_text()
        self.assertEqual(set(re.findall(r'<iframe src="\.\./pages/([^"#]+)', gallery)), {name for *_, name in NAMES})


if __name__ == '__main__':
    unittest.main()
