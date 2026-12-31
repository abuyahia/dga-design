/* Modal — native <dialog>: the browser traps focus and handles Escape.
   This file adds opening, closing, backdrop presses and focus return. */
(() => {
  const mounted = new WeakMap();

  function mount(dialog) {
    if (mounted.has(dialog)) return mounted.get(dialog);
    const body = dialog.querySelector('.modal__body');
    let opener = null, pressedOutside = false;
    const notify = (type, detail) => dialog.dispatchEvent(new CustomEvent(type, {bubbles: true, detail}));
    const outside = event => {
      const box = dialog.getBoundingClientRect();
      return event.target === dialog && (event.clientX < box.left || event.clientX > box.right || event.clientY < box.top || event.clientY > box.bottom);
    };
    const instance = {
      dialog,
      open(from) {
        if (dialog.open) return;
        opener = from || document.activeElement;
        dialog.returnValue = '';
        dialog.showModal();
        // A scrolling body without controls must be reachable with the keyboard.
        if (body) {
          if (body.scrollHeight > body.clientHeight) body.tabIndex = 0;
          else body.removeAttribute('tabindex');
        }
        notify('modal:open', {opener});
      },
      close(value) { if (dialog.open) dialog.close(value); }
    };

    dialog.addEventListener('click', event => {
      const button = event.target.closest('[data-modal-close]');
      if (button && button.closest('dialog') === dialog) instance.close(button.value || '');
    });
    dialog.addEventListener('pointerdown', event => { pressedOutside = outside(event); });
    dialog.addEventListener('pointerup', event => {
      if (pressedOutside && outside(event) && dialog.dataset.modalDismiss === 'backdrop') instance.close('');
      pressedOutside = false;
    });
    dialog.addEventListener('close', event => {
      if (event.target !== dialog) return;
      if (opener && opener.isConnected) opener.focus();
      opener = null;
      notify('modal:close', {returnValue: dialog.returnValue});
    });
    mounted.set(dialog, instance);
    return instance;
  }

  /* One listener serves every opener, also those added later. */
  document.addEventListener('click', event => {
    const opener = event.target.closest('[data-modal-open]');
    const dialog = opener && document.getElementById(opener.dataset.modalOpen);
    if (dialog && typeof dialog.showModal === 'function') mount(dialog).open(opener);
  });

  window.PlatformModal = {mount};
  const start = () => document.querySelectorAll('dialog[data-modal]').forEach(dialog => mount(dialog));
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', start);
  else start();
})();
