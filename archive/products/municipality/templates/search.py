"""Derive the Municipality static search index from every registered page and service."""
import re

SAFE_ROUTE = re.compile(r'[a-z][a-z0-9-]*\.html')
TYPE_LABELS = {
    'services': 'الخدمات', 'notices': 'الإعلانات والفرص', 'projects': 'المشاريع', 'news': 'الأخبار',
    'consultations': 'الاستشارات', 'resources': 'اللوائح والأدلة', 'data': 'البيانات المفتوحة',
    'municipalities': 'البلديات التابعة', 'institutional': 'عن الأمانة', 'support': 'المشاركة والتواصل',
}
INSTITUTIONAL = {'about.html', 'mayor.html', 'organization.html', 'transparency.html'}
SUPPORT = {'contact.html', 'faq.html', 'report.html', 'participation.html', 'you-said-we-did.html'}


def _kind(page):
    path, sections = page['path'], set(page['sections'])
    if path in INSTITUTIONAL:
        return 'institutional'
    if path in SUPPORT:
        return 'support'
    if path.startswith('notice') or path == 'notices.html':
        return 'notices'
    if path.startswith('project'):
        return 'projects'
    if path.startswith('consultation'):
        return 'consultations'
    if path.startswith('municipalit'):
        return 'municipalities'
    if sections & {'editorial-listing', 'editorial-detail'}:
        return 'news'
    if 'resource-detail' in sections:
        return 'data' if page['record']['kind'] == 'dataset' else 'resources'
    if path == 'regulations.html':
        return 'resources'
    if path == 'open-data.html':
        return 'data'
    return None


def apply(data, content_root=None):
    search_page = next((page for page in data['pages'] if page['path'] == 'search.html'), None)
    if search_page is None:
        return data
    records, routes = [], set()
    for service in data['services']:
        route = 'service-' + service['id'] + '.html'
        records.append({'id': 'service-' + service['id'], 'type': 'services', 'type_label': TYPE_LABELS['services'],
                        'title': service['title'], 'summary': service['description'], 'route': route, 'date': service['updated']})
        routes.add(route)
    for page in data['pages']:
        kind = _kind(page)
        if not kind or page['path'] in routes or not SAFE_ROUTE.fullmatch(page['path']):
            continue
        records.append({'id': page['path'][:-5], 'type': kind, 'type_label': TYPE_LABELS[kind], 'title': page['title'],
                        'summary': page.get('description', page['title']), 'route': page['path'],
                        **({'date': page['updated']} if page.get('updated') else {})})
        routes.add(page['path'])
    search_page['search']['records'] = records
    return data
