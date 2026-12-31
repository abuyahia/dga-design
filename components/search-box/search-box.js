/* Search Box: clear button. Tooltip opens the voice hint; searching and speech input belong to the consumer. */
(() => {
  const mounted = new WeakMap();

  function mount(root) {
    if (mounted.has(root)) return mounted.get(root);
    const input = root.querySelector('.search-box__input');
    if (!input) return null;
    const clearButton = root.querySelector('.search-box__clear');

    const clear = () => {
      if (input.disabled || input.readOnly || !input.value) return;
      input.value = '';
      input.focus();
      input.dispatchEvent(new Event('input', {bubbles: true}));
      root.dispatchEvent(new CustomEvent('search-box:clear', {bubbles: true}));
    };

    if (clearButton) {
      clearButton.hidden = false;
      // Keep focus in the field: some browsers do not focus a clicked button.
      clearButton.addEventListener('mousedown', event => event.preventDefault());
      clearButton.addEventListener('click', clear);
    }

    const instance = {input, clear};
    mounted.set(root, instance);
    return instance;
  }

  const init = () => document.querySelectorAll('[data-search-box]').forEach(root => mount(root));
  window.PlatformSearchBox = {mount};
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init);
  else init();
})();
