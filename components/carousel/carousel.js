/* Adds dots, arrows, keyboard and an announcement to a scroll-snap row of slides. */
(() => {
  const mounted = new WeakMap();
  let uid = 0;

  function mount(root) {
    if (mounted.has(root)) return mounted.get(root);
    /* data-track lets a "Dots Only" carousel control a row that stands elsewhere on the page. */
    const track = root.dataset.track ? document.getElementById(root.dataset.track) : root.querySelector('.carousel__track');
    if (!track || !track.children.length) return null;
    const slides = [...track.children];
    const previous = root.querySelector('.carousel__arrow--previous');
    const next = root.querySelector('.carousel__arrow--next');
    const controls = root.querySelector('.carousel__controls');
    const words = (template, index) => template.replace('{n}', index + 1).replace('{total}', slides.length);
    let current = -1, target = null, timer = 0;

    if (!track.id) track.id = `carousel-track-${uid += 1}`;
    root.classList.add('carousel--ready');
    const rtl = () => getComputedStyle(track).direction === 'rtl';
    const several = slides.length > 1;

    const status = document.createElement('div');
    status.className = 'carousel__status';
    status.setAttribute('role', 'status');
    root.append(status);

    const dots = controls && several ? slides.map((_, i) => {
      const dot = document.createElement('button');
      dot.type = 'button';
      dot.className = 'carousel__dot';
      dot.setAttribute('aria-label', words(root.dataset.dotLabel || '{n}', i));
      dot.setAttribute('aria-controls', track.id);
      dot.addEventListener('click', () => go(i));
      return dot;
    }) : [];
    if (controls) {
      controls.replaceChildren(...dots);
      controls.hidden = !several;
    }
    [[previous, -1], [next, 1]].forEach(([arrow, step]) => {
      if (!arrow) return;
      arrow.hidden = !several;
      arrow.setAttribute('aria-controls', track.id);
      arrow.addEventListener('click', () => go((target ?? current) + step));
    });

    function show(index) {
      if (index === current) return;
      const first = current === -1;
      current = index;
      dots.forEach((dot, i) => i === index ? dot.setAttribute('aria-current', 'true') : dot.removeAttribute('aria-current'));
      /* aria-disabled instead of disabled: the arrow keeps the focus at the last slide. */
      if (previous) previous.setAttribute('aria-disabled', String(index === 0));
      if (next) next.setAttribute('aria-disabled', String(index === slides.length - 1));
      if (first) return;
      status.textContent = words(root.dataset.statusLabel || '{n} / {total}', index);
      root.dispatchEvent(new CustomEvent('carousel:change', {bubbles: true, detail: {index, slide: slides[index]}}));
    }

    function scroll(index, behavior) {
      const start = side => rtl() ? side.right : side.left;
      const box = track.getBoundingClientRect();
      track.scrollTo({left: track.scrollLeft + start(slides[index].getBoundingClientRect()) - start(box), behavior});
    }

    function go(index) {
      if (index < 0 || index >= slides.length || index === (target ?? current)) return;
      target = index;
      show(index);
      scroll(index, matchMedia('(prefers-reduced-motion: reduce)').matches ? 'instant' : 'smooth');
      settle();
    }

    /* The slide whose start is nearest to the start of the track. */
    function visible() {
      const start = element => { const b = element.getBoundingClientRect(); return rtl() ? b.right : b.left; };
      const origin = start(track);
      const distances = slides.map(slide => Math.abs(start(slide) - origin));
      return distances.indexOf(Math.min(...distances));
    }

    /* While a button scrolls the row, the dots stay on the chosen slide. */
    function settle() {
      clearTimeout(timer);
      timer = setTimeout(() => { target = null; if (track.clientWidth) show(visible()); }, 200);
    }

    track.addEventListener('scroll', () => {
      if (target === null && track.clientWidth) show(visible());
      settle();
    }, {passive: true});
    ['pointerdown', 'wheel', 'touchstart'].forEach(type => track.addEventListener(type, () => { target = null; }, {passive: true}));

    function keys(event) {
      if (event.altKey || event.ctrlKey || event.metaKey || event.shiftKey) return;
      const onDot = dots.includes(event.target);
      if (event.target !== track && !onDot) return;
      const from = onDot ? dots.indexOf(event.target) : target ?? current;
      const forward = rtl() ? 'ArrowLeft' : 'ArrowRight', back = rtl() ? 'ArrowRight' : 'ArrowLeft';
      const index = {[forward]: Math.min(from + 1, slides.length - 1), [back]: Math.max(from - 1, 0), Home: 0, End: slides.length - 1}[event.key];
      if (index === undefined) return;
      event.preventDefault();
      go(index);
      if (onDot) dots[index].focus({preventScroll: true});
    }
    track.addEventListener('keydown', keys);
    if (controls) controls.addEventListener('keydown', keys);

    /* Keep the same slide in view when the width changes. */
    let width = track.clientWidth;
    new ResizeObserver(() => {
      if (!track.clientWidth || track.clientWidth === width) return;
      width = track.clientWidth;
      scroll(current, 'instant');
    }).observe(track);

    show(track.clientWidth ? visible() : 0);
    const instance = {go, get index() { return current; }};
    mounted.set(root, instance);
    return instance;
  }

  window.PlatformCarousel = {mount};
  const start = () => document.querySelectorAll('[data-carousel]').forEach(mount);
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', start);
  else start();
})();
