/* Search Page: marks the searched words in the results, and runs the sample.
   A real page searches on its server: the search, filter, sort and pages are GET
   forms and links that work without this file. Remove data-sp-sample there: the
   marking stays, with the "search-page:input" event and SearchPage.update for
   results while typing. */
(() => {
  /* Same folding as the option search of Filtration: no tashkeel, no hamza, no capitals. */
  const fold = text => text.normalize('NFKD').replace(/[\u0300-\u036f\u0640\u064b-\u0655]/g, '').toLowerCase();
  const all = (root, selector) => [...root.querySelectorAll(selector)];

  const wordsOf = query => fold(query).split(/\s+/).filter(Boolean);

  /* Marks the words of `query` in a text. The letters never change, and tashkeel
     belongs to the letter before it. */
  function markText(node, words) {
    const letters = [];
    const signs = [];
    for (const sign of node.data) {
      const folded = fold(sign);
      if (!folded && letters.length) letters.at(-1).text += sign;
      else letters.push({ text: sign });
      for (let i = 0; i < folded.length; i += 1) signs.push(letters.at(-1));
    }
    const folded = fold(node.data);
    words.forEach(word => {
      for (let at = folded.indexOf(word); at >= 0; at = folded.indexOf(word, at + 1)) signs.slice(at, at + word.length).forEach(letter => { letter.marked = true; });
    });
    if (!letters.some(letter => letter.marked)) return;
    const parts = [];
    letters.forEach((letter, index) => {
      if (!index || Boolean(letter.marked) !== Boolean(letters[index - 1].marked)) {
        parts.push(letter.marked ? Object.assign(document.createElement('mark'), { className: 'sp-mark' }) : new Text());
      }
      parts.at(-1).textContent += letter.text;
    });
    node.replaceWith(...parts);
  }

  /* Marks the words of the field in the results. An icon inside a text stays. */
  function mark(root) {
    const words = wordsOf(root.querySelector('[data-sp-search]').elements.q.value);
    all(root, '[data-sp-list] [data-sp-text]').forEach(node => {
      all(node, '.sp-mark').forEach(old => old.replaceWith(...old.childNodes));
      node.normalize();
      const texts = document.createTreeWalker(node, NodeFilter.SHOW_TEXT);
      const list = [];
      while (texts.nextNode()) list.push(texts.currentNode);
      if (words.length) list.forEach(text => markText(text, words));
    });
  }

  /* After new results: the title, the number, the filter, the links and the marks follow the query. */
  function update(root, query, count) {
    const write = (selector, text) => {
      const node = root.querySelector(selector);
      if (node.textContent !== String(text)) node.textContent = text;
    };
    write('[data-sp-query]', query);
    write('[data-sp-count]', count);
    root.querySelector('[data-sp-filter]').elements.q.value = query;
    all(root, '[data-sp-sort], [data-sp-pages] a[href]').forEach(link => {
      const values = new URLSearchParams(link.getAttribute('href'));
      values.set('q', query);
      link.setAttribute('href', `?${values}`);
    });
    mark(root);
  }

  function mount(root) {
    const form = root.querySelector('[data-sp-search]');
    const list = root.querySelector('[data-sp-list]');
    if (!form || !list) return;
    const field = form.elements.q;
    field.addEventListener('input', () => {
      root.dispatchEvent(new CustomEvent('search-page:input', { bubbles: true, detail: { query: field.value.trim() } }));
    });
    mark(root);
    if (root.hasAttribute('data-sp-sample')) sample(root, form, field, list);
  }

  /* ── The sample: the results of the page stand for the whole site ── */

  function sample(root, form, field, list) {
    const items = all(list, '[data-sp-item]');
    const filter = root.querySelector('[data-sp-filter]');
    const sort = root.querySelector('[data-sp-sort]');
    const pages = root.querySelector('[data-sp-pages]');
    const first = { query: root.querySelector('[data-sp-query]').textContent, count: root.querySelector('[data-sp-count]').textContent };
    let types = [];

    const show = () => {
      const words = wordsOf(field.value);
      items.forEach(item => {
        const text = fold(all(item, '[data-sp-text]').map(node => node.textContent).join(' '));
        item.hidden = (types.length > 0 && !types.includes(item.dataset.spItem)) || !words.every(word => text.includes(word));
      });
      const shown = items.filter(item => !item.hidden).length;
      const whole = shown === items.length;
      update(root, field.value.trim() || first.query, whole ? first.count : shown);
      root.querySelector('[data-sp-empty]').hidden = shown > 0;
      pages.hidden = !whole;
    };
    field.addEventListener('input', show);
    form.addEventListener('submit', event => { event.preventDefault(); show(); });
    filter.addEventListener('submit', event => {
      event.preventDefault();
      types = new FormData(filter).getAll('type');
      show();
    });

    sort.addEventListener('click', event => {
      event.preventDefault();
      const order = sort.dataset.spSort === 'asc' ? 'desc' : 'asc';
      if ((sort.dataset.spSort || 'asc') !== order) list.append(...all(list, '[data-sp-item]').reverse());
      sort.dataset.spSort = order;
      root.querySelector('[data-sp-order]').textContent = root.dataset[order];
    });

    const links = all(pages, '[data-sp-page]');
    const steps = all(pages, '[data-sp-step]');
    const open = number => {
      const at = links.findIndex(link => link.dataset.spPage === number);
      links.forEach((link, index) => {
        if (index === at) link.setAttribute('aria-current', 'page');
        else link.removeAttribute('aria-current');
      });
      /* A page inside the list of "..." shows on its button. */
      pages.querySelector('.pagination__item--overflow').classList.toggle('pagination__item--current', Boolean(links[at].closest('.pagination__overflow-panel')));
      steps.forEach(step => {
        const next = links[at + Number(step.dataset.spStep)];
        step.toggleAttribute('href', Boolean(next));
        if (next) { step.href = next.getAttribute('href'); step.removeAttribute('aria-disabled'); step.removeAttribute('role'); }
        else { step.setAttribute('aria-disabled', 'true'); step.setAttribute('role', 'link'); }
      });
      root.querySelector('h1').scrollIntoView({ block: 'nearest' });
    };
    pages.addEventListener('click', event => {
      const link = event.target.closest('a');
      if (!link) return;
      event.preventDefault();
      if (!link.hasAttribute('href')) return;
      const now = links.findIndex(item => item.hasAttribute('aria-current'));
      const target = link.dataset.spPage ? link : links[now + Number(link.dataset.spStep)];
      open(target.dataset.spPage);
      /* On the first and last page the link just used is switched off: the focus goes to the page number. */
      if (!link.hasAttribute('href')) target.focus({ preventScroll: true });
    });
    show();
  }

  window.SearchPage = { update };
  document.querySelectorAll('.sp-page').forEach(mount);
})();
