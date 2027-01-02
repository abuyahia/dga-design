import json
import re
import unittest

from scripts import build_help_support as builder
from scripts import template_frame as frame

BASE = builder.BASE
CARD = re.compile(r'<li class="card service-card">.*?</li>', re.S)


class HelpSupportTest(unittest.TestCase):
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

    def test_six_cards_with_the_icon_title_and_lines_of_figma(self):
        for name, copy in (('help-support.html', builder.AR), ('help-support-en.html', builder.EN)):
            cards = CARD.findall(self.pages()[name])
            self.assertEqual(len(cards), 6, name)
            for number, card in enumerate(cards):
                faq = number in (1, 4)
                at = (name, number)
                title = copy['faq' if faq else 'contact']
                self.assertEqual(re.findall(r'<h2 class="card__title">([^<]+)</h2>', card), [title], at)
                self.assertEqual(re.findall(r'data-icon="([^"]+)" data-icon-type="([^"]+)"', card)[0], ('message-question' if faq else 'mail-02', 'stroke-rounded'), at)
                self.assertIn(f'<p class="card__body">{copy["sample"]}</p>', card, at)
                self.assertEqual(re.findall(r'<strong>([^<]+):</strong> ([^<]+)</p>', card), [] if faq else list(copy['facts']), at)
                self.assertEqual(re.findall(r'<a class="btn btn--secondary-solid" href="#main" aria-label="([^"]+)">', card), [title], at)

    def test_card_texts_are_escaped_and_optional(self):
        card = frame.topic_card('A <b>', 'x?a=1&b=2', icon='<svg></svg>', text='5 < 6', facts=(('"k"', '<i>'),))
        for part in ('A &lt;b&gt;', 'x?a=1&amp;b=2', '5 &lt; 6', '<strong>&quot;k&quot;:</strong> &lt;i&gt;', '<span class="service-card__icon" aria-hidden="true"><svg></svg></span>'):
            self.assertIn(part, card)
        bare = frame.topic_card('A')
        self.assertNotIn('card__body', bare)
        self.assertNotIn('service-card__icon', bare)
        self.assertIn('<img src="a.svg" alt="">', frame.topic_card('A', icon='a.svg'))

    def test_new_icon_takes_the_colour_of_the_text(self):
        text = (frame.ROOT / 'final/icons/message-question-24.svg').read_text()
        self.assertIn('viewBox="0 0 24 24"', text)
        self.assertEqual(set(re.findall(r'(?:fill|stroke)="([^"]+)"', text)), {'none', 'currentColor'})

    def test_english_page_holds_no_arabic_but_the_language_link(self):
        self.assertEqual(set(re.findall(r'[\u0600-\u06ff]+', self.pages()['help-support-en.html'])), {'عربي'})

    def test_links_files_and_ids_resolve(self):
        for name, text in self.pages().items():
            self.assertEqual(len(re.findall(r'<h1[ >]', text)), 1, name)
            ids = re.findall(r'\sid="([^"]+)"', text)
            self.assertEqual(len(ids), len(set(ids)), name)
            self.assertLessEqual(set(re.findall(r'href="#([^"]+)"', text)), set(ids), name)
            for target in re.findall(r'(?:href|src|action)="([^"#?]+)', text):
                if not re.match(r'https?:|mailto:|tel:', target):
                    self.assertTrue((BASE / 'pages' / target).is_file(), f'{name}: {target}')

    def test_layout_css_holds_no_raw_colours(self):
        self.assertEqual(re.findall(r'#[0-9a-fA-F]{3,8}\b(?![-\w])', (BASE / 'help-support.css').read_text()), [])


if __name__ == '__main__':
    unittest.main()
