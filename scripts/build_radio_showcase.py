from pathlib import Path
from build_site import render, SHOWCASE_STYLES
from showcase_shell import SHELL_HEAD, shell_body
root=Path(__file__).resolve().parents[1]
body='<h1>Radio Button</h1><p>جرّب التحويم والضغط والتنقل بلوحة المفاتيح. تعرض المجموعات أيضًا حالتي التعطيل.</p>'
for theme in ['brand','neutral']:
 body+='<fieldset><legend>'+theme+'</legend>'
 for value,label,attributes in [('one','خيار أول',''),('two','خيار محدد',' checked'),('disabled','غير متاح',' disabled'),('disabled-checked','محدد وغير متاح',' checked disabled')]:
  name=theme if not attributes.endswith('disabled') else theme+'-'+value
  body+=render('final/components/radio/template.html',dict(name=name,value=value,label=label,attributes=attributes),('attributes',)).replace('radio--brand','radio--'+theme)
 body+='</fieldset>'
folder=root/'final/components/radio/showcases';folder.mkdir(exist_ok=True)
(folder/'index.html').write_text('<!doctype html><html lang="ar" dir="rtl"><meta charset="utf-8"><meta name="viewport" content="width=device-width"><title>Radio Button</title>'+SHELL_HEAD+''.join('<link rel="stylesheet" href="../../../../'+a+'">' for a in SHOWCASE_STYLES)+shell_body('radio','<main class="ds-container">'+body+'</main>')+'</body></html>')
