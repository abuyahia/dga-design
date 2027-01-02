/* Copy buttons: <button class="… t-copy" data-copy="value" data-copied="message" data-failed="message" hidden>.
   They stay hidden without this script, because they can do nothing then. */
(() => {
  const buttons = document.querySelectorAll('[data-copy]');
  if (!buttons.length) return;
  const status = document.createElement('p');
  status.className = 'sr-only';
  status.setAttribute('role', 'status');
  document.body.append(status);

  async function copy(text) {
    try {
      await navigator.clipboard.writeText(text);
      return true;
    } catch { // no permission, or a page without https
      const area = document.createElement('textarea');
      area.className = 'sr-only';
      area.value = text;
      area.readOnly = true;
      document.body.append(area);
      area.select();
      const done = document.execCommand('copy');
      area.remove();
      return done;
    }
  }

  for (const button of buttons) {
    let timer;
    button.hidden = false;
    button.addEventListener('click', async () => {
      status.textContent = '';
      const done = await copy(button.dataset.copy);
      button.focus();
      button.classList.toggle('is-copied', done);
      status.textContent = done ? button.dataset.copied : button.dataset.failed;
      clearTimeout(timer);
      timer = setTimeout(() => button.classList.remove('is-copied'), 2000);
    });
  }
})();
