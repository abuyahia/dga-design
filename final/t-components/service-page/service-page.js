/* Service Page: the round play button starts the video of the steps, then the browser shows its own
   controls. The tabs, the cards and the feedback are mounted by their own components. */
(() => {
  document.querySelectorAll('[data-service-video]').forEach(box => {
    const video = box.querySelector('video'), button = box.querySelector('button'), note = box.querySelector('[role=status]');
    const ready = () => { video.controls = false; button.hidden = false; };
    ready();
    button.addEventListener('click', async () => {
      note.textContent = '';
      if (!video.src && !video.querySelector('source')) {
        note.textContent = box.dataset.empty;
        return;
      }
      video.controls = true;
      button.hidden = true;
      video.focus();
      try {
        await video.play();
      } catch {
        // A file that cannot be played. A pause before the start also ends here, and is not an error.
        if (!video.error && video.networkState !== HTMLMediaElement.NETWORK_NO_SOURCE) return;
        ready();
        note.textContent = box.dataset.failed;
        button.focus();
      }
    });
  });
})();
