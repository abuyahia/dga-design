"""Consultations listing, detail (with "what we heard, what we did") and the generated outcomes page."""
import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import municipality_common as mc  # noqa: E402

STATUS = {'open': 'مفتوحة', 'analysing': 'قيد التحليل', 'outcome': 'نُشرت النتائج'}


def validate(page, asset_root):
    mc.require(page, ('view', 'hijri', 'names'), 'Consultations page')
    if page['view'] in ('listing', 'outcomes'):
        mc.require(page, ('records',), 'Consultations listing')
    elif page['view'] == 'detail':
        mc.require(page, ('record', 'handoff'), 'Consultation detail')
    else:
        raise ValueError('Unknown consultations view')
    for item in page.get('records', [page.get('record')]):
        if item['status'] not in STATUS:
            raise ValueError('Consultation status is unsupported')
        if item['status'] == 'outcome' and not item.get('outcome'):
            raise ValueError('Published consultations require an outcome')


def _card(item, hijri, names):
    meta = mc.status_tag(STATUS[item['status']], mc.STATUS_COLORS[item['status']]) + ' ' + mc.tag(item['topic'])
    when = 'تغلق' if item['status'] == 'open' else 'أُغلقت'
    body = '<p>{}</p><dl class="municipality-card__facts"><div><dt>البلدية</dt><dd>{}</dd></div><div><dt>{}</dt><dd>{}</dd></div></dl>'.format(
        mc.esc(item['summary']), mc.esc(mc.municipality_names(item['municipality_ids'], names)), when, mc.date_markup(item['closes'], hijri))
    return '<article class="card record-card municipality-card" data-record data-status="{}" data-topic="{}" data-municipality="{}" data-search="{}">{}<p class="record-card__meta">{}</p>{}{}</article>'.format(
        item['status'], mc.esc(item['topic']), '|'.join(item['municipality_ids']), mc.esc(item['title'] + ' ' + item['summary']),
        mc.media(item.get('image')), meta, mc.card_title(item['title'], 'consultation-' + item['id'] + '.html', 'h2'), body)


def _listing(page, render):
    records = page['records']
    areas = [(k, v) for k, v in page['names'].items() if any(k in x['municipality_ids'] for x in records)]
    controls = mc.filter_select('الحالة', 'data-filter-status', [(k, v) for k, v in STATUS.items() if any(x['status'] == k for x in records)]) + mc.filter_select(
        'الموضوع', 'data-filter-topic', [(t, t) for t in dict.fromkeys(x['topic'] for x in records)]) + mc.filter_select('البلدية', 'data-filter-municipality', areas)
    no_open = '' if any(x['status'] == 'open' for x in records) else mc.inline_alert('لا توجد استشارات مفتوحة الآن', 'تابع هذه الصفحة أو اطّلع على نتائج الاستشارات السابقة.')
    grid = no_open + mc.cards_grid([_card(x, page['hijri'], page['names']) for x in records])
    extra = '<p class="municipality-more"><a class="link" href="you-said-we-did.html">قلتم… وفعلنا: ما الذي تغيّر بعد مشاركتكم</a></p>'
    return mc.collection(mc.intro(page, render), controls, '{} استشارات'.format(len(records)), grid, 'لا توجد استشارات مطابقة.', extra)


def _outcome(item, hijri, page):
    outcome = item['outcome']
    report = outcome['report']
    return '<section class="municipality-section municipality-outcome" aria-labelledby="outcome-title"><h2 id="outcome-title">ماذا سمعنا وماذا فعلنا</h2>{}<dl class="record-detail__metadata"><div><dt>المشاركون</dt><dd>{}</dd></div><div><dt>تاريخ نشر النتائج</dt><dd>{}</dd></div></dl><h3>أبرز ما سمعناه</h3>{}<div class="municipality-said-did ds-grid ds-grid--halves"><div class="card"><h3>قلتم</h3><p>{}</p></div><div class="card"><h3>فعلنا</h3><p>{}</p></div></div><h3>القرار</h3><p>{}</p><h3>الخطوات التالية</h3>{}<h3>التقرير</h3>{}</section>'.format(
        '', mc.esc(outcome['participants']), mc.date_markup(outcome['published'], hijri), mc.list_items(outcome['highlights']),
        mc.esc(outcome['said']), mc.esc(outcome['did']), mc.esc(outcome['decision']), mc.list_items(outcome['next_steps']), mc.attachments([report], page))


def _timeline_index(item, reference):
    ref = date.fromisoformat(reference)
    for index, phase in enumerate(item['timeline']):
        if ref <= date.fromisoformat(phase['to']):
            return index
    return len(item['timeline'])


def _detail(page, render):
    item, hijri = page['record'], page['hijri']
    status = '<p class="municipality-status">{} {}</p>'.format(mc.status_tag(STATUS[item['status']], mc.STATUS_COLORS[item['status']]), mc.tag(item['topic']))
    alert = ''
    if item['status'] == 'analysing':
        alert = mc.inline_alert('انتهت فترة المشاركة', 'نعمل على تحليل الآراء، وسننشر النتائج والقرار في هذه الصفحة.')
    dates = '<section class="municipality-key-dates card" aria-labelledby="consultation-dates"><h2 id="consultation-dates">المواعيد</h2>{}</section>'.format(mc.metadata([
        ('فتح المشاركة', mc.date_markup(item['opens'], hijri)), ('إغلاق المشاركة', mc.date_markup(item['closes'], hijri)),
        ('البلدية', mc.esc(mc.municipality_names(item['municipality_ids'], page['names'])))]))
    participate = ''
    if item['status'] == 'open':
        participate = mc.section('consultation-participate', 'كيف تشارك', mc.list_items(item['how_to_participate']) + mc.handoff_button(page['handoff']['label'], page['handoff']['platform'], mc.platform_url(page, page['handoff']['platform']), page))
    steps = [(p['title'], '{} – {}'.format(mc.gregorian(p['from']), mc.gregorian(p['to'])) if p['from'] != p['to'] else mc.gregorian(p['from'])) for p in item['timeline']]
    current = len(steps) if item['status'] == 'outcome' else _timeline_index(item, page['reference_date'])
    stepper = mc.section('consultation-stages', 'مراحل الاستشارة', mc.phase_indicator('مراحل الاستشارة', steps, current, render))
    documents = mc.section('consultation-documents', 'الوثائق', mc.attachments(item.get('documents', []), page))
    outcome = _outcome(item, hijri, page) if item['status'] == 'outcome' else ''
    project = mc.section('consultation-project', 'المشروع المرتبط', mc.cards_grid([mc.record_card(
        page['project']['title'], 'project-' + page['project']['id'] + '.html', page['project']['summary'],
        mc.status_tag(mc.PROJECT_STAGE_LABELS[page['project']['stage']], mc.PROJECT_STAGE_COLORS[page['project']['stage']]))])) if page.get('project') else ''
    return mc.detail(mc.intro(page, render, parent=('الاستشارات', 'consultations.html'), title=item['title']),
                     status + alert + dates + participate + outcome + stepper + documents + project)


def _outcomes(page, render):
    items = ''.join('<article class="card municipality-outcome-card municipality-card"><h2 class="card__title municipality-card__title"><a class="municipality-card__link" href="consultation-{}.html">{}</a></h2><div class="municipality-said-did ds-grid ds-grid--halves"><div><h3>قلتم</h3><p>{}</p></div><div><h3>فعلنا</h3><p>{}</p></div></div><p class="record-card__meta">نُشرت النتائج {}</p></article>'.format(
        x['id'], mc.esc(x['title']), mc.esc(x['outcome']['said']), mc.esc(x['outcome']['did']), mc.date_markup(x['outcome']['published'], page['hijri'])) for x in page['records'])
    empty = '' if page['records'] else mc.inline_alert('لا توجد نتائج منشورة بعد', 'تظهر هنا نتائج كل استشارة بعد إغلاقها وتحليلها.')
    return '<section class="record-collection municipality-collection"><div class="ds-container">{}{}<div class="record-collection__list">{}</div><p class="municipality-more"><a class="link" href="consultations.html">كل الاستشارات</a></p></div></section>'.format(
        mc.intro(page, render), empty, items)


def render(page, render_markup, asset_root, asset_prefix):
    validate(page, asset_root)
    return {'listing': _listing, 'detail': _detail, 'outcomes': _outcomes}[page['view']](page, render_markup)
