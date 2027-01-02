/* Generic horizontal tabs. Routes and page-specific headings belong to consumers. */
(() => {
  const mounted = new WeakMap();

  /* .tab-bar--fit: the tabs without room, or past --tab-bar-slots, move to the menu of the "…"
     button. A tab chosen there takes the last place in the row. */
  function mountFit(bar, buttons, choose) {
    const more = bar.querySelector('.tab-more');
    const group = more.querySelector('.menu__group');
    const rows = buttons.map(button => {
      const row = Object.assign(document.createElement('button'), {className: 'menu__item', type: 'button', tabIndex: -1});
      row.setAttribute('role', 'menuitem');
      row.append(Object.assign(document.createElement('span'), {className: 'menu__text', textContent: button.textContent.trim()}));
      return row;
    });
    group.replaceChildren(...rows);
    more.addEventListener('menu:select', event => choose(rows.indexOf(event.detail.item)));

    const fit = () => {
      const style = getComputedStyle(bar);
      const slots = parseInt(style.getPropertyValue('--tab-bar-slots'), 10) || Infinity;
      buttons.forEach(button => { button.hidden = false; });
      more.hidden = false;
      const widths = buttons.map(button => button.getBoundingClientRect().width);
      const selected = buttons.findIndex(button => button.getAttribute('aria-selected') === 'true');
      let room = bar.getBoundingClientRect().width;
      let shown = buttons.map(() => true);
      if (buttons.length > slots || widths.reduce((sum, width) => sum + width, 0) > room) {
        room -= (parseFloat(getComputedStyle(more).minInlineSize) || more.offsetWidth) + widths[selected];
        let count = 1, full = false;
        shown = buttons.map((button, i) => {
          if (i === selected) return true;
          full = full || count + 1 >= slots || widths[i] > room;
          if (full) return false;
          room -= widths[i];
          count += 1;
          return true;
        });
      }
      buttons.forEach((button, i) => { button.hidden = !shown[i]; rows[i].hidden = shown[i]; });
      more.hidden = shown.every(Boolean);
    };
    let width = 0;
    new ResizeObserver(([entry]) => {
      if (entry.contentRect.width === width) return;
      width = entry.contentRect.width;
      fit();
    }).observe(bar);
    document.fonts.ready.then(fit);
    return fit;
  }

  function mount(root, {onSelect = () => {}} = {}) {
    if (mounted.has(root)) return mounted.get(root);
    const list = root.querySelector('.tab-list');
    const buttons = [...list.querySelectorAll('button')];
    const panels = buttons.map(button => root.querySelector('#' + button.dataset.panel));
    if (!buttons.length || panels.some(panel => !panel)) return null;
    list.hidden = false;
    list.setAttribute('role', 'tablist');
    buttons.forEach((button, i) => {
      button.setAttribute('role', 'tab');
      button.setAttribute('aria-controls', panels[i].id);
      panels[i].setAttribute('role', 'tabpanel');
      panels[i].setAttribute('aria-labelledby', button.id);
      panels[i].tabIndex = 0;
    });
    let fit = () => {};
    const select = (index, focus = false) => {
      buttons.forEach((button, i) => {
        button.setAttribute('aria-selected', String(i === index));
        button.tabIndex = i === index ? 0 : -1;
        panels[i].hidden = panels[i] !== panels[index];
      });
      // Tabs that filter one list share its panel: the panel takes the name of the selected tab.
      panels[index].setAttribute('aria-labelledby', buttons[index].id);
      fit();
      if (focus) buttons[index].focus();
    };
    const activate = (index, focus = false) => { select(index, focus); onSelect(panels[index], index); };
    buttons.forEach((button, i) => {
      button.addEventListener('click', () => activate(i));
      button.addEventListener('keydown', event => {
        let next = i;
        const rtl = getComputedStyle(root).direction === 'rtl';
        if (event.key === 'ArrowRight') next = (i + (rtl ? -1 : 1) + buttons.length) % buttons.length;
        else if (event.key === 'ArrowLeft') next = (i + (rtl ? 1 : -1) + buttons.length) % buttons.length;
        else if (event.key === 'Home') next = 0;
        else if (event.key === 'End') next = buttons.length - 1;
        else return;
        event.preventDefault();
        activate(next, true);
      });
    });
    const instance = {select, panels};
    mounted.set(root, instance);
    const bar = list.closest('.tab-bar--fit');
    if (bar) fit = mountFit(bar, buttons, index => activate(index, true));
    select(0);
    return instance;
  }
  window.PlatformTabs = {mount};
})();
