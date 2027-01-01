import re
import unittest
from pathlib import Path
from scripts.icons import ICONS, icon

FINAL = ICONS.parent
paths = lambda svg: re.findall(r'\sd="([^"]+)"', svg)


class IconsTest(unittest.TestCase):
    def test_inline_icons_are_the_figma_exports(self):
        used = set()
        for page in [*FINAL.rglob('*.html'), *FINAL.rglob('*.md')]:
            for tag, body in re.findall(r'<svg([^>]*data-icon="[^>]*)>(.*?)</svg>', page.read_text(), re.S):
                name = re.search(r'data-icon="([^"]+)"', tag).group(1)
                size = re.search(r'viewBox="0 0 (\d+) ', tag).group(1)
                used.add(f'{name}-{size}')
                self.assertEqual(paths(body), paths((ICONS / f'{name}-{size}.svg').read_text()), (page, name))
        self.assertEqual(used, {path.stem for path in ICONS.glob('*.svg')}, 'final/icons holds only the icons in use')

    def test_every_template_icon_has_its_figma_name(self):
        sections = re.split(r'^### ', (FINAL.parent / 'docs/icons.md').read_text(encoding='utf-8'), flags=re.M)[1:]
        named = {re.search(r'\(`([^`]+)`\)', part).group(1): set(re.findall(r'`([^`]+)`', part.split('\n## ')[0])) for part in sections}
        for folder in sorted((FINAL / 't-components').glob('*/assets')):
            files = {path.stem for path in folder.glob('*.svg')}
            self.assertEqual(files - named[folder.parent.name], set(), folder)

    def test_icon_takes_the_colour_of_its_place(self):
        svg = icon('arrow-right-02', 24, 'aria-hidden="true"')
        self.assertIn('data-icon="arrow-right-02" data-icon-type="stroke-rounded" viewBox="0 0 24 24"', svg)
        for path in ICONS.glob('*.svg'):
            allowed = {'none', 'currentColor', 'white'} if path.stem.endswith('-container-20') else {'none', 'currentColor'}
            self.assertLessEqual(set(re.findall(r'(?:fill|stroke)="([^"]+)"', path.read_text())), allowed, path.name)


if __name__ == '__main__':
    unittest.main()
