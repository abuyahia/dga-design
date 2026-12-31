"""Generate a card showcase from the canonical service data and renderer."""
from pathlib import Path
import json
try:
 from .build_site import render
 from .service_markup import service_card
 from .showcase_shell import SHELL_HEAD, shell_body
except ImportError:
 from build_site import render
 from service_markup import service_card
 from showcase_shell import SHELL_HEAD, shell_body
ROOT=Path(__file__).resolve().parents[1]
data=json.loads((ROOT/'site/government.json').read_text())
styles=['token.css','styles/base/global.css','styles/base/layout.css','assets/fonts/fonts.css','final/s-components/card/card.css','final/components/tag/tag.css','final/components/button/button.css','final/s-components/service-card/service-card.css','templates/service/service.css']
body=''.join(service_card(service,render,'example-') for service in data['services'])
# Links point to the pages of the built site; images come from the source packages.
body=body.replace('src="final/', 'src="../../../../final/').replace('src="templates/', 'src="../../../../templates/').replace('href="service-', 'href="../../../../dist/government/service-')
page='<!doctype html><html lang="ar" dir="rtl"><meta charset="utf-8"><meta name="viewport" content="width=device-width"><title>بطاقات الخدمات</title>'+SHELL_HEAD+''.join('<link rel="stylesheet" href="../../../../'+s+'">' for s in styles)+shell_body('service-card','<main class="ds-container"><h1>بطاقات الخدمات</h1><div class="service-catalog__grid">'+body+'</div></main>')+'</body></html>'
base=ROOT/'final/s-components/service-card/showcases';base.mkdir(exist_ok=True);(base/'index.html').write_text(page)
