"""Generate Table, Table of Contents and Progress Indicator showcases from their templates."""
from pathlib import Path
try:
    from .build_site import render
    from .component_paths import component_path
    from .table_markup import render_table
    from .showcase_shell import SHOWCASE_HEAD, shell_body
except ImportError:
    from build_site import render
    from component_paths import component_path
    from table_markup import render_table
    from showcase_shell import SHOWCASE_HEAD, shell_body

ROOT = Path(__file__).resolve().parents[1]
BASE_STYLES = ['token.css', 'styles/base/global.css', 'assets/fonts/fonts.css']

STEPS = [
    {'title': 'بيانات مقدم الطلب', 'description': 'وصف مختصر للخطوة الأولى'},
    {'title': 'تفاصيل الطلب', 'description': 'وصف مختصر للخطوة الثانية'},
    {'title': 'المراجعة والإرسال', 'description': 'وصف مختصر للخطوة الثالثة'},
]


def variant(title, note, body):
    return '<section class="variant"><h2 class="variant__title">'+title+'</h2><p>'+note+'</p>'+body+'</section>'


def preview(markup, direction='rtl'):
    return '<div class="showcase" dir="'+direction+'"><div class="showcase__row"><div class="showcase__item">'+markup+'</div></div></div>'


def table_page():
    rows = [['الربع الأول', '1,240', '82%'], ['الربع الثاني', '1,385', '85%'], ['الربع الثالث', '1,410', '88%']]
    columns = ['الفترة', 'عدد الطلبات', 'نسبة الإنجاز']
    months = ['يناير', 'فبراير', 'مارس', 'أبريل', 'مايو', 'يونيو', 'يوليو', 'أغسطس', 'سبتمبر', 'أكتوبر', 'نوفمبر', 'ديسمبر']
    def table(name, caption, columns, rows, row_headers=False, **options):
        return render_table({'id': name, 'caption': caption, 'columns': columns, 'rows': rows, 'row_headers': row_headers, **options}, render)
    return ''.join([
        variant('Default', 'جميع الأرقام في هذه الصفحة بيانات توضيحية فقط.', preview(table('default', 'مؤشرات الطلبات', columns, rows))),
        variant('Row headers', 'الخلية الأولى في كل صف عنوان للصف.', preview(table('row-headers', 'مؤشرات الطلبات بعناوين صفوف', columns, rows, True))),
        variant('Horizontal scroll', 'الجدول العريض يتمرر داخل إطاره، ويمكن التركيز عليه وتمريره بلوحة المفاتيح.', preview(table('scroll', 'الطلبات الشهرية', ['القناة', *(month+' (عدد الطلبات)' for month in months)], [['البوابة', *(str(100+index*7) for index in range(12))], ['التطبيق', *(str(80+index*9) for index in range(12))]], True))),
        variant('Contained, striped, equal columns', 'إطار حول الجدول، وصفوف متناوبة، وأعمدة متساوية. يمكن استخدام كل خيار وحده.', preview(table('contained', 'مؤشرات الطلبات في إطار', columns, rows, True, contained=True, striped=True, equal=True))),
        variant('LTR', 'القالب نفسه داخل سياق من اليسار إلى اليمين.', preview(table('ltr', 'Request indicators', ['Period', 'Requests', 'Completion'], [['Q1', '1,240', '82%'], ['Q2', '1,385', '85%']]), 'ltr')),
    ])


def progress_items(current):
    items = []
    for index, step in enumerate(STEPS, 1):
        items.append(render('final/components/progress-indicator/item.html', {
            **step, 'index': index,
            'state_class': 'is-complete' if index < current else 'is-current' if index == current else '',
            'current_attribute': ' aria-current="step"' if index == current else '',
        }, ('current_attribute',)))
    return ''.join(items)


def progress(current):
    active = STEPS[current-1]
    return render('final/components/progress-indicator/template.html', {
        'items': progress_items(current), 'current_index': current, 'total': len(STEPS),
        'current_title': active['title'], 'current_description': active['description'],
    }, ('items',)).replace('aria-label="تقدم النموذج"', 'aria-label="تقدم النموذج — الخطوة '+str(current)+'"')


def rich_steps(modifier):
    """card-item.html in the three states. Linked steps are equal: all current, without a state text or a button."""
    linked = modifier.endswith('--linked')
    items = ''.join(render('final/components/progress-indicator/card-item.html', {
        'state_class': 'is-current' if linked else state, 'index': index, 'title': 'عنوان الخطوة '+name, 'description': 'وصف الخطوة في سطر أو سطرين.', 'details': '',
        'current_attribute': ' aria-current="step"' if state == 'is-current' and not linked else '',
        'state_label': '' if linked else '<span class="sr-only"> ('+label+')</span>',
        'action': '<span class="progress-indicator__action"><button class="btn btn--primary btn--md" type="button">بدء الخطوة</button></span>' if state == 'is-current' and not linked else '',
    }, ('current_attribute', 'state_label', 'action', 'details')) for index, (name, state, label) in enumerate([
        ('الأولى', 'is-complete', 'مكتملة'), ('الثانية', 'is-current', 'الخطوة الحالية'), ('الثالثة', 'is-upcoming', 'لم تبدأ بعد')], 1))
    return '<div class="progress-indicator progress-indicator--status '+modifier+'" role="group" aria-label="مراحل المسار"><ol class="progress-indicator__steps" role="list">\n'+items+'</ol></div>'


def progress_page():
    parts = [variant('Step '+str(current)+' of '+str(len(STEPS)), note, preview(progress(current))) for current, note in [
        (1, 'بداية المسار. تحت عرض 768px يتحول المكوّن تلقائيًا إلى الملخص الدائري.'),
        (2, 'خطوة مكتملة ثم الخطوة الحالية.'),
        (3, 'الخطوة الأخيرة.')]]
    status = render('final/components/progress-indicator/status.html', {'label': 'مراحل المشروع', 'items': progress_items(2)}, ('items',))
    summary = render('final/components/progress-indicator/radial.html', {
        'label': 'خطوات الطلب', 'items': progress_items(2), 'current_index': 2, 'total': len(STEPS), 'count': '2 من 3',
        'current_title': STEPS[1]['title'], 'current_description': STEPS[1]['description'], 'next': '<p class="radial-stepper__next">التالي: '+STEPS[2]['title']+'</p>'}, ('items', 'next'))
    parts.append(variant('Radial Stepper on small screens', 'القائمة نفسها، وتحت عرض 768px يظهر مكوّن Radial Stepper كما في قالب النموذج الرسمي.', preview(summary)))
    parts.append(variant('Status', 'عرض مراحل للقراءة فقط؛ تبقى القائمة كاملة على كل الشاشات.', preview(status)))
    parts.append(variant('Cards', 'خطوات للقراءة داخل بطاقات، مع زر اختياري للخطوة الحالية.', preview(rich_steps('progress-indicator--cards'))))
    parts.append(variant('Cards raised', 'البطاقات نفسها بظل بدل الحد.', preview(rich_steps('progress-indicator--cards progress-indicator--raised'))))
    parts.append(variant('Linked', 'سلسلة مرقمة متساوية بلون الهوية.', preview(rich_steps('progress-indicator--linked'))))
    return ''.join(parts)


TOC_SECTIONS = [
    ('purpose', 'الغرض', 'فهرس داخل الصفحة للمحتوى الطويل، وكل عنصر رابط إلى قسم في الصفحة نفسها.', []),
    ('structure', 'البنية', 'ترويسة تحمل عنوان الصفحة، ثم قائمة مرتبة من الروابط.', [
        ('structure-header', 'الترويسة', 'تعرض تسمية السياق وعنوان الصفحة.'),
        ('structure-nested', 'العناصر الفرعية', 'تتميز بخط جانبي محايد قبل النص، ويبقى مؤشر العنصر النشط على حافة القائمة.')]),
    ('behavior', 'السلوك', 'يتحدث العنصر النشط عند النقر أو التمرير، وتعمل الروابط دون JavaScript.', []),
    ('accessibility', 'إتاحة الوصول', 'رابط واحد فقط يحمل aria-current في كل وقت.', []),
]


def toc(nested, label):
    items = []
    for identifier, title, _, children in TOC_SECTIONS:
        items.append((identifier, title, ''))
        if nested:
            items.extend((child[0], child[1], ' table-of-contents__list-item--nested') for child in children)
    markup = ''.join(render('final/components/table-of-contents/item.html', {
        'id': identifier, 'label': title, 'nested_class': nested_class,
        'current': ' aria-current="location"' if index == 0 else '',
    }, ('nested_class', 'current')) for index, (identifier, title, nested_class) in enumerate(items))
    return render('final/components/table-of-contents/template.html', {'page_title': 'فهرس المحتويات', 'items': markup}, ('items',)).replace('aria-label="فهرس محتويات الصفحة"', 'aria-label="'+label+'"')


def toc_page():
    article = ''
    for identifier, title, text, children in TOC_SECTIONS:
        article += '<section id="'+identifier+'" tabindex="-1"><h3>'+title+'</h3><p>'+text+'</p>'
        article += ''.join('<section id="'+child[0]+'" tabindex="-1"><h4>'+child[1]+'</h4><p>'+child[2]+'</p></section>' for child in children)+'</section>'
    live = '<div class="toc-demo"><div class="toc-demo__nav">'+toc(True, 'فهرس المثال الحي')+'</div><div class="toc-demo__article">'+article+'</div></div>'
    return ''.join([
        variant('Default', 'قائمة بمستوى واحد. روابطها تنقل إلى أقسام المثال الحي أسفل الصفحة.', preview(toc(False, 'فهرس بمستوى واحد'))),
        variant('Nested — live example', 'قائمة بعناصر فرعية؛ مرّر الصفحة أو انقر رابطًا ليتغير العنصر النشط.', live),
    ])


TOC_LAYOUT = '''<style>
/* Showcase layout only: the component leaves its placement to the parent. */
.toc-demo { display: grid; gap: var(--space-32); }
.toc-demo__article, .toc-demo__article section { display: grid; gap: var(--space-16); align-content: start; }
.toc-demo__article > section { min-block-size: 60dvh; }
@media (min-width: 1280px) {
  .toc-demo { grid-template-columns: minmax(0, 1fr) minmax(0, 3fr); }
  .toc-demo__nav { position: sticky; inset-block-start: var(--space-24); align-self: start; }
}
</style>'''


def page(component, title, content, head='', script=''):
    styles = [*BASE_STYLES, component_path(component)+'/'+component+'.css']
    return ('<!doctype html><html lang="ar" dir="rtl"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>'+title+'</title>'
            + SHOWCASE_HEAD+''.join('<link rel="stylesheet" href="../../../../'+style+'">' for style in styles)+head+'</head>'
            + shell_body(component, content, title+' Showcase')+script+'</body></html>')


def build():
    for component, title, content, head, script in [
        ('table', 'Table', table_page(), '', ''),
        ('progress-indicator', 'Progress Indicator', progress_page(), ''.join('<link rel="stylesheet" href="../../../../'+style+'">' for style in ('styles/base/accessibility.css', 'final/components/button/button.css', 'final/components/radial-stepper/radial-stepper.css')), ''),
        ('table-of-contents', 'Table of Contents', toc_page(), TOC_LAYOUT, '<script src="../table-of-contents.js"></script>'),
    ]:
        folder = ROOT/component_path(component)/'showcases'
        folder.mkdir(exist_ok=True)
        (folder/'index.html').write_text(page(component, title, content, head, script))


if __name__ == '__main__':
    build()
