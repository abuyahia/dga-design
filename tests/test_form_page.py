import json
import re
import unittest

from scripts import build_form_page as builder

BASE = builder.BASE
FIELD = re.compile(r'<div class="(text-input text-input--label-semibold[^"]*)"><label class="text-input__label" for="([^"]+)">(.*?)</label><div class="text-input__field">(.*?<input[^>]*>.*)')


class FormPageTest(unittest.TestCase):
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

    def test_seven_rows_of_a_required_and_an_optional_field(self):
        for name, text in self.pages().items():
            fields = FIELD.findall(text)
            self.assertEqual([identifier for _, identifier, _, _ in fields], [f'{state}-{kind}' for state in builder.STATES for kind in ('required', 'optional')], name)
            for classes, identifier, label, rest in fields:
                state, kind = identifier.split('-')
                field = re.search(r'<input[^>]*>', rest)[0]
                at = (name, identifier)
                self.assertEqual('label__required' in label, kind == 'required', at)
                self.assertEqual(' required aria-required="true"' in field, kind == 'required', at)
                self.assertEqual('text-input--error' in classes and ' aria-invalid="true"' in field, state == 'error', at)
                self.assertEqual('text-input--disabled' in classes and ' disabled' in field, state == 'disabled', at)
                self.assertEqual('data-icon="search-01"' in rest, state == 'icon', at)
                self.assertEqual('text-input__helper"' in rest, state in ('helper', 'error'), at)
                self.assertEqual('input-affix' in rest, state in ('prefix', 'suffix'), at)
                if state in ('prefix', 'suffix'):
                    self.assertEqual(rest.index('input-affix') < rest.index('<input'), state == 'prefix', at)

    def test_every_description_and_label_points_to_an_element(self):
        for name, text in self.pages().items():
            ids = set(re.findall(r'\sid="([^"]+)"', text))
            described = re.findall(r'aria-describedby="([^"]+)"', text)
            self.assertGreaterEqual(len(described), 8, name)
            self.assertLessEqual({part for value in described for part in value.split()}, ids, name)
            self.assertLessEqual(set(re.findall(r'<label[^>]* for="([^"]+)"', text)), ids, name)

    def test_both_views_of_the_steps_show_the_same_step(self):
        for lang, name in (('ar', 'form.html'), ('en', 'form-en.html')):
            text = self.pages()[name]
            steps = builder.COPY[lang]['steps']
            self.assertEqual(re.findall(r'<strong>([^<]+)</strong>', re.search('<main.*</main>', text, re.S)[0]), [title for title, _ in steps])
            self.assertEqual(text.count('aria-current="step"'), 1)
            self.assertEqual(re.search(r'aria-current="step">.*?<strong>([^<]+)', text, re.S)[1], re.search(r'radial-stepper__name">([^<]+)', text)[1])
            self.assertIn(steps[builder.CURRENT][0], re.search(r'radial-stepper__next">([^<]+)', text)[1])
            self.assertIn(f'--radial-stepper-value: {builder.CURRENT}; --radial-stepper-total: {len(steps)}', text)

    def test_the_last_step_has_no_next_step_and_a_wrong_step_is_refused(self):
        copy = builder.COPY['en']
        self.assertNotIn('radial-stepper__next', builder.progress(copy['steps'], 3, copy))
        for step in (0, 4):
            with self.assertRaises(ValueError):
                builder.progress(copy['steps'], step, copy)

    def test_texts_of_a_field_are_escaped(self):
        markup = builder.field('x', 'A <b>', '"quoted"', prefix='<i>', helper='5 < 6')
        self.assertIn('A &lt;b&gt;', markup)
        self.assertIn('placeholder="&quot;quoted&quot;"', markup)
        self.assertIn('&lt;i&gt;', markup)
        self.assertIn('5 &lt; 6', markup)
        self.assertIn('aria-describedby="x-prefix x-help"', markup)

    def test_feedback_without_a_last_modified_line(self):
        for name, text in self.pages().items():
            self.assertEqual(text.count('t-updated'), 0, name)
            self.assertIn('final/s-components/page-feedback/page-feedback.css', text, name)

    def test_english_page_holds_no_arabic_but_the_language_link(self):
        self.assertEqual(set(re.findall(r'[\u0600-\u06ff]+', self.pages()['form-en.html'])), {'عربي'})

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
        self.assertEqual(re.findall(r'#[0-9a-fA-F]{3,8}\b(?![-\w])', (BASE / 'form-page.css').read_text()), [])


if __name__ == '__main__':
    unittest.main()
