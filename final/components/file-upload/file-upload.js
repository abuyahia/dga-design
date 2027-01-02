/* Single-file selection UI. Validation policy and submission remain consumer-owned.
   Optional parts of the markup: [data-file-error] shows the message inside the file row,
   [data-file-status] (role="status") tells it to screen readers. */
(() => {
  const mounted = new WeakMap();
  function mount(root, {validate = () => '', onError = () => {}} = {}) {
    if (mounted.has(root)) return mounted.get(root);
    const part = key => root.querySelector(`[data-file-${key}]`);
    const input = root.querySelector('input[type=file]');
    const browse = part('browse'), name = part('name'), message = part('error'), status = part('status');
    const instance = {error: ''};
    const show = () => {
      const file = input.files[0];
      const error = file ? validate(file) : '';
      instance.error = error;
      name.textContent = file?.name || '';
      if (message) message.textContent = error;
      if (status) status.textContent = [file?.name, error].filter(Boolean).join(': ');
      root.classList.toggle('is-uploaded', Boolean(file));
      root.querySelector('.file-item').classList.toggle('file-item--error', Boolean(error));
      onError(error);
    };
    instance.clear = () => { input.value = ''; show(); };
    browse.addEventListener('click', () => input.click());
    part('remove').addEventListener('click', () => { instance.clear(); browse.focus(); });
    input.addEventListener('change', show);
    mounted.set(root, instance);
    if (input.files.length) show(); // the browser can keep the file when the user comes back to the page
    return instance;
  }
  window.PlatformFileUpload = {mount};
})();
