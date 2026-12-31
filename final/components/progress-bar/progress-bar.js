/* Keeps the drawn value, the percentage text and the ARIA values of a progress bar in step.
   PlatformProgressBar.mount(root).set({ value, state, helper, valueText }) */
(() => {
  const mounted = new WeakMap();
  const STATES = ['success', 'error'];

  function mount(root) {
    if (!root) return null;
    if (mounted.has(root)) return mounted.get(root);
    const block = root.classList.contains('progress-circle') ? 'progress-circle' : 'progress-bar';
    const bar = root.matches('[role="progressbar"]') ? root : root.querySelector('[role="progressbar"]');
    if (!bar) return null;
    const text = root.querySelector('.' + block + '__value');
    const helper = root.querySelector('.progress-bar__helper > span');
    const min = Number(bar.getAttribute('aria-valuemin') || 0);
    const max = Number(bar.getAttribute('aria-valuemax') || 100);
    let state = STATES.find(name => root.classList.contains(block + '--' + name)) || null;
    let value = Number(bar.getAttribute('aria-valuenow') || min);

    /* `state` stays as it is when it is left out; null returns to normal progress. */
    const set = (next = {}) => {
      if (Number.isFinite(next.value)) value = Math.min(max, Math.max(min, next.value));
      if ('state' in next) state = STATES.includes(next.state) ? next.state : null;
      const percent = max > min ? (value - min) / (max - min) * 100 : 0;
      const label = Math.round(percent) + '%';
      root.style.setProperty('--progress-bar-value', String(percent));
      STATES.forEach(name => root.classList.toggle(block + '--' + name, name === state));
      if (text) text.textContent = label;
      if (helper && next.helper !== undefined && helper.textContent !== next.helper) helper.textContent = next.helper;
      bar.setAttribute('aria-valuenow', String(value));
      if (next.valueText) bar.setAttribute('aria-valuetext', next.valueText);
      else if (state && helper) bar.setAttribute('aria-valuetext', label + ', ' + helper.textContent.trim());
      else if (!state || 'state' in next) bar.removeAttribute('aria-valuetext');
      const detail = { value, percent, state };
      root.dispatchEvent(new CustomEvent('progress-bar:change', { bubbles: true, detail }));
      return detail;
    };

    const instance = { set, get value() { return value; }, get state() { return state; } };
    mounted.set(root, instance);
    return instance;
  }

  const auto = () => document.querySelectorAll('[data-progress-bar]').forEach(mount);
  window.PlatformProgressBar = { mount };
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', auto);
  else auto();
})();
