/* e-Participation: address-bar links to the open data tabs, and the filter of the
   two rating charts. Tabs, charts and filters are their own components. Load after them. */
(() => {
  document.querySelectorAll('[data-ep-tabs]').forEach(root => {
    const tabs = PlatformTabs.mount(root, {onSelect: panel => { history.replaceState(null, '', '#' + panel.id); show(); }});
    if (!tabs) return;
    tabs.panels.forEach(panel => panel.querySelector('h2').classList.add('sr-only'));  // the tab shows the name
    const list = root.querySelector('.ep-tabs');
    const show = () => {  // brings the selected tab into the scrolling list
      const box = list.getBoundingClientRect(), tab = list.querySelector('[aria-selected="true"]').getBoundingClientRect();
      list.scrollLeft += tab.left < box.left ? tab.left - box.left : Math.max(0, tab.right - box.right);
    };
    const open = () => {
      const index = location.hash ? tabs.panels.findIndex(panel => '#' + panel.id === location.hash) : 0;
      if (index < 0) return;
      tabs.select(index);
      show();
    };
    addEventListener('hashchange', open);
    open();
  });

  /* The chosen values stay in the chart; without a choice all of them do. */
  document.querySelectorAll('[data-ep-filter] form').forEach(form => {
    const figure = form.closest('.ep-panel').querySelector('[data-charts]');
    const name = form.querySelector('input').name;
    form.addEventListener('submit', event => {
      event.preventDefault();
      const chosen = new FormData(form).getAll(name);
      [...figure.querySelector('tbody').rows].forEach((row, i) => {
        row.hidden = chosen.length > 0 && !chosen.includes(String(i + 1));
        if (row.hidden) row.cells[1].dataset.value = '';
        else delete row.cells[1].dataset.value;
      });
      PlatformCharts.mount(figure).update();
    });
    form.closest('[data-ep-filter]').hidden = false;
  });
})();
