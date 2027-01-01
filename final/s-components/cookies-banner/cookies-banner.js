/* Cookies Banner — changes between the three views and reports the choice.
   It sets no cookies: the page listens to `cookies:choice` and loads what was allowed. */
(() => {
  const mounted = new WeakMap();

  function mount(root) {
    if (mounted.has(root)) return mounted.get(root);
    const key = root.dataset.cookiesKey;
    const views = [...root.querySelectorAll('[data-cookies-view]')];
    const switches = [...root.querySelectorAll('.switch__input[name]')];
    const fixed = root.matches('.cookies-banner--fixed');
    let opener = null, choices = null;

    const notify = (type, detail) => root.dispatchEvent(new CustomEvent(type, {bubbles: true, detail}));
    /* Storage can be blocked by the browser: the banner then asks again on the next page. */
    const store = value => {
      if (!key) return;
      try { value ? localStorage.setItem(key, JSON.stringify(value)) : localStorage.removeItem(key); } catch { /* blocked */ }
    };
    const read = () => {
      if (!key) return null;
      try {
        const value = JSON.parse(localStorage.getItem(key));
        return value && typeof value === 'object' ? value : null;
      } catch { return null; }
    };
    /* Without a choice the switches go back to the markup, so a withdrawn answer is never preselected. */
    const sync = () => switches.forEach(input => { if (!input.disabled) input.checked = choices ? choices[input.name] === true : input.defaultChecked; });
    const show = (name, focus) => {
      const view = views.find(item => item.dataset.cookiesView === name) || views[0];
      views.forEach(item => { item.hidden = item !== view; });
      if (fixed) document.querySelectorAll('.cookies-banner--fixed:not([hidden])').forEach(other => { if (other !== root) other.hidden = true; });
      root.hidden = false;
      root.scrollTop = 0;
      if (!focus) return;
      const title = view.querySelector('.cookies-banner__title');
      title.tabIndex = -1;
      title.focus();
    };
    const close = () => {
      root.hidden = true;
      if (opener && opener.isConnected) opener.focus();
      opener = null;
    };
    const choose = (action, allowed) => {
      choices = Object.fromEntries(switches.map(input => [input.name, input.disabled || allowed(input)]));
      sync();
      store(choices);
      show('message', true);
      notify('cookies:choice', {action, choices: {...choices}});
    };
    const actions = {
      accept: () => choose('accept', () => true),
      reject: () => choose('reject', () => false),
      confirm: () => choose('confirm', input => input.checked),
      manage: () => show('manage', true),
      undo() {
        choices = null;
        store(null);
        sync();
        show('default', true);
        notify('cookies:undo');
      },
      close() { close(); notify('cookies:close', {choices: choices && {...choices}}); }
    };

    root.addEventListener('click', event => {
      const button = event.target.closest('[data-cookies-action]');
      if (button && root.contains(button)) actions[button.dataset.cookiesAction]?.();
    });

    const instance = {
      root,
      get choices() { return choices && {...choices}; },
      open(view = 'default', from = null) { opener = from; sync(); show(view, true); },
      close
    };
    /* A fixed banner covers the end of the page: give the page that much more room while it is visible. */
    if (fixed) new ResizeObserver(() => {
      if (root.hidden && document.querySelector('.cookies-banner--fixed:not([hidden])')) return;
      const room = root.hidden ? '' : `${root.offsetHeight}px`;
      document.documentElement.style.scrollPaddingBlockEnd = room;
      document.body.style.paddingBlockEnd = room;
    }).observe(root);
    mounted.set(root, instance);
    choices = read();
    sync();
    return instance;
  }

  /* One listener serves every button that opens a banner again, for example in the footer. */
  document.addEventListener('click', event => {
    const opener = event.target.closest('[data-cookies-open]');
    const root = opener && document.getElementById(opener.dataset.cookiesOpen);
    if (root) mount(root).open(opener.dataset.cookiesOpenView, opener);
  });

  window.PlatformCookies = {mount};
  /* A banner with a key asks once. Without a key it waits for open(). */
  const start = () => document.querySelectorAll('[data-cookies-banner]').forEach(root => {
    const instance = mount(root);
    if (root.dataset.cookiesKey && !instance.choices) root.hidden = false;
  });
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', start);
  else start();
})();
