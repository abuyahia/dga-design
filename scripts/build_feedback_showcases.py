"""Generate standalone examples from the canonical feedback renderers."""
import html
from html.parser import HTMLParser
from pathlib import Path
from build_site import render, ASSETS
from component_paths import component_path
from feedback_markup import render_feedback
from showcase_shell import SHOWCASE_HEAD, shell_body

ROOT = Path(__file__).resolve().parents[1]
VOID = {'img', 'input', 'path'}
# Only the styles these sections need, in the order of the built sites.
STYLES = {'assets/fonts/fonts.css', 'token.css', 'styles/base/global.css', 'styles/base/accessibility.css', 'styles/composites/feedback.css',
          'final/components/button/button.css', 'final/components/link/link.css', 'final/components/text-input/text-input.css', 'final/components/textarea/textarea.css'}
OWN_STYLES = {
    'page-feedback': {'final/s-components/page-feedback/page-feedback.css', 'final/components/checkbox/checkbox-2.css', 'final/components/radio/radio.css'},
    'service-rating': {'final/s-components/service-rating/service-rating.css', 'final/components/rating/rating.css'},
}
# Frame widths are the Figma frames. The sections respond to the frame, not the window.
PAGE_STYLE = '''    <style>
      .preview-block { margin-block-end: var(--space-24); }
      .showcase { overflow-x: auto; }
      .showcase__row { flex-direction: column; gap: var(--space-12); }
      .showcase__item { flex: none; }
      .example--desktop { inline-size: 1440px; }
      .example--mobile { inline-size: 362px; }
      .example--all { inline-size: 100%; }
      .example--all.example--mobile { inline-size: 362px; }
      .example-controls { display: flex; flex-wrap: wrap; gap: var(--space-8); }
      .showcase__item > .feedback { outline: var(--border-width-thin) solid var(--gray-200); }
    </style>
'''
STATES = {
    'page': [('default', 'Default', 'Default'), ('open-yes', 'Opened after Yes', 'Opened-Yes'), ('open-no', 'Opened after No', 'Opened-No'), ('submitted', 'Submitted', 'Submitted')],
    'service': [('default', 'Default', 'Default'), ('open', 'Open', 'Open'), ('submitted', 'Submitted', 'Submitted')],
}
STATISTICS = {'page': {'count': 2843, 'percentage': 60}, 'service': {'count': 1544, 'average': 3.9}}


class Tree(HTMLParser):
    """Collect elements and text, so the Code tab can show indented markup."""

    def __init__(self, source):
        super().__init__(convert_charrefs=False)
        self.root = ('', [])
        self.stack = [self.root]
        self.feed(source)

    def handle_starttag(self, tag, attrs):
        node = (self.get_starttag_text(), [])
        self.stack[-1][1].append(node)
        if tag not in VOID:
            self.stack.append(node)

    def handle_startendtag(self, tag, attrs):
        self.stack[-1][1].append((self.get_starttag_text(), []))

    def handle_endtag(self, tag):
        if tag not in VOID:
            node = self.stack.pop()
            node[1].append(('/' + tag, None))

    def handle_data(self, data):
        self.stack[-1][1].append(data)

    def handle_entityref(self, name):
        self.stack[-1][1].append(f'&{name};')

    def handle_charref(self, name):
        self.stack[-1][1].append(f'&#{name};')


def flat(node):
    if isinstance(node, str):
        return node
    start, children = node
    return start if not children else start + ''.join(f'<{c[0]}>' if isinstance(c, tuple) and c[1] is None else flat(c) for c in children)


def pretty(node, depth=0):
    """Put child elements on their own lines. An element with text of its own stays on one line."""
    pad = '  ' * depth
    start, children = node
    inner = [c for c in children if not (isinstance(c, tuple) and c[1] is None) and not (isinstance(c, str) and not c.strip())]
    if not inner or any(isinstance(c, str) for c in inner):
        return pad + flat(node)
    close = children[-1][0] if children[-1][1] is None else ''
    return '\n'.join([pad + start, *(pretty(c, depth + 1) for c in inner), f'{pad}<{close}>'])


def section(kind, state, lang, name):
    is_open = state.startswith('open')
    source = render_feedback(
        kind, name, render, STATISTICS[kind], prefix=name, state=state, lang=lang, connected=True,
        score={'open': 1, 'submitted': 5}.get(state) if kind == 'service' else None,
        comment=('النص المُدخل' if lang == 'ar' else 'Entered text') if is_open else '')
    source = source.replace('src="final/', 'src="../../../../final/')
    # Written from column 0, so the Code tab shows no extra indentation.
    return pretty(Tree(source).root[1][0])


def example(kind, state, label, figma, lang, size):
    # Arabic is the language of the built sites, so its direction comes from the page, not the section.
    language = ' lang="ar" dir="rtl"' if lang == 'ar' else ''
    props = f'State={figma}, RTL={"True" if lang == "ar" else "False"}, Size={size.capitalize()}'
    return (f'          <div class="showcase">\n            <div class="showcase__row" data-props="{props}">\n'
            f'              <span class="showcase__label">{label}</span>\n              <div class="showcase__item example--{size}"{language}>\n'
            + section(kind, state, lang, f'{size}-{lang}-{state}') + '\n              </div>\n            </div>\n          </div>\n')


def all_in_one(kind, name, styles, lang):
    """One section whose single markup covers every state and width. The buttons stay out of the Code tab."""
    # The copied section carries its own language, because some mobile rules depend on it.
    source = section(kind, 'default', lang, name if lang == 'ar' else f'{name}-{lang}')
    if lang == 'ar':
        source = source.replace(' data-feedback-component', ' lang="ar" dir="rtl" data-feedback-component', 1)
    files = ''.join(f'  {path}\n' for path in [*styles, 'styles/composites/feedback.js (before </body>)'])
    controls = ''.join(f'<button class="btn btn--secondary-outline btn--sm" type="button" {attributes}>{label}</button>' for attributes, label in [
        ('data-example-width="desktop" aria-pressed="true"', 'Desktop'), ('data-example-width="mobile" aria-pressed="false"', 'Mobile 362px'),
        ('data-example-restart', 'Start again')])
    return ('          <div class="showcase">\n            <div class="showcase__row">\n'
            '              <span class="showcase__label">One section, one code: default, open, submitted, desktop and mobile</span>\n'
            f'              <div class="example-controls">{controls}</div>\n              <div class="showcase__item example--all" data-all-in-one>\n'
            f'<!-- Files:\n{files}  To send: PlatformFeedback.setSubmitHandler(section, async payload => true) -->\n'
            + source + '\n              </div>\n            </div>\n          </div>\n')


def variant(title, content):
    return f'        <section class="variant">\n          <h2 class="variant__title">{title}</h2>\n{content}        </section>\n'


for name, title, kind in [('page-feedback', 'Page Feedback', 'page'), ('service-rating', 'Service Rating', 'service')]:
    body = variant('Interactive', '          <div class="interactive" data-live lang="ar" dir="rtl">\n            <p class="interactive__title" lang="en" dir="ltr">Open, submit and close. Nothing is sent.</p>\n'
                   + section(kind, 'default', 'ar', 'live') + '\n          </div>\n')
    for lang, language in [('ar', 'Arabic'), ('en', 'English')]:
        for size, width in [('desktop', 1440), ('mobile', 362)]:
            body += variant(f'{size.capitalize()} {width}px — {language}', ''.join(example(kind, *state, lang, size) for state in STATES[kind]))
    styles = [s for s in ASSETS if s in STYLES | OWN_STYLES[name]]
    for lang, suffix in [('ar', ''), ('en', ' — English')]:
        body += variant('All in one — every state, desktop and mobile' + suffix, all_in_one(kind, name, styles, lang))
    links = ''.join(f'    <link rel="stylesheet" href="../../../../{html.escape(s)}">\n' for s in styles)
    # Every example gets a handler, so it shows the connected texts. Nothing leaves the page.
    page = f'''<!doctype html>
<html lang="en" dir="ltr">
  <head>
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <title>{title} — Showcase</title>
    {SHOWCASE_HEAD}
{links}{PAGE_STYLE}    <script>
      // showcase.js reads the Code tabs on document; window runs after it, so the code stays as written.
      window.addEventListener('DOMContentLoaded', () => {{
        const script = document.createElement('script');
        script.src = '../../../../styles/composites/feedback.js';
        script.onload = () => document.querySelectorAll('[data-feedback-component]')
          .forEach(section => PlatformFeedback.setSubmitHandler(section, async () => true));
        document.head.append(script);
        document.querySelectorAll('[data-all-in-one]').forEach(all => {{
          const row = all.parentElement, markup = all.innerHTML, widths = [...row.querySelectorAll('[data-example-width]')];
          widths.forEach(button => button.addEventListener('click', () => {{
            all.classList.toggle('example--mobile', button.dataset.exampleWidth === 'mobile');
            widths.forEach(other => other.setAttribute('aria-pressed', String(other === button)));
          }}));
          row.querySelector('[data-example-restart]').addEventListener('click', () => {{
            all.innerHTML = markup;
            PlatformFeedback.init(all);
            PlatformFeedback.setSubmitHandler(all.querySelector('[data-feedback-component]'), async () => true);
          }});
        }});
      }});
    </script>
  </head>
  {shell_body(name, chr(10) + body + '      ', title + ' Showcase')}</body>
</html>
'''
    folder = ROOT / component_path(name) / 'showcases'
    folder.mkdir(exist_ok=True)
    (folder / 'index.html').write_text(page)
