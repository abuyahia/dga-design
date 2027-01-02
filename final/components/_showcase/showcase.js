/* ==========================================================================
   showcase.js — Shared Showcase Infrastructure
   Platform Code Design System
   --------------------------------------------------------------------------
   Responsibilities:
     1. Build the page shell (sidebar + header) from data attributes
     2. Initialize Preview / Code tabs on .showcase and .interactive
     3. Initialize Copy buttons
     4. Render Figma prop tags from data-props attributes
     5. Initialize indeterminate checkboxes (.showcase-indeterminate)

   Contract (HTML side):
     <body
       data-showcase
       data-current-component="button"
       data-showcase-title="Button Showcase">
       <div data-showcase-shell>
         <main data-showcase-content>
           <!-- component examples only — no shell markup -->
         </main>
       </div>
     </body>

   Required links in <head>:
     <link rel="stylesheet" href="../../../../token.css" />
     <link rel="stylesheet" href="../../../components/_showcase/showcase.css" />
     <script src="../../../components/_showcase/showcase.js" defer></script>
   ========================================================================== */

(function () {
  'use strict';

  /* ── Component registry ──────────────────────────────────────────────── */
  /*
     Add a new entry here whenever a new component gains a showcase.
     Order determines sidebar order. Composites in final/s-components need folder: 's-components', templates in final/t-components folder: 't-components'.
  */
  var COMPONENTS = [
    { id: 'accordion', label: 'Accordion' },
    { id: 'accordion-new', label: 'Accordion (New)' },
    { id: 'avatar', label: 'Avatar' },
    { id: 'breadcrumb', label: 'Breadcrumb' },
    { id: 'button', label: 'Button' },
    { id: 'card', folder: 's-components', label: 'Card' },
    { id: 'carousel', folder: 's-components', label: 'Carousel' },
    { id: 'charts', folder: 's-components', label: 'Charts' },
    { id: 'checkbox', label: 'Checkbox' },
    { id: 'chip', label: 'Chip' },
    { id: 'code-snippet', folder: 's-components', label: 'Code Snippet' },
    { id: 'content-switcher', label: 'Content Switcher' },
    { id: 'cookies-banner', folder: 's-components', label: 'Cookies Banner' },
    { id: 'date-picker', folder: 's-components', label: 'Date Picker' },
    { id: 'dga-links', label: 'DGA Links' },
    { id: 'digital-stamp', folder: 's-components', label: 'Digital Stamp' },
    { id: 'divider', label: 'Divider' },
    { id: 'file-upload', label: 'File Upload' },
    { id: 'filtration', folder: 's-components', label: 'Filtration' },
    { id: 'floating-button', label: 'Floating Button' },
    { id: 'footer', folder: 's-components', label: 'Footer' },
    { id: 'inline-alert', folder: 's-components', label: 'Inline Alert' },
    { id: 'input-affix', label: 'Input Affix' },
    { id: 'label', label: 'Label' },
    { id: 'life-journeys', folder: 't-components', label: 'Template: Life Journeys' },
    { id: 'about-entity', folder: 't-components', label: 'Template: About Entity' },
    { id: 'e-participation', folder: 't-components', label: 'Template: e-Participation' },
    { id: 'content-page', folder: 't-components', label: 'Template: Content Page' },
    { id: 'search-page', folder: 't-components', label: 'Template: Search Page' },
    { id: 'page-not-found', folder: 't-components', label: 'Template: Page Not Found' },
    { id: 'site-map', folder: 't-components', label: 'Template: Site Map' },
    { id: 'faq-page', folder: 't-components', label: 'Template: FAQ' },
    { id: 'form-page', folder: 't-components', label: 'Template: Form' },
    { id: 'help-support', folder: 't-components', label: 'Template: Help & Support' },
    { id: 'contact-us', folder: 't-components', label: 'Template: Contact Us' },
    { id: 'feedback-section', folder: 't-components', label: 'Template: Feedback Section' },
    { id: 'service-page', folder: 't-components', label: 'Template: Service Page' },
    { id: 'home-page', folder: 't-components', label: 'Template: Home Page' },
    { id: 'foundations', folder: 't-components', label: 'Foundations' },
    { id: 'link', label: 'Link' },
    { id: 'list', label: 'List' },
    { id: 'loading', label: 'Loading' },
    { id: 'menu', folder: 's-components', label: 'Menu' },
    { id: 'metric', folder: 's-components', label: 'Metric' },
    { id: 'modal', folder: 's-components', label: 'Modal' },
    { id: 'nav-drawer', folder: 's-components', label: 'Nav Drawer' },
    { id: 'navigation-header', folder: 's-components', label: 'Navigation Header' },
    { id: 'notification', folder: 's-components', label: 'Notification' },
    { id: 'notification-toast', folder: 's-components', label: 'Notification Toast' },
    { id: 'number-input', label: 'Number Input' },
    { id: 'page-feedback', folder: 's-components', label: 'Page Feedback' },
    { id: 'pagination', label: 'Pagination' },
    { id: 'progress-bar', label: 'Progress Bar' },
    { id: 'progress-indicator', label: 'Progress Indicator' },
    { id: 'quote', label: 'Quote' },
    { id: 'radial-stepper', label: 'Radial Stepper' },
    { id: 'radio', label: 'Radio' },
    { id: 'rating', label: 'Rating' },
    { id: 'search-box', folder: 's-components', label: 'Search Box' },
    { id: 'second-nav-header', folder: 's-components', label: 'Second Nav Header' },
    { id: 'select', label: 'Select' },
    { id: 'service-card', folder: 's-components', label: 'Service Card' },
    { id: 'service-rating', folder: 's-components', label: 'Service Rating' },
    { id: 'skeleton', label: 'Skeleton' },
    { id: 'slideout-menu', folder: 's-components', label: 'Slideout Menu' },
    { id: 'slider', label: 'Slider' },
    { id: 'structured-list', folder: 's-components', label: 'Structured List' },
    { id: 'switch', label: 'Switch' },
    { id: 'tab', label: 'Tab' },
    { id: 'table', label: 'Table' },
    { id: 'table-of-contents', label: 'Table of Contents' },
    { id: 'tag', label: 'Tag' },
    { id: 'text-input', label: 'Text Input' },
    { id: 'textarea', label: 'Textarea' },
    { id: 'tooltip', label: 'Tooltip' },
  ];

  /* ── Read body data attributes ───────────────────────────────────────── */

  var body = document.body;
  var currentComponent = body.getAttribute('data-current-component') || '';
  var showcaseTitle = body.getAttribute('data-showcase-title') || '';

  /* ── 1. Shell builder ────────────────────────────────────────────────── */

  function buildShell() {
    var shell = document.querySelector('[data-showcase-shell]');
    if (!shell) return;

    var sidebar = buildSidebar();
    shell.insertBefore(sidebar, shell.firstChild);
    revealCurrent(sidebar);

    if (showcaseTitle) {
      var content = shell.querySelector('[data-showcase-content]');
      if (content) buildHeader(content);
    }
  }

  /* ── 2. Sidebar ──────────────────────────────────────────────────────── */

  function buildSidebar() {
    var aside = document.createElement('aside');
    aside.setAttribute('data-showcase-sidebar', '');
    aside.dir = 'ltr';

    var nav = document.createElement('nav');
    nav.className = 'showcase-sidebar__nav';
    nav.setAttribute('aria-label', 'Component showcases');

    COMPONENTS.forEach(function (comp) {
      var a = document.createElement('a');
      a.href = '../../../' + (comp.folder || 'components') + '/' + comp.id + '/showcases/index.html';
      a.className = 'showcase-sidebar__link';
      a.textContent = comp.label;

      if (comp.id === currentComponent) {
        a.classList.add('is-active');
        a.setAttribute('aria-current', 'page');
      }

      nav.appendChild(a);
    });

    aside.appendChild(nav);
    return aside;
  }

  /* Bring the current entry into view without scrolling the page itself:
     the sidebar scrolls vertically on desktop, its nav horizontally on mobile. */
  function revealCurrent(sidebar) {
    var link = sidebar.querySelector('[aria-current="page"]');
    if (!link) return;
    var nav = link.parentNode;
    var linkBox = link.getBoundingClientRect();
    var sidebarBox = sidebar.getBoundingClientRect();
    var navBox = nav.getBoundingClientRect();
    if (linkBox.bottom > sidebarBox.bottom) {
      sidebar.scrollTop += linkBox.top - sidebarBox.top - sidebar.clientHeight / 2;
    }
    if (linkBox.right > navBox.right) {
      nav.scrollLeft += linkBox.left - navBox.left - nav.clientWidth / 2;
    }
  }

  /* ── 3. Page header ──────────────────────────────────────────────────── */

  function buildHeader(content) {
    var componentName = showcaseTitle.replace(/\s*Showcase\s*$/i, '').trim();

    var header = document.createElement('header');
    header.className = 'page__header';

    var meta = document.createElement('p');
    meta.className = 'page__meta';
    meta.textContent = 'Design System / Components / ' + componentName;

    var h1 = document.createElement('h1');
    h1.className = 'page__title';
    h1.textContent = showcaseTitle;

    header.appendChild(meta);
    header.appendChild(h1);
    content.insertBefore(header, content.firstChild);
  }

  /* ── 4. Preview / Code tabs ──────────────────────────────────────────── */

  function extractComponentCode(el) {
    if (el.classList.contains('showcase')) {
      var parts = [];

      el.querySelectorAll('.showcase__row').forEach(function (row) {
        var labelEl = row.querySelector('.showcase__label');
        var labelText = labelEl ? labelEl.textContent.trim() : '';
        var itemEl = row.querySelector('.showcase__item');
        var code;

        if (itemEl) {
          /* Strip prop-tags from code output — they are showcase-only markup */
          var clone = itemEl.cloneNode(true);
          var propTags = clone.querySelector('.prop-tags');
          if (propTags) propTags.parentNode.removeChild(propTags);
          code = clone.innerHTML.trim();
        } else {
          var siblings = Array.from(row.children).filter(function (c) {
            return c !== labelEl;
          });
          code = siblings.map(function (c) { return c.outerHTML; }).join('\n').trim();
        }

        if (labelText) parts.push('<!-- ' + labelText + ' -->');
        if (code) parts.push(code);
        parts.push('');
      });

      return parts.join('\n').trim();
    }

    if (el.classList.contains('interactive')) {
      var items = Array.from(el.children).filter(function (c) {
        return !c.classList.contains('interactive__title');
      });
      return items.map(function (c) { return c.outerHTML; }).join('\n\n').trim();
    }

    return el.innerHTML.trim();
  }

  function initTabs() {
    document.querySelectorAll('.showcase, .interactive').forEach(function (el) {
      var sourceHTML = extractComponentCode(el);

      /* Wrapper block */
      var block = document.createElement('div');
      block.className = 'preview-block';

      /* Tab bar */
      var tabBar = document.createElement('div');
      tabBar.className = 'preview-tabs';
      tabBar.setAttribute('role', 'tablist');

      var btnPreview = document.createElement('button');
      btnPreview.type = 'button';
      btnPreview.className = 'preview-tab is-active';
      btnPreview.textContent = 'Preview';
      btnPreview.setAttribute('role', 'tab');
      btnPreview.setAttribute('aria-selected', 'true');

      var btnCode = document.createElement('button');
      btnCode.type = 'button';
      btnCode.className = 'preview-tab';
      btnCode.textContent = 'Code';
      btnCode.setAttribute('role', 'tab');
      btnCode.setAttribute('aria-selected', 'false');

      tabBar.appendChild(btnPreview);
      tabBar.appendChild(btnCode);

      /* Preview pane */
      var previewPane = document.createElement('div');
      previewPane.className = 'preview-pane';
      previewPane.setAttribute('role', 'tabpanel');

      /* Code pane */
      var codePane = document.createElement('div');
      codePane.className = 'code-pane';
      codePane.hidden = true;
      codePane.setAttribute('role', 'tabpanel');

      var toolbar = document.createElement('div');
      toolbar.className = 'code-pane__toolbar';

      var copyBtn = document.createElement('button');
      copyBtn.type = 'button';
      copyBtn.className = 'code-copy-btn';
      copyBtn.textContent = 'Copy';
      toolbar.appendChild(copyBtn);

      var pre = document.createElement('pre');
      var code = document.createElement('code');
      code.textContent = sourceHTML;
      pre.appendChild(code);

      codePane.appendChild(toolbar);
      codePane.appendChild(pre);

      /* Assemble */
      el.parentNode.insertBefore(block, el);
      previewPane.appendChild(el);
      block.appendChild(tabBar);
      block.appendChild(previewPane);
      block.appendChild(codePane);

      /* Tab activation */
      function activate(showCode) {
        btnPreview.classList.toggle('is-active', !showCode);
        btnPreview.setAttribute('aria-selected', showCode ? 'false' : 'true');
        btnCode.classList.toggle('is-active', showCode);
        btnCode.setAttribute('aria-selected', showCode ? 'true' : 'false');
        previewPane.hidden = showCode;
        codePane.hidden = !showCode;
      }

      btnPreview.addEventListener('click', function () { activate(false); });
      btnCode.addEventListener('click', function () { activate(true); });

      /* Copy button */
      copyBtn.addEventListener('click', function () {
        if (navigator.clipboard && navigator.clipboard.writeText) {
          navigator.clipboard.writeText(sourceHTML).then(function () {
            copyBtn.textContent = 'Copied!';
            setTimeout(function () { copyBtn.textContent = 'Copy'; }, 2000);
          }).catch(function () {
            fallbackCopy(sourceHTML, copyBtn);
          });
        } else {
          fallbackCopy(sourceHTML, copyBtn);
        }
      });
    });
  }

  function fallbackCopy(text, btn) {
    var ta = document.createElement('textarea');
    ta.value = text;
    ta.style.cssText = 'position:fixed;top:-9999px;left:-9999px;opacity:0';
    document.body.appendChild(ta);
    ta.select();
    try {
      document.execCommand('copy');
      btn.textContent = 'Copied!';
      setTimeout(function () { btn.textContent = 'Copy'; }, 2000);
    } catch (e) {
      btn.textContent = 'Error';
      setTimeout(function () { btn.textContent = 'Copy'; }, 2000);
    }
    document.body.removeChild(ta);
  }

  /* ── 5. Figma prop tags ──────────────────────────────────────────────── */

  function initPropTags() {
    document.querySelectorAll('.showcase__row[data-props]').forEach(function (row) {
      var labelEl = row.querySelector('.showcase__label');
      var others = Array.from(row.children).filter(function (c) { return c !== labelEl; });
      if (!others.length) return;

      var first = others[0];
      var item;

      if (first.classList.contains('showcase__item')) {
        item = first;
      } else {
        item = document.createElement('div');
        item.className = 'showcase__item';
        first.replaceWith(item);
        item.appendChild(first);
      }

      row.style.alignItems = 'flex-start';

      var tags = document.createElement('div');
      tags.className = 'prop-tags';

      row.getAttribute('data-props').split(',').forEach(function (part) {
        part = part.trim();
        var eq = part.indexOf('=');
        if (eq < 0) return;
        var k = part.slice(0, eq).trim();
        var v = part.slice(eq + 1).trim();
        var t = document.createElement('span');
        t.className = 'prop-tag';
        t.innerHTML =
          '<span class="prop-tag__key">' + escapeHtml(k) + '</span>' +
          '<span class="prop-tag__eq">=</span>' +
          '<span class="prop-tag__val">' + escapeHtml(v) + '</span>';
        tags.appendChild(t);
      });

      item.appendChild(tags);
    });
  }

  function escapeHtml(str) {
    return str
      .replace(/&/g, '&amp;')
      .replace(/</g, '&lt;')
      .replace(/>/g, '&gt;')
      .replace(/"/g, '&quot;');
  }

  /* ── 6. sc-tabs wiring (used by inline-alert and similar showcases) ─── */

  function initScTabs() {
    document.querySelectorAll('.sc-tabs[role="tablist"]').forEach(function (tablist) {
      var tabs = Array.from(tablist.querySelectorAll('.sc-tab'));

      tabs.forEach(function (tab) {
        tab.addEventListener('click', function () {
          var targetId = tab.getAttribute('data-tab-target');
          if (!targetId) return;

          tabs.forEach(function (t) {
            t.classList.remove('sc-tab--active');
            t.setAttribute('aria-selected', 'false');
          });

          tab.classList.add('sc-tab--active');
          tab.setAttribute('aria-selected', 'true');

          var item = tablist.closest('.sc-item');
          if (!item) return;

          item.querySelectorAll('.sc-panel').forEach(function (panel) {
            panel.hidden = (panel.id !== targetId);
          });
        });
      });
    });

    document.querySelectorAll('.sc-copy').forEach(function (btn) {
      btn.addEventListener('click', function () {
        var panel = btn.closest('.sc-panel--code');
        if (!panel) return;
        var pre = panel.querySelector('pre');
        var text = pre ? pre.textContent : '';

        if (navigator.clipboard && navigator.clipboard.writeText) {
          navigator.clipboard.writeText(text).then(function () {
            btn.textContent = 'Copied!';
            setTimeout(function () { btn.textContent = 'Copy'; }, 2000);
          }).catch(function () { fallbackCopy(text, btn); });
        } else {
          fallbackCopy(text, btn);
        }
      });
    });
  }

  /* ── 7. Indeterminate checkboxes ─────────────────────────────────────── */

  function initIndeterminate() {
    document.querySelectorAll('.showcase-indeterminate').forEach(function (input) {
      input.indeterminate = true;
    });
  }

  /* ── Bootstrap ───────────────────────────────────────────────────────── */

  document.addEventListener('DOMContentLoaded', function () {
    buildShell();
    initTabs();
    initPropTags();
    initIndeterminate();
    initScTabs();
  });

}());
