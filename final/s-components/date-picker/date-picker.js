/* Date Picker: builds the calendar, keeps the fields and the value together.
   Dates are kept as whole days since 1970 in UTC, so time zones cannot move them. */
(() => {
  const mounted = new WeakMap();
  const DAY = 864e5;
  let count = 0;

  const STRINGS = {
    en: {open: 'Choose date', previous: 'Previous month', next: 'Next month', year: 'Year', start: 'Start date', end: 'End date', apply: 'Submit', cancel: 'Cancel', invalid: 'Enter a valid date.', presets: 'QUICK OPTION',
      'today': 'Today', 'this-week': 'This week', 'last-week': 'Last week', 'this-month': 'This month', 'last-month': 'Last month', 'last-3-months': 'Last 3 months', 'last-7-days': 'Last 7 days', 'last-30-days': 'Last 30 days', 'last-90-days': 'Last 90 days'},
    ar: {open: 'اختر التاريخ', previous: 'الشهر السابق', next: 'الشهر التالي', year: 'السنة', start: 'تاريخ البداية', end: 'تاريخ النهاية', apply: 'تأكيد', cancel: 'إلغاء', invalid: 'أدخل تاريخا صحيحا.', presets: 'خيارات سريعة',
      'today': 'اليوم', 'this-week': 'هذا الأسبوع', 'last-week': 'الأسبوع الماضي', 'this-month': 'هذا الشهر', 'last-month': 'الشهر الماضي', 'last-3-months': 'آخر 3 أشهر', 'last-7-days': 'آخر 7 أيام', 'last-30-days': 'آخر 30 يوما', 'last-90-days': 'آخر 90 يوما'},
  };

  const icon = (box, path) => `<svg viewBox="${box}" fill="none" aria-hidden="true" focusable="false"><path d="${path}" fill="currentColor" fill-rule="evenodd" clip-rule="evenodd"/></svg>`;
  const ICONS = {
    previous: icon('8 8 24 24', 'M11.2504 19.9997C11.2504 20.3732 11.4161 20.7198 11.5729 20.98C11.7422 21.2609 11.9699 21.5508 12.2196 21.8335C12.7206 22.4005 13.3743 23.0095 14.0087 23.5604C14.6468 24.1145 15.2827 24.6247 15.7577 24.9955C15.9956 25.1812 16.1941 25.3326 16.3335 25.4379C16.4032 25.4906 16.4582 25.5318 16.496 25.56L16.5396 25.5923L16.5511 25.6009L16.5551 25.6039C16.8886 25.8495 17.3586 25.7786 17.6042 25.4451C17.8499 25.1116 17.7787 24.6422 17.4452 24.3965L17.4325 24.3871L17.3925 24.3573C17.357 24.3309 17.3046 24.2917 17.2376 24.241C17.1036 24.1398 16.9115 23.9932 16.6806 23.813C16.2182 23.4521 15.6041 22.9592 14.9922 22.4278C14.3765 21.8932 13.7802 21.3344 13.3437 20.8403C13.3161 20.8091 13.2894 20.7784 13.2636 20.7482L28.0004 20.7482C28.4147 20.7482 28.7504 20.4124 28.7504 19.9982C28.7504 19.584 28.4147 19.2482 28.0004 19.2482L13.2661 19.2482C13.2912 19.219 13.317 19.1893 13.3437 19.159C13.7802 18.665 14.3765 18.1061 14.9922 17.5716C15.6041 17.0402 16.2181 16.5473 16.6806 16.1863C16.9114 16.0062 17.1036 15.8596 17.2376 15.7583C17.3046 15.7077 17.357 15.6685 17.3925 15.6421L17.4325 15.6123L17.4452 15.6029C17.7787 15.3572 17.8499 14.8877 17.6042 14.5542C17.3586 14.2207 16.8886 14.1498 16.5551 14.3955L16.5511 14.3985L16.5396 14.407L16.496 14.4394C16.4582 14.4676 16.4032 14.5088 16.3335 14.5614C16.1941 14.6668 15.9956 14.8182 15.7577 15.0039C15.2826 15.3747 14.6468 15.8849 14.0087 16.439C13.3743 16.9898 12.7206 17.5988 12.2196 18.1659C11.9699 18.4486 11.7422 18.7385 11.5729 19.0193C11.417 19.278 11.2524 19.622 11.2504 19.993'),
    next: icon('8 8 24 24', 'M28.7496 19.9996C28.7496 19.6261 28.5839 19.2795 28.4271 19.0193C28.2578 18.7384 28.0301 18.4485 27.7804 18.1658C27.2794 17.5988 26.6257 16.9898 25.9914 16.4389C25.3533 15.8848 24.7174 15.3746 24.2423 15.0038C24.0044 14.8181 23.806 14.6667 23.6665 14.5614C23.5968 14.5087 23.5418 14.4675 23.504 14.4393L23.4604 14.407L23.4489 14.3984L23.4449 14.3954C23.1114 14.1498 22.6414 14.2207 22.3958 14.5542C22.1501 14.8877 22.2213 15.3571 22.5548 15.6028L22.5675 15.6122L22.6076 15.642C22.643 15.6684 22.6954 15.7076 22.7624 15.7583C22.8964 15.8595 23.0886 16.0061 23.3194 16.1863C23.7819 16.5472 24.396 17.0401 25.0079 17.5715C25.6235 18.1061 26.2198 18.6649 26.6563 19.159C26.6839 19.1902 26.7106 19.2209 26.7364 19.2511L11.9996 19.2511C11.5854 19.2511 11.2496 19.5869 11.2496 20.0011C11.2496 20.4153 11.5854 20.7511 11.9996 20.7511L26.7339 20.7511C26.7089 20.7803 26.683 20.81 26.6563 20.8403C26.2198 21.3343 25.6235 21.8932 25.0079 22.4277C24.396 22.9591 23.7819 23.452 23.3194 23.813C23.0886 23.9931 22.8964 24.1397 22.7624 24.241C22.6954 24.2916 22.643 24.3308 22.6076 24.3572L22.5675 24.387L22.5548 24.3964C22.2213 24.6421 22.1501 25.1116 22.3958 25.4451C22.6414 25.7786 23.1114 25.8495 23.4449 25.6038L23.4489 25.6008L23.4604 25.5923L23.504 25.5599C23.5418 25.5317 23.5968 25.4905 23.6666 25.4379C23.806 25.3325 24.0044 25.1811 24.2423 24.9954C24.7174 24.6246 25.3533 24.1144 25.9914 23.5603C26.6257 23.0095 27.2794 22.4005 27.7804 21.8334C28.0301 21.5507 28.2578 21.2608 28.4271 20.98C28.583 20.7213 28.7476 20.3773 28.7496 20.0063'),
    chevron: icon('0 0 16 16', 'M4.40248 5.70352C4.48374 5.81111 4.72634 6.13227 4.87083 6.31741C5.16021 6.68822 5.55561 7.18094 5.98215 7.67221C6.41085 8.16595 6.86119 8.64681 7.26126 9.00031C7.46187 9.17756 7.63809 9.31225 7.78351 9.39992C7.92028 9.48237 8.00107 9.49951 8.00107 9.49951C8.00107 9.49951 8.07949 9.48236 8.21625 9.39992C8.36167 9.31225 8.53789 9.17757 8.7385 9.00031C9.13858 8.64682 9.58892 8.16595 10.0176 7.6722C10.4441 7.18093 10.8396 6.6882 11.1289 6.31739C11.2734 6.13224 11.5157 5.81154 11.5969 5.70395C11.7607 5.4816 12.074 5.43365 12.2964 5.5974C12.5187 5.76116 12.5662 6.07415 12.4025 6.2965L12.4013 6.29806C12.3162 6.41077 12.0648 6.74363 11.9173 6.93261C11.6214 7.3118 11.2144 7.81907 10.7727 8.32781C10.3332 8.83406 9.84938 9.35319 9.40064 9.74969C9.17684 9.94744 8.94998 10.1253 8.73253 10.2563C8.52882 10.3791 8.27089 10.5 7.99988 10.5C7.72887 10.5 7.47095 10.3791 7.26723 10.2563C7.04979 10.1252 6.82293 9.94744 6.59913 9.74969C6.15038 9.35319 5.6666 8.83406 5.22705 8.32782C4.78535 7.81909 4.3784 7.31182 4.08248 6.93264C3.93494 6.74359 3.68363 6.41086 3.5986 6.29828L3.59752 6.29686C3.43376 6.07451 3.48103 5.76119 3.70337 5.59743C3.92571 5.43368 4.23872 5.48119 4.40248 5.70352Z'),
    check: icon('0 0 20 20', 'M16.2648 4.96456C16.5145 5.2029 16.5237 5.59852 16.2854 5.8482L7.53539 15.0149C7.4192 15.1366 7.25883 15.2063 7.09056 15.2083C6.92229 15.2102 6.76034 15.1443 6.64135 15.0253L3.72468 12.1086C3.48061 11.8645 3.48061 11.4688 3.72468 11.2247C3.96876 10.9806 4.36449 10.9806 4.60857 11.2247L7.0729 13.689L15.3812 4.98511C15.6195 4.73542 16.0152 4.72622 16.2648 4.96456Z'),
  };

  // Element with attributes; null and false attributes are left out.
  function el(tag, attributes = {}, ...children) {
    const node = document.createElement(tag);
    for (const [name, value] of Object.entries(attributes)) {
      if (value !== null && value !== undefined && value !== false) node.setAttribute(name, value === true ? '' : value);
    }
    node.append(...children.filter(child => child !== null));
    return node;
  }

  function iconSpan(name) {
    const span = el('span', {class: 'btn__icon'});
    span.innerHTML = ICONS[name];
    return span;
  }

  /* ── Dates ─────────────────────────────────────────────────────────────── */

  const day = (year, month, date) => Date.UTC(year, month, date) / DAY;
  const parts = value => { const d = new Date(value * DAY); return {year: d.getUTCFullYear(), month: d.getUTCMonth(), date: d.getUTCDate(), weekday: d.getUTCDay()}; };
  const toISO = value => (value === null ? '' : new Date(value * DAY).toISOString().slice(0, 10));
  // A day only when year, month and date really exist (31 April does not).
  const strict = (year, month, date) => {
    const value = day(year, month - 1, date);
    const p = parts(value);
    return year >= 1000 && p.year === year && p.month === month - 1 && p.date === date ? value : null;
  };
  const fromISO = text => { const m = /^(\d{4})-(\d{2})-(\d{2})$/.exec((text || '').trim()); return m ? strict(+m[1], +m[2], +m[3]) : null; };
  const addMonths = (value, months) => {
    const p = parts(value);
    const last = parts(day(p.year, p.month + months + 1, 0)).date;
    return day(p.year, p.month + months, Math.min(p.date, last));
  };
  const monthStart = value => { const p = parts(value); return day(p.year, p.month, 1); };

  /* ── Component ─────────────────────────────────────────────────────────── */

  function mount(root) {
    if (mounted.has(root)) return mounted.get(root);
    const data = root.dataset;
    const inline = root.classList.contains('date-picker--inline');
    const inputs = [...root.querySelectorAll('.date-picker__input')];
    let host = root.querySelector('.date-picker__fields');
    if (!host) {
      if (!inline) return null;
      host = root;
    }

    const id = `date-picker-${++count}`;
    const range = 'range' in data;
    const locale = data.locale || root.closest('[lang]')?.lang || 'en';
    const strings = STRINGS[/^ar\b/i.test(locale) ? 'ar' : 'en'];
    const text = key => data[`label${key[0].toUpperCase()}${key.slice(1)}`] || strings[key];
    const formatter = options => new Intl.DateTimeFormat(locale, {...options, calendar: 'gregory', numberingSystem: 'latn', timeZone: 'UTC'});
    const say = (format, value) => format.format(new Date(value * DAY));
    const formats = {full: formatter({weekday: 'long', day: 'numeric', month: 'long', year: 'numeric'}), month: formatter({month: 'long'}), monthYear: formatter({month: 'long', year: 'numeric'}), weekday: formatter({weekday: 'long'}), short: formatter({weekday: 'short'})};
    const pattern = (data.format || 'DD/MM/YY').toUpperCase();
    const months = Math.min(Math.max(Number(data.months) || 1, 1), 2);
    const useActions = 'actions' in data && !inline;
    const presetNames = (data.presets || '').split(/[\s,]+/).filter(name => name && Object.hasOwn(strings, name) && (range || name === 'today'));
    const now = new Date();
    const localToday = day(now.getFullYear(), now.getMonth(), now.getDate());
    const weekStart = (() => {
      if (data.weekStart !== 'locale') return (Number(data.weekStart) || 0) % 7;
      const info = new Intl.Locale(locale);
      return ((info.getWeekInfo ? info.getWeekInfo() : info.weekInfo)?.firstDay || 0) % 7;
    })();

    // Read at every use, so pages can change them later.
    const today = () => fromISO(data.today) ?? localToday;
    const limit = () => ({min: fromISO(data.min) ?? -Infinity, max: fromISO(data.max) ?? Infinity});
    const isDisabled = value => {
      const {min, max} = limit();
      return value < min || value > max
        || (data.disabledDates || '').split(/[\s,]+/).includes(toISO(value))
        || (data.disabledWeekdays || '').split(/[\s,]+/).includes(String(parts(value).weekday));
    };
    const clamp = value => { const {min, max} = limit(); return Math.min(Math.max(value, min), max); };

    /* ── Text in the fields ──────────────────────────────────────────────── */

    const print = value => {
      if (value === null) return '';
      const p = parts(value);
      return pattern.replace(/YYYY|YY|MM|DD/g, key => ({YYYY: String(p.year), YY: String(p.year).slice(-2), MM: String(p.month + 1).padStart(2, '0'), DD: String(p.date).padStart(2, '0')}[key]));
    };
    // Follows the order of the format; accepts Arabic digits, any separator or none.
    const parse = typed => {
      const plain = typed.replace(/[٠-٩۰-۹]/g, digit => String(digit.charCodeAt(0) & 15)).replace(/[\u200e\u200f\u061c]/g, '').trim();
      if (fromISO(plain) !== null) return fromISO(plain);
      const order = pattern.match(/YYYY|YY|MM|DD/g) || [];
      let groups = plain.split(/[^\d]+/).filter(Boolean);
      if (groups.length === 1 && [6, 8].includes(plain.length)) {
        let at = 0;
        groups = order.map(key => { const size = key[0] === 'Y' ? plain.length - 4 : 2; at += size; return plain.slice(at - size, at); });
      }
      if (groups.length !== 3 || order.length !== 3) return null;
      const found = {};
      order.forEach((key, i) => { found[key[0]] = groups[i]; });
      if (found.D.length > 2 || found.M.length > 2 || ![2, 4].includes(found.Y.length)) return null;
      let year = Number(found.Y);
      if (found.Y.length === 2) {
        // The year closest to today, at most 20 years ahead.
        const current = parts(today()).year;
        year += Math.floor((current + 20) / 100) * 100;
        if (year > current + 20) year -= 100;
      }
      return strict(year, Number(found.M), Number(found.D));
    };

    /* ── State ───────────────────────────────────────────────────────────── */

    const saved = (data.value || '').split('/').map(fromISO);
    const initial = [0, 1].slice(0, range ? 2 : 1).map(i => saved[i] ?? (inputs[i] ? parse(inputs[i].value) : null));
    let value = [...initial];
    let draft = [...value];
    let edge = 0;
    let focused = clamp(draft[0] ?? today());
    let view = monthStart(focused);
    let opener = null;
    let quiet = false; // true while close() moves the focus itself
    const owned = new WeakSet();

    // The text field shows the date in its format; a hidden field sends it as YYYY-MM-DD.
    const hidden = inputs.map(input => {
      if (!input.name) return null;
      const field = el('input', {type: 'hidden', name: input.name});
      input.removeAttribute('name');
      input.after(field);
      return field;
    });

    const readValue = () => (range ? value.map(toISO) : toISO(value[0]));

    function mark(input, wrong) {
      if (wrong) {
        owned.add(input);
        input.setAttribute('aria-invalid', 'true');
        input.setCustomValidity(text('invalid'));
      } else if (owned.has(input)) {
        owned.delete(input);
        input.removeAttribute('aria-invalid');
        input.setCustomValidity('');
      }
    }

    function writeFields() {
      inputs.forEach((input, i) => {
        input.value = print(value[i]);
        if (hidden[i]) hidden[i].value = toISO(value[i]);
        mark(input, false);
      });
    }

    function commit(next, notify = true) {
      const changed = next.some((item, i) => item !== value[i]);
      value = [...next];
      draft = [...next];
      writeFields();
      if (changed && notify) root.dispatchEvent(new CustomEvent('date-picker:change', {bubbles: true, detail: {value: readValue()}}));
    }

    /* ── Calendar markup ─────────────────────────────────────────────────── */

    const calendars = Array.from({length: months}, (_, index) => {
      const month = el('p', {class: 'date-picker__month', id: `${id}-month-${index}`, 'aria-live': 'polite'});
      const yearText = el('span', {class: 'btn__text'});
      const yearButton = el('button', {class: 'btn btn--subtle btn--md', type: 'button', 'aria-haspopup': 'listbox', 'aria-expanded': 'false', 'aria-controls': `${id}-years-${index}`}, yearText, iconSpan('chevron'));
      const list = el('ul', {class: 'date-picker__years', id: `${id}-years-${index}`, role: 'listbox', 'aria-label': text('year'), hidden: true});
      const nav = el('div', {class: 'date-picker__nav'}, month, el('div', {class: 'date-picker__year'}, yearButton, list));
      const body = el('tbody');
      const head = el('tr');
      for (let i = 0; i < 7; i += 1) {
        const sample = day(2024, 0, 7 + weekStart + i); // 7 January 2024 is a Sunday
        const long = say(formats.weekday, sample);
        const short = /^ar\b/i.test(locale) ? long.replace(/^ال/, '') : [...say(formats.short, sample)].slice(0, 2).join('');
        head.append(el('th', {class: 'date-picker__weekday', scope: 'col', abbr: long}, short));
      }
      const grid = el('table', {class: 'date-picker__grid', role: 'grid', 'aria-multiselectable': range ? 'true' : null}, el('thead', {}, head), body);
      const item = {index, month, yearText, yearButton, list, body, grid, first: 0};
      yearButton.addEventListener('click', () => (list.hidden ? openYears(item) : closeYears(true)));
      list.addEventListener('click', event => { const option = event.target.closest('[role="option"]'); if (option) pickYear(item, Number(option.dataset.year)); });
      list.addEventListener('keydown', event => yearKeys(item, event));
      return Object.assign(item, {nav, node: el('div', {class: 'date-picker__calendar'}, nav, grid)});
    });

    const arrow = (name, step) => {
      const button = el('button', {class: 'btn btn--subtle btn--icon-only', type: 'button', 'aria-label': text(name)}, iconSpan(name));
      button.addEventListener('click', () => {
        if (button.getAttribute('aria-disabled') === 'true') return;
        moveView(step);
      });
      return button;
    };
    const previous = arrow('previous', -1);
    const next = arrow('next', 1);
    calendars[0].nav.append(previous, next);

    const presetButtons = presetNames.map(name => {
      const button = el('button', {class: 'menu__item', type: 'button', 'data-preset': name}, el('span', {class: 'menu__text'}, strings[name]));
      button.addEventListener('click', () => {
        if (button.getAttribute('aria-disabled') !== 'true') pickPreset(name);
      });
      return button;
    });
    const presets = presetButtons.length
      ? el('div', {class: 'date-picker__presets', role: 'group', 'aria-labelledby': `${id}-presets`}, el('p', {class: 'date-picker__presets-label', id: `${id}-presets`}, text('presets')), ...presetButtons)
      : null;

    let actions = null;
    if (useActions) {
      const cancel = el('button', {class: 'btn btn--secondary-outline', type: 'button', 'data-date-picker-cancel': true}, el('span', {class: 'btn__text'}, text('cancel')));
      const apply = el('button', {class: 'btn btn--neutral', type: 'button', 'data-date-picker-apply': true}, el('span', {class: 'btn__text'}, text('apply')));
      cancel.addEventListener('click', () => close(true));
      apply.addEventListener('click', () => { commit(draft); close(true); });
      actions = el('div', {class: 'date-picker__actions'}, cancel, apply);
    }

    const popup = el('div', {class: 'date-picker__popup', id, role: inline ? 'group' : 'dialog', 'aria-label': data.labelDialog || text('open'), hidden: !inline},
      el('div', {class: 'date-picker__body'}, presets, el('div', {class: 'date-picker__calendars'}, ...calendars.map(item => item.node))), actions);

    const layered = !inline && typeof popup.showPopover === 'function';
    if (layered) popup.popover = 'manual';

    /* ── Drawing ─────────────────────────────────────────────────────────── */

    function drawDay(value_, item, firstDay, lastDay) {
      const [start, end = null] = draft;
      const isStart = value_ === start;
      const isEnd = range && value_ === end;
      const outside = value_ < firstDay || value_ > lastDay;
      const disabled = isDisabled(value_);
      const spread = range && start !== null && end !== null && end > start;
      const place = !spread || value_ < start || value_ > end ? null : isStart ? 'start' : isEnd ? 'end' : 'middle';
      const prefix = range && isStart ? `${text('start')}, ` : isEnd ? `${text('end')}, ` : '';
      const button = el('button', {
        class: 'date-picker__day', type: 'button', tabindex: '-1', 'data-date': toISO(value_),
        'aria-label': prefix + say(formats.full, value_),
        'aria-current': value_ === today() ? 'date' : null,
        'aria-disabled': disabled ? 'true' : null,
        'data-selected': isStart || isEnd, 'data-outside': outside,
      }, el('span', {class: 'date-picker__date'}, String(parts(value_).date)));
      return el('td', {class: 'date-picker__cell', role: 'gridcell', 'aria-selected': isStart || isEnd || place ? 'true' : 'false', 'data-range': place}, button);
    }

    function draw() {
      const {min, max} = limit();
      for (const item of calendars) {
        const first = addMonths(view, item.index);
        const last = addMonths(first, 1) - 1;
        item.first = first;
        const from = first - ((parts(first).weekday - weekStart + 7) % 7);
        item.month.textContent = say(formats.month, first);
        item.yearText.textContent = String(parts(first).year);
        item.yearButton.setAttribute('aria-label', `${text('year')}: ${parts(first).year}`);
        item.grid.setAttribute('aria-label', say(formats.monthYear, first));
        item.body.replaceChildren(...Array.from({length: 6}, (_, week) => el('tr', {}, ...Array.from({length: 7}, (__, i) => drawDay(from + week * 7 + i, item, first, last)))));
      }
      previous.setAttribute('aria-disabled', String(view <= min));
      next.setAttribute('aria-disabled', String(addMonths(view, months) > max));
      for (const button of presetButtons) {
        const dates = presetRange(button.dataset.preset);
        button.setAttribute('aria-disabled', String(dates.some(isDisabled)));
      }
      const target = dayButton(focused);
      if (target) target.tabIndex = 0;
    }

    // Two months can show the same day; the one inside its own month wins.
    function dayButton(target) {
      const found = [...popup.querySelectorAll(`[data-date="${toISO(target)}"]`)];
      return found.find(button => !('outside' in button.dataset)) || found[0] || null;
    }

    function show(target) {
      focused = clamp(target);
      const first = monthStart(focused);
      if (first < view) view = first;
      else if (first >= addMonths(view, months)) view = addMonths(first, 1 - months);
      draw();
    }

    function focusDay(target) {
      show(target);
      dayButton(focused)?.focus();
    }

    function moveView(step) {
      const {min, max} = limit();
      const target = addMonths(view, step);
      if (addMonths(target, 1) - 1 < min || target > max) return;
      view = target;
      // Keep one focusable day in the visible months.
      if (focused < view || focused >= addMonths(view, months)) focused = clamp(addMonths(focused, step));
      if (focused < view || focused >= addMonths(view, months)) focused = clamp(view);
      draw();
    }

    /* ── Choosing ────────────────────────────────────────────────────────── */

    function settle(done) {
      const inside = popup.contains(document.activeElement);
      if (!useActions) {
        commit(draft);
        if (done && !inline) { close(true); return; }
      }
      show(focused);
      if (inside) dayButton(focused)?.focus();
    }

    function pick(target) {
      if (isDisabled(target)) return;
      focused = target;
      if (!range) {
        draft = [target];
        settle(true);
        return;
      }
      const [start] = draft;
      if (edge === 1 && start !== null && target >= start) {
        draft = [start, target];
        edge = 0;
        settle(true);
      } else {
        draft = [target, null];
        edge = 1;
        settle(false);
      }
    }

    function presetRange(name) {
      const t = today();
      const week = t - ((parts(t).weekday - weekStart + 7) % 7);
      const month = monthStart(t);
      return {
        'today': [t, t], 'this-week': [week, week + 6], 'last-week': [week - 7, week - 1],
        'this-month': [month, addMonths(month, 1) - 1], 'last-month': [addMonths(month, -1), month - 1],
        'last-3-months': [addMonths(t, -3) + 1, t], 'last-7-days': [t - 6, t], 'last-30-days': [t - 29, t], 'last-90-days': [t - 89, t],
      }[name];
    }

    function pickPreset(name) {
      const dates = presetRange(name);
      draft = range ? dates : [dates[0]];
      edge = 0;
      focused = dates[0];
      settle(true);
    }

    /* ── Year list ───────────────────────────────────────────────────────── */

    function openYears(item) {
      closeYears(false);
      const {min, max} = limit();
      const current = parts(item.first).year;
      const from = Math.min(Number.isFinite(min) ? parts(min).year : parts(today()).year - 100, current);
      const to = Math.max(Number.isFinite(max) ? parts(max).year : parts(today()).year + 10, current);
      const options = [];
      for (let year = from; year <= to; year += 1) {
        const option = el('li', {class: 'date-picker__year-option', role: 'option', tabindex: year === current ? '0' : '-1', 'aria-selected': String(year === current), 'data-year': String(year)}, String(year));
        if (year === current) option.insertAdjacentHTML('beforeend', ICONS.check);
        options.push(option);
      }
      item.list.replaceChildren(...options);
      item.list.hidden = false;
      item.yearButton.setAttribute('aria-expanded', 'true');
      const selected = item.list.querySelector('[aria-selected="true"]');
      item.list.scrollTop = selected.offsetTop - item.list.clientHeight / 2 + selected.offsetHeight / 2;
      selected.focus({preventScroll: true});
    }

    function closeYears(refocus) {
      const item = calendars.find(entry => !entry.list.hidden);
      if (!item) return false;
      if (refocus) item.yearButton.focus();
      item.list.hidden = true;
      item.yearButton.setAttribute('aria-expanded', 'false');
      return true;
    }

    function pickYear(item, year) {
      const target = addMonths(item.first, (year - parts(item.first).year) * 12 - item.index);
      const {min, max} = limit();
      closeYears(true);
      view = Math.min(Math.max(target, Number.isFinite(min) ? monthStart(min) : target), Number.isFinite(max) ? monthStart(max) : target);
      focused = clamp(addMonths(view, 0) + Math.min(parts(focused).date, parts(addMonths(view, 1) - 1).date) - 1);
      draw();
    }

    function yearKeys(item, event) {
      const options = [...item.list.children];
      const at = options.indexOf(document.activeElement);
      const to = {ArrowDown: at + 1, ArrowUp: at - 1, PageDown: at + 7, PageUp: at - 7, Home: 0, End: options.length - 1}[event.key];
      if (event.key === 'Enter' || event.key === ' ') {
        event.preventDefault();
        if (at >= 0) pickYear(item, Number(options[at].dataset.year));
      } else if (event.key === 'Tab') {
        closeYears(true);
      } else if (to !== undefined) {
        event.preventDefault();
        event.stopPropagation();
        const target = options[Math.min(Math.max(to, 0), options.length - 1)];
        options.forEach(option => { option.tabIndex = option === target ? 0 : -1; });
        target.focus();
      }
    }

    /* ── Opening and closing ─────────────────────────────────────────────── */

    const isOpen = () => inline || !popup.hidden;
    const canOpen = input => !input || (!input.disabled && !input.readOnly);

    function place() {
      if (!layered) return;
      const style = getComputedStyle(popup);
      // The two distances come from the tokens, through real CSS properties.
      const gap = parseFloat(style.scrollMarginTop);
      const space = parseFloat(style.scrollMarginBottom);
      const width = document.documentElement.clientWidth;
      const height = window.innerHeight;
      const anchor = host.getBoundingClientRect();
      const box = popup.getBoundingClientRect();
      const rtl = style.direction === 'rtl';
      const left = Math.max(gap, Math.min(rtl ? anchor.right - box.width : anchor.left, width - gap - box.width));
      const below = anchor.bottom + space;
      const above = anchor.top - space - box.height;
      // Under the field, else over it, else as low as the window allows.
      const top = below + box.height <= height - gap ? below : above >= gap ? above : Math.max(gap, height - gap - box.height);
      popup.style.setProperty('--_popup-x', `${rtl ? left + box.width - width : left}px`);
      popup.style.setProperty('--_popup-y', `${top}px`);
    }

    function open(input = inputs[0]) {
      if (inline || !canOpen(input)) return;
      const i = Math.max(inputs.indexOf(input), 0);
      const wasOpen = !popup.hidden;
      if (!wasOpen) draft = [...value];
      opener = input || null;
      if (range) edge = i === 1 && draft[0] !== null ? 1 : 0;
      if (wasOpen) return;
      popup.hidden = false;
      if (layered) popup.showPopover();
      const base = clamp(value[i] ?? value[0] ?? today());
      focused = base;
      view = monthStart(base);
      draw();
      place();
      inputs.forEach(item => item.setAttribute('aria-expanded', 'true'));
      root.dispatchEvent(new CustomEvent('date-picker:open', {bubbles: true}));
    }

    function close(refocus) {
      if (inline || popup.hidden) return;
      closeYears(false);
      quiet = true;
      if (refocus) (opener || inputs[0])?.focus();
      quiet = false;
      if (layered) popup.hidePopover();
      popup.hidden = true;
      draft = [...value];
      inputs.forEach(item => item.setAttribute('aria-expanded', 'false'));
      root.dispatchEvent(new CustomEvent('date-picker:close', {bubbles: true}));
    }

    /* ── Events ──────────────────────────────────────────────────────────── */

    popup.addEventListener('click', event => {
      const button = event.target.closest('.date-picker__day');
      if (button && button.getAttribute('aria-disabled') !== 'true') pick(fromISO(button.dataset.date));
      if (!event.target.closest('.date-picker__year')) closeYears(false);
    });

    // A press on plain text would drop the focus, and Escape would no longer reach the calendar.
    popup.addEventListener('mousedown', event => {
      if (!inline && !event.target.closest('button, .date-picker__years')) event.preventDefault();
    });

    popup.addEventListener('keydown', event => {
      const button = event.target.closest('.date-picker__day');
      if (!button || event.altKey || event.ctrlKey || event.metaKey) return;
      const at = fromISO(button.dataset.date);
      const forward = getComputedStyle(popup).direction === 'rtl' ? -1 : 1;
      const column = (parts(at).weekday - weekStart + 7) % 7;
      const to = {
        ArrowLeft: at - forward, ArrowRight: at + forward, ArrowUp: at - 7, ArrowDown: at + 7,
        Home: at - column, End: at + 6 - column,
        PageUp: addMonths(at, event.shiftKey ? -12 : -1), PageDown: addMonths(at, event.shiftKey ? 12 : 1),
      }[event.key];
      if (to === undefined) return;
      event.preventDefault();
      focusDay(to);
    });

    root.addEventListener('keydown', event => {
      if (event.key !== 'Escape' || (inline && !calendars.some(item => !item.list.hidden)) || !isOpen()) return;
      event.preventDefault();
      event.stopPropagation();
      if (!closeYears(true)) close(true);
    });

    root.addEventListener('focusout', event => {
      if (quiet || !event.relatedTarget) return;
      if (!root.contains(event.relatedTarget)) close(false);
      else if (!event.relatedTarget.closest('.date-picker__year')) closeYears(false);
    });

    document.addEventListener('pointerdown', event => {
      if (!root.contains(event.target)) { closeYears(false); close(false); }
    });

    for (const name of ['resize', 'scroll']) {
      window.addEventListener(name, event => {
        if (!inline && !popup.hidden && !(event.target instanceof Node && popup.contains(event.target))) place();
      }, {capture: true, passive: true});
    }

    inputs.forEach((input, i) => {
      if (!inline) {
        for (const [name, content] of [['role', 'combobox'], ['aria-haspopup', 'dialog'], ['aria-expanded', 'false'], ['aria-controls', id], ['aria-autocomplete', 'none'], ['autocomplete', 'off']]) input.setAttribute(name, content);
        input.addEventListener('click', () => open(input));
        input.addEventListener('keydown', event => {
          if (event.key !== 'ArrowDown' || !canOpen(input)) return;
          event.preventDefault();
          open(input);
          focusDay(focused);
        });
        input.closest('.date-picker__field').querySelector('.date-picker__toggle')?.addEventListener('click', () => {
          if (!popup.hidden) { close(true); return; }
          open(input);
          focusDay(focused);
        });
      }
      input.addEventListener('change', () => {
        const typed = input.value.trim() === '' ? null : parse(input.value);
        const nextValue = value.map((item, at) => (at === i ? typed : item));
        const reversed = nextValue.every(item => item !== null) && nextValue[0] > nextValue[nextValue.length - 1];
        if (input.value.trim() !== '' && (typed === null || isDisabled(typed) || reversed)) {
          value[i] = null;
          draft = [...value];
          if (hidden[i]) hidden[i].value = '';
          mark(input, true);
          root.dispatchEvent(new CustomEvent('date-picker:invalid', {bubbles: true, detail: {input, text: input.value}}));
        } else {
          commit(nextValue);
        }
        if (isOpen()) show(typed ?? value[0] ?? focused);
      });
    });

    // Follow disabled and readonly when the page changes them.
    const follow = () => inputs.forEach((input, i) => {
      const toggle = input.closest('.date-picker__field').querySelector('.date-picker__toggle');
      if (toggle) toggle.disabled = !canOpen(input);
      if (hidden[i]) hidden[i].disabled = input.disabled;
    });
    const observer = new MutationObserver(follow);
    inputs.forEach(input => observer.observe(input, {attributes: true, attributeFilter: ['disabled', 'readonly']}));
    follow();

    // The page may cancel the reset, for example to empty the form instead.
    inputs[0]?.form?.addEventListener('reset', event => setTimeout(() => {
      if (event.defaultPrevented) return;
      commit(initial, false);
      if (isOpen()) draw();
    }));

    host.append(popup);
    writeFields();
    if (inline) draw();

    const api = {
      open: () => open(),
      close: () => close(false),
      get value() { return readValue(); },
      // Dates as YYYY-MM-DD; an empty text clears. No event is sent.
      setValue(...dates) {
        commit(value.map((_, i) => fromISO(dates.flat()[i])), false);
        focused = clamp(value[0] ?? today());
        view = monthStart(focused);
        if (isOpen()) draw();
      },
    };
    mounted.set(root, api);
    return api;
  }

  window.PlatformDatePicker = {mount};
  const start = () => document.querySelectorAll('[data-date-picker]').forEach(root => mount(root));
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', start);
  else start();
})();
