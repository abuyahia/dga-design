/* Dismisses a notification with its close button and keeps the keyboard focus on the page.
   PlatformNotification.mount(root) → { dismiss, show } */
(() => {
  const mounted = new WeakMap();
  const usable = element => Boolean(element && element.isConnected && element !== document.body && element.getClientRects().length);

  function mount(root) {
    if (!root) return null;
    if (mounted.has(root)) return mounted.get(root);
    let previous = null;

    root.addEventListener('focusin', event => {
      if (event.relatedTarget && !root.contains(event.relatedTarget)) previous = event.relatedTarget;
    });

    /* data-notification-return (a selector) wins, then the element focused before,
       then the close button of another notification on the page. */
    const focusTarget = () => {
      const selector = root.dataset.notificationReturn;
      const chosen = selector ? document.querySelector(selector) : null;
      if (usable(chosen)) return chosen;
      if (usable(previous)) return previous;
      return [...document.querySelectorAll('.notification__close')].find(button => !root.contains(button) && usable(button)) || null;
    };

    const dismiss = () => {
      if (root.hidden) return false;
      const allowed = root.dispatchEvent(new CustomEvent('notification:dismiss', { bubbles: true, cancelable: true }));
      if (!allowed) return false;
      const hadFocus = root.contains(document.activeElement);
      root.hidden = true;
      if (hadFocus) {
        const target = focusTarget();
        if (target) target.focus();
      }
      return true;
    };

    const show = () => {
      if (!root.hidden) return;
      root.hidden = false;
      root.dispatchEvent(new CustomEvent('notification:show', { bubbles: true }));
    };

    const close = root.querySelector('.notification__close');
    if (close) close.addEventListener('click', dismiss);
    const instance = { dismiss, show };
    mounted.set(root, instance);
    return instance;
  }

  const auto = () => document.querySelectorAll('[data-notification]').forEach(mount);
  window.PlatformNotification = { mount };
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', auto);
  else auto();
})();
