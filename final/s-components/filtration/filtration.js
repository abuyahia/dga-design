/* Filtration: opens the panel, counts and lists filters, clears them, reveals
   and searches options, and drives the range slider. The panel is a GET form,
   so filtering works without this file. */
(function () {
  'use strict';

  var FIELDS = 'input[name], select[name], textarea[name]';
  var mounted = new WeakSet();

  function all(root, selector) { return [].slice.call(root.querySelectorAll(selector)); }

  function text(node) {
    if (!node) return '';
    var copy = node.cloneNode(true);
    all(copy, '.filtration__count, svg, [hidden]').forEach(function (part) { part.remove(); });
    return copy.textContent.replace(/\s+/g, ' ').trim();
  }

  function fold(value) {
    return value.normalize('NFKD').replace(/[\u0300-\u036f\u0640\u064b-\u0655]/g, '').toLowerCase().trim();
  }

  function mountFiltration(root) {
    var form = root.querySelector('form.filtration__panel');
    if (!form || mounted.has(root)) return;
    mounted.add(root);

    var trigger = root.querySelector('.filtration__trigger');
    var results = root.querySelector('.filtration__results');
    var chipTemplate = results && results.querySelector('template');
    var overlay = root.classList.contains('filtration--overlay');
    var draft = [];
    var applied = [];

    /* ── Reading the form ── */

    function groupName(field) {
      var group = field.closest('[role="group"], [role="radiogroup"]');
      var id = group && group.getAttribute('aria-labelledby');
      return id ? text(document.getElementById(id.split(' ')[0])) : '';
    }

    function fieldName(field) {
      return field.dataset.filtrationName || text(field.labels && field.labels[0]) || groupName(field);
    }

    function read() {
      var list = [];
      all(form, FIELDS).forEach(function (field) {
        if (field.disabled || field.type === 'hidden' || field.type === 'range' || field.closest('.date-picker')) return;
        if (field.type === 'checkbox' || field.type === 'radio') {
          if (field.checked && field.value) list.push({ name: fieldName(field), fields: [field] });
        } else if (field.value.trim()) {
          list.push({ name: fieldName(field) + ': ' + field.value.trim(), fields: [field] });
        }
      });
      all(form, '.date-picker').forEach(function (picker) {
        var pair = all(picker, '.date-picker__input');
        var values = pair.filter(function (field) {
          return !field.disabled && sentDate(field);
        }).map(function (field) { return field.value.trim(); });
        if (values.length) list.push({ name: fieldName(pair[0]) + ': ' + values.join(' – '), fields: pair });
      });
      all(form, '.slider').forEach(function (slider) {
        var pair = all(slider, 'input[type="range"]');
        if (!pair.length || pair[0].disabled) return;
        var values = pair.map(numberOf).sort(function (a, b) { return a - b; });
        var moved = pair.length > 1
          ? values[0] !== +pair[0].min || values[1] !== +pair[0].max
          : values[0] !== +pair[0].min;
        if (moved) list.push({ name: groupName(pair[0]) + ': ' + values.join(' – '), fields: pair });
      });
      return list.sort(function (a, b) {
        return a.fields[0].compareDocumentPosition(b.fields[0]) & Node.DOCUMENT_POSITION_FOLLOWING ? -1 : 1;
      });
    }

    function numberOf(field) { return +field.value; }

    /* Date Picker sends the date in a hidden field after the text field. A date
       it refused is not sent, so it is not a filter. */
    function sentDate(field) {
      var hidden = field.nextElementSibling;
      return hidden && hidden.type === 'hidden' ? hidden.value : field.value.trim();
    }

    function emptyDate(picker) {
      if (window.PlatformDatePicker) window.PlatformDatePicker.mount(picker).setValue('');
      else all(picker, '.date-picker__input').forEach(function (field) { field.value = ''; });
    }

    function empty(field) {
      var picker = field.closest('.date-picker');
      if (picker) emptyDate(picker);
      else if (field.type === 'checkbox') field.checked = false;
      else if (field.type === 'radio') {
        var any = all(form, 'input[type="radio"]').filter(function (item) {
          return item.name === field.name && !item.value;
        })[0];
        if (any) any.checked = true; else field.checked = false;
      } else if (field.type === 'range') {
        field.value = field.classList.contains('slider__input--end') ? field.max : field.min;
      } else field.value = '';
    }

    /* ── Showing the state ── */

    function sync() {
      draft = read();
      all(form, '[data-filtration-count]').forEach(function (node) {
        node.textContent = '(' + draft.length + ')';
        node.hidden = !draft.length;
      });
      all(form, '[data-filtration-selected]').forEach(function (node) {
        var section = node.closest('.filtration__section');
        var count = draft.filter(function (item) { return section.contains(item.fields[0]); }).length;
        var pattern = count === 1 && node.dataset.one ? node.dataset.one : node.dataset.filtrationSelected;
        node.textContent = (pattern || '({n})').replace('{n}', count);
        node.hidden = !count;
      });
      all(form, '.slider--range').forEach(paint);
    }

    function showApplied() {
      applied = draft.slice();
      if (!chipTemplate) return;
      all(results, 'li').forEach(function (item) { item.remove(); });
      applied.forEach(function (filter) {
        var chip = chipTemplate.content.cloneNode(true);
        var button = chip.querySelector('button');
        chip.querySelector('.chip__label').textContent = filter.name;
        button.setAttribute('aria-label', (results.dataset.removeLabel || 'Remove {name}').replace('{name}', filter.name));
        button.addEventListener('click', function () { remove(filter); });
        results.appendChild(chip);
      });
      results.hidden = !applied.length;
    }

    function emit(name, detail) {
      root.dispatchEvent(new CustomEvent('filtration:' + name, { bubbles: true, detail: detail }));
    }

    function changed(reason) {
      sync();
      emit('change', { reason: reason, count: draft.length });
    }

    function remove(filter) {
      var index = applied.indexOf(filter);
      filter.fields.forEach(empty);
      changed('remove');
      /* The browser can only show its message on a field that is visible. */
      var valid = form.checkValidity();
      if (!valid) setOpen(true);
      form.requestSubmit();
      if (!valid) return;
      var buttons = all(results, 'button');
      var next = buttons[Math.min(index, buttons.length - 1)] || trigger;
      if (next) next.focus();
    }

    /* ── Open and close ── */

    function isOpen() { return !form.hidden; }

    function setOpen(open, focusTrigger) {
      if (open === isOpen()) return;
      form.hidden = !open;
      trigger.setAttribute('aria-expanded', String(open));
      if (focusTrigger) trigger.focus();
      emit('toggle', { expanded: open });
    }

    if (trigger) {
      var startOpen = root.hasAttribute('data-open');
      form.hidden = !startOpen;
      trigger.hidden = false;
      trigger.setAttribute('aria-expanded', String(startOpen));
      if (form.id) trigger.setAttribute('aria-controls', form.id);
      trigger.addEventListener('click', function () { setOpen(!isOpen()); });
    }

    if (trigger && overlay) {
      /* A press on a label then keeps the focus in the panel. Without this it goes to a
         focusable ancestor, such as <main tabindex="-1">, and the panel would close. */
      form.tabIndex = -1;
      document.addEventListener('keydown', function (event) {
        if (event.key !== 'Escape' || event.defaultPrevented || !isOpen()) return;
        /* The first Escape in a filled search field only empties that field. */
        if (event.target.type === 'search' && event.target.value) return;
        setOpen(false, true);
      });
      document.addEventListener('pointerdown', function (event) {
        if (isOpen() && !root.contains(event.target)) setOpen(false);
      });
      root.addEventListener('focusout', function (event) {
        if (isOpen() && event.relatedTarget && !root.contains(event.relatedTarget)) setOpen(false);
      });
    }

    /* ── Changes, clear and apply ── */

    form.addEventListener('input', function (event) {
      if (event.target.closest('[data-filtration-search]')) search(event.target);
      else sync();
    });
    form.addEventListener('change', function (event) {
      if (event.target.closest('[data-filtration-search]')) return;
      /* A mounted Date Picker reports its own changes, below. */
      if (event.target.matches('.date-picker__input:not([name])')) return;
      changed('input');
    });
    ['date-picker:change', 'date-picker:invalid'].forEach(function (name) {
      form.addEventListener(name, function () { changed('input'); });
    });
    form.addEventListener('reset', function (event) {
      event.preventDefault();
      all(form, FIELDS).forEach(function (field) {
        if (!field.disabled && field.type !== 'hidden' && !(field.type === 'radio' && !field.checked)) empty(field);
      });
      all(form, '.date-picker').forEach(function (picker) {
        if (!picker.querySelector('.date-picker__input:disabled')) emptyDate(picker);
      });
      changed('clear');
    });
    /* A page that filters without reloading cancels submit. This listener is on
       the document, so it runs after the page's own listeners on the form. */
    document.addEventListener('submit', function (event) {
      if (event.target !== form || !event.defaultPrevented) return;
      showApplied();
      if (overlay && trigger && isOpen()) setOpen(false, true);
    });

    /* ── Long lists: "show more" and search ── */

    function apply(section) {
      var field = section.querySelector('[data-filtration-search] input');
      var more = section.querySelector('[data-filtration-more]');
      var query = field ? fold(field.value) : '';
      var limit = more && !section.hasAttribute('data-expanded') ? +more.dataset.filtrationMore : Infinity;
      var rows = all(section, '.filtration__options > li');
      var shown = 0;
      rows.forEach(function (row, index) {
        row.hidden = query ? fold(text(row)).indexOf(query) < 0 : index >= limit;
        if (!row.hidden) shown += 1;
      });
      if (more) {
        var rest = rows.length - limit;
        more.hidden = Boolean(query) || !(rest > 0);
        var number = more.querySelector('[data-filtration-rest]');
        if (number && rest > 0 && rest !== Infinity) number.textContent = rest;
      }
      var none = section.querySelector('.filtration__empty');
      if (none) none.hidden = shown > 0;
    }

    function search(field) { apply(field.closest('.filtration__section')); }

    all(form, '.filtration__section').forEach(function (section) {
      var box = section.querySelector('[data-filtration-search]');
      var more = section.querySelector('[data-filtration-more]');
      if (box) {
        box.hidden = false;
        box.addEventListener('keydown', function (event) { if (event.key === 'Enter') event.preventDefault(); });
      }
      if (more) more.addEventListener('click', function () {
        section.setAttribute('data-expanded', '');
        apply(section);
        var first = all(section, '.filtration__options > li')[+more.dataset.filtrationMore];
        var control = first && first.querySelector('input:not(:disabled)');
        if (control) control.focus();
      });
      if (box || more) apply(section);
    });

    /* ── Range slider (see the Slider contract) ── */

    function paint(slider) {
      var pair = all(slider, 'input[type="range"]');
      var values = pair.map(numberOf);
      var low = Math.min.apply(null, values);
      var high = Math.max.apply(null, values);
      var min = +pair[0].min;
      var span = +pair[0].max - min;
      var fill = slider.querySelector('.slider__fill');
      fill.style.setProperty('--fill-start', (low - min) / span * 100 + '%');
      fill.style.setProperty('--fill-end', (high - min) / span * 100 + '%');
      /* Keep the lower thumb reachable when both sit at the upper end. */
      pair[1].style.zIndex = low > min + span / 2 ? '1' : '';
      all(slider, '.slider__value').forEach(function (node, index) { node.textContent = index ? high : low; });
    }

    all(form, '.slider--range').forEach(function (slider) {
      var wrap = slider.querySelector('.slider__control-wrap');
      var pair = all(slider, 'input[type="range"]');
      var active = null;
      /* Thumbs may not cross: the value of one stops at the other. */
      pair.forEach(function (field, index) {
        field.addEventListener('input', function () {
          var other = +pair[1 - index].value;
          if (index ? +field.value < other : +field.value > other) field.value = other;
        });
      });
      function follow(event) {
        var box = wrap.getBoundingClientRect();
        var ratio = (event.clientX - box.left) / box.width;
        if (getComputedStyle(wrap).direction === 'rtl') ratio = 1 - ratio;
        var value = +pair[0].min + ratio * (+pair[0].max - +pair[0].min);
        if (!active) active = value < (+pair[0].value + +pair[1].value) / 2 ? pair[0] : pair[1];
        active.value = value;
        active.dispatchEvent(new Event('input', { bubbles: true }));
      }
      wrap.addEventListener('pointerdown', function (event) {
        if (event.target !== wrap || event.button !== 0 || pair[0].disabled) return;
        event.preventDefault();
        wrap.setPointerCapture(event.pointerId);
        follow(event);
        active.focus();
      });
      wrap.addEventListener('pointermove', function (event) { if (active) follow(event); });
      wrap.addEventListener('lostpointercapture', function () {
        if (active) active.dispatchEvent(new Event('change', { bubbles: true }));
        active = null;
      });
    });

    /* The values the page loaded with are the applied filters. */
    sync();
    showApplied();
  }

  function mount(scope) {
    var root = scope || document;
    if (root.matches && root.matches('[data-filtration]')) mountFiltration(root);
    all(root, '[data-filtration]').forEach(mountFiltration);
  }

  window.PlatformFiltration = { mount: mount };
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', function () { mount(); });
  else mount();
}());
