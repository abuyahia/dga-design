import json
import re
import unittest
from html import unescape

from scripts import build_service_page as builder

BASE = builder.BASE
LANGS = (('ar', 'service-page.html'), ('en', 'service-page-en.html'))


class ServicePageTest(unittest.TestCase):
    def pages(self):
        return {p.name: p.read_text() for p in (BASE / 'pages').glob('*.html')}

    def main(self, name):
        return re.search('<main.*</main>', self.pages()[name], re.S)[0]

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

    def test_both_languages_hold_the_same_parts(self):
        ar, en = builder.COPY['ar'], builder.COPY['en']
        self.assertEqual(ar.keys(), en.keys())
        for key in ar:
            if isinstance(ar[key], tuple):
                self.assertEqual(len(ar[key]), len(en[key]), key)

    def test_three_panels_have_an_address_and_a_title_for_their_tab(self):
        for lang, name in LANGS:
            tabs = re.search(r'<div class="lj-tabs" data-lj-tabs.*?<aside', self.main(name), re.S)[0]
            self.assertEqual(re.findall(r'<section class="lj-panel" id="([^"]+)"[^>]*>\s*<h2[^>]*>([^<]+)</h2>', tabs), list(zip(('steps', 'conditions', 'documents'), builder.COPY[lang]['tabs'])), name)

    def test_steps_are_an_ordered_list_in_the_order_of_figma(self):
        for lang, name in LANGS:
            first = re.search(r'<ol class="list list--ordered[^>]*>(.*?)</ol>', self.main(name), re.S)[1]
            self.assertEqual([unescape(t) for t in re.findall(r'<span class="list__text">([^<]+)</span>', first)], list(builder.COPY[lang]['steps']), name)
            self.assertEqual(first.count('<li'), 7)

    def test_facts_icons_payment_and_stores_follow_figma(self):
        logos = {'ar': ['mada', 'stc-pay', 'badge-google-play', 'badge-app-store', 'badge-app-gallery'], 'en': ['stc-pay', 'mada', 'badge-app-store', 'badge-google-play', 'badge-app-gallery']}
        for lang, name in LANGS:
            card = re.search('<aside.*</aside>', self.main(name), re.S)[0]
            self.assertEqual(re.findall('data-icon="([^"]+)"', card), ['user', 'clock-01', 'computer-phone-sync', 'riyal-circular', 'link-square-02', 'call', 'link-square-02', 'mail-01', 'link-square-02'], name)
            self.assertEqual(re.findall(r'src="[^"]*/([^/"]+)\.svg"', card), logos[lang], name)
            self.assertNotIn('alt=""', card, name)
            self.assertEqual(re.findall('href="((?:tel|mailto):[^"]+)"', card), ['tel:9200343222', 'mailto:help@company.sa'], name)

    def test_video_works_without_javascript(self):
        for lang, name in LANGS:
            box = re.search('<div class="service-video".*?</div>', self.main(name), re.S)[0]
            self.assertRegex(box, '<video[^>]* controls[^>]*>', name)
            self.assertNotIn('autoplay', box)
            button = re.search('<button[^>]*>', box)[0]
            self.assertIn(' hidden', button, name)
            self.assertIn(f'aria-label="{builder.COPY[lang]["play"]}"', button, name)

    def test_cards_are_named_by_their_place(self):
        for lang, name in LANGS:
            row = re.search('<section class="carousel.*?</section>', self.main(name), re.S)[0]
            labels = re.findall(r'class="carousel__slide"[^>]* aria-label="([^"]+)"', row)
            self.assertEqual(labels, [builder.COPY[lang]['carousel'][4].format(i, 8) for i in range(1, 9)], name)

    def test_title_levels_follow_each_other(self):
        for lang, name in LANGS:
            copy = builder.COPY[lang]
            found = [(level, unescape(text)) for level, text in re.findall(r'<h(\d)[^>]*>([^<]+)</h\d>', self.main(name))]
            self.assertEqual(found[:9], [('1', copy['title']), *(('2', label) for label in copy['tabs']), ('2', copy['payment']), ('2', copy['faq']), ('3', copy['phone']), ('3', copy['email']), ('2', copy['apps'])], name)
            self.assertEqual(found[9], ('2', copy['related']), name)
            self.assertEqual(found[10:18], [('3', copy['card_title'])] * 8, name)
            self.assertEqual(found[18], ('2', copy['comments']), name)

    def test_rating_of_the_service_comes_before_the_feedback_of_the_page(self):
        for name, text in self.pages().items():
            places = [text.index(part) for part in ('t-updated t-updated--end', 'data-feedback-component="service"', 'data-feedback-component="page"', '<footer')]
            self.assertEqual(places, sorted(places), name)

    def test_english_page_holds_no_arabic_but_the_language_link(self):
        self.assertEqual(set(re.findall(r'[\u0600-\u06ff]+', self.pages()['service-page-en.html'])), {'عربي'})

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
        self.assertEqual(re.findall(r'#[0-9a-fA-F]{3,8}\b(?![-\w])', (BASE / 'service-page.css').read_text()), [])


if __name__ == '__main__':
    unittest.main()
