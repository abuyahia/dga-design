/* Tooltip — opens on hover and keyboard focus, closes on Escape, stays open while
   the pointer is over it. Escape and outside presses are the only document listeners. */
(() => {
  const mounted = new WeakMap();
  const CLOSE_DELAY = 200; // time to move the pointer from the trigger to the hint
  const OPPOSITE = {top: 'bottom', bottom: 'top', left: 'right', right: 'left'};
  let current = null;

  function mount(root) {
    if (mounted.has(root)) return mounted.get(root);
    const tip = root.querySelector('.tooltip');
    const trigger = [...root.children].find(child => child !== tip);
    if (!tip || !trigger || typeof tip.showPopover !== 'function') return null;
    if (!tip.id) tip.id = 'tooltip-' + Math.random().toString(36).slice(2, 9);
    const described = (trigger.getAttribute('aria-describedby') || '').split(/\s+/).filter(Boolean);
    if (!described.includes(tip.id)) trigger.setAttribute('aria-describedby', [...described, tip.id].join(' '));
    tip.setAttribute('popover', 'manual');
    const wanted = OPPOSITE[root.dataset.placement] ? root.dataset.placement : 'top';
    const align = root.dataset.align || 'center';
    let timer = 0, frame = 0;

    const px = name => parseFloat(getComputedStyle(tip).getPropertyValue(name)) || 0;
    const size = side => { tip.dataset.beak = OPPOSITE[side]; return tip.getBoundingClientRect(); };

    /* Physical coordinates: Figma keeps Left, Right, Start and End in place in RTL. */
    function place() {
      const beak = px('--tooltip-beak-depth'), gap = beak + px('--tooltip-trigger-gap'), edge = px('--tooltip-viewport-gap');
      const inset = px('--tooltip-beak-offset') + beak; // box edge to the middle of the beak
      const box = trigger.getBoundingClientRect(), vw = document.documentElement.clientWidth, vh = document.documentElement.clientHeight;
      const fits = side => {
        const need = size(side);
        return {top: box.top - gap - need.height, bottom: vh - box.bottom - gap - need.height, left: box.left - gap - need.width, right: vw - box.right - gap - need.width}[side] >= edge;
      };
      const vertical = wanted === 'top' || wanted === 'bottom';
      const side = [wanted, OPPOSITE[wanted], ...(vertical ? [] : ['bottom', 'top'])].find(fits) || (vertical ? wanted : 'bottom');
      tip.style.removeProperty('--_tooltip-x');
      tip.style.removeProperty('--_tooltip-y');
      const at = size(side), up = side === 'top' || side === 'bottom';
      const length = up ? at.width : at.height, limit = up ? vw : vh;
      const middle = up ? box.left + box.width / 2 : box.top + box.height / 2;
      let start = middle - (align === 'start' ? inset : align === 'end' ? length - inset : length / 2);
      start = Math.max(edge, Math.min(start, limit - edge - length));
      const x = up ? start : side === 'left' ? box.left - gap - at.width : box.right + gap;
      const y = up ? (side === 'top' ? box.top - gap - at.height : box.bottom + gap) : start;
      const point = Math.max(beak, Math.min(middle - start - beak, length - 3 * beak));
      tip.style.setProperty('--_tooltip-x', x - at.left + 'px');
      tip.style.setProperty('--_tooltip-y', y - at.top + 'px');
      tip.style.setProperty('--_tooltip-beak', point + 'px');
    }

    const onMove = () => { cancelAnimationFrame(frame); frame = requestAnimationFrame(() => { if (instance.isOpen) place(); }); };
    const resized = new ResizeObserver(onMove); // the font may load after the hint opens
    const notify = open => root.dispatchEvent(new CustomEvent('tooltip:toggle', {bubbles: true, detail: {open}}));
    const instance = {
      get isOpen() { return tip.matches(':popover-open'); },
      open() {
        clearTimeout(timer);
        if (instance.isOpen) return;
        if (current) current.close();
        current = instance;
        tip.showPopover();
        root.dataset.open = '';
        place();
        addEventListener('scroll', onMove, {capture: true, passive: true});
        addEventListener('resize', onMove);
        resized.observe(tip);
        notify(true);
      },
      close() {
        clearTimeout(timer);
        if (!instance.isOpen) return;
        tip.hidePopover();
        delete root.dataset.open;
        if (current === instance) current = null;
        removeEventListener('scroll', onMove, {capture: true});
        removeEventListener('resize', onMove);
        resized.disconnect();
        notify(false);
      },
      contains: node => root.contains(node)
    };
    const later = () => { clearTimeout(timer); timer = setTimeout(() => { if (!trigger.matches(':focus-visible')) instance.close(); }, CLOSE_DELAY); };

    root.addEventListener('pointerenter', event => { if (event.pointerType !== 'touch') instance.open(); });
    root.addEventListener('pointerleave', event => { if (event.pointerType !== 'touch') later(); });
    trigger.addEventListener('focus', () => { if (trigger.matches(':focus-visible')) instance.open(); });
    trigger.addEventListener('blur', () => { if (!root.matches(':hover')) instance.close(); });
    trigger.addEventListener('click', () => instance.open());
    mounted.set(root, instance);
    return instance;
  }

  document.addEventListener('keydown', event => {
    if (event.key !== 'Escape' || !current) return;
    event.preventDefault(); // the first Escape closes the hint, not the dialog around it
    event.stopPropagation();
    current.close();
  }, true);
  document.addEventListener('pointerdown', event => { if (current && !current.contains(event.target)) current.close(); }, true);

  window.PlatformTooltip = {mount};
  const start = () => document.querySelectorAll('[data-tooltip]').forEach(root => mount(root));
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', start);
  else start();
})();
