"""Filter controls for listing pages, composed from Text Input and Select."""
import html


def filter_query(label, field_id='filter-query'):
    """Search field that content-collections.js reads through data-filter-query."""
    return ('<div class="text-input"><label class="text-input__label" for="{id}">{label}</label>'
            '<div class="text-input__field"><div class="text-input__inner"><input class="text-input__input" type="search" id="{id}" '
            'autocomplete="off" data-filter-query></div></div></div>').format(id=html.escape(field_id, quote=True), label=html.escape(label))


def filter_select(label, attribute, options, field_id=None, all_label='الكل'):
    """Select from (value, text) pairs. all_label=None leaves out the empty first option."""
    field_id = field_id or attribute.removeprefix('data-')
    items = ([] if all_label is None else [('', all_label)]) + list(options)
    return ('<div class="text-input select-input"><label class="text-input__label" for="{id}">{label}</label>'
            '<div class="text-input__field"><div class="text-input__inner"><select class="text-input__input select-input__control" id="{id}" {attribute}>{options}</select>'
            '<img class="select-input__chevron" src="final/components/select/assets/chevron.svg" alt="" width="14" height="8"></div></div></div>').format(
        id=html.escape(field_id, quote=True), label=html.escape(label), attribute=attribute,
        options=''.join('<option value="{}">{}</option>'.format(html.escape(value, quote=True), html.escape(text)) for value, text in items))
