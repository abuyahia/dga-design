import json
import re
import unittest
from html import unescape

from scripts import build_contact_us as builder
from scripts import template_fields as fields
from scripts import template_frame as frame

BASE = builder.BASE
LANGS = (('ar', 'contact-us.html'), ('en', 'contact-us-en.html'))


class ContactUsTest(unittest.TestCase):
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

    def test_eight_controls_in_the_order_of_figma_with_label_and_placeholder(self):
        names = ['first-name', 'last-name', 'email', 'phone-code', 'phone', 'subject', 'category', 'message', 'attachment']
        keys = {'first-name': 'first', 'last-name': 'last', 'email': 'email', 'phone': 'phone', 'subject': 'subject', 'message': 'message'}
        for lang, name in LANGS:
            form = re.search('<form class="contact-us-form".*?</form>', self.pages()[name], re.S)[0]
            controls = re.findall(r'<(?:input|select|textarea)[^>]*>', form)
            self.assertEqual([re.search(r' name="([^"]+)"', tag)[1] for tag in controls], names, name)
            by_name = dict(zip(names, controls))
            for field, key in keys.items():
                label, placeholder = builder.COPY[lang][key]
                self.assertIn(f'placeholder="{placeholder}"', by_name[field], (name, field))
                self.assertRegex(form, rf'<label class="text-input__label" for="{field}">(<span class="label__required" aria-hidden="true">\*</span> )?{re.escape(label)}</label>')
            self.assertEqual([n for n in names if ' required' in by_name[n]], ['first-name', 'last-name', 'email', 'phone'], name)
            self.assertEqual(form.count('class="label__required"'), 4, name)
            self.assertEqual(re.findall(r'type="([^"]+)"', by_name['email'] + by_name['phone']), ['email', 'tel'])
            self.assertEqual(form.count('text-input--filled-darker'), 7, name)
            self.assertEqual(form.count('text-input--label-semibold') + form.count('file-upload--label-semibold'), 8, name)

    def test_category_starts_with_a_placeholder_that_cannot_be_chosen(self):
        for lang, name in LANGS:
            options = re.findall(r'<option[^>]*>[^<]*</option>', re.search(r'<select[^>]*id="category".*?</select>', self.pages()[name], re.S)[0])
            self.assertEqual(options[0], f'<option value="" selected disabled hidden>{builder.COPY[lang]["category"][1]}</option>')
            self.assertEqual(len(options), 1 + len(builder.COPY[lang]['categories']))
            self.assertTrue(all('disabled' not in option and 'value=""' not in option for option in options[1:]))

    def test_country_codes_keep_the_plus_sign_at_their_left(self):
        for name, text in self.pages().items():
            self.assertEqual(re.findall(r'<option value="(\+\d+)">(.)(\+\d+)</option>', text), [(code, '\u200e', code) for code in builder.CODES], name)
        self.assertEqual(builder.CODES[0], '+966')

    def test_file_limits_are_the_same_in_the_text_and_in_the_check(self):
        for lang, name in LANGS:
            text = self.pages()[name]
            self.assertEqual(re.findall(r'data-max-bytes="(\d+)"', text), ['2097152'], name)
            self.assertIn('accept=".jpg,.jpeg,.png,.pdf"', text, name)
            root = re.search(r'<div class="file-upload [^>]*>', text)[0]
            for part, message in zip(('size', 'type', 'empty'), builder.COPY[lang]['errors']):
                self.assertIn(f'data-error-{part}="{message}"', root, name)

    def test_each_copy_button_copies_the_value_before_it(self):
        for lang, name in LANGS:
            card = re.search('<aside.*</aside>', self.pages()[name], re.S)[0]
            values = re.findall(r'<(?:a|span) class="(?:link link--md|contact-us-plain)"(?: href="([^"]+)")? dir="ltr">([^<]+)</(?:a|span)><button class="btn btn--subtle btn--sm btn--icon-only t-copy" type="button" aria-label="([^"]+)" data-copy="([^"]+)"[^>]* hidden>', card)
            self.assertEqual([(href, shown) for href, shown, _, _ in values], [
                ('tel:9200343222', '9200343222'), ('sms:199099', '199099'), ('mailto:help@company.sa', 'help@company.sa'), ('', '00966-11-434-6654'),
                ('tel:998', '998'), ('tel:999', '999'), ('tel:997', '997')], name)
            for _, shown, label, copied in values:
                self.assertEqual(copied, shown, name)
                self.assertTrue(label.endswith(': ' + shown), (name, label))
            self.assertEqual(card.count('data-copy='), 7, name)

    def test_emergency_numbers_are_the_saudi_ones(self):
        self.assertEqual([[number for _, number in builder.COPY[lang]['numbers']] for lang in ('ar', 'en')], [['998', '999', '997']] * 2)

    def test_icons_of_the_card_are_those_of_figma(self):
        order = {'ar': ['instagram', 'linkedin-02', 'new-twitter'], 'en': ['new-twitter', 'linkedin-02', 'instagram']}
        for lang, name in LANGS:
            card = re.search('<aside.*</aside>', self.pages()[name], re.S)[0]
            icons = [found for found, kind in re.findall(r'data-icon="([^"]+)" data-icon-type="([^"]+)"', card) if kind == 'stroke-rounded' and found not in ('copy-01', 'tick-02')]
            self.assertEqual(icons, ['call', 'message-02', 'mail-01', 'mail-01', 'location-01', 'link-04', *order[lang]], name)

    def test_every_description_label_and_name_points_to_an_element(self):
        for name, text in self.pages().items():
            ids = set(re.findall(r'\sid="([^"]+)"', text))
            pointed = {part for value in re.findall(r'aria-(?:describedby|labelledby)="([^"]+)"', text) for part in value.split()}
            self.assertLessEqual({'contact-title', 'channels-title', 'social-title', 'emergency-title', 'attachment-error', 'attachment-help'}, pointed, name)
            self.assertLessEqual(pointed, ids, name)
            self.assertLessEqual(set(re.findall(r'<label[^>]* for="([^"]+)"', text)), ids, name)

    def test_title_levels_follow_each_other(self):
        for lang, name in LANGS:
            main = re.search('<main.*</main>', self.pages()[name], re.S)[0]
            copy = builder.COPY[lang]
            self.assertEqual([(level, unescape(text)) for level, text in re.findall(r'<h(\d)[^>]*>([^<]+)</h\d>', main)],
                             [('1', copy['title']), ('2', copy['channels']), ('2', copy['social']), ('2', copy['emergency'])], name)

    def test_texts_of_the_fields_are_escaped(self):
        for markup in (fields.select('x', 'A <b>', '<i>', (('"v"', '5 < 6'),)), fields.textarea('x', 'A <b>', '<i>'), fields.upload('x', 'A <b>', '<i>', '<u>', '<s>', '.pdf'),
                       fields.field('x', 'A <b>', '<i>'), fields.country_code('x', '<i>', ('<b>',)), frame.copy_button('<b>', '"<i>"', 'en')):
            self.assertIsNone(re.search(r'<[bius]>', markup), markup)
        self.assertIn('value="&quot;v&quot;">5 &lt; 6<', fields.select('x', 'A', 'B', (('"v"', '5 < 6'),)))

    def test_english_page_holds_no_arabic_but_the_language_link(self):
        self.assertEqual(set(re.findall(r'[\u0600-\u06ff]+', self.pages()['contact-us-en.html'])), {'عربي'})

    def test_links_files_and_ids_resolve(self):
        for name, text in self.pages().items():
            ids = re.findall(r'\sid="([^"]+)"', text)
            self.assertEqual(len(ids), len(set(ids)), name)
            self.assertLessEqual(set(re.findall(r'href="#([^"]+)"', text)), set(ids), name)
            for target in re.findall(r'(?:href|src|action)="([^"#?]+)', text):
                if not re.match(r'https?:|mailto:|tel:|sms:', target):
                    self.assertTrue((BASE / 'pages' / target).is_file(), f'{name}: {target}')

    def test_layout_css_holds_no_raw_colours(self):
        for path in (BASE / 'contact-us.css', frame.ROOT / 'final/components/select/select.css', frame.ROOT / 'final/components/input-affix/input-affix.css'):
            self.assertEqual(re.findall(r'#[0-9a-fA-F]{3,8}\b(?![-\w])', path.read_text()), [], path)


if __name__ == '__main__':
    unittest.main()
