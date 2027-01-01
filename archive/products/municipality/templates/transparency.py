"""Transparency & performance: native indicator cards, voice-of-beneficiary table, reports."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import municipality_common as mc  # noqa: E402

try:
    from scripts.table_markup import render_table
except ImportError:
    from table_markup import render_table

TRENDS = {'up': ('صاعد', '↑'), 'down': ('نازل', '↓'), 'flat': ('ثابت', '→')}
CSV_PATH = 'downloads/indicators.csv'


def validate(page, asset_root):
    mc.require(page, ('title', 'transparency', 'hijri'), 'Transparency page')
    if not (Path(asset_root) / CSV_PATH).is_file():
        raise ValueError('Transparency requires the accessible indicators CSV')
    for indicator in page['transparency']['indicators']:
        if indicator['trend'] not in TRENDS:
            raise ValueError('Indicator trend is unsupported')


def _indicator(item, source, updated, demo):
    trend_label, arrow = TRENDS[item['trend']]
    target = '<p class="municipality-indicator__target">المستهدف: <bdi>{} {}</bdi></p>'.format(mc.esc(item['target']), mc.esc(item['unit'])) if item.get('target') else ''
    return '<article class="card municipality-indicator"><p class="municipality-indicator__label">{}</p><p class="municipality-indicator__value"><bdi>{}</bdi> <span>{}</span></p>{}<p class="municipality-indicator__meta">{} · الاتجاه: <span aria-hidden="true">{}</span> {}</p><p class="municipality-indicator__explain">{}</p><p class="municipality-indicator__source">{}{}</p></article>'.format(
        mc.esc(item['label']), mc.esc(item['value']), mc.esc(item['unit']), target, mc.esc(item['period']), arrow, trend_label,
        mc.esc(item['explanation']), mc.esc(source), ' — بيانات تجريبية' if demo else '')


def render(page, render_markup, asset_root, asset_prefix):
    validate(page, asset_root)
    data, hijri = page['transparency'], page['hijri']
    groups = []
    for pillar_id, pillar in data['pillars'].items():
        cards = [_indicator(x, data['source'], data['updated'], mc.is_demo(page)) for x in data['indicators'] if x['goal'] == pillar_id]
        if cards:
            groups.append('<section class="municipality-indicator-group" aria-labelledby="pillar-{0}"><h3 id="pillar-{0}">{1}</h3><div class="municipality-indicator-grid ds-grid">{2}</div></section>'.format(
                pillar_id, mc.esc(pillar), ''.join(cards)))
    indicators = mc.section('indicators', 'مؤشرات الأداء', '<p class="municipality-source">المصدر: {} · آخر تحديث {}</p>{}<p><a class="btn btn--secondary-outline" href="{}{}" download>تنزيل المؤشرات (CSV)</a></p>'.format(
        mc.esc(data['source']), mc.date_markup(data['updated'], hijri), ''.join(groups), asset_prefix, CSV_PATH))
    voice = data['voice']
    table = render_table({
        'id': 'voice-of-beneficiary', 'caption': voice['caption'], 'row_headers': True,
        'columns': ['القناة', *voice['periods']],
        'rows': [[row['channel'], *row['values']] for row in voice['rows']],
    }, render_markup)
    voice_section = mc.section('voice', 'صوت المستفيد', '<p>عدد البلاغات والشكاوى المستلمة حسب القناة لكل ربع.</p>' + table)
    reports = mc.section('reports', 'التقارير', '<ol class="municipality-attachments">{}</ol>'.format(''.join(
        '<li class="municipality-attachment"><span class="municipality-attachment__title">{}</span> <bdi class="municipality-attachment__meta">{} · {}</bdi> {} {}</li>'.format(
            mc.esc(r['title']), mc.esc(r['format']), mc.esc(r['size']), mc.date_markup(r['published'], hijri),
            ' <span class="municipality-attachment__note">ملف عرض غير متاح للتنزيل</span>' if mc.is_demo(page) else '') for r in data['reports'])))
    links = mc.section('transparency-links', 'روابط ذات صلة', '<ul class="municipality-links"><li><a class="link link--inline" href="open-data.html">البيانات المفتوحة</a></li><li><a class="link link--inline" href="notices.html">الإعلانات والفرص</a></li><li><a class="link link--inline" href="you-said-we-did.html">قلتم… وفعلنا</a></li></ul>')
    return '<section class="record-collection municipality-collection"><div class="ds-container">{}{}{}{}{}</div></section>'.format(
        mc.intro(page, render_markup), indicators, voice_section, reports, links)
