"""E-participation hub: channel cards plus a live strip of open consultations."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import municipality_common as mc  # noqa: E402


def validate(page, asset_root):
    mc.require(page, ('title', 'channels', 'open_consultations', 'hijri'), 'Participation hub')
    for channel in page['channels']:
        if set(channel) != {'title', 'description', 'href'}:
            raise ValueError('Participation channels require title, description and href')


def render(page, render_markup, asset_root, asset_prefix):
    validate(page, asset_root)
    channels = mc.cards_grid([mc.record_card(c['title'], c['href'], c['description']) for c in page['channels']])
    if page['open_consultations']:
        strip = mc.cards_grid([mc.record_card(x['title'], 'consultation-' + x['id'] + '.html', x['summary'],
                                              mc.status_tag('مفتوحة', 'green') + ' تغلق ' + mc.date_markup(x['closes'], page['hijri']), image=x.get('image'))
                               for x in page['open_consultations']])
    else:
        strip = mc.inline_alert('لا توجد استشارات مفتوحة الآن', 'تابعنا لاحقًا أو اطّلع على نتائج الاستشارات السابقة.')
    body = mc.section('open-now', 'استشارات مفتوحة الآن', strip, ('consultations.html', 'كل الاستشارات')) + mc.section('channels', 'قنوات المشاركة', channels)
    return '<section class="record-collection municipality-collection"><div class="ds-container">{}{}</div></section>'.format(mc.intro(page, render_markup), body)
