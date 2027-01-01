/* Pagination: opens and closes the list of the "..." button. Everything else is links or buttons. */
(() => {
  const TRIGGER = '.pagination__item--overflow';
  const triggerOf = node => node.closest?.('.pagination__overflow-wrapper')?.querySelector(TRIGGER);
  const close = except => document.querySelectorAll(`${TRIGGER}[aria-expanded="true"]`).forEach(trigger => {
    if (trigger !== except) trigger.setAttribute('aria-expanded', 'false');
  });

  document.addEventListener('click', event => {
    const trigger = event.target.closest?.(TRIGGER);
    const option = event.target.closest?.('.pagination__overflow-option');
    /* The list closes on a choice, so the focus goes back to its button. */
    if (option?.contains(document.activeElement)) triggerOf(option)?.focus({ preventScroll: true });
    close(option ? null : trigger || triggerOf(event.target));
    if (trigger) trigger.setAttribute('aria-expanded', String(trigger.getAttribute('aria-expanded') !== 'true'));
  });
  document.addEventListener('focusin', event => close(triggerOf(event.target)));
  document.addEventListener('keydown', event => {
    if (event.key !== 'Escape' || event.defaultPrevented) return;
    const trigger = triggerOf(event.target);
    if (trigger?.getAttribute('aria-expanded') === 'true') trigger.focus();
    close();
  });
})();
