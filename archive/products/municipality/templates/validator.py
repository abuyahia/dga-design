"""Validate Municipality demo collections, their relations and date-derived statuses."""
import json
import re
from datetime import date, timedelta
from pathlib import Path

SLUG = re.compile(r'[a-z][a-z0-9-]*')
NOTICE_TYPES = {
    'investment': 'فرصة استثمارية',
    'auction': 'مزايدة',
    'movables': 'بيع منقولات',
    'grant-lottery': 'قرعة منح',
    'expropriation': 'نزع ملكية',
    'general': 'إعلان عام',
}
MUNICIPALITY_KINDS = {'headquarters': 'مقر الأمانة', 'governorate': 'بلدية محافظة', 'sub': 'بلدية فرعية'}
NOTICE_STATUS = {'open': 'مفتوح', 'closing-soon': 'يغلق قريبًا', 'closed': 'مغلق'}
PROJECT_STAGES = ('study', 'design', 'execution', 'completed')
CONSULTATION_STATUS = {'open': 'مفتوحة', 'analysing': 'قيد التحليل', 'outcome': 'نُشرت النتائج'}


def _iso(value, label):
    try:
        return date.fromisoformat(value)
    except (TypeError, ValueError):
        raise ValueError(f'{label} must be an ISO date') from None


def _load(root, name, key):
    payload = json.loads((Path(root) / name).read_text())
    if payload.get('schema_version') != 1 or not isinstance(payload.get(key), list) or not payload[key]:
        raise ValueError(f'{name} must use schema_version 1 and a nonempty {key} list')
    return payload


def _unique_ids(records, label):
    ids = [item.get('id') for item in records]
    if any(not isinstance(x, str) or not SLUG.fullmatch(x) for x in ids) or len(ids) != len(set(ids)):
        raise ValueError(f'{label} IDs must be unique slugs')
    return set(ids)


def _check_municipalities(item, municipality_ids, label):
    values = item.get('municipality_ids')
    if not isinstance(values, list) or not values or len(values) != len(set(values)):
        raise ValueError(f'{label} requires a unique nonempty municipality_ids list')
    missing = [x for x in values if x not in municipality_ids]
    if missing:
        raise ValueError(f'{label} references unknown municipalities: {", ".join(missing)}')


def notice_status(notice, reference, closing_soon_days):
    """Deadline notices close on `closes`; display-period notices close on `display_to`."""
    end = notice.get('closes') or notice.get('display_to')
    end_date = _iso(end, notice['id'] + ' end date')
    if reference > end_date:
        return 'closed'
    if notice.get('closes') and end_date - reference <= timedelta(days=closing_soon_days):
        return 'closing-soon'
    return 'open'


def consultation_status(consultation, reference):
    if consultation.get('outcome'):
        return 'outcome'
    return 'open' if reference <= _iso(consultation['closes'], consultation['id'] + ' closes') else 'analysing'


def load_collections(content_root, known=None):
    """Load and validate native collections; `known` maps collection names to ID sets from shared contracts."""
    known = known or {}
    root = Path(content_root)
    settings = json.loads((root / 'settings.json').read_text())
    reference = date.today() if settings.get('reference_date') == 'build' else _iso(settings.get('reference_date'), 'settings.reference_date')
    if settings.get('mode') not in ('demo', 'production'):
        raise ValueError('settings.mode must be demo or production')
    for key, platform in settings.get('platforms', {}).items():
        if not isinstance(platform.get('label'), str) or not platform['label'].strip():
            raise ValueError(f'settings.platforms.{key} requires a label')
        for field in ('url', 'issue_url_template'):
            value = platform.get(field)
            if value is not None and (not isinstance(value, str) or not value.startswith('https://') or ' ' in value):
                raise ValueError(f'settings.platforms.{key}.{field} must be an HTTPS URL or null')
    soon = settings.get('closing_soon_days')
    if not isinstance(soon, int) or soon < 0:
        raise ValueError('settings.closing_soon_days must be a non-negative integer')

    municipalities = _load(root, 'municipalities.json', 'municipalities')
    municipality_ids = _unique_ids(municipalities['municipalities'], 'Municipality')
    service_ids = known.get('services', set())
    for item in municipalities['municipalities']:
        if item.get('kind') not in MUNICIPALITY_KINDS:
            raise ValueError(f'Municipality {item["id"]} has an unsupported kind')
        for field in ('name', 'summary', 'address', 'hours', 'phone'):
            if not isinstance(item.get(field), str) or not item[field].strip():
                raise ValueError(f'Municipality {item["id"]} requires {field}')
        if service_ids and any(x not in service_ids for x in item.get('services_available', [])):
            raise ValueError(f'Municipality {item["id"]} references unknown services')

    notices = _load(root, 'notices.json', 'notices')
    _unique_ids(notices['notices'], 'Notice')
    for item in notices['notices']:
        label = 'Notice ' + item['id']
        if item.get('type') not in NOTICE_TYPES:
            raise ValueError(f'{label} has an unsupported type')
        if item['type'] != 'general' and item['type'] not in notices['how_to_participate']:
            raise ValueError(f'{label} type has no how_to_participate block')
        for field in ('title', 'reference', 'summary'):
            if not isinstance(item.get(field), str) or not item[field].strip():
                raise ValueError(f'{label} requires {field}')
        _check_municipalities(item, municipality_ids, label)
        published = _iso(item.get('published'), label + ' published')
        if not (item.get('closes') or item.get('display_to')):
            raise ValueError(f'{label} requires closes or display_to')
        for field in ('opens', 'closes', 'inquiry_deadline', 'envelope_opening', 'display_from', 'display_to'):
            if field in item:
                _iso(item[field], f'{label} {field}')
        if item.get('closes') and _iso(item['closes'], label) < published:
            raise ValueError(f'{label} closes before it is published')
        if 'service_id' in item and service_ids and item['service_id'] not in service_ids:
            raise ValueError(f'{label} references an unknown service')
        item['status'] = notice_status(item, reference, soon)

    labels = {p['label'] for p in settings.get('platforms', {}).values()}
    handoffs = [b['handoff']['platform'] for b in notices['how_to_participate'].values() if b.get('handoff')]
    consultations = _load(root, 'consultations.json', 'consultations')
    handoffs.append(consultations['handoff']['platform'])
    handoffs.append(json.loads((root / 'issues.json').read_text())['handoff']['platform'])
    unknown = sorted(set(handoffs) - labels)
    if labels and unknown:
        raise ValueError('Hand-off platforms must be declared in settings.platforms: ' + ', '.join(unknown))
    _unique_ids(consultations['consultations'], 'Consultation')
    project_ids = known.get('projects')
    for item in consultations['consultations']:
        label = 'Consultation ' + item['id']
        _check_municipalities(item, municipality_ids, label)
        if _iso(item.get('opens'), label) > _iso(item.get('closes'), label):
            raise ValueError(f'{label} dates are out of order')
        outcome = item.get('outcome')
        if outcome is not None:
            required = {'published', 'participants', 'highlights', 'said', 'did', 'decision', 'next_steps', 'report'}
            if not isinstance(outcome, dict) or not required.issubset(outcome):
                raise ValueError(f'{label} outcome is incomplete')
            if _iso(outcome['published'], label) < _iso(item['closes'], label):
                raise ValueError(f'{label} outcome is published before the consultation closes')
        if project_ids is not None and item.get('project_id') and item['project_id'] not in project_ids:
            raise ValueError(f'{label} references an unknown project')
        item['status'] = consultation_status(item, reference)

    issues = _load(root, 'issues.json', 'categories')
    _unique_ids(issues['categories'], 'Issue category')
    for category in issues['categories']:
        if not category.get('issues'):
            raise ValueError(f'Issue category {category["id"]} requires issues')
        _unique_ids(category['issues'], 'Issue')

    transparency = _load(root, 'transparency.json', 'indicators')
    _unique_ids(transparency['indicators'], 'Indicator')
    for indicator in transparency['indicators']:
        if indicator.get('goal') not in transparency['pillars']:
            raise ValueError(f'Indicator {indicator["id"]} references an unknown pillar')
    voice = transparency['voice']
    if any(len(row['values']) != len(voice['periods']) for row in voice['rows']):
        raise ValueError('Voice rows must match the number of periods')

    projects = _load(root, 'projects.json', 'projects')
    project_ids = _unique_ids(projects['projects'], 'Project')
    consultation_ids = {x['id'] for x in consultations['consultations']}
    for item in projects['projects']:
        label = 'Project ' + item['id']
        if item.get('stage') not in PROJECT_STAGES:
            raise ValueError(f'{label} has an unsupported stage')
        _check_municipalities(item, municipality_ids, label)
        for field in ('title', 'summary', 'domain'):
            if not isinstance(item.get(field), str) or not item[field].strip():
                raise ValueError(f'{label} requires {field}')
        _iso(item.get('updated'), label + ' updated')
        for phase in ('planning', 'execution'):
            window = item['schedule'].get(phase)
            if window is not None and (len(window) != 2 or _iso(window[0], label) > _iso(window[1], label)):
                raise ValueError(f'{label} {phase} window is invalid')
        if item['stage'] in ('execution', 'completed') and not item['schedule'].get('execution'):
            raise ValueError(f'{label} in {item["stage"]} requires an execution window')
        for milestone in item.get('milestones', []) + item.get('updates', []):
            _iso(milestone.get('date'), label + ' milestone/update')
        if item.get('consultation_id') is not None and item['consultation_id'] not in consultation_ids:
            raise ValueError(f'{label} references an unknown consultation')
        if any(x not in project_ids or x == item['id'] for x in item.get('related_ids', [])):
            raise ValueError(f'{label} related projects must resolve without self links')
    for item in consultations['consultations']:
        if item.get('project_id') and item['project_id'] not in project_ids:
            raise ValueError(f'Consultation {item["id"]} references an unknown project')

    news_links = json.loads((root / 'news-links.json').read_text())['links']
    news_ids = known.get('news')
    for news_id, values in news_links.items():
        _check_municipalities({'municipality_ids': values}, municipality_ids, 'News link ' + news_id)
        if news_ids is not None and news_id not in news_ids:
            raise ValueError(f'News link references unknown news {news_id}')

    settings['reference_iso'] = reference.isoformat()
    return {
        'projects': projects,
        'news_links': news_links,
        'settings': settings,
        'reference_date': reference,
        'municipalities': municipalities,
        'notices': notices,
        'consultations': consultations,
        'issues': issues,
        'transparency': transparency,
    }
