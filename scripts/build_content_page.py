"""Build the Content Page template in final/t-components from the approved components.

Every text comes from the DGA Figma file (see reference.json); corrected typing mistakes
are listed in content-page.contract.md.
Run: python3 scripts/build_content_page.py
"""
try:
    from scripts import template_frame as frame
    from scripts.build_site import render
    from scripts.icons import icon
except ImportError:
    import template_frame as frame
    from build_site import render
    from icons import icon

BASE = frame.TEMPLATES / 'content-page'
e = frame.e
CHECK = icon('checkmark-circle-02', 16, 'width="16" height="16" focusable="false"')
LINK = icon('link-04', 20, 'width="20" height="20" focusable="false"')
AR = {
    'content-page': ('مثال لصفحة المحتوى القياسية', (
        'هنا يمكنك إضافة وصف مختصر لصفحة المحتوى. عادةً ما يتم استخدام بنية صفحة المحتوى هذه لصفحات المحتوى القياسية',
        'يتم استخدام العديد من المكونات في صفحات المحتوى القياسية، بما في ذلك: العنوان 3، والعنوان 4، والقوائم المرتبة وغير المرتبة، ومحتوى النص الأساسي، والارتباطات التشعبية، والوسائط المتعددة الغنية بما في ذلك الصور ومقاطع الفيديو.')),
    'heavy-content-page': ('مثال صفحة المحتوى الثقيل', (
        'هنا يمكنك إضافة وصف موجز لصفحة المحتوى. عادة ما يستخدم هيكل صفحة المحتوى هذا لصفحات المحتوى الثقيلة.',
        'تتطلب صفحات المحتوى الثقيل قائمة جانبية داخل الصفحة للسماح للمستخدمين بالتنقل بسهولة عبر الأقسام. المكونات النموذجية المستخدمة في صفحات المحتوى وحدها مع قائمة التنقل داخل الصفحة هي العنوان 3، والعنوان 4، والقوائم المرتبة وغير المرتبة ومع الأيقونة، ومحتوى النص الأساسي، والوسائط المتعددة الغنية بما في ذلك الصور ومقاطع الفيديو.')),
    'section': 'قسم {}', 'subsection': 'القسم الفرعي {}',
    'sentence': 'وهذا مثال على نمط الفقرة الذي يتبعه نظام التصميم. نفس النمط متسق عبر جميع أقسام النص الأساسي.',
    'sub_sentences': 4,
    'ordered': ('عنصر القائمة مرتبة', 'عنصر قائمة'), 'unordered': ('عنصر القائمة الغير مرتبة', 'عنصر قائمة'),
    'icons': ('مع أيقونة', 'عنصر قائمة'), 'icons_mixed': ('مع أيقونة', 'عنصر قائمة'), 'icons_heavy': ('مع أيقونة', 'عنصر قائمة'),
    'links': ('يتم استخدام الروابط عندما تكون هناك حاجة لاستخدام آلية ربط لتوجيه المستخدم إلى صفحة أخرى داخل البوابة أو إلى بوابة خارجية. هناك نوعان من الروابط التي يمكن استخدامها',
              'روابط داخل هيئة نصية',
              'تمامًا كما هو الحال في هذا المثال، حيث تم وضع خط تحتها بلون أخضر غامق والروابط المستقلة التي يمكن استخدامها بشكل منفصل. يتم وضع خط تحت الروابط المستقلة وتحتوي على رمز:'),
    'link': 'مثال رابط', 'media': 'مكان الصورة أو الفيديو',
    'toc': ('في هذه الصفحة', '[اسم الصفحة]', 'فهرس محتويات الصفحة'),
}
AR['forms'] = ' '.join([AR['sentence']] * 16)
EN = {
    'content-page': ('Standard Content Page Example', (
        'Here you can add a brief description of the content page. Usually this content page structure is used for standard content pages',
        'Several components are used in standard content pages include: heading 3, heading 4, ordered and unordered lists, body text content, hyperlinks, and rich multimedia including images and videos')),
    'heavy-content-page': ('Heavy Content Page Example', (
        'Here you can add a brief description of the content page. Usually this content page structure is used for heavy content pages.',
        'Heavy content pages require a side in-page menu to allow users to easily navigate through the sections. The typical components used in content pages alone with the in-page navigation menu are heading 3, heading 4, ordered and unordered lists, body text content, and rich multimedia including images and videos')),
    'section': 'Section {}', 'subsection': 'Sub Section {}',
    'sentence': 'This is an example of the paragraph style followed by the design system. The same style is consistent across all body text sections.',
    'sub_sentences': 2,
    'ordered': ('Ordered list item', 'List item'), 'unordered': ('Unordered list item', 'List item'),
    'icons': ('With icon', 'List item'), 'icons_mixed': ('List item', 'List item'), 'icons_heavy': ('With icon list item', 'List item'),
    'forms': '. '.join(['When using forms, the standard form fields used are text fields which are typically used for short text input. Statuses of the form field are default, active, focused, error, hint, and disabled'] * 3),
    'links': ('Links are used when there is a need to use a linking mechanism for directing the user to another page within the portal or to an external portal. There are two types of links that can be used',
              'Links within a text body',
              'just like this example are underlined with a bold green color and Standalone links which can be used separately. Standalone links are underlined and contain an icon:'),
    'link': 'Link example', 'media': 'Place of the image or video',
    'toc': ('On this page', 'Page Title', 'Contents of the page'),
}


# ── Blocks ────────────────────────────────────────────────────────────────────

def paragraph(text):
    return f'<p>{e(text)}</p>'


def item_list(kind, names, levels):
    """List component. names: the text of each level. levels: the level of each item, as '1222'."""
    tag = 'ol' if kind == 'ordered' else 'ul'
    mark = f'<span class="list__icon" aria-hidden="true">{CHECK}</span>' if kind == 'with-icon' else ''
    items = ''.join(f'<li class="list__item list__item--level-{("one", "two")[int(level) - 1]}">{mark}<span class="list__text">{e(names[int(level) - 1])}</span></li>' for level in levels)
    return f'<{tag} class="list list--{kind} list--neutral" role="list">{items}</{tag}>'


def inline_link(label):
    return f'<a class="link link--primary link--md link--inline" href="#main">{e(label)}</a>'


def standalone_link(label):
    return f'<a class="link link--primary link--md link--inline" href="#main">{e(label)}<span class="t-icon t-icon--sm" aria-hidden="true">{LINK}</span></a>'


def media(label):
    """Empty box of the sample. Put an <img> or a <video> inside it and remove role and aria-label."""
    return f'<div class="cp-media" role="img" aria-label="{e(label)}"></div>'


# ── Sections ──────────────────────────────────────────────────────────────────

def standard_sections(copy):
    """(blocks, subsections) of each section; a subsection is a list of blocks."""
    text = lambda count: paragraph(' '.join([copy['sentence']] * count))
    before, label, after = copy['links']
    return (
        ([text(3), item_list('ordered', copy['ordered'], '1222'), item_list('unordered', copy['unordered'], '1222'), item_list('with-icon', copy['icons'], '1222')], ()),
        ([text(2), item_list('ordered', copy['ordered'], '1211'), item_list('unordered', copy['unordered'], '1211'), item_list('with-icon', copy['icons_mixed'], '1212')], ()),
        ([paragraph(copy['forms'])], ([text(copy['sub_sentences']), media(copy['media'])], [text(6)])),
        ([f'<p>{e(before)} {inline_link(label)} {e(after)}</p>', standalone_link(copy['link'])], ()),
    )


def heavy_sections(copy):
    text = lambda count: paragraph(' '.join([copy['sentence']] * count))
    return (
        ([text(3)], ()),
        ([text(1)] * 4 + [item_list('ordered', copy['ordered'], '1222'), item_list('unordered', copy['unordered'], '1222'), text(1), item_list('with-icon', copy['icons_heavy'], '1222')], ()),
        ([text(2)] * 3, ()),
        ([text(1)] * 3, ([text(2)] * 3 + [media(copy['media'])], [text(2)] * 2, [text(2)] * 3)),
        ([paragraph(copy['links'][0] + ':')] * 3 + [standalone_link(copy['link'])], ()),
        ([text(2)] * 3 + [text(4), text(8)], ()),
    )


def article(sections, copy, tight=()):
    """tight: numbers of the sections whose blocks stand 8px apart."""
    def part(level, identifier, title, blocks, modifier=''):
        return f'<h{level} id="{identifier}" tabindex="-1">{e(title)}</h{level}><div class="cp-flow{modifier}">{"".join(blocks)}</div>'
    markup = ''
    for number, (blocks, subsections) in enumerate(sections, 1):
        inner = ''.join(f'<section class="cp-subsection">{part(3, f"section-{number}-{i}", copy["subsection"].format(i), sub)}</section>' for i, sub in enumerate(subsections, 1))
        markup += f'<section class="cp-section">{part(2, f"section-{number}", copy["section"].format(number), blocks, " cp-flow--tight" if number in tight else "")}{inner}</section>'
    return f'<div class="cp-sections">{markup}</div>'


def contents(sections, copy):
    """Table of Contents component: every section and subsection of the page."""
    entry = lambda identifier, label, nested='', current='': render('final/components/table-of-contents/item.html', {'id': identifier, 'label': label, 'nested_class': nested, 'current': current}, ('current',))
    items = ''
    for number, (_, subsections) in enumerate(sections, 1):
        items += entry(f'section-{number}', copy['section'].format(number), current=' aria-current="location"' if number == 1 else '')
        items += ''.join(entry(f'section-{number}-{i}', copy['subsection'].format(i), ' table-of-contents__list-item--nested') for i in range(1, len(subsections) + 1))
    eyebrow, title, label = copy['toc']
    markup = render('final/components/table-of-contents/template.html', {'page_title': title, 'items': items}, ('items',))
    return markup.replace(AR['toc'][2], label).replace(AR['toc'][0], eyebrow)


# ── Pages ─────────────────────────────────────────────────────────────────────

def write(name, lang, copy, content, **needs):
    suffix, other = ('', '-en') if lang == 'ar' else ('-en', '')
    title, texts = copy[name]
    body = (frame.hero(title, ((frame.SITE[lang]['home'], '#main'),), texts, lang, 'cp')
            + f'<div class="t-container cp-body"><hr class="divider">{content}</div>')
    frame.write_site_page(BASE, name + suffix, title, body, lang, f'{name}{other}.html', updated_end=lang == 'en', styles=('../content-page.css',), body_class='cp',
                          components=('divider', 'list', *needs.pop('components', ())), **needs)


def main():
    frame.write_runtime()
    for lang, copy in (('ar', AR), ('en', EN)):
        write('content-page', lang, copy, article(standard_sections(copy), copy))
        sections = heavy_sections(copy)
        write('heavy-content-page', lang, copy, f'<div class="cp-layout">{contents(sections, copy)}{article(sections, copy, tight=(5,))}</div>',
              components=('table-of-contents',), scripts=('final/components/table-of-contents/table-of-contents.js',))
    frame.write_gallery(BASE, 'قالب صفحة المحتوى')


if __name__ == '__main__':
    main()
