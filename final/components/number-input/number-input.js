/* Number Input: increase and decrease buttons on top of the native number input. */
(() => {
  const mounted = new WeakMap();
  const EPSILON = 1e-9;
  const growsInCss = window.CSS && CSS.supports('field-sizing', 'content');

  function mount(root) {
    if (mounted.has(root)) return mounted.get(root);
    const input = root.querySelector('.number-input__input');
    const buttons = {
      1: root.querySelector('[data-number-step="up"]'),
      '-1': root.querySelector('[data-number-step="down"]'),
    };
    if (!input || !buttons[1] || !buttons[-1]) return null;

    const number = (value, fallback) => (value === '' || value === null || Number.isNaN(Number(value)) ? fallback : Number(value));

    // The next value in a direction, or null at the limit. Steps start at min, like the native control.
    const next = direction => {
      const min = number(input.min, -Infinity);
      const max = number(input.max, Infinity);
      const step = Math.max(number(input.step, 1), 0) || 1;
      const value = Number.isNaN(input.valueAsNumber) ? 0 : input.valueAsNumber;
      const base = Number.isFinite(min) ? min : number(input.getAttribute('value'), 0);
      if (value < min) return direction > 0 ? min : null;
      if (value > max) return direction < 0 ? base + Math.floor((max - base) / step + EPSILON) * step : null;
      if (input.step === 'any') return value + direction > max || value + direction < min ? null : value + direction;
      const position = (value - base) / step;
      const target = base + (direction > 0 ? Math.floor(position + EPSILON) + 1 : Math.ceil(position - EPSILON) - 1) * step;
      return target < min - EPSILON || target > max + EPSILON ? null : target;
    };

    const decimals = value => (String(value).split('.')[1] || '').length;
    const text = value => {
      if (!Number.isInteger(value)) {
        const places = Math.max(decimals(input.step), decimals(input.min), decimals(input.value), decimals(input.getAttribute('value') || ''));
        return String(Number(value.toFixed(Math.min(places, 20) || 10)));
      }
      return String(value);
    };

    const update = () => {
      const locked = input.disabled || input.readOnly;
      for (const direction of [1, -1]) {
        const button = buttons[direction];
        const disabled = locked || next(direction) === null;
        // A disabled button drops keyboard focus; hand it to the field.
        if (disabled && !button.disabled && !locked && button.matches(':focus-visible')) input.focus();
        if (button.disabled !== disabled) button.disabled = disabled;
      }
      if (!growsInCss) input.style.inlineSize = input.value ? `calc(${input.value.length}ch + 2 * var(--number-input-padding-inline))` : '';
    };

    const step = direction => {
      const target = input.disabled || input.readOnly ? null : next(direction);
      if (target === null) return;
      input.value = text(target);
      input.dispatchEvent(new Event('input', {bubbles: true}));
      input.dispatchEvent(new Event('change', {bubbles: true}));
      root.dispatchEvent(new CustomEvent('number-input:change', {bubbles: true, detail: {value: input.valueAsNumber}}));
    };

    buttons[1].addEventListener('click', () => step(1));
    buttons[-1].addEventListener('click', () => step(-1));
    input.addEventListener('input', update);
    input.addEventListener('change', update);
    if (input.form) input.form.addEventListener('reset', () => setTimeout(update));
    new MutationObserver(update).observe(input, {attributes: true, attributeFilter: ['disabled', 'readonly', 'min', 'max', 'step', 'value']});

    const instance = {input, step, update};
    mounted.set(root, instance);
    update();
    return instance;
  }

  const init = () => document.querySelectorAll('[data-number-input]').forEach(root => mount(root));
  window.PlatformNumberInput = {mount};
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init);
  else init();
})();
