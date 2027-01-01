/* Life Journeys: address-bar links to tabs and dialogs, onboarding steps, the
   two-question rating and the partner row. Tabs, dialogs, carousels and the page
   feedback are mounted by their own components. Load after them. */
(() => {
  const handlers = new WeakMap();
  const MESSAGES = {
    score: 'اختر تقييمًا من 1 إلى 5 لكل سؤال.',
    failed: 'تعذر إرسال التقييم. حاول مرة أخرى.',
    sent: 'تم إرسال ردك بنجاح!',
    preview: 'اكتملت المعاينة محليًا؛ لم تُرسل بيانات.'
  };

  const tabGroups = [...document.querySelectorAll('[data-lj-tabs]')].map(root =>
    PlatformTabs.mount(root, {onSelect: panel => history.replaceState(null, '', '#' + panel.id)})).filter(Boolean);

  const onboarding = document.querySelector('[data-lj-onboarding]');
  let showStep = () => {};
  if (onboarding) {
    const slides = [...onboarding.querySelectorAll('[data-lj-slide]')];
    const back = onboarding.querySelector('[data-lj-back]'), next = onboarding.querySelector('[data-lj-next]');
    const modal = PlatformModal.mount(onboarding);
    let current = 0;
    showStep = index => {
      current = index;
      slides.forEach((slide, i) => { slide.hidden = i !== index; });
      const title = slides[index].querySelector('h2'), body = slides[index].querySelector('.modal__body');
      back.textContent = slides[index].dataset.back;
      next.textContent = slides[index].dataset.next;
      onboarding.setAttribute('aria-labelledby', title.id);
      body.scrollTop = 0;
      if (body.scrollHeight > body.clientHeight) body.tabIndex = 0;
      else body.removeAttribute('tabindex');
      title.focus();
    };
    back.addEventListener('click', () => current ? showStep(current - 1) : modal.close(''));
    next.addEventListener('click', () => current < slides.length - 1 ? showStep(current + 1) : modal.close(''));
    onboarding.addEventListener('modal:open', () => showStep(0));
  }

  const rating = document.querySelector('[data-lj-rating]');
  if (rating) {
    const form = rating.querySelector('form'), error = form.querySelector('[role=alert]');
    const status = document.querySelector('[data-lj-rating-status]');
    const paint = () => form.querySelectorAll('.rating').forEach(group => {
      const value = +(group.querySelector('input:checked')?.value || 0);
      group.querySelectorAll('input').forEach(input => {
        const star = input.nextElementSibling, filled = +input.value <= value;
        star.src = star.src.replace(filled ? 'StateNormal' : 'StateSelected', filled ? 'StateSelected' : 'StateNormal');
      });
    });
    let pending = false;
    form.addEventListener('change', () => { error.hidden = true; paint(); });
    form.addEventListener('submit', async event => {
      event.preventDefault();
      if (pending) return;
      const data = new FormData(form), missing = ['access', 'experience'].find(name => !data.get(name));
      if (missing) {
        error.textContent = MESSAGES.score;
        error.hidden = false;
        form.querySelector(`input[name=${missing}]`).focus();
        return;
      }
      const payload = {access: +data.get('access'), experience: +data.get('experience'), comment: data.get('comment')};
      const handler = handlers.get(rating);
      pending = true;
      form.setAttribute('aria-busy', 'true');
      try {
        if (handler && await handler(payload) !== true) throw new Error('Submission not confirmed');
        PlatformModal.mount(rating).close('submitted');
        form.reset();
        paint();
        status.textContent = handler ? MESSAGES.sent : MESSAGES.preview;
        status.scrollIntoView({block: 'center'});
      } catch {
        error.textContent = MESSAGES.failed;
        error.hidden = false;
      } finally {
        pending = false;
        form.removeAttribute('aria-busy');
      }
    });
  }

  document.querySelectorAll('[data-lj-scroll]').forEach(button => button.addEventListener('click', () => {
    const row = button.parentElement.querySelector('ul');
    const forward = button.dataset.ljScroll === 'next' ? 1 : -1;
    const direction = getComputedStyle(row).direction === 'rtl' ? -1 : 1;
    row.scrollBy({left: forward * direction * row.clientWidth * .8, behavior: matchMedia('(prefers-reduced-motion: reduce)').matches ? 'instant' : 'smooth'});
  }));

  /* #current, #services …: a tab. #onboarding, #onboarding-2, #rating: a dialog. */
  const open = () => {
    const id = location.hash.slice(1);
    if (!id) return;
    tabGroups.forEach(group => {
      const index = group.panels.findIndex(panel => panel.id === id);
      if (index >= 0) group.select(index);
    });
    const step = /^onboarding(?:-([1-3]))?$/.exec(id);
    if (step && onboarding) {
      PlatformModal.mount(onboarding).open();
      showStep((+step[1] || 1) - 1);
    }
    if (id === 'rating' && rating) PlatformModal.mount(rating).open();
  };
  open();
  window.addEventListener('hashchange', open);

  /* Connect the rating to a server: the function gets the answers and resolves to true when they are saved. */
  window.LifeJourneys = {setRatingHandler(handler) {
    if (typeof handler !== 'function') throw new TypeError('Expected an async submission function');
    if (rating) handlers.set(rating, handler);
  }};
})();
