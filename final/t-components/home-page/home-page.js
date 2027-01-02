/* Home Page: the search panel under the header, the news row and the partner row.
   The search field, the slides and the arrows are mounted by their own components. */
(() => {
  const panel = document.querySelector('[data-home-search]');
  const opener = document.querySelector('[data-home-search-open]');
  if (panel && opener) {
    const close = panel.querySelector('.home-search__close');
    const header = opener.closest('header');
    const visible = element => element.getClientRects().length > 0;

    const set = open => {
      panel.hidden = !open;
      opener.setAttribute('aria-expanded', String(open));
      if (open) opener.dataset.selected = 'true';
      else delete opener.dataset.selected;
    };
    const show = () => { set(true); panel.querySelector('input').focus(); };
    const hide = back => {
      set(false);
      if (location.hash === '#search') history.replaceState(null, '', location.pathname + location.search);
      /* On phones the search action is inside the closed menu. */
      if (back) (visible(opener) ? opener : header.querySelector('.nav-header__toggle')).focus();
    };

    panel.dataset.ready = '';
    close.hidden = false;
    set(false);

    /* On the document, so that the header closes its menu first. */
    document.addEventListener('click', event => {
      if (opener.contains(event.target)) {
        event.preventDefault();
        if (panel.hidden) show();
        else hide(true);
      } else if (!panel.hidden && !panel.contains(event.target)) hide(false);
    });
    close.addEventListener('click', () => hide(true));
    header.addEventListener('keydown', event => {
      if (event.key !== 'Escape' || panel.hidden) return;
      event.preventDefault();
      hide(true);
    });
    /* The panel covers the page: it closes when the focus moves on. */
    header.addEventListener('focusout', event => {
      if (!panel.hidden && event.relatedTarget && !header.contains(event.relatedTarget)) hide(false);
    });

    const fromAddress = () => { if (location.hash === '#search') show(); };
    fromAddress();
    /* The browser moves to the panel after this file and takes the focus away. */
    window.addEventListener('load', () => requestAnimationFrame(fromAddress));
    window.addEventListener('hashchange', fromAddress);
  }

  const phone = matchMedia('(max-width: 767px)');
  const news = document.querySelector('.home-news .carousel__track');
  const partners = document.querySelector('.home-partners ul');
  const arrange = () => {
    /* The news is a row to scroll on phones only. */
    if (news) phone.matches ? news.setAttribute('tabindex', '0') : news.removeAttribute('tabindex');
    /* The row starts at the edge of the screen; the logo under the arrow can be scrolled out. */
    if (partners) {
      const start = phone.matches ? parseFloat(getComputedStyle(partners).getPropertyValue('--home-partner-start')) || 0 : 0;
      partners.scrollLeft = getComputedStyle(partners).direction === 'rtl' ? -start : start;
    }
  };
  arrange();
  phone.addEventListener('change', arrange);
})();
