"""Build the Site Map template in final/t-components from the approved components.

Every text comes from the DGA Figma file (see reference.json); the differences are
listed in site-map.contract.md.
Run: python3 scripts/build_site_map.py
"""
try:
    from scripts import template_frame as frame
    from scripts.icons import icon
except ImportError:
    import template_frame as frame
    from icons import icon

BASE = frame.TEMPLATES / 'site-map'
NAME = 'site-map'
e = frame.e
# Each group is a main page and the pages under it, from top to bottom; each digit is the level of one link.
GROUPS = ('12222343222', '123422232222', '12223', '12222', '12234222', '1222', '1222', '12222')
# Title of the page, then the sample name of each level.
COPY = {
    'ar': ('خريطة الموقع', 'رابط الصفحة', 'الرابط الفرعي للصفحة', 'الرابط الفرعي الثاني للصفحة', 'الرابط الفرعي الثالث للصفحة'),
    'en': ('Sitemap', 'Page Link', 'Sub Page Link', 'Sub-sub Page Link', 'Sub-sub-sub Page Link'),
}
EXTERNAL = {'ar': 'موقع خارجي', 'en': 'external site'}


def nest(links):
    """((level, label, href), …) from top to bottom, as a tree: [(label, href, [children]), …]."""
    root = []
    branch = [root]  # branch[n] holds the links of level n + 1
    for level, label, href in links:
        if not 1 <= level <= len(branch):
            raise ValueError(f'"{label}" is on level {level} without a page on level {level - 1} above it')
        children = []
        branch[level - 1].append((label, href, children))
        branch[level:] = [children]
    return root


def tree(pages, lang, main=True):
    """Nested lists of Link components: medium for the main pages, small for the pages under them.
    A full address (https://…) leads out of the platform, so its link gets the icon the Figma guide asks for."""
    size = ' link--md' if main else ''
    mark = icon('link-square-02', 20, f'class="site-map-external" width="16" height="16" role="img" aria-label="{EXTERNAL[lang]}" focusable="false"')
    items = ''.join(f'<li><a class="link link--primary{size}" href="{e(href)}">{e(label)}{mark if href.startswith("http") else ""}</a>{tree(children, lang, False) if children else ""}</li>\n' for label, href, children in pages)
    return f'<ul{" class=" + chr(34) + "site-map-tree" + chr(34) if main else ""} role="list">\n{items}</ul>'


def main():
    frame.write_runtime()
    for lang, suffix, other in (('ar', '', '-en'), ('en', '-en', '')):
        title, *names = COPY[lang]
        links = [(int(level), names[int(level) - 1], '#main') for group in GROUPS for level in group]
        body = frame.hero(title, ((frame.SITE[lang]['home'], '#main'),), lang=lang, name=NAME) + f'\n<div class="t-container site-map-body">{tree(nest(links), lang)}</div>'
        frame.write_site_page(BASE, NAME + suffix, title, body, lang, f'{NAME}{other}.html', updated_end=True, styles=('../site-map.css',), body_class=NAME)
    frame.write_gallery(BASE, 'قالب خريطة الموقع')


if __name__ == '__main__':
    main()
