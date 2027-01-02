"""Build the Form template in final/t-components from the approved components.

Every text comes from the DGA Figma file (see reference.json); the differences are
listed in form-page.contract.md.
Run: python3 scripts/build_form_page.py
"""
try:
    from scripts import template_frame as frame
    from scripts.breadcrumb_markup import render_breadcrumb
    from scripts.icons import icon
except ImportError:
    import template_frame as frame
    from breadcrumb_markup import render_breadcrumb
    from icons import icon

BASE = frame.TEMPLATES / 'form-page'
render = frame.render
e = frame.e
# The rows of the sample: one state of Text Input in each, first as a required field, then as an optional one.
STATES = ('default', 'icon', 'prefix', 'suffix', 'helper', 'error', 'disabled')
CURRENT = 2
SEARCH = icon('search-01', 24, 'class="text-input__icon" aria-hidden="true" focusable="false"')
HELP = icon('help-circle', 16, 'class="text-input__helper-icon" aria-hidden="true" focusable="false"', 'stroke')
COPY = {
    'ar': {
        'title': 'حقول النص',
        'text': 'عند استخدام النماذج، فإن حقول النموذج القياسية المستخدمة هي حقول نصية تُستخدم عادةً لإدخال نص قصير. حالات حقل النموذج هي الافتراضي، النشط، المركز، الخطأ، التلميح، والمعطل.',
        'note': '* المعلومات المطلوبة', 'required': 'إدخال النص الإلزامي', 'optional': 'إدخال النص الاختياري', 'placeholder': 'نص تلميحي',
        'prefix': 'نص', 'suffix': 'نص', 'help': 'نص مساعد', 'back': 'رجوع', 'next': 'التالي',
        'progress': 'خطوات النموذج', 'count': '{} من {}', 'next_step': 'التالي: {}',
        'steps': (('الخطوة الأولى', 'وصف الخطوة'), ('الخطوة الثانية', 'وصف الخطوة'), ('الخطوة الثالثة', 'وصف الخطوة')),
    },
    'en': {
        'title': 'Text Fields',
        'text': 'When using forms, the standard form fields used are text fields which are typically used for short text input. Statuses of the form field are default, active, focused, error, hint, and disabled',
        'note': '* Required information', 'required': 'Mandatory Text Input', 'optional': 'Optional Text Input', 'placeholder': 'Entered text',
        'prefix': 'Prefix', 'suffix': 'Suffix', 'help': 'Help Text', 'back': 'Back', 'next': 'Next',
        'progress': 'Form steps', 'count': '{} of {}', 'next_step': 'Next: {}',
        'steps': (('Step One', 'this is step description'), ('Step Two', 'this is step description'), ('Step Three', 'this is step description')),
    },
}


def field(name, label, placeholder, *, required=False, search=False, prefix='', suffix='', helper='', error=False, disabled=False):
    """One Text Input. prefix, suffix and helper are texts; each is connected to the input for screen readers."""
    described = [f'{name}-{part}' for part, text in (('prefix', prefix), ('suffix', suffix), ('help', helper)) if text]
    attributes = ''.join((
        ' required aria-required="true"' if required else '', f' aria-describedby="{" ".join(described)}"' if described else '',
        ' aria-invalid="true"' if error else '', ' disabled' if disabled else ''))
    affix = lambda part, text: f'<div class="input-affix input-affix--text input-affix--solid" id="{name}-{part}" aria-hidden="true"><span class="input-affix__text">{e(text)}</span></div>' if text else ''
    mark = '<span class="label__required" aria-hidden="true">*</span> ' if required else ''
    return (f'<div class="text-input text-input--label-semibold{" text-input--error" if error else ""}{" text-input--disabled" if disabled else ""}">'
            f'<label class="text-input__label" for="{name}">{mark}{e(label)}</label>'
            f'<div class="text-input__field">{affix("prefix", prefix)}<div class="text-input__inner">'
            + (SEARCH if search else '')
            + f'<input class="text-input__input" type="text" id="{name}" name="{name}" placeholder="{e(placeholder)}"{attributes}></div>{affix("suffix", suffix)}</div>'
            + (f'<p class="text-input__helper" id="{name}-help">{HELP}{e(helper)}</p>' if helper else '')
            + '</div>')


def sample_row(state, copy):
    """The same state twice, as in Figma: a required field and an optional one."""
    options = {'search': state == 'icon', 'prefix': copy['prefix'] if state == 'prefix' else '', 'suffix': copy['suffix'] if state == 'suffix' else '',
               'helper': copy['help'] if state in ('helper', 'error') else '', 'error': state == 'error', 'disabled': state == 'disabled'}
    return '<div class="form-page-row">\n' + '\n'.join(
        field(f'{state}-{kind}', copy[kind], copy['placeholder'], required=kind == 'required', **options) for kind in ('required', 'optional')) + '\n</div>\n'


def progress(steps, current, copy):
    """Progress Indicator; below 768px it shows the Radial Stepper of the same step. steps: ((title, description), …)."""
    if not 1 <= current <= len(steps):
        raise ValueError(f'There is no step {current} in {len(steps)} steps')
    items = ''.join(render('final/components/progress-indicator/item.html', {
        'index': index, 'title': title, 'description': description,
        'state_class': 'is-complete' if index < current else 'is-current' if index == current else '',
        'current_attribute': ' aria-current="step"' if index == current else '',
    }, ('current_attribute',)) for index, (title, description) in enumerate(steps, 1))
    title, description = steps[current - 1]
    following = f'<p class="radial-stepper__next">{e(copy["next_step"].format(steps[current][0]))}</p>' if current < len(steps) else ''
    return render('final/components/progress-indicator/radial.html', {
        'label': copy['progress'], 'items': items, 'current_index': current, 'total': len(steps), 'count': copy['count'].format(current, len(steps)),
        'current_title': title, 'current_description': description, 'next': following}, ('items', 'next'))


def body(lang, page):
    copy = COPY[lang]
    crumbs = render_breadcrumb([{'label': frame.SITE[lang]['home'], 'href': '#main'}, {'label': copy['title'], 'current': True}], render, navigation_label=frame.SITE[lang]['crumbs'])
    return (f'<div class="t-container form-page-layout">\n{crumbs}\n{progress(copy["steps"], CURRENT, copy)}'
            f'<div class="form-page-main">\n<h1 id="form-title">{e(copy["title"])}</h1>\n<p>{e(copy["text"])}</p>\n'
            f'<form class="form-page-form" action="{page}" method="get" aria-labelledby="form-title">\n<p class="form-page-note">{e(copy["note"])}</p>\n'
            f'<div class="form-page-fields">\n{"".join(sample_row(state, copy) for state in STATES)}</div>\n'
            f'<div class="form-page-actions"><a class="btn btn--secondary-outline" href="#main"><span class="btn__text">{e(copy["back"])}</span></a>'
            f'<button class="btn btn--primary" type="submit"><span class="btn__text">{e(copy["next"])}</span></button></div>\n</form>\n</div>\n</div>')


def main():
    frame.write_runtime()
    for lang, suffix, other in (('ar', '', '-en'), ('en', '-en', '')):
        page = f'form{suffix}.html'
        frame.write_site_page(BASE, 'form' + suffix, COPY[lang]['title'], body(lang, page), lang, f'form{other}.html', modified=False,
                              components=('input-affix', 'label', 'progress-indicator', 'radial-stepper'), styles=('../form-page.css',), body_class='form-page')
    frame.write_gallery(BASE, 'قالب النموذج')


if __name__ == '__main__':
    main()
