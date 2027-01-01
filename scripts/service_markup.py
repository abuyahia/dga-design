"""Service catalogue, cards and detail-page composition from one service record."""
import html
from urllib.parse import urlsplit
try:
    from scripts.page_intro_markup import render_page_intro
except ImportError:
    from page_intro_markup import render_page_intro


TASK_LABELS={'pay':'ادفع','request':'اطلب','report':'بلّغ','inquire':'استعلم'}
CHANNEL_LABELS={'online':'إلكترونيًا','phone':'عبر الهاتف','in-person':'حضوريًا','email':'بالبريد الإلكتروني'}
def detail_url(service): return 'service-'+service['id']+'.html'
def start_url(service): return service.get('start_url') or detail_url(service)+'#start'


def validate_services(services):
    if not isinstance(services, list) or not services:
        raise ValueError('Services must be a nonempty list')
    ids = [service.get('id') for service in services]
    if len(ids) != len(set(ids)):
        raise ValueError('Service IDs must be unique')
    for service in services:
        for field in ['start_url','guide_url','video_url','support_url']:
            value=service.get(field)
            if value and (urlsplit(value).scheme!='https' or not urlsplit(value).netloc or urlsplit(value).username):
                raise ValueError('Service resource URLs must use HTTPS: '+field)
        if not service.get('audiences') or not all(isinstance(a,str) and a for a in service['audiences']):
            raise ValueError('Service audiences are required')
        for field in ['steps','requirements','documents']:
            if not isinstance(service.get(field),list) or not service[field] or not all(isinstance(x,str) and x for x in service[field]):
                raise ValueError('Service detail lists are required: '+field)
        for app in service.get('apps',[]):
            if urlsplit(app['href']).scheme!='https': raise ValueError('App links must use HTTPS')
        if 'category' in service and (not isinstance(service['category'], str) or not service['category'].strip()):
            raise ValueError('Service category must be nonempty text')
        for field in ('related_service_ids', 'program_ids', 'regulation_ids', 'resource_ids'):
            values = service.get(field, [])
            if not isinstance(values, list) or len(values) != len(set(values)):
                raise ValueError('Service relationship IDs must be unique lists: ' + field)
        if service.get('id') in service.get('related_service_ids', []):
            raise ValueError('A service cannot relate to itself')
        if any(target not in ids for service_id in service.get('related_service_ids', []) for target in [service_id]):
            raise ValueError('Related service IDs must resolve inside the service collection')


def tags(service):
    return ''.join('<span class="tag tag--sm tag--success">'+html.escape(a)+'</span>' for a in service['audiences'])


def service_card(service,render,prefix=''):
    task_attribute=' data-task="'+service['task']+'"' if service.get('task') in TASK_LABELS else ''
    return render('final/s-components/service-card/template.html',{**service,'task_attribute':task_attribute,'card_id':prefix+service['id'],'category':service.get('category',''),'audience_keys':'|'.join(service['audiences']),'search_text':service['title']+' '+service['description'],'tags':tags(service),'detail_url':detail_url(service),'start_url':start_url(service)},('tags','task_attribute'))


def catalogue(services,render):
    audiences=list(dict.fromkeys(a for s in services for a in s['audiences']))
    categories=list(dict.fromkeys(s['category'] for s in services if s.get('category')))
    filters=''.join('<button class="tab tab--h" type="button" data-audience="'+html.escape(a,quote=True)+'" aria-pressed="'+str(i==0).lower()+'">'+html.escape('الكل' if not a else a)+'</button>' for i,a in enumerate(['']+audiences))
    category_options=''.join('<option value="'+html.escape(value,quote=True)+'">'+html.escape(value)+'</option>' for value in categories)
    tasks=[t for t in TASK_LABELS if any(s.get('task')==t for s in services)]
    task_filters=('<div class="service-catalog__tasks" role="group" aria-label="ماذا تريد أن تفعل؟" hidden>'+''.join('<button class="tab tab--h" type="button" data-task-filter="'+t+'" aria-pressed="false">'+TASK_LABELS[t]+'</button>' for t in tasks)+'</div>') if tasks else ''
    return render('sections/service-catalog/template.html',{'filters':filters,'task_filters':task_filters,'category_options':category_options,'cards':''.join(service_card(s,render) for s in services)},('filters','task_filters','category_options','cards'))


def overview(service,services,render,default_contact_url=None,relations=None):
    page_intro = render_page_intro({'title': service['title']}, render, breadcrumb_items=[
        {'label': 'الرئيسية', 'href': 'index.html'},
        {'label': 'الخدمات الإلكترونية', 'href': 'services.html'},
        {'label': service['title'], 'current': True},
    ])
    labels=[('steps','الخطوات'),('requirements','شروط الاستخدام'),('documents','المستندات المطلوبة')]
    buttons=''.join('<button class="tab tab--h" type="button" id="tab-'+key+'" data-panel="panel-'+key+'">'+label+'</button>' for key,label in labels)
    panels=[]
    for key,label in labels:
        video='<video class="service-page__video" controls preload="none" src="'+html.escape(service['video_url'],quote=True)+'" aria-label="شرح خطوات الخدمة"></video>' if key=='steps' and service.get('video_url') else ''
        listing='ol' if key=='steps' else 'ul'
        panels.append('<section class="service-page__panel" id="panel-'+key+'"><h2>'+label+'</h2>'+video+'<'+listing+'>'+''.join('<li>'+html.escape(x)+'</li>' for x in service[key])+'</'+listing+'></section>')
    fact_data=[('الفئة المستهدفة','، '.join(service['audiences']),'imgElements'),('مدة الخدمة',service['duration'],'imgElements1'),('قنوات تقديم الخدمة',service['channels'],'imgElements2'),('تكلفة الخدمة',service['cost'],'imgElements3'),('الجهة المالكة',service['owner'],None),('لغات تقديم الخدمة',service['languages'],None)]
    facts=''.join('<div class="service-page__fact">'+('<span class="service-page__fact-icon" aria-hidden="true"><img src="templates/service/assets/card-'+icon+'.svg" alt=""></span>' if icon else '')+'<div><dt>'+label+'</dt><dd>'+html.escape(value)+'</dd></div></div>' for label,value,icon in fact_data)
    support_service=next((s for s in services if s['id']=='support'),None)
    contact_url=service.get('support_url') or default_contact_url or (start_url(support_service) if support_service else 'services.html')
    support='<a class="link link--md" href="'+html.escape(contact_url,quote=True)+'">التواصل مع الدعم</a>'
    for field,scheme in [('phone','tel:'),('email','mailto:')]:
        if service.get(field):support+='<a class="link link--md" dir="ltr" href="'+scheme+html.escape(service[field],quote=True)+'">'+html.escape(service[field])+'</a>'
    guide='<a class="btn btn--secondary-solid" href="'+html.escape(service['guide_url'],quote=True)+'">تحميل دليل المستخدم</a>' if service.get('guide_url') else ''
    apps='<div class="service-page__apps"><h2>تطبيقات الجوال</h2>'+''.join('<a class="link" href="'+html.escape(a['href'],quote=True)+'">'+html.escape(a['label'])+'</a>' for a in service.get('apps',[]))+'</div>' if service.get('apps') else ''
    handoff=service.get('handoff_platform')
    launch_copy=('تُنفَّذ هذه الخدمة عبر '+html.escape(handoff)+' (منصة خارجية). رابط الانتقال غير نشط في هذه المعاينة ولا تُرسل طلبات من هذه الصفحة.') if handoff else 'هذه معاينة لمسار بدء الخدمة. يضاف رابط منصة التنفيذ عند تخصيص القالب للجهة، ولا تُرسل طلبات من هذه الصفحة.'
    launch='' if service.get('start_url') else '<section class="service-page__launch" id="start" tabindex="-1"><h2>بدء '+html.escape(service['title'])+'</h2><p>'+launch_copy+'</p><a class="link link--md" href="#panel-steps" data-open-steps>مراجعة خطوات الخدمة</a></section>'
    channels=''
    if service.get('channel_cards'):
        channels='<section class="service-page__channels" aria-labelledby="service-channels"><h2 id="service-channels">قنوات تقديم الخدمة</h2><ul class="service-page__channel-list ds-grid" role="list">'+''.join('<li class="card service-page__channel"><p class="service-page__channel-type">'+CHANNEL_LABELS[c['type']]+'</p><h3 class="card__title">'+html.escape(c['title'])+'</h3><p class="card__body">'+html.escape(c['description'])+'</p></li>' for c in service['channel_cards'])+'</ul></section>'
    faq=''.join('<details><summary>'+html.escape(x['question'])+'</summary><p>'+html.escape(x['answer'])+'</p></details>' for x in service['faq'])
    related_ids=service.get('related_service_ids', [])
    related=[s for service_id in related_ids for s in services if s['id']==service_id]
    if not related:
        related=[s for s in services if s['id']!=service['id']]
        related.sort(key=lambda s:not bool(set(s['audiences'])&set(service['audiences'])))
    relationship_links=[]
    if relations:
        mappings=(('program_ids',relations.get('portfolio',{})),('regulation_ids',relations.get('regulatory',{})),('resource_ids',relations.get('resources',{})))
        for field,mapping in mappings:
            for identifier in service.get(field,[]):
                target=mapping.get(identifier)
                if target: relationship_links.append('<li><a class="link link--inline" href="{}">{}</a></li>'.format(html.escape(target['route'],quote=True),html.escape(target['title'])))
    relationships='<section class="service-page__relations"><div class="ds-container"><h2>محتوى مرتبط بالخدمة</h2><ul class="list">{}</ul></div></section>'.format(''.join(relationship_links)) if relationship_links else ''
    return render('sections/service-overview/template.html',{**service,'contact_url':contact_url,'start_url':start_url(service),'page_intro':page_intro,'tags':tags(service),'tab_buttons':buttons,'panels':''.join(panels),'facts':facts,'support':support,'guide':guide,'apps':apps,'launch':launch,'related':''.join(service_card(s,render,'related-') for s in related[:3]),'faq':faq,'relationships':relationships,'channels':channels,'start_label':('ابدأ الخدمة على '+handoff) if handoff else 'بدء الخدمة'},('page_intro','tags','tab_buttons','panels','facts','support','guide','apps','launch','related','faq','relationships','channels'))
