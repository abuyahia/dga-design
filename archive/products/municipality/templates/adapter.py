"""Load Municipality collections, resolve relations and register list/detail pages."""
import importlib.util
import json
import re
import shutil
import subprocess
from pathlib import Path

try:
    from scripts.editorial_markup import validate_editorial_records, route as news_route
    from scripts.resource_markup import validate_resource_records, route as resource_route
except ImportError:
    from editorial_markup import validate_editorial_records, route as news_route
    from resource_markup import validate_resource_records, route as resource_route

_spec = importlib.util.spec_from_file_location('municipality_validator', Path(__file__).with_name('validator.py'))
validator = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(validator)

REGULATION_KINDS = ('guide', 'regulation', 'circular')


def municipality_route(item_id):
    return 'municipality-' + item_id.removeprefix('m-') + '.html'


def notice_route(item_id):
    return 'notice-' + item_id + '.html'


def project_route(item_id):
    return 'project-' + item_id + '.html'


def consultation_route(item_id):
    return 'consultation-' + item_id + '.html'


def _page(data, path):
    page = next((x for x in data['pages'] if x['path'] == path), None)
    if page is None:
        raise ValueError(f'Municipality page must be registered: {path}')
    return page


def _json(root, name, key):
    payload = json.loads((root / name).read_text())
    if set(payload) != {'schema_version', key} or payload['schema_version'] != 1:
        raise ValueError(f'{name} schema is invalid')
    return payload[key]


ISO_DATE = re.compile(r'"(\d{4}-\d{2}-\d{2})"')
HIJRI_SCRIPT = Path(__file__).resolve().parents[4] / '.claude/skills/category-template-builder/scripts/build_hijri_map.mjs'


def _hijri(root, extra_dates=()):
    """Load hijri.json; regenerate it with Node when demo content gained new dates."""
    path = root / 'hijri.json'
    needed = set(extra_dates)
    for file in root.glob('*.json'):
        if file.name != 'hijri.json':
            needed.update(ISO_DATE.findall(file.read_text()))
    dates = json.loads(path.read_text())['dates'] if path.is_file() else {}
    missing = needed - set(dates)
    if missing and shutil.which('node') and HIJRI_SCRIPT.is_file():
        subprocess.run(['node', str(HIJRI_SCRIPT), str(root), *sorted(extra_dates)], check=True, capture_output=True)
        dates = json.loads(path.read_text())['dates']
        missing = needed - set(dates)
    if missing:
        raise ValueError('hijri.json is missing dates ' + ', '.join(sorted(missing)[:5]) + '; run build_hijri_map.mjs')
    return dates


def _platform_links(settings, services):
    """Production hand-offs: services whose platform has a configured URL get a real start link."""
    by_label = {p['label']: p for p in settings.get('platforms', {}).values()}
    for service in services:
        platform = by_label.get(service.get('handoff_platform'))
        if platform and platform.get('url'):
            service['start_url'] = platform['url']


def _detail(data, path, title, description, updated, sections, **extra):
    data['pages'].append({'path': path, 'title': title, 'description': description, 'updated': updated,
                          'canonical': path, 'sections': sections, **extra})


def apply(data, content_root):
    root = Path(content_root).resolve()
    news = _json(root, 'news.json', 'news')
    validate_editorial_records(news)
    resources = _json(root, 'resources.json', 'resources')
    validate_resource_records(resources)
    collections = validator.load_collections(root, known={'services': {s['id'] for s in data['services']}, 'news': {x['id'] for x in news}})
    settings = collections['settings']
    hijri = _hijri(root, (settings['reference_iso'],))
    _platform_links(settings, data['services'])
    municipalities = collections['municipalities']['municipalities']
    names = {x['id']: x['name'] for x in municipalities}
    notices = collections['notices']
    consultations = collections['consultations']
    projects = collections['projects']['projects']
    news_links = collections['news_links']
    services = {s['id']: s for s in data['services']}
    shared = {'hijri': hijri, 'names': names, 'reference_date': settings['reference_iso'],
              'mode': settings['mode'], 'platforms': settings.get('platforms', {})}

    # Municipalities: directory + one hub page per municipality, aggregated by municipality_ids.
    _page(data, 'municipalities.html').update(shared, view='directory', records=municipalities,
                                              facts_source=collections['municipalities']['facts_source'])
    for item in municipalities:
        related = lambda records: [x for x in records if item['id'] in x['municipality_ids']]
        _detail(data, municipality_route(item['id']), item['name'], item['summary'], settings['reference_iso'],
                ['municipality-hub', 'feedback'], **shared, view='detail', record=item,
                facts_source=collections['municipalities']['facts_source'],
                projects=related(projects), notices=[x for x in related(notices['notices']) if x['status'] != 'closed'],
                consultations=[x for x in related(consultations['consultations']) if x['status'] == 'open'],
                news=[x for x in news if item['id'] in news_links.get(x['id'], [])],
                services=[services[x] for x in item.get('services_available', [])],
                nav_current='municipalities.html', breadcrumb_parent={'label': 'البلديات التابعة', 'href': 'municipalities.html'})

    # Notices.
    _page(data, 'notices.html').update(shared, view='listing', records=notices['notices'], how_to=notices['how_to_participate'])
    for item in notices['notices']:
        _detail(data, notice_route(item['id']), item['title'], item['summary'], item['published'],
                ['notices', 'feedback'], **shared, view='detail', record=item,
                how_to=notices['how_to_participate'].get(item['type']),
                related=[x for x in notices['notices'] if x['type'] == item['type'] and x['id'] != item['id']],
                service=services.get(item.get('service_id')),
                nav_current='notices.html', breadcrumb_parent={'label': 'الإعلانات والفرص', 'href': 'notices.html'})

    # Projects.
    consultation_map = {x['id']: x for x in consultations['consultations']}
    project_map = {x['id']: x for x in projects}
    _page(data, 'projects.html').update(shared, view='listing', records=projects)
    for item in projects:
        _detail(data, project_route(item['id']), item['title'], item['summary'], item['updated'],
                ['projects', 'feedback'], **shared, view='detail', record=item,
                consultation=consultation_map.get(item.get('consultation_id')),
                related=[project_map[x] for x in item.get('related_ids', [])],
                nav_current='projects.html', breadcrumb_parent={'label': 'المشاريع', 'href': 'projects.html'})

    # Consultations and the generated "you said, we did" page.
    records = sorted(consultations['consultations'], key=lambda x: ('open', 'analysing', 'outcome').index(x['status']))
    _page(data, 'consultations.html').update(shared, view='listing', records=records, handoff=consultations['handoff'])
    _page(data, 'you-said-we-did.html').update(shared, view='outcomes', records=[x for x in records if x['status'] == 'outcome'])
    for item in consultations['consultations']:
        _detail(data, consultation_route(item['id']), item['title'], item['summary'], (item['outcome'] or {}).get('published', item['opens']),
                ['consultations', 'feedback'], **shared, view='detail', record=item, handoff=consultations['handoff'],
                project=project_map.get(item.get('project_id')),
                nav_current='consultations.html', breadcrumb_parent={'label': 'الاستشارات', 'href': 'consultations.html'})

    _page(data, 'report.html').update(shared, issues=collections['issues'])
    _page(data, 'transparency.html').update(shared, transparency=collections['transparency'])
    _page(data, 'participation.html').update(open_consultations=[x for x in records if x['status'] == 'open'], **shared)

    # News: shared Editorial contract; municipality links stay in product data.
    data['editorial_records'] = news
    _page(data, 'news.html')['records'] = news
    for item in news:
        _detail(data, news_route(item), item['title'], item['summary'], item['updated'], ['editorial-detail', 'feedback'],
                record=item, breadcrumb_parent={'label': 'أخبار الأمانة', 'href': 'news.html'}, nav_current='news.html')

    # Regulations & guides and open data: two libraries on the shared Resource contract.
    data['resource_records'] = resources
    library = [x for x in resources if x['kind'] in REGULATION_KINDS]
    datasets = [x for x in resources if x['kind'] == 'dataset']
    _page(data, 'regulations.html').update(records=library, kinds=REGULATION_KINDS)
    _page(data, 'open-data.html').update(records=datasets, kinds=('dataset',))
    for item in resources:
        parent = ('البيانات المفتوحة', 'open-data.html') if item['kind'] == 'dataset' else ('اللوائح والأدلة', 'regulations.html')
        _detail(data, resource_route(item), item['title'], item['summary'], item['updated'], ['resource-detail', 'feedback'],
                record=item, breadcrumb_parent={'label': parent[0], 'href': parent[1]}, nav_current=parent[1])

    # Home (and the city profile preview) resolve featured records from the same collections.
    home_records = {
        'services': data['services'], 'municipalities': municipalities, 'projects': projects,
        'notices': [x for x in notices['notices'] if x['status'] != 'closed'],
        'consultations': [x for x in records if x['status'] == 'open'],
        'news': sorted(news, key=lambda x: x['published'], reverse=True),
        'indicators': collections['transparency']['indicators'],
    }
    for path in ('index.html', 'city-home.html'):
        page = next((x for x in data['pages'] if x['path'] == path), None)
        if page is not None:
            page.update(shared, collections=home_records)
    return data
