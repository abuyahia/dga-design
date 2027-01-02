/* FAQ: searches the questions of the page while typing, filters them by category and type,
   and takes the rating of an answer. Search, filter, tabs and rating are each optional.
   Load after the components, _shared/runtime/core.js and _shared/highlight.js. */
(() => {
  const { fold, wordsOf, mark } = window.TemplateHighlight;
  const all = (root, selector) => [...root.querySelectorAll(selector)];
  let send = null;

  function mount(root) {
    const items = all(root, '[data-faq-item]');
    const texts = all(root, '[data-faq-item] [data-faq-text]');
    const content = items.map(item => fold(all(item, '[data-faq-text]').map(node => node.textContent).join(' ')));
    const search = root.querySelector('[data-faq-search]');
    const filter = root.querySelector('[data-faq-filter]');
    const status = root.querySelector('[data-faq-status]');
    const empty = root.querySelector('[data-faq-empty]');
    const readTypes = () => (filter ? new FormData(filter).getAll('type') : []);
    let types = readTypes();

    const show = () => {
      const words = search ? wordsOf(search.elements.q.value) : [];
      const category = root.querySelector('.tab-list [aria-selected="true"]')?.dataset.faqCategory || '';
      items.forEach((item, index) => {
        item.hidden = Boolean(category && item.dataset.faqCategory !== category)
          || (types.length > 0 && !types.includes(item.dataset.faqType))
          || !words.every(word => content[index].includes(word));
      });
      mark(texts, words);
      const count = items.filter(item => !item.hidden).length;
      if (empty) empty.hidden = count > 0;
      return count;
    };
    const update = () => {
      const count = show();
      if (status) status.textContent = status.dataset.faqStatus.replace('{}', count);
    };

    const tabs = root.querySelector('.tab-list') && window.PlatformTabs.mount(root, { onSelect: update });
    search?.addEventListener('input', () => {
      if (tabs && search.elements.q.value.trim()) tabs.select(0);  // results belong to "All", the first tab
      update();
    });
    search?.addEventListener('submit', event => event.preventDefault());
    filter?.addEventListener('submit', event => {
      event.preventDefault();
      types = readTypes();
      update();
    });
    all(root, '[data-faq-rate]').forEach(rate => mountRating(rate, root.dataset));
    show();
  }

  function mountRating(rate, messages) {
    const ask = rate.querySelector('.faq-rate__ask');
    const done = rate.querySelector('.faq-rate__done');
    const error = rate.querySelector('[role="alert"]');
    let pending = false;
    rate.hidden = false;
    ask.addEventListener('click', async event => {
      const button = event.target.closest('button');
      if (!button || pending) return;
      pending = true;
      error.hidden = true;
      try {
        if (send && await send({ question: rate.dataset.faqRate, useful: button.value === 'yes' }) !== true) throw new Error('Rating not confirmed');
        ask.hidden = true;
        done.hidden = false;
        done.querySelector('[role="status"]').textContent = send ? messages.rateDone : messages.ratePreview;
        done.focus();
      } catch {
        error.hidden = false;
        error.textContent = messages.rateFailed;
      }
      pending = false;
    });
  }

  /* handler({question, useful}) sends the rating and returns true when the server has it.
     Without a handler the page says that nothing was sent. */
  window.FaqPage = {
    setRatingHandler(handler) {
      if (typeof handler !== 'function') throw new TypeError('Expected an async function');
      send = handler;
    },
  };
  document.querySelectorAll('[data-faq]').forEach(mount);
})();
