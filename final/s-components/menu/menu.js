/* Menu button — role="menu" with roving keyboard focus.
   Arrows, Home, End and first letters move; Enter and Space act; Escape, Tab and
   an outside press close. Focus returns to the button. */
(() => {
  const mounted = new WeakMap();
  const TYPE_DELAY = 500;
  let current = null;

  function mount(root) {
    if (mounted.has(root)) return mounted.get(root);
    const menu = root.querySelector('.menu');
    const trigger = [...root.children].find(child => child !== menu);
    if (!menu || !trigger || typeof menu.showPopover !== 'function') return null;
    if (!menu.id) menu.id = 'menu-' + Math.random().toString(36).slice(2, 9);
    menu.setAttribute('popover', 'manual');
    trigger.setAttribute('aria-haspopup', 'menu');
    trigger.setAttribute('aria-expanded', 'false');
    trigger.setAttribute('aria-controls', menu.id);

    const items = () => [...menu.querySelectorAll('[role^="menuitem"]')].filter(item => !item.closest('[hidden]'));
    const isOff = item => item.disabled || item.getAttribute('aria-disabled') === 'true';
    const px = name => parseFloat(getComputedStyle(menu).getPropertyValue(name)) || 0;
    const rtl = () => getComputedStyle(menu).direction === 'rtl';
    const label = item => (item.getAttribute('aria-label') || (item.querySelector('.menu__text') || item).textContent).trim().toLocaleLowerCase();
    const setSwitch = item => { const input = item.querySelector('.switch__input'); if (input) input.checked = item.getAttribute('aria-checked') === 'true'; };
    items().forEach(item => { item.tabIndex = -1; setSwitch(item); });
    let typed = '', typeTimer = 0, frame = 0;

    function focus(item) {
      if (!item) return;
      items().forEach(other => { other.tabIndex = other === item ? 0 : -1; });
      item.focus();
    }

    function place() {
      const gap = px('--menu-offset'), edge = px('--menu-viewport-gap');
      menu.style.removeProperty('--_menu-x');
      menu.style.removeProperty('--_menu-y');
      const at = menu.getBoundingClientRect(), box = trigger.getBoundingClientRect();
      const vw = document.documentElement.clientWidth, vh = document.documentElement.clientHeight;
      const toRight = (root.dataset.align === 'end') !== rtl(); // line up the right edges
      const wantX = toRight ? box.right - at.width : box.left;
      const below = box.bottom + gap, above = box.top - gap - at.height;
      const wantY = below + at.height <= vh - edge || above < edge ? below : above;
      const keep = (value, size, limit) => Math.max(edge, Math.min(value, limit - edge - size));
      menu.style.setProperty('--_menu-x', keep(wantX, at.width, vw) - at.left + 'px');
      menu.style.setProperty('--_menu-y', keep(wantY, at.height, vh) - at.top + 'px');
    }

    const onMove = event => { if (event.target === menu) return; cancelAnimationFrame(frame); frame = requestAnimationFrame(() => { if (instance.isOpen) place(); }); };
    const notify = (type, detail) => root.dispatchEvent(new CustomEvent(type, {bubbles: true, detail}));
    const instance = {
      get isOpen() { return menu.matches(':popover-open'); },
      open(where = 'first') {
        if (instance.isOpen || isOff(trigger)) return;
        if (current) current.close(false);
        current = instance;
        menu.showPopover();
        trigger.setAttribute('aria-expanded', 'true');
        place();
        addEventListener('scroll', onMove, {capture: true, passive: true});
        addEventListener('resize', onMove);
        const all = items();
        focus(all[where === 'last' ? all.length - 1 : 0]);
        notify('menu:toggle', {open: true});
      },
      close(returnFocus = true) {
        if (!instance.isOpen) return;
        if (returnFocus) trigger.focus();
        menu.hidePopover();
        trigger.setAttribute('aria-expanded', 'false');
        if (current === instance) current = null;
        removeEventListener('scroll', onMove, {capture: true});
        removeEventListener('resize', onMove);
        notify('menu:toggle', {open: false});
      },
      contains: node => root.contains(node)
    };

    trigger.addEventListener('click', () => (instance.isOpen ? instance.close() : instance.open()));
    trigger.addEventListener('keydown', event => {
      if (event.key !== 'ArrowDown' && event.key !== 'ArrowUp') return;
      event.preventDefault();
      instance.open(event.key === 'ArrowUp' ? 'last' : 'first');
    });

    menu.addEventListener('keydown', event => {
      const all = items(), item = event.target.closest('[role^="menuitem"]'), index = all.indexOf(item);
      if (index < 0 || event.ctrlKey || event.metaKey || event.altKey) return;
      const row = item.closest('.menu__row');
      const move = target => { event.preventDefault(); focus(target); };
      if (event.key === 'ArrowDown') return move(all[(index + 1) % all.length]);
      if (event.key === 'ArrowUp') return move(all[(index - 1 + all.length) % all.length]);
      if (event.key === 'Home') return move(all[0]);
      if (event.key === 'End') return move(all[all.length - 1]);
      if (event.key === 'ArrowLeft' || event.key === 'ArrowRight') {
        if (!row) return undefined;
        const forward = (event.key === 'ArrowRight') !== rtl();
        return move(row.querySelector(forward ? '.menu__action' : '.menu__item'));
      }
      if (event.key === 'Tab') return instance.close(); // the browser then moves on from the button
      if (event.key === 'Enter' || (event.key === ' ' && !typed)) {
        event.preventDefault();
        if (!event.repeat) item.click();
        return undefined;
      }
      if (event.key.length === 1) {
        event.preventDefault();
        clearTimeout(typeTimer);
        typeTimer = setTimeout(() => { typed = ''; }, TYPE_DELAY);
        typed += event.key.toLocaleLowerCase();
        const same = [...typed].every(letter => letter === typed[0]);
        const text = same ? typed[0] : typed, from = same ? index + 1 : index;
        focus([...all.slice(from), ...all.slice(0, from)].find(other => label(other).startsWith(text)));
      }
      return undefined;
    });

    menu.addEventListener('click', event => {
      const item = event.target.closest('[role^="menuitem"]');
      if (!item) return;
      if (isOff(item)) { event.preventDefault(); event.stopPropagation(); return; }
      const role = item.getAttribute('role');
      if (role === 'menuitemcheckbox') {
        item.setAttribute('aria-checked', String(item.getAttribute('aria-checked') !== 'true'));
        setSwitch(item);
      } else if (role === 'menuitemradio') {
        const group = item.closest('[role="group"]') || menu;
        group.querySelectorAll('[role="menuitemradio"]').forEach(other => other.setAttribute('aria-checked', String(other === item)));
      }
      if (role !== 'menuitemcheckbox') instance.close();
      notify('menu:select', {item, checked: item.hasAttribute('aria-checked') ? item.getAttribute('aria-checked') === 'true' : null});
    });

    mounted.set(root, instance);
    return instance;
  }

  document.addEventListener('keydown', event => {
    if (event.key !== 'Escape' || !current) return;
    event.preventDefault(); // Escape closes the menu, not the dialog around it
    event.stopPropagation();
    current.close();
  }, true);
  document.addEventListener('pointerdown', event => { if (current && !current.contains(event.target)) current.close(false); }, true);
  document.addEventListener('focusin', event => { if (current && !current.contains(event.target)) current.close(false); });

  window.PlatformMenu = {mount};
  const start = () => document.querySelectorAll('[data-menu]').forEach(root => mount(root));
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', start);
  else start();
})();
