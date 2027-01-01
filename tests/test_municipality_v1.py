import importlib.util
import json
import re
import subprocess
import sys
import tempfile
import unittest
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location('municipality_builder', ROOT / 'scripts' / 'build_site.py')
BUILDER = importlib.util.module_from_spec(SPEC)
sys.path.insert(0, str(ROOT / 'scripts'))
SPEC.loader.exec_module(BUILDER)

REQUIRED_ROUTES = {
    'index.html', 'about.html', 'mayor.html', 'organization.html', 'municipalities.html', 'municipality-ufuq.html',
    'services.html', 'service-commercial-license.html', 'report.html', 'notices.html', 'notice-n01.html',
    'projects.html', 'project-pr01.html', 'news.html', 'news-nw01.html', 'participation.html', 'consultations.html',
    'consultation-c03.html', 'you-said-we-did.html', 'transparency.html', 'open-data.html', 'regulations.html',
    'resource-setback-rules.html', 'contact.html', 'faq.html', 'search.html',
}


class Outline(HTMLParser):
    def __init__(self):
        super().__init__()
        self.h1 = 0
        self.links = []
        self.ids = set()

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        self.h1 += tag == 'h1'
        if attrs.get('id'):
            self.ids.add(attrs['id'])
        for key in ('href', 'src'):
            if attrs.get(key):
                self.links.append(attrs[key])


class MunicipalityV1Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        cls.out = Path(cls.tmp.name)
        cls.pages = BUILDER.build_product('municipality', cls.out)
        cls.html = {name: (cls.out / name).read_text() for name in cls.pages}

    @classmethod
    def tearDownClass(cls):
        cls.tmp.cleanup()

    def test_every_required_page_type_is_built(self):
        self.assertTrue(REQUIRED_ROUTES.issubset(self.pages), REQUIRED_ROUTES - set(self.pages))
        self.assertGreaterEqual(len(self.pages), 60)

    def test_pages_that_can_show_an_inline_alert_load_its_stylesheet(self):
        stylesheet = 'final/s-components/inline-alert/inline-alert.css'
        templates = ROOT / 'archive/products' / 'municipality' / 'templates'
        registered = BUILDER.STYLE_SECTIONS[stylesheet]
        for renderer_id, spec in BUILDER.PRODUCT_RENDERER_REGISTRY['municipality'].items():
            if 'module' in spec and 'inline_alert(' in (templates / spec['module']).read_text():
                self.assertIn(renderer_id, registered)
        shown = [name for name, page in self.html.items() if 'class="inline-alert ' in page]
        self.assertTrue(shown)
        for name in shown:
            self.assertIn(f'href="{stylesheet}"', self.html[name], name)

    def test_mayor_portrait_loads_the_avatar_stylesheet(self):
        self.assertIn('class="avatar ', self.html['mayor.html'])
        self.assertIn('href="final/components/avatar/avatar.css"', self.html['mayor.html'])

    def test_single_h1_and_closed_link_graph(self):
        outlines = {}
        for name, markup in self.html.items():
            outline = Outline()
            outline.feed(markup)
            outlines[name] = outline
            self.assertEqual(outline.h1, 1, name)
        for name, outline in outlines.items():
            for link in outline.links:
                if link.startswith(('http', 'mailto:', 'tel:', '#')):
                    continue
                path, _, fragment = link.partition('#')
                path = path.split('?')[0]
                self.assertTrue((self.out / path).exists(), f'{name} -> {link}')
                if fragment and path.endswith('.html'):
                    self.assertIn(fragment, outlines[path].ids, f'{name} -> {link}')

    def test_shell_is_the_shared_government_shell(self):
        for markup in self.html.values():
            self.assertIn('class="digital-stamp"', markup)
            self.assertIn('nav-header', markup)
            self.assertIn('class="skip-link', markup)

    def test_date_derived_statuses_are_rendered(self):
        listing = self.html['notices.html']
        for label in ('مفتوح', 'يغلق قريبًا', 'مغلق'):
            self.assertIn(label, listing)
        self.assertIn('انتهت فترة التقديم', self.html['notice-n03.html'])
        self.assertIn('ماذا سمعنا وماذا فعلنا', self.html['consultation-c03.html'])
        self.assertIn('انتهت فترة المشاركة', self.html['consultation-c02.html'])
        self.assertIn('aria-current="step"', self.html['project-pr01.html'])
        self.assertNotIn('aria-current="step"', self.html['project-pr03.html'])  # completed: all phases done

    def test_hijri_and_gregorian_dates_are_paired(self):
        self.assertIn('<time datetime="2026-10-22">', self.html['notice-n01.html'])
        self.assertRegex(self.html['notice-n01.html'], r'1448 هـ — 22 أكتوبر 2026م')

    def test_municipality_hub_aggregates_related_records(self):
        hub = self.html['municipality-ufuq.html']
        for route in ('project-pr01.html', 'notice-n01.html', 'consultation-c01.html', 'news-nw01.html'):
            self.assertIn(route, hub)
        self.assertNotIn('notice-n03.html', self.html['municipality-sahil.html'])  # closed notices are not promoted

    def test_external_handoffs_are_inactive_and_labelled(self):
        service = self.html['service-commercial-license.html']
        self.assertIn('ابدأ الخدمة على منصة بلدي', service)
        self.assertIn('قنوات تقديم الخدمة', service)
        report = self.html['report.html']
        main = report[report.index('municipality-collection'):report.index('<div class="inline-alert') + 1] + report[report.index('municipality-issue-grid'):report.index('report-track')]
        self.assertIn('منصة خارجية', main)
        self.assertNotRegex(main, r'<a [^>]*href="https?://')

    def test_notices_reuse_accordion_component(self):
        listing = self.html['notices.html']
        self.assertEqual(listing.count('class="accordion"'), 5)
        self.assertIn('sections/faq/faq.runtime.js', listing)
        self.assertNotIn('<details', listing[listing.index('<main'):listing.index('</main>')])

    def test_service_task_facet(self):
        catalogue = self.html['services.html']
        self.assertIn('data-task-filter="pay"', catalogue)
        self.assertIn('data-task="inquire"', catalogue)

    def test_search_index_covers_product_families(self):
        types = set(re.findall(r'data-type="([a-z-]+)"', self.html['search.html']))
        self.assertTrue({'services', 'notices', 'projects', 'news', 'consultations', 'resources', 'data', 'municipalities'}.issubset(types), types)

    def test_transparency_uses_table_component_and_accessible_csv(self):
        page = self.html['transparency.html']
        self.assertIn('class="table-wrapper"', page)
        self.assertIn('<caption', page)
        self.assertIn('final/components/table/table.css', page)
        csv = self.out / 'assets/products/municipality/downloads/indicators.csv'
        self.assertTrue(csv.is_file())
        indicators = json.loads((ROOT / 'archive/products/municipality/content/demo/transparency.json').read_text())['indicators']
        self.assertEqual(len(csv.read_text().strip().splitlines()) - 1, len(indicators))

    def test_city_profile_reuses_the_same_renderer(self):
        self.assertIn('noindex', self.html['city-home.html'])
        regional, city = self.html['index.html'], self.html['city-home.html']
        self.assertLess(regional.index('id="home-municipalities"'), regional.index('id="home-projects"'))
        self.assertNotIn('id="home-municipalities"', city)
        self.assertIn('id="home-planning"', city)

    def test_product_is_isolated_from_other_products(self):
        for markup in self.html.values():
            self.assertNotIn('products/authority', markup)
            self.assertNotIn('products/ministry', markup)
            self.assertNotIn('هيئة نماء', markup)

    def test_locked_contract_passes(self):
        result = subprocess.run([sys.executable, 'scripts/check_locked_contract.py', 'municipality'], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(result.returncode, 0, result.stdout)


class LockedContractCheckerTests(unittest.TestCase):
    def test_checker_flags_locked_selectors_and_raw_values(self):
        spec = importlib.util.spec_from_file_location('locked', ROOT / 'scripts' / 'check_locked_contract.py')
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        with tempfile.TemporaryDirectory() as directory:
            css = Path(directory) / 'bad.css'
            css.write_text('.product .card__title{margin:0}.product-box{color:#fff;padding:12px}.ok{--card-width:100%}@media (max-width: 767px){.x{gap:var(--space-8)}}')
            problems = module.check_css(css)
        self.assertEqual(len(problems), 3, problems)
        with tempfile.TemporaryDirectory() as directory:
            product = Path(directory)
            (product / 'renderer.py').write_text("html = '<details><summary>x</summary></details><table></table>'")
            self.assertEqual(len(module.check_markup(product)), 2)


class SharedExtensionTests(unittest.TestCase):
    def test_optional_service_fields_are_validated(self):
        base = {'task': 'fly'}
        with self.assertRaises(ValueError):
            BUILDER._validate_optional_service_fields(base)
        with self.assertRaises(ValueError):
            BUILDER._validate_optional_service_fields({'channel_cards': [{'type': 'fax', 'title': 'x', 'description': 'y'}]})
        BUILDER._validate_optional_service_fields({'task': 'pay', 'handoff_platform': 'منصة', 'proactive': True})

    def test_resource_listing_defaults_keep_existing_kinds(self):
        from scripts.resource_markup import DEFAULT_LISTING_KINDS, KINDS
        self.assertEqual(DEFAULT_LISTING_KINDS, ('guide', 'report', 'template', 'dataset'))
        self.assertIn('regulation', KINDS)
        self.assertIn('circular', KINDS)


if __name__ == '__main__':
    unittest.main()


def _load_module(name, relative):
    spec = importlib.util.spec_from_file_location(name, ROOT / relative)
    module = importlib.util.module_from_spec(spec)
    sys.path.insert(0, str((ROOT / relative).parent))
    spec.loader.exec_module(module)
    return module


class ProductionModeTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.mc = _load_module('municipality_common_test', 'archive/products/municipality/templates/municipality_common.py')
        cls.adapter = _load_module('municipality_adapter_test', 'archive/products/municipality/templates/adapter.py')
        cls.validator = cls.adapter.validator

    def test_handoff_is_disabled_without_url_and_live_with_url(self):
        demo = self.mc.handoff_button('قدّم', 'منصة فرص', None, {'mode': 'demo'})
        self.assertIn('aria-disabled="true"', demo)
        self.assertIn('غير نشط', demo)
        production = self.mc.handoff_button('قدّم', 'منصة فرص', None, {'mode': 'production'})
        self.assertNotIn('غير نشط', production)
        live = self.mc.handoff_button('قدّم', 'منصة فرص', 'https://furas.example/', {'mode': 'production'})
        self.assertIn('href="https://furas.example/"', live)
        self.assertIn('منصة خارجية', live)
        self.assertNotIn('aria-disabled', live)

    def test_attachments_with_url_download_and_demo_notes_follow_mode(self):
        rows = [{'title': 'كراسة', 'format': 'PDF', 'size': '1 MB', 'url': 'assets/products/municipality/downloads/x.pdf'}, {'title': 'مخطط', 'format': 'PDF', 'size': '2 MB'}]
        demo = self.mc.attachments(rows, {'mode': 'demo'})
        self.assertIn('download', demo)
        self.assertIn('غير متاح للتنزيل', demo)
        self.assertNotIn('غير متاح للتنزيل', self.mc.attachments(rows, {'mode': 'production'}))

    def test_configured_platform_activates_service_start_links(self):
        services = [{'id': 'a', 'handoff_platform': 'منصة بلدي'}, {'id': 'b', 'handoff_platform': 'منصة فرص'}]
        self.adapter._platform_links({'platforms': {'balady': {'label': 'منصة بلدي', 'url': 'https://balady.example/'}, 'furas': {'label': 'منصة فرص', 'url': None}}}, services)
        self.assertEqual(services[0]['start_url'], 'https://balady.example/')
        self.assertNotIn('start_url', services[1])

    def _settings_variant(self, change):
        import shutil
        directory = tempfile.TemporaryDirectory()
        target = Path(directory.name)
        shutil.copytree(ROOT / 'archive/products/municipality/content/demo', target, dirs_exist_ok=True)
        settings = json.loads((target / 'settings.json').read_text())
        change(settings)
        (target / 'settings.json').write_text(json.dumps(settings, ensure_ascii=False))
        return directory, target

    def test_build_reference_date_uses_today(self):
        from datetime import date
        directory, target = self._settings_variant(lambda s: s.update(reference_date='build', mode='production'))
        with directory:
            data = self.validator.load_collections(target)
        self.assertEqual(data['reference_date'], date.today())

    def test_invalid_mode_platform_url_and_unknown_handoff_fail(self):
        cases = (
            (lambda s: s.update(mode='live'), 'mode'),
            (lambda s: s['platforms']['balady'].update(url='http://insecure.example'), 'HTTPS'),
            (lambda s: s['platforms']['furas'].update(label='منصة أخرى'), 'Hand-off platforms'),
        )
        for change, message in cases:
            directory, target = self._settings_variant(change)
            with directory, self.assertRaisesRegex(ValueError, message):
                self.validator.load_collections(target)

    def test_demo_build_marks_demo_content_and_uses_illustrations(self):
        out = Path(tempfile.mkdtemp())
        try:
            BUILDER.build_product('municipality', out)
            notice = (out / 'notice-n01.html').read_text()
            self.assertIn('غير نشط في هذه المعاينة', notice)
            self.assertIn('assets/products/municipality/illustrations/', (out / 'projects.html').read_text())
            self.assertTrue((out / 'assets/products/municipality/illustrations/hero.svg').is_file())
            self.assertIn('assets/products/municipality/illustrations/drainage.svg', (out / 'news-nw01.html').read_text())
        finally:
            import shutil
            shutil.rmtree(out)
