"""Municipal projects listing and project detail (phase stepper + key facts)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import municipality_common as mc  # noqa: E402

STAGE_DESCRIPTIONS = {
    'study': 'دراسة الاحتياج والخيارات',
    'design': 'التصميم التفصيلي والطرح والترسية',
    'execution': 'أعمال التنفيذ في الموقع',
    'completed': 'الاستلام والتشغيل',
}


def validate(page, asset_root):
    mc.require(page, ('view', 'hijri', 'names'), 'Projects page')
    if page['view'] == 'listing':
        mc.require(page, ('records',), 'Projects listing')
    elif page['view'] == 'detail':
        mc.require(page, ('record', 'related'), 'Project detail')
    else:
        raise ValueError('Unknown projects view')
    for item in page.get('records', [page.get('record')]):
        if item['stage'] not in mc.PROJECT_STAGE_LABELS:
            raise ValueError('Project stage is unsupported')


def _window(window, hijri):
    if not window:
        return ''
    return '{} إلى {}'.format(mc.date_markup(window[0], hijri), mc.date_markup(window[1], hijri))


def _short_window(window):
    return '<bdi>{}–{}</bdi>'.format(window[0][:7], window[1][:7]) if window else 'لم يُحدد'


def _card(item, names):
    stage = item['stage']
    meta = mc.status_tag(mc.PROJECT_STAGE_LABELS[stage], mc.PROJECT_STAGE_COLORS[stage]) + ' ' + mc.tag(item['domain'])
    window = item['schedule'].get('execution') or item['schedule'].get('planning')
    body = '<p>{}</p><dl class="municipality-card__facts"><div><dt>البلدية</dt><dd>{}</dd></div><div><dt>{}</dt><dd>{}</dd></div></dl>'.format(
        mc.esc(item['summary']), mc.esc(mc.municipality_names(item['municipality_ids'], names)),
        'فترة التنفيذ' if item['schedule'].get('execution') else 'فترة الدراسة', _short_window(window))
    return '<article class="card record-card municipality-card" data-record data-status="{}" data-topic="{}" data-municipality="{}" data-search="{}">{}<p class="record-card__meta">{}</p>{}{}</article>'.format(
        stage, mc.esc(item['domain']), '|'.join(item['municipality_ids']), mc.esc(item['title'] + ' ' + item['summary']),
        mc.media(item.get('image')), meta, mc.card_title(item['title'], 'project-' + item['id'] + '.html', 'h2'), body)


def _listing(page, render):
    order = [s for s, _ in mc.PROJECT_STAGES]
    records = sorted(page['records'], key=lambda x: (x['stage'] == 'completed', order.index(x['stage'])))
    domains = list(dict.fromkeys(x['domain'] for x in records))
    areas = [(k, v) for k, v in page['names'].items() if any(k in x['municipality_ids'] for x in records)]
    controls = '<label>ابحث في المشاريع <input type="search" data-filter-query></label>' + mc.filter_select(
        'المرحلة', 'data-filter-status', [(s, l) for s, l in mc.PROJECT_STAGES if any(x['stage'] == s for x in records)]) + mc.filter_select(
        'المجال', 'data-filter-topic', [(d, d) for d in domains]) + mc.filter_select('البلدية', 'data-filter-municipality', areas)
    grid = mc.cards_grid([_card(x, page['names']) for x in records])
    return mc.collection(mc.intro(page, render), controls, '{} مشاريع'.format(len(records)), grid, 'لا توجد مشاريع مطابقة.')


def _detail(page, render):
    item, hijri = page['record'], page['hijri']
    order = [s for s, _ in mc.PROJECT_STAGES]
    current = order.index(item['stage'])
    if item['stage'] == 'completed':
        current = len(order)  # every phase complete
    steps = [(label, STAGE_DESCRIPTIONS[key]) for key, label in mc.PROJECT_STAGES]
    hero = '<img class="municipality-detail__media" src="{}{}" alt="" width="640" height="360">'.format(mc.ASSET_PREFIX, mc.esc(item['image'])) if item.get('image') else ''
    stepper = '<section class="municipality-section" aria-labelledby="project-phase"><h2 id="project-phase">مرحلة المشروع: {}</h2>{}</section>'.format(
        mc.esc(mc.PROJECT_STAGE_LABELS[item['stage']]), mc.phase_indicator('مراحل المشروع', steps, current, render))
    facts = mc.metadata([
        ('المجال', mc.esc(item['domain'])),
        ('البلدية', mc.esc(mc.municipality_names(item['municipality_ids'], page['names']))),
        ('فترة الدراسة والتصميم', _window(item['schedule'].get('planning'), hijri)),
        ('فترة التنفيذ', _window(item['schedule'].get('execution'), hijri) or 'تُحدد بعد اعتماد الخيار'),
        ('القيمة التقديرية', mc.esc(item['estimated_value']) if item.get('estimated_value') else ''),
        ('الجهة المنفذة', mc.esc(item['contractor']) if item.get('contractor') else 'تُحدد بعد الترسية'),
        ('آخر تحديث', mc.date_markup(item['updated'], hijri)),
    ])
    scope = mc.section('project-scope', 'نطاق الأعمال', mc.list_items(item.get('scope', [])) if item.get('scope') else '')
    milestones = mc.section('project-milestones', 'المعالم الزمنية', '<ol class="municipality-timeline">{}</ol>'.format(''.join(
        '<li>{} <span>{}</span></li>'.format(mc.date_markup(m['date'], hijri), mc.esc(m['title'])) for m in item.get('milestones', []))) if item.get('milestones') else '')
    updates = mc.section('project-updates', 'آخر التحديثات', '<ol class="municipality-timeline">{}</ol>'.format(''.join(
        '<li>{} <span>{}</span></li>'.format(mc.date_markup(u['date'], hijri), mc.esc(u['text'])) for u in sorted(item.get('updates', []), key=lambda u: u['date'], reverse=True))) if item.get('updates') else '')
    documents = mc.section('project-documents', 'المستندات', mc.attachments(item.get('documents', []), page))
    consultation = ''
    if page.get('consultation'):
        c = page['consultation']
        consultation = mc.section('project-consultation', 'الاستشارة المرتبطة', mc.cards_grid([mc.record_card(
            c['title'], 'consultation-' + c['id'] + '.html', c['summary'], mc.status_tag({'open': 'مفتوحة', 'analysing': 'قيد التحليل', 'outcome': 'نُشرت النتائج'}[c['status']], mc.STATUS_COLORS[c['status']]), image=c.get('image'))]))
    related = mc.section('project-related', 'مشاريع ذات صلة', mc.cards_grid([
        mc.record_card(x['title'], 'project-' + x['id'] + '.html', '', mc.status_tag(mc.PROJECT_STAGE_LABELS[x['stage']], mc.PROJECT_STAGE_COLORS[x['stage']]), image=x.get('image')) for x in page['related']]))
    return mc.detail(mc.intro(page, render, parent=('المشاريع', 'projects.html'), title=item['title']),
                     hero + stepper + facts + scope + milestones + updates + documents + consultation + related)


def render(page, render_markup, asset_root, asset_prefix):
    validate(page, asset_root)
    return _listing(page, render_markup) if page['view'] == 'listing' else _detail(page, render_markup)
