/* Nav Drawer — group disclosure and the modal version.
   Markup starts expanded, so every link is reachable without this file. */
(function () {
  'use strict';

  var EVENT = 'nav-drawer:toggle';
  var mounted = new WeakSet();

  function emit(target, detail) {
    target.dispatchEvent(new CustomEvent(EVENT, { bubbles: true, detail: detail }));
  }

  function setExpanded(button, expanded, silent) {
    button.setAttribute('aria-expanded', String(expanded));
    if (!silent) emit(button, { type: 'group', expanded: expanded });
  }

  function mountDialog(dialog) {
    var opener = null;
    var openers = dialog.id
      ? [].slice.call(document.querySelectorAll('[data-nav-drawer-open="' + CSS.escape(dialog.id) + '"]'))
      : [];

    openers.forEach(function (button) {
      button.setAttribute('aria-haspopup', 'dialog');
      button.setAttribute('aria-expanded', String(dialog.open));
      button.addEventListener('click', function (event) {
        event.preventDefault();
        if (dialog.open) return;
        opener = button;
        dialog.showModal();
        button.setAttribute('aria-expanded', 'true');
        emit(dialog, { type: 'drawer', expanded: true });
      });
    });

    dialog.addEventListener('click', function (event) {
      if (event.target.closest('[data-nav-drawer-close]')) { dialog.close(); return; }
      var link = event.target.closest('a[href]');
      if (link && link.getAttribute('href').charAt(0) === '#') { dialog.close(); return; }
      if (event.target !== dialog) return;
      var box = dialog.getBoundingClientRect();
      var inside = event.clientX >= box.left && event.clientX <= box.right &&
        event.clientY >= box.top && event.clientY <= box.bottom;
      if (!inside) dialog.close();
    });

    /* Escape, the close button and an outside click all end here. */
    dialog.addEventListener('close', function () {
      openers.forEach(function (button) { button.setAttribute('aria-expanded', 'false'); });
      if (opener) opener.focus();
      opener = null;
      emit(dialog, { type: 'drawer', expanded: false });
    });
  }

  function mountDrawer(drawer) {
    if (mounted.has(drawer)) return;
    mounted.add(drawer);

    drawer.querySelectorAll('.nav-drawer__item[aria-expanded]').forEach(function (button) {
      /* Start collapsed only once the script can open the group again. */
      if (button.hasAttribute('data-collapsed')) {
        var panel = button.nextElementSibling;
        var current = panel && panel.querySelector('[aria-current="page"]');
        setExpanded(button, Boolean(current), true);
      }
      button.addEventListener('click', function () {
        setExpanded(button, button.getAttribute('aria-expanded') !== 'true');
      });
    });

    if (drawer.tagName === 'DIALOG') mountDialog(drawer);
  }

  function mount(root) {
    var scope = root || document;
    if (scope.matches && scope.matches('[data-nav-drawer]')) mountDrawer(scope);
    scope.querySelectorAll('[data-nav-drawer]').forEach(mountDrawer);
  }

  window.PlatformNavDrawer = { mount: mount };

  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', function () { mount(document); });
  else mount(document);
})();
