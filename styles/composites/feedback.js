/* Component-scoped progressive enhancement. No network request without an explicit adapter. */
(() => {
 const handlers = new WeakMap();
 const assetRoot = new URL('../../final/s-components/service-rating/assets/', document.currentScript.src);
 const star = state => new URL(`default-imgSizeMediumState${state}StyleBrand.svg`, assetRoot).href;
 const normal = star('Normal'), filled = star('Selected');
 const MESSAGES = {
  ar: {
   note: 'يرجى عدم تضمين معلومات شخصية أو مالية. سيتم إرسال تعليقك وتسجيله لغرض تحسين الخدمات.',
   service: 'تم إرسال ردك بنجاح!', page: 'تم إرسال ردك بنجاح', preview: 'اكتملت المعاينة محليًا؛ لم تُرسل بيانات.',
   reason: 'اختر سببًا واحدًا على الأقل.', score: 'اختر تقييمًا من 1 إلى 5.', failed: 'تعذر إرسال التقييم. حاول مرة أخرى.'
  },
  en: {
   note: 'Please don’t include personal or financial information. Your review will be submitted and recorded to improve services.',
   service: 'Your feedback is submitted!', page: 'Your feedback is submitted!', preview: 'The local preview is complete; nothing was sent.',
   reason: 'Choose at least one reason.', score: 'Choose a rating from 1 to 5.', failed: 'Your feedback was not sent. Try again.'
  }
 };
 const messages = component => MESSAGES[component.closest('[lang]')?.lang.startsWith('en') ? 'en' : 'ar'];
 const still = matchMedia('(prefers-reduced-motion: reduce)');
 // Figma moves between the states in 300ms with ease-in.
 const move = (component, change) => {
  const parts = [...component.querySelectorAll('.feedback-summary, .feedback-form, .feedback-result')];
  const before = component.offsetHeight, wereHidden = parts.filter(part => part.hidden);
  change();
  if (still.matches) return;
  const style = getComputedStyle(component), after = component.offsetHeight;
  const timing = {duration: parseFloat(style.getPropertyValue('--transition-slow')) || 0, easing: style.getPropertyValue('--ease-in').trim() || 'ease-in'};
  if (before !== after) component.animate([before, after].map(size => ({blockSize: size + 'px', overflow: 'clip'})), timing);
  wereHidden.filter(part => !part.hidden).forEach(part => part.animate([{opacity: 0}, {opacity: 1}], timing));
 };
 function init(root = document) {
  root.querySelectorAll('[data-feedback-component]').forEach(component => {
   if (component.dataset.initialized) return;
   component.dataset.initialized = 'true';
   const form = component.querySelector('form'), summary = component.querySelector('.feedback-summary');
   const result = component.querySelector('.feedback-result'), error = component.querySelector('.feedback-error');
   const triggers = [...component.querySelectorAll('[data-feedback], [data-rating-open]')];
   const isService = component.dataset.feedbackComponent === 'service';
   let choice = component.dataset.choice || null, pending = false;
   let opener = triggers.find(button => button.dataset.feedback === choice) || triggers[0];
   const text = key => messages(component)[key];
   const show = state => {
    component.dataset.state = state;
    form.hidden = state !== 'open';
    result.hidden = state !== 'submitted';
    summary.hidden = isService ? state !== 'default' : state === 'submitted';
    error.hidden = true;
   };
   const showError = message => { error.hidden = false; error.textContent = message; };
   const paint = score => component.querySelectorAll('input[name=score]').forEach(input => { input.nextElementSibling.src = +input.value <= score ? filled : normal; });
   const close = () => {
    if (pending || component.dataset.state !== 'open') return;
    move(component, () => {
     show('default');
     triggers.forEach(button => button.setAttribute('aria-expanded', 'false'));
     opener.focus();
    });
   };
   triggers.forEach(button => {
    button.hidden = false;
    button.addEventListener('click', () => move(component, () => {
     opener = button;
     if (!isService && choice !== button.dataset.feedback) {
      form.reset(); choice = button.dataset.feedback;
     }
     // Figma keeps both answers the same colour, so no aria-pressed: Button paints it as selected.
     triggers.forEach(trigger => trigger.setAttribute('aria-expanded', String(trigger === button)));
     show('open');
     form.querySelectorAll('[data-reason-group]').forEach(label => {
      label.hidden = label.dataset.reasonGroup !== choice;
      label.querySelector('input').disabled = label.hidden;
     });
     form.querySelector(isService ? 'input[name=score]' : 'input[name=reason]:not(:disabled)').focus();
    }));
   });
   component.querySelector('[data-feedback-close]').addEventListener('click', close);
   component.addEventListener('keydown', event => { if (event.key === 'Escape' && component.dataset.state === 'open') { event.preventDefault(); close(); } });
   form.addEventListener('change', event => {
    error.hidden = true;
    if (event.target.name === 'score') paint(+event.target.value);
   });
   form.addEventListener('submit', async event => {
    event.preventDefault(); if (pending) return;
    const data = new FormData(form), reasons = data.getAll('reason');
    if (!isService && (!choice || !reasons.length)) { showError(text('reason')); form.querySelector('input[name=reason]:not(:disabled)').focus(); return; }
    if (isService && !(+data.get('score') >= 1 && +data.get('score') <= 5)) { showError(text('score')); return; }
    const payload = {kind: component.dataset.feedbackComponent, subject: component.dataset.feedbackId, comment: data.get('comment'), ...(isService ? {score: +data.get('score')} : {useful: choice === 'yes', reasons, gender: data.get('gender') || 'unspecified'})};
    const adapter = handlers.get(component);
    pending = true; form.setAttribute('aria-busy', 'true'); error.hidden = true;
    const controls = [...component.querySelectorAll('button,input,textarea')]; const disabled = controls.map(control => control.disabled);
    controls.forEach(control => control.disabled = true);
    try {
     if (adapter && await adapter(payload) !== true) throw new Error('Submission not confirmed');
     if (isService) {
      result.querySelector('[data-feedback-score]').textContent = `(${payload.score}.0)`;
      result.querySelectorAll('.rating__star-icon').forEach((icon, i) => { icon.src = i < payload.score ? filled : normal; });
     }
     move(component, () => {
      show('submitted');
      result.querySelector('[role=status]').textContent = text(adapter ? payload.kind : 'preview');
      triggers.forEach(trigger => trigger.setAttribute('aria-expanded', 'false'));
      result.focus(); form.reset();
     });
     component.dispatchEvent(new CustomEvent('feedback:complete', {bubbles: true, detail: {kind: payload.kind, subject: payload.subject, preview: !adapter}}));
    } catch {
     showError(text('failed'));
    } finally {
     controls.forEach((control,i) => control.disabled = disabled[i]);
     pending = false; form.removeAttribute('aria-busy');
    }
   });
  });
 }
 window.PlatformFeedback = {init, setSubmitHandler(component, handler) {
  if (typeof handler !== 'function') throw new TypeError('Expected an async submission function');
  handlers.set(component, handler);
  const note = component.querySelector('.feedback-note');
  if (!note) return;
  // Only Service Rating has a note in Figma; Page Feedback shows one in the local preview.
  if (component.dataset.feedbackComponent === 'service') { note.textContent = messages(component).note; return; }
  component.querySelector('[type=submit]').removeAttribute('aria-describedby');
  note.remove();
 }};
 init();
})();
