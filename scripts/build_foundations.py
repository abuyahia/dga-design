"""Generate the Foundations reference (Arabic and English): colours, type, shadows, spacing and grids.

Every name and number comes from token.css, and every sample is painted with the token itself. The paragraphs are the
official ones of Platforms Code (texts.json). scripts/check_foundations.py compares the tokens with the official values.
"""
import json
import re
try:
    from scripts import template_frame as frame
    from scripts.check_foundations import colour, read_tokens, shadow
except ImportError:
    import template_frame as frame
    from check_foundations import colour, read_tokens, shadow

BASE = frame.TEMPLATES / 'foundations'
TOKENS = read_tokens()
TEXTS = json.loads((BASE / 'texts.json').read_text())
e = frame.e
STEPS = ('25', '50', '100', '200', '300', '400', '500', '600', '700', '800', '900', '950')
STRONG, WHITE = TOKENS['--color-text-strong'], TOKENS['--white']


class Words:
    """w('عربي', 'English') gives the text of the page language; w.official('gold') a paragraph of Platforms Code."""

    def __init__(self, lang):
        self.lang = lang

    def __call__(self, arabic, english):
        return e(arabic if self.lang == 'ar' else english)

    def official(self, *names):
        return ''.join(f'<p class="fd-text">{e(TEXTS[name][self.lang])}</p>' for name in names)


def px(token):
    return float(TOKENS[token].removesuffix('px'))


def number(value, digits=3):
    return f'{round(value, digits):g}'


def rem(value):
    return number(value / 16, 4) + 'rem'


def code(token):
    return f'<code class="fd-code" dir="ltr">{token}</code>'


def ltr(text):
    return f'<bdi dir="ltr">{text}</bdi>'


def part(name, title, body):
    return f'<section class="fd-part" id="{name}" aria-labelledby="{name}-title">\n<h2 class="fd-part__title" id="{name}-title">{title}</h2>\n{body}</section>\n'


def sub(title, body):
    return f'<h3 class="fd-sub">{title}</h3>\n{body}'


def table(w, caption, heads, rows, extra=''):
    """The Table component. heads: text. rows: lists of cells; the first one is the header of its row."""
    row = lambda cells: '<tr class="table__row"><th class="table__cell table__cell--row-header" scope="row">' + cells[0] + '</th>' + ''.join(f'<td class="table__cell">{cell}</td>' for cell in cells[1:]) + '</tr>'
    return (f'<div class="table-wrapper table-wrapper--contained fd-table{extra}" role="region" aria-label="{caption}" tabindex="0"><table class="table"><thead class="table__head"><tr class="table__row">'
            + ''.join(f'<th class="table__header-cell" scope="col">{head}</th>' for head in heads) + '</tr></thead>\n<tbody class="table__body">' + '\n'.join(map(row, rows)) + '</tbody></table></div>\n')


# ── Colours ──────────────────────────────────────────────────────────────

def channels(value):
    return [int(value[i:i + 2], 16) for i in (1, 3, 5)]


def mixed(front, back):
    """A colour with alpha on a solid one."""
    solid, _, alpha = colour(front).partition(' ')
    share = float(alpha.rstrip('%')) / 100 if alpha else 1
    return '#' + ''.join('%02x' % round(a * share + b * (1 - share)) for a, b in zip(channels(solid), channels(back)))


def contrast(one, two):
    def light(value):
        r, g, b = (c / 3294.6 if c <= 10 else ((c / 255 + .055) / 1.055) ** 2.4 for c in channels(value))
        return .2126 * r + .7152 * g + .0722 * b
    low, high = sorted((light(one), light(two)))
    return (high + .05) / (low + .05)


def ink_on(value):
    """White or near black text on a sample, whichever reads better."""
    return 'light' if contrast(value, WHITE) > contrast(value, STRONG) else 'dark'


def swatches(name, token, label):
    """The twelve shades of one colour."""
    items = ''
    for step in STEPS:
        value = TOKENS[f'--{token}-{step}']
        items += (f'<li class="fd-swatch fd-swatch--{ink_on(value)}" style="background-color: var(--{token}-{step})"><span class="fd-swatch__name">{label} {ltr(step)}</span>'
                  f'{code(f"--{token}-{step}")}<span class="fd-swatch__value">{ltr(value.upper())}</span></li>\n')
    return f'<ul class="fd-swatches" aria-label="{name}">\n{items}</ul>\n'


def colours(w):
    shades = lambda arabic, english, token, short: swatches(w(arabic, english), token, w(*short))
    gradients = ''
    for token in (name for name in TOKENS if name.startswith('--grad-sa-')):
        start, end, *angle = token.removeprefix('--grad-sa-').split('-')
        gradients += (f'<li class="fd-gradient"><span class="fd-gradient__box" style="background-image: var({token})"></span><span>{w("من", "From")} {ltr("SA " + start)} {w("إلى", "to")} {ltr("SA " + end)}، {ltr(".".join(angle) + "°")}</span>{code(token)}</li>\n'
                      .replace('،', '،' if w.lang == 'ar' else ','))

    def inks(title, back, samples):
        """Text colours on one background, with the contrast that decides where they may be used."""
        ground = TOKENS[back]
        items = ''
        for token, arabic, english in samples:
            ratio = contrast(mixed(TOKENS[token], ground), ground)
            use = w('لكل النصوص', 'For all text') if ratio >= 4.5 else w('للنص الكبير فقط، 24 بكسل فأكبر', 'Only for large text, 24px and up')
            items += (f'<li class="fd-ink" style="background-color: var({back}); color: var({token})"><span class="fd-ink__sample">{w(arabic, english)}</span>'
                      f'<span class="fd-ink__note fd-ink__note--{"light" if contrast(ground, WHITE) > 4.5 else "dark"}">{code(token)}<span>{w("التباين", "Contrast")} {ltr(number(int(ratio * 10) / 10) + ":1")}</span><span>{use}</span></span></li>\n')
        return sub(title, f'<ul class="fd-inks">\n{items}</ul>\n')
    levels = (('نص أساسي', 'Primary text'), ('نص ثانوي', 'Secondary text'), ('نص ثالثي', 'Tertiary text'))
    named = lambda *tokens: [(token, *level) for token, level in zip(tokens, levels)]
    clear = ''
    for step in sorted((name.rsplit('-', 1)[1] for name in TOKENS if name.startswith('--color-white-alpha-')), key=int):
        ground = mixed(TOKENS[f'--color-white-alpha-{step}'], TOKENS['--sa-800'])
        clear += (f'<li class="fd-clear__item fd-clear__item--{ink_on(ground)}" style="background-color: var(--color-white-alpha-{step})"><span>{ltr(step + "%")}</span>{code(f"--color-white-alpha-{step}")}</li>\n')
    return (
        part('overview', w('نظرة عامة', 'Overview'), w.official('colors_1', 'colors_2'))
        + part('neutral', w('الألوان المحايدة', 'Neutral colors'), shades('الألوان المحايدة', 'Neutral colors', 'gray', ('رمادي', 'Gray')) + w.official('neutral_colors'))
        + part('primary', w('الألوان الأساسية', 'Primary colors'), shades('الألوان الأساسية', 'Primary colors', 'sa', ('أخضر', 'SA')) + w.official('primary_colors'))
        + part('secondary', w('الألوان الثانوية', 'Secondary colors'),
               sub(w('لوحة ألوان الذهبي', 'Gold color palette'), shades('لوحة ألوان الذهبي', 'Gold color palette', 'gold', ('ذهبي', 'Gold')) + w.official('gold'))
               + sub(w('لوحة ألوان الخزامى', 'Lavender color palette'), shades('لوحة ألوان الخزامى', 'Lavender color palette', 'lavender', ('خزامى', 'Lavender')) + w.official('lavender')))
        + part('semantic', w('الألوان الدلالية', 'Semantic colors'), w.official('semantic_colors') + ''.join(
            sub(w(f'لوحة ألوان {arabic}', f'{english} color palette'), shades(f'لوحة ألوان {arabic}', f'{english} color palette', token, (short, english)) + w.official(f'{token}_color'))
            for token, arabic, short, english in (('error', 'الخطأ', 'خطأ', 'Error'), ('warning', 'التحذير', 'تحذير', 'Warning'), ('info', 'المعلومات', 'معلومات', 'Info'), ('success', 'النجاح', 'نجاح', 'Success'))))
        + part('gradients', w('الألوان المتدرجة', 'Gradient colors'), f'<ul class="fd-gradients">\n{gradients}</ul>\n' + w.official('gradient_colors'))
        + part('text-colors', w('ألوان النص مع الخلفية', 'Text colors with background'), w.official('text_colors_with_background')
               + inks(w('ألوان النص الداكنة على الخلفيات الفاتحة', 'Dark text colors on light backgrounds'), '--white', named('--gray-950', '--gray-700', '--gray-600'))
               + inks(w('ألوان النص الفاتحة على الخلفيات الداكنة', 'Light text colors on dark backgrounds'), '--gray-950', named('--white', '--color-white-alpha-70', '--color-white-alpha-60'))
               + inks(w('ألوان نص كود المنصات على خلفيات فاتحة', 'Platforms Code text colors on light backgrounds'), '--white', named('--sa-800', '--sa-600', '--sa-500'))
               + inks(w('ألوان النص الدلالي على الخلفيات الفاتحة', 'Semantic text colors on light backgrounds'), '--white',
                      (('--error-600', 'نص الخطأ', 'Error text'), ('--warning-600', 'نص التحذير', 'Warning text'), ('--success-600', 'نص النجاح', 'Success text'), ('--info-600', 'نص المعلومات', 'Info text')))
               + w.official('importanceof')
               + f'<p class="fd-text">{w("النص الأصغر من 24 بكسل يحتاج تباينًا لا يقل عن 4.5:1. النص بحجم 24 بكسل فأكبر وعناصر الواجهة الرسومية تحتاج 3:1 على الأقل.", "Text below 24px needs a contrast of at least 4.5:1. Text of 24px and up, and graphical parts of the interface, need at least 3:1.")}</p>\n')
        + part('transparent', w('الأبيض الشفاف', 'Transparent white'), f'<p class="fd-text">{w("للحالات والخطوط فوق الخلفيات الداكنة والملوّنة.", "For states and lines on dark and colored backgrounds.")}</p>\n<ul class="fd-clear">\n{clear}</ul>\n'))


# ── Type ─────────────────────────────────────────────────────────────────

FACES = (('--font-weight-body', 'عادي', 'Regular'), ('--font-weight-medium', 'متوسط', 'Medium'), ('--font-weight-semibold', 'شبه عريض', 'Semibold'), ('--font-weight-heading', 'عريض', 'Bold'))


def typography(w):
    def scale(kind):
        rows = ''
        for step in [name.removeprefix('--fs-') for name in TOKENS if name.startswith(f'--fs-{kind}-')]:
            size, line, tracking = px(f'--fs-{step}'), px(f'--lh-{step}'), TOKENS[f'--trk-{step}']
            facts = [(w('حجم الخط', 'Font size'), f'{number(size)}px / {rem(size)}', f'--fs-{step}'), (w('ارتفاع السطر', 'Line height'), f'{number(line)}px / {rem(line)}', f'--lh-{step}')]
            if tracking != '0':
                facts.append((w('تباعد الأحرف', 'Tracking'), f'{number(float(tracking.removesuffix("em")) * 100)}%', f'--trk-{step}'))
            samples = ''.join(f'<p style="font-weight: var({token})">{w("كود المنصات", "Platforms Code")} {w(arabic, english)}</p>' for token, arabic, english in FACES)
            rows += (f'<li class="fd-scale"><h3 class="fd-sub">{ltr(step.replace("-", " ").capitalize())}</h3><dl class="fd-facts">' + ''.join(f'<div><dt>{name}</dt><dd>{ltr(value)} {code(token)}</dd></div>' for name, value, token in facts)
                     + f'</dl><div class="fd-scale__samples" style="font-size: var(--fs-{step}); line-height: var(--lh-{step}); letter-spacing: var(--trk-{step})">{samples}</div></li>\n')
        return f'<ul class="fd-scales">\n{rows}</ul>\n'
    weights = ''.join(f'<li class="fd-weight"><span class="fd-weight__sample" aria-hidden="true" style="font-weight: var({token})">{w("أبجد", "Ag")}</span><span>{w(arabic, english)} {ltr(TOKENS[token])}</span>{code(token)}</li>\n' for token, arabic, english in FACES)
    glyphs = ('ا ب ت ث ج ح خ د ذ ر ز س ش ص ض ط ظ ع غ ف ق ك ل م ن هـ و ي', 'ABCDEFGHIJKLMNOPQRSTUVWXYZ abcdefghijklmnopqrstuvwxyz') if w.lang == 'ar' else ('ABCDEFGHIJKLMNOPQRSTUVWXYZ abcdefghijklmnopqrstuvwxyz',)
    return (
        part('font', w('الخط', 'Typeface'), f'<div class="fd-font" aria-hidden="true"><p class="fd-font__name" dir="ltr">IBM Plex Sans Arabic</p>' + ''.join(f'<p{"" if w.lang == "ar" and i == 0 else " dir=" + chr(34) + "ltr" + chr(34)}>{line}</p>' for i, line in enumerate((*glyphs, '0123456789 !@#$%^&amp;*()'))) + '</div>\n'
             + w.official('ibm') + f'<p class="fd-text">{w("الرمز", "Token")}: {code("--font-sans")}</p>\n')
        + part('weights', w('وزن الخط', 'Font weight'), f'<ul class="fd-weights">\n{weights}</ul>\n' + w.official('font_weight'))
        + part('display', w('نمط العرض', 'Display style'), w.official('display') + scale('display'))
        + part('text', w('نمط النص', 'Text style'), w.official('line_height') + scale('text')))


# ── Shadows ──────────────────────────────────────────────────────────────

def effects(w):
    names = [name for name in TOKENS if re.fullmatch(r'--shadow-(?:xs|sm|md|lg|xl|2xl|3xl)', name)]
    rows = []
    for name in names:
        layers = [re.fullmatch(r'([-\d.]+)/([-\d.]+)/([-\d.]+)/([-\d.]+) (#\w+)(?: (\d+)%)?', layer).groups() for layer in shadow(TOKENS[name]).split(' + ')]
        stack = lambda index: '<span class="fd-layers">' + ''.join(f'<span>{ltr(layer[index])}</span>' for layer in layers) + '</span>'
        rows.append([code(name), *(stack(i) for i in range(4)), '<span class="fd-layers">' + ''.join(f'<span>{ltr(f"{layer[4].upper()}، {layer[5]}%".replace("،", ","))}</span>' for layer in layers) + '</span>', f'<span class="fd-shadow" style="box-shadow: var({name})"></span>'])
    blurs = ''.join(f'<li class="fd-blur"><span class="fd-blur__stage"><span class="fd-blur__glass" style="-webkit-backdrop-filter: blur(var({name})); backdrop-filter: blur(var({name}))"></span></span><span>{ltr(TOKENS[name])}</span>{code(name)}</li>\n' for name in TOKENS if name.startswith('--bd-blur-'))
    traits = (('shadow_direction', 'اتجاه الظل', 'Shadow direction'), ('shadow_color', 'لون الظل', 'Shadow color'), ('shadow_spread', 'انتشار الظل', 'Shadow spread'), ('shadow_blur', 'ضبابية الظل', 'Shadow blur'))
    return (
        part('about-shadows', w('إنشاء الظلال', 'Creating shadows'), w.official('shadow') + '<dl class="fd-terms">\n' + ''.join(f'<div><dt>{w(arabic, english)}</dt><dd>{e(TEXTS[key][w.lang])}</dd></div>\n' for key, arabic, english in traits) + '</dl>\n')
        + part('shadows', w('الظلال في كود المنصات', 'Shadows in Platforms Code'), w.official('shadows_platform')
               + table(w, w('قيم الظلال', 'Shadow values'), (w('الرمز', 'Token'), w('المحور X', 'X-axis'), w('المحور Y', 'Y-axis'), w('الضبابية', 'Blur'), w('الانتشار', 'Spread'), w('اللون والشفافية', 'Color and opacity'), w('مثال', 'Example')), rows, ' fd-table--shadows')
               + '<div class="fd-tips">' + f'<div class="fd-tip fd-tip--do"><h3 class="fd-sub">{w("افعل", "Do")}</h3><p>{e(TEXTS["tip_do1"][w.lang])}</p></div><div class="fd-tip fd-tip--avoid"><h3 class="fd-sub">{w("تجنب", "Avoid")}</h3><p>{e(TEXTS["tip_avoid1"][w.lang])}</p></div></div>\n')
        + part('blurs', w('ضبابية الخلفية في كود المنصات', 'Backdrop blur in Platforms Code'), f'<ul class="fd-blurs">\n{blurs}</ul>\n' + w.official('backdrop')))


# ── Spacing, radius and grids ────────────────────────────────────────────

def spacing(w):
    def measures(caption, names, full):
        """Bars in proportion to the largest value of the table."""
        rows = [[code(name), ltr(number(px(name)) + 'px'), ltr(rem(px(name))), f'<span class="fd-bar" style="inline-size: {number(px(name) / full * 100)}%"></span>'] for name in names]
        return table(w, caption, (w('الرمز', 'Token'), w('بكسل', 'Pixels'), w('الحجم (أساس 16 بكسل)', 'Size (16px base)'), w('القياس', 'Measure')), rows, ' fd-table--bars')
    numbered = sorted((name for name in TOKENS if re.fullmatch(r'--space-\d+', name)), key=px)
    widths = sorted((name for name in TOKENS if re.fullmatch(r'--width-(?:xxs|xs|sm|md|lg|xl|[2-6]xl)', name)), key=px)
    corners = ''.join(f'<li class="fd-corner"><span class="fd-corner__box" style="border-start-start-radius: var({name})"></span><span>{ltr(TOKENS[name])}</span>{code(name)}</li>\n' for name in ('none', 'xs', 'sm', 'md', 'lg', 'xl', 'full') for name in [f'--radius-{name}'])
    devices = (('desktop', 'سطح المكتب', 'Desktop'), ('tablet', 'الجهاز اللوحي', 'Tablet'), ('mobile', 'الجوال', 'Mobile'))
    grids = ''
    for device, arabic, english in devices:
        columns, gutter, margin = int(TOKENS[f'--grid-{device}-cols']), px(f'--grid-{device}-gutter'), px(f'--grid-{device}-margin')
        width = px(f'--bp-{device}')
        facts = ((w('عرض الشاشة', 'Screen'), f'--bp-{device}'), (w('الأعمدة', 'Columns'), f'--grid-{device}-cols'), (w('الفواصل', 'Gutters'), f'--grid-{device}-gutter'), (w('الهوامش', 'Margins'), f'--grid-{device}-margin'), (w('المحتوى', 'Content'), f'--grid-{device}-container'))
        grids += (f'<h3 class="fd-sub">{w(arabic, english)}</h3><dl class="fd-facts">' + ''.join(f'<div><dt>{name}</dt><dd>{ltr(TOKENS[token])} {code(token)}</dd></div>' for name, token in facts) + '</dl>\n'
                  f'<div class="fd-screen fd-screen--{device}" aria-hidden="true"><div class="fd-grid" style="padding-inline: {number(margin / width * 100)}%; column-gap: {number(gutter / (width - 2 * margin) * 100)}%">' + '<span></span>' * columns + '</div></div>\n')
    return (
        part('spacing', w('المسافات', 'Spacing'), f'<p class="fd-text">{w("اسم الرمز هو قيمته بالبكسل. استخدم هذه الأسماء دائمًا: أسماء", "The name of a token is its value in pixels. Always use these names: the")} {code("--spacing-*")} {w("في المشروع أكبر بدرجة من الأسماء نفسها في فيقما.", "names of this project are one step larger than the same names in Figma.")}</p>\n'
             + measures(w('قيم المسافات', 'Spacing values'), numbered, px(numbered[-1])))
        + part('widths', w('العروض', 'Widths'), measures(w('قيم العروض', 'Width values'), widths, px(widths[-1])))
        + part('containers', w('الحاويات', 'Containers'), measures(w('قيم الحاويات', 'Container values'), ('--container-padding-mobile', '--container-padding-desktop', '--container-max-width', '--paragraph-max-width'), px('--container-max-width')))
        + part('radius', w('الزوايا', 'Radius'), f'<ul class="fd-corners">\n{corners}</ul>\n')
        + part('grids', w('النظام الشبكي', 'Grid system'), w.official('grid_system') + '<dl class="fd-terms">\n' + ''.join(f'<div><dt>{w(arabic, english)}</dt><dd>{e(TEXTS[key][w.lang])}</dd></div>\n' for key, arabic, english in (('columns', 'الأعمدة', 'Columns'), ('gutters', 'الفواصل', 'Gutters'), ('margins', 'الهوامش', 'Margins'))) + '</dl>\n' + grids))


# ── Pages ────────────────────────────────────────────────────────────────

PAGES = (
    ('colors', 'الألوان', 'Colors', 'colors_lead', colours),
    ('typography', 'الخطوط', 'Typography', 'type_lead', typography),
    ('effects', 'الظلال', 'Effect styles', 'shadow_lead', effects),
    ('spacing', 'المسافات والشبكة', 'Spacing and grids', 'layout_lead', spacing),
)


def file_name(name, lang):
    return f'{name}{"" if lang == "ar" else "-en"}.html'


def page(name, title, english, lead, make, lang):
    """Plain document: these pages show the values, so they have no site header, footer or stamp."""
    w = Words(lang)
    other = 'en' if lang == 'ar' else 'ar'
    library = w('أساسات كود المنصات', 'Platforms Code Foundations')
    links = ''.join(f'<li><a class="link link--neutral link--md" href="{file_name(item[0], lang)}"{" aria-current=" + chr(34) + "page" + chr(34) if item[0] == name else ""}>{w(item[1], item[2])}</a></li>' for item in PAGES)
    body = make(w)
    parts = ''.join(f'<li><a class="link link--primary" href="#{ref}">{text}</a></li>' for ref, text in re.findall(r'<section class="fd-part" id="([^"]*)".*?<h2[^>]*>(.*?)</h2>', body, re.S))
    styles = ('token.css', 'styles/base/global.css', 'styles/base/accessibility.css', 'assets/fonts/fonts.css', 'final/components/link/link.css', 'final/components/table/table.css', '../foundations.css')
    document = (
        f'<!doctype html>\n<html lang="{lang}" dir="{"rtl" if lang == "ar" else "ltr"}">\n<head>\n<meta charset="utf-8">\n<meta name="viewport" content="width=device-width, initial-scale=1">\n<title>{library}: {w(title, english)}</title>\n'
        + ''.join(f'<link rel="stylesheet" href="{path}">\n' for path in styles)
        + f'</head>\n<body class="fd-page">\n<a class="skip-link" href="#main">{frame.COPY[lang]["skip"]}</a>\n<header class="fd-top"><p class="fd-top__name">{library}</p>'
        f'<a class="link link--neutral link--md" href="{file_name(name, other)}" lang="{other}" hreflang="{other}">{"English" if lang == "ar" else "عربي"}</a>'
        f'<nav class="fd-top__pages" aria-label="{w("صفحات الأساسات", "Foundations pages")}"><ul>{links}</ul></nav></header>\n'
        f'<main id="main" tabindex="-1">\n<h1 class="fd-title">{w(title, english)}</h1>\n<p class="fd-lead">{e(TEXTS[lead][lang])}</p>\n<nav class="fd-index" aria-label="{w("أقسام هذه الصفحة", "Sections of this page")}"><ul>{parts}</ul></nav>\n{body}</main>\n</body>\n</html>\n')
    for folder in ('token.css', 'styles/', 'assets/fonts/', 'final/'):
        document = document.replace(f'="{folder}', f'="{frame.UP}{folder}')
    return '\n'.join(line.rstrip() for line in document.splitlines()) + '\n'


def main():
    (BASE / 'pages').mkdir(parents=True, exist_ok=True)
    for name, title, english, lead, make in PAGES:
        for lang in ('ar', 'en'):
            (BASE / 'pages' / file_name(name, lang)).write_text(page(name, title, english, lead, make, lang))
    frame.write_gallery(BASE, 'Foundations — المعرض')
    gallery = BASE / 'showcases/index.html'  # a reference, not a page template: the shared gallery adds that word
    gallery.write_text(gallery.read_text().replace('data-showcase-title="Foundations Template"', 'data-showcase-title="Foundations"'))


if __name__ == '__main__':
    main()
