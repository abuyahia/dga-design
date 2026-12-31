import unittest
from pathlib import Path

from scripts.build_site import render
from scripts.table_markup import render_table

ROOT = Path(__file__).resolve().parents[1]


TABLE = {
    'id': 'voice',
    'caption': 'البلاغات حسب القناة',
    'columns': ['القناة', 'الربع الأول'],
    'rows': [['بلاغات 940', '14,210'], ['<script>', '1']],
    'row_headers': True,
}


class TableComponentTests(unittest.TestCase):
    def test_semantics(self):
        out = render_table(TABLE, render)
        self.assertIn('<caption id="voice-caption"', out)
        self.assertIn('aria-labelledby="voice-caption"', out)
        self.assertEqual(out.count('scope="col"'), 2)
        self.assertEqual(out.count('scope="row"'), 2)
        self.assertIn('<bdi>14,210</bdi>', out)

    def test_escapes_cell_text(self):
        out = render_table(TABLE, render)
        self.assertNotIn('<script>', out)
        self.assertIn('&lt;script&gt;', out)

    def test_rejects_ragged_rows(self):
        with self.assertRaises(ValueError):
            render_table({**TABLE, 'rows': [['one']]}, render)

    def test_css_uses_only_logical_properties(self):
        css = (ROOT / 'final/components/table/table.css').read_text()
        for physical in ('margin-left', 'margin-right', 'padding-left', 'padding-right', 'border-left', 'border-right', 'text-align: left', 'text-align: right'):
            self.assertNotIn(physical, css)


if __name__ == '__main__':
    unittest.main()
