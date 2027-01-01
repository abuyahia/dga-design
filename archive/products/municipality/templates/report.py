"""Report an issue: categories × issue types, each handing off to 940 / Balady (inactive in the demo)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import municipality_common as mc  # noqa: E402


def validate(page, asset_root):
    mc.require(page, ('title', 'issues'), 'Report an issue')
    issues = page['issues']
    mc.require(issues, ('handoff', 'emergency', 'after_report', 'categories'), 'Issue categories')


def render(page, render_markup, asset_root, asset_prefix):
    validate(page, asset_root)
    issues = page['issues']
    platform = issues['handoff']['platform']
    config = next((p for p in page.get('platforms', {}).values() if p['label'] == platform), {})
    template = config.get('issue_url_template')

    def issue_link(issue):
        label = '{} <span class="municipality-handoff__platform">— {} (منصة خارجية)</span>'.format(mc.esc(issue['title']), mc.esc(platform))
        if template:
            return '<a class="link link--md" href="{}" rel="external noopener" data-issue-type="{}">{}</a>'.format(mc.esc(template.format(type=issue['id'])), mc.esc(issue['id']), label)
        return '<a class="link link--md" role="link" aria-disabled="true" data-issue-type="{}">{}</a>'.format(mc.esc(issue['id']), label)

    emergency = mc.inline_alert('حالة طارئة؟', issues['emergency'], 'destructive')
    categories = ''.join(
        '<section class="card municipality-issue-category" aria-labelledby="issue-{0}"><h2 class="card__title" id="issue-{0}">{1}</h2><ul class="municipality-issue-list">{2}</ul></section>'.format(
            category['id'], mc.esc(category['title']), ''.join('<li>{}</li>'.format(issue_link(issue)) for issue in category['issues']))
        for category in issues['categories'])
    track = mc.section('report-track', 'تابع بلاغك', '<p>تابع حالة بلاغ سابق برقم البلاغ عبر {} أو بالاتصال على 940.</p>{}'.format(
        mc.esc(platform), mc.handoff_button('تابع بلاغًا سابقًا', platform, config.get('url'), page)))
    after = mc.section('report-after', 'ماذا يحدث بعد البلاغ', mc.list_items(issues['after_report'], ordered=True))
    note = '<p class="municipality-source">روابط الإبلاغ تنقل في الموقع الحقيقي إلى {} بنوع الملاحظة محددًا مسبقًا؛ وهي غير نشطة في هذه المعاينة.</p>'.format(mc.esc(platform)) if mc.is_demo(page) and not template else ''
    body = emergency + '<div class="municipality-issue-grid ds-grid">{}</div>'.format(categories) + note + track + after
    return '<section class="record-collection municipality-collection"><div class="ds-container">{}{}</div></section>'.format(mc.intro(page, render_markup), body)
