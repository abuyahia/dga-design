import copy
import importlib.util
import json
import shutil
import tempfile
import unittest
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CONTENT = ROOT / 'archive/products' / 'municipality' / 'content' / 'demo'
SPEC = importlib.util.spec_from_file_location('municipality_validator', ROOT / 'archive/products' / 'municipality' / 'templates' / 'validator.py')
validator = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(validator)


class MunicipalityDataTests(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        shutil.copytree(CONTENT, self.tmp, dirs_exist_ok=True)

    def tearDown(self):
        shutil.rmtree(self.tmp)

    def _edit(self, name, change):
        path = self.tmp / name
        payload = json.loads(path.read_text())
        change(payload)
        path.write_text(json.dumps(payload, ensure_ascii=False))

    def test_demo_collections_validate(self):
        data = validator.load_collections(CONTENT)
        self.assertEqual(data['reference_date'], date(2026, 10, 1))
        self.assertEqual(len(data['municipalities']['municipalities']), 6)

    def test_notice_statuses_cover_every_state(self):
        notices = validator.load_collections(CONTENT)['notices']['notices']
        statuses = {item['id']: item['status'] for item in notices}
        self.assertEqual(statuses['n01'], 'open')
        self.assertEqual(statuses['n02'], 'closing-soon')
        self.assertEqual(statuses['n03'], 'closed')
        self.assertEqual(statuses['n06'], 'open')

    def test_consultation_statuses_cover_every_state(self):
        items = validator.load_collections(CONTENT)['consultations']['consultations']
        self.assertEqual([x['status'] for x in items], ['open', 'analysing', 'outcome'])

    def test_unknown_municipality_fails(self):
        self._edit('notices.json', lambda p: p['notices'][0].__setitem__('municipality_ids', ['m-missing']))
        with self.assertRaisesRegex(ValueError, 'unknown municipalities'):
            validator.load_collections(self.tmp)

    def test_unknown_project_fails_when_projects_are_known(self):
        with self.assertRaisesRegex(ValueError, 'unknown project'):
            validator.load_collections(CONTENT, known={'projects': {'pr01'}})

    def test_incomplete_outcome_fails(self):
        self._edit('consultations.json', lambda p: p['consultations'][2]['outcome'].pop('did'))
        with self.assertRaisesRegex(ValueError, 'outcome is incomplete'):
            validator.load_collections(self.tmp)

    def test_hijri_map_covers_every_demo_date(self):
        hijri = json.loads((CONTENT / 'hijri.json').read_text())['dates']
        for name in ('notices.json', 'consultations.json', 'settings.json'):
            text = (CONTENT / name).read_text()
            import re
            for iso in re.findall(r'"(\d{4}-\d{2}-\d{2})"', text):
                self.assertIn(iso, hijri, f'{iso} from {name} is missing in hijri.json')
        self.assertEqual(hijri['2026-10-01'], '20 ربيع الآخر 1448 هـ')


if __name__ == '__main__':
    unittest.main()
