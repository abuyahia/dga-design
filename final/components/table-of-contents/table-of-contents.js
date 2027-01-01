(function () {
  // A section is being read once its heading reaches this distance from the top of the window.
  const READING_LINE = 160;
  const mounted = new WeakSet();
  function init(root = document) {
  for (const toc of [...(root.matches?.('[data-table-of-contents]') ? [root] : []), ...root.querySelectorAll('[data-table-of-contents]')]) {
    if (mounted.has(toc)) continue;
    const links = [...toc.querySelectorAll('.table-of-contents__link')];
    const entries = links.map(link => ({link, section: document.getElementById(link.hash.slice(1))})).filter(entry => entry.section);
    if (!entries.length) continue;
    mounted.add(toc);

    let marked = null;
    const setActive = link => {
      if (marked === link) return;
      marked = link;
      for (const entry of entries) {
        if (entry.link === link) entry.link.setAttribute('aria-current', 'location');
        else entry.link.removeAttribute('aria-current');
      }
      // Long contents scroll in their own box: keep the marked entry in view there, without moving the page.
      if (toc.scrollHeight <= toc.clientHeight) return;
      const box = toc.getBoundingClientRect();
      const item = link.getBoundingClientRect();
      if (item.top < box.top) toc.scrollTop -= box.top - item.top;
      else if (item.bottom > box.bottom) toc.scrollTop += item.bottom - box.bottom;
    };

    // The entry the reader asked for, by a click or by the address. It stays marked while its section is in place.
    let chosen = null;
    let arrived = false;
    const choose = entry => {
      chosen = entry;
      arrived = false;
      setActive(entry.link);
    };
    const chooseFromAddress = () => {
      const match = location.hash && entries.find(entry => entry.link.hash === location.hash);
      if (match) choose(match);
    };

    for (const entry of entries) entry.link.addEventListener('click', () => choose(entry));

    let scheduled = false;
    const update = () => {
      scheduled = false;
      const page = document.scrollingElement;
      const position = page.scrollTop;
      const end = page.scrollHeight - page.clientHeight;
      const tops = entries.map(entry => entry.section.getBoundingClientRect().top);
      // The last sections may be too close to the end of the page to reach the reading line.
      // They share the scrolling that is left after the last section that does reach it.
      const starts = tops.map(top => top + position - READING_LINE);
      const reachable = end > 0 ? starts.filter(start => start <= end).length : entries.length;
      const from = Math.max(0, starts[reachable - 1] ?? 0);
      const step = (end - from) / (entries.length - reachable + 1);
      for (let i = reachable; i < entries.length; i += 1) starts[i] = from + step * (i - reachable + 1);

      if (chosen) {
        const index = entries.indexOf(chosen);
        const inPlace = index < reachable ? tops[index] >= 0 && tops[index] <= READING_LINE : position >= starts[reachable];
        if (inPlace) {
          arrived = true;
          setActive(chosen.link);
          return;
        }
        if (arrived) chosen = null;
      }
      const active = entries.reduce((current, entry, i) => starts[i] <= position ? entry : current, entries[0]);
      setActive(active.link);
    };
    const requestUpdate = () => {
      if (scheduled) return;
      scheduled = true;
      requestAnimationFrame(update);
    };

    addEventListener('scroll', requestUpdate, {passive: true});
    addEventListener('resize', requestUpdate);
    addEventListener('hashchange', chooseFromAddress);
    chooseFromAddress();
    update();
  }
  }
  window.PlatformTableOfContents = {init};
  init();
})();
