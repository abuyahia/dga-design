"""Form fields of the official templates: one function for each control, built on its component.

name is both the id and the name of the control; texts are escaped here.
"""
try:
    from scripts.build_site import render
    from scripts.icons import icon
    from scripts.template_frame import e
except ImportError:
    from build_site import render
    from icons import icon
    from template_frame import e

SEARCH = icon('search-01', 24, 'class="text-input__icon" aria-hidden="true" focusable="false"')
HELP = icon('help-circle', 16, 'class="text-input__helper-icon" aria-hidden="true" focusable="false"', 'stroke')
LABEL = ' text-input--label-semibold'


def field(name, label, placeholder, *, required=False, search=False, prefix='', suffix='', helper='', error=False, disabled=False, darker=False, kind='text', attributes='', lead=''):
    """One Text Input. prefix, suffix and helper are texts; each is connected to the input for screen readers.
    darker: the gray style without a border. kind: type of the input. attributes: more of them, as markup.
    lead: markup before the input inside the field, such as country_code()."""
    described = [f'{name}-{part}' for part, text in (('prefix', prefix), ('suffix', suffix), ('help', helper)) if text]
    attributes = (' ' + attributes if attributes else '') + ''.join((
        ' required aria-required="true"' if required else '', f' aria-describedby="{" ".join(described)}"' if described else '',
        ' aria-invalid="true"' if error else '', ' disabled' if disabled else ''))
    affix = lambda part, text: f'<div class="input-affix input-affix--text input-affix--solid" id="{name}-{part}" aria-hidden="true"><span class="input-affix__text">{e(text)}</span></div>' if text else ''
    mark = '<span class="label__required" aria-hidden="true">*</span> ' if required else ''
    return (f'<div class="text-input{LABEL}{" text-input--filled-darker" if darker else ""}{" text-input--error" if error else ""}{" text-input--disabled" if disabled else ""}">'
            f'<label class="text-input__label" for="{name}">{mark}{e(label)}</label>'
            f'<div class="text-input__field">{lead}{affix("prefix", prefix)}<div class="text-input__inner">'
            + (SEARCH if search else '')
            + f'<input class="text-input__input" type="{kind}" id="{name}" name="{name}" placeholder="{e(placeholder)}"{attributes}></div>{affix("suffix", suffix)}</div>'
            + (f'<p class="text-input__helper" id="{name}-help">{HELP}{e(helper)}</p>' if helper else '')
            + '</div>')


def country_code(name, label, codes):
    """Dropdown affix with the list of the browser. codes: the first one is chosen. The mark keeps "+" at the left in Arabic."""
    options = ''.join(f'<option value="{e(code)}">\u200e{e(code)}</option>' for code in codes)
    return (f'<div class="input-affix input-affix--dropdown input-affix--solid input-affix--native"><select class="input-affix__select" name="{name}" aria-label="{e(label)}" autocomplete="tel-country-code">{options}</select>'
            f'<span class="input-affix__arrow" aria-hidden="true">{icon("arrow-down-01", 20)}</span></div>')


def select(name, label, placeholder, options):
    """placeholder: gray text of the closed list; it has no value and is not in the list. options: ((value, text), …)."""
    first = f'<option value="" selected disabled hidden>{e(placeholder)}</option>'
    return _labelled(render('final/components/select/template.html', {
        'id': name, 'name': name, 'label': label, 'options': first + ''.join(f'<option value="{e(value)}">{e(text)}</option>' for value, text in options)}, ('options',)))


def textarea(name, label, placeholder, attributes=''):
    return _labelled(render('final/components/textarea/template.html', {
        'id': name, 'name': name, 'label': label, 'placeholder': placeholder, 'attributes': ' ' + attributes if attributes else ''}, ('attributes',)))


def upload(name, label, helper, browse, remove, accept, attributes=''):
    """Single File Upload. Load file-upload.js and call PlatformFileUpload.mount with the rules of the page."""
    parts = {'success_icon': icon('feedback-success-check-container', 20, 'focusable="false"'), 'error_icon': icon('feedback-error-exclamation-container', 20, 'focusable="false"'),
             'remove_icon': icon('multiplication-sign', 16, 'aria-hidden="true" focusable="false"'), 'attributes': ' ' + attributes if attributes else ''}
    return render('final/components/file-upload/single.html', {
        'id': name, 'name': name, 'label': label, 'helper': helper, 'browse': browse, 'remove': remove, 'accept': accept, **parts}, tuple(parts))


def _labelled(markup):
    """The semibold label of the templates, added to the markup of a component."""
    return markup.replace('class="text-input ', f'class="text-input{LABEL} ', 1)
