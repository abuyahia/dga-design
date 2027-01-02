from pathlib import Path
from build_site import render, SHOWCASE_STYLES
from component_paths import component_path
from showcase_shell import SHELL_HEAD, shell_body
root=Path(__file__).resolve().parents[1]
for name in ['select','textarea']:
 body='<h1>'+name+'</h1><p>حقول عادية، خطأ، وتعطيل؛ جرّب التركيز بلوحة المفاتيح والتحويم.</p>'
 for state in ['default']+['placeholder']*(name=='select')+['error','disabled']:
  values=dict(id=name+'-'+state,name=name+'-'+state,label=state,placeholder='أدخل النص',attributes=' disabled' if state=='disabled' else '',options='<option>اختر الفئة</option><option>استفسار</option><option>اقتراح</option>')
  field=render(component_path(name)+'/template.html',values,('attributes','options'))
  if state=='placeholder':field=field.replace('<option>','<option value="" selected disabled hidden>',1)
  elif state!='default':field=field.replace('text-input--filled-darker','text-input--filled-darker text-input--'+state)
  if name=='select' and state=='disabled':field=field.replace('<select ','<select disabled ')
  if state=='error':field=field.replace(' hidden></p>','>مثال على رسالة التحقق.</p>').replace('aria-describedby=','aria-invalid="true" aria-describedby=')
  body+='<div class="ds-reading">'+field+'</div>'
 folder=root/component_path(name)/'showcases';folder.mkdir(exist_ok=True)
 (folder/'index.html').write_text('<!doctype html><html lang="ar" dir="rtl"><meta charset="utf-8"><meta name="viewport" content="width=device-width"><title>'+name+'</title>'+SHELL_HEAD+''.join('<link rel="stylesheet" href="../../../../'+a+'">' for a in SHOWCASE_STYLES)+shell_body(name,'<main class="ds-container ds-stack">'+body.replace('src="final/','src="../../../../final/')+'</main>')+'</body></html>')
