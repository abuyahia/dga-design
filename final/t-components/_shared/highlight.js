/* Marks the searched words in texts of the page. Shared by the templates with a search field.
   Load before the script of the template. The mark is <mark class="t-mark">. */
(() => {
  /* Same folding as the option search of Filtration: no tashkeel, no hamza, no capitals. */
  const fold = text => text.normalize('NFKD').replace(/[\u0300-\u036f\u0640\u064b-\u0655]/g, '').toLowerCase();
  const wordsOf = query => fold(query).split(/\s+/).filter(Boolean);

  /* Marks the words in one text. The letters never change, and tashkeel belongs to the letter before it. */
  function markText(node, words) {
    const letters = [];
    const signs = [];
    for (const sign of node.data) {
      const folded = fold(sign);
      if (!folded && letters.length) letters.at(-1).text += sign;
      else letters.push({ text: sign });
      for (let i = 0; i < folded.length; i += 1) signs.push(letters.at(-1));
    }
    const folded = fold(node.data);
    words.forEach(word => {
      for (let at = folded.indexOf(word); at >= 0; at = folded.indexOf(word, at + 1)) signs.slice(at, at + word.length).forEach(letter => { letter.marked = true; });
    });
    if (!letters.some(letter => letter.marked)) return;
    const parts = [];
    letters.forEach((letter, index) => {
      if (!index || Boolean(letter.marked) !== Boolean(letters[index - 1].marked)) {
        parts.push(letter.marked ? Object.assign(document.createElement('mark'), { className: 't-mark' }) : new Text());
      }
      parts.at(-1).textContent += letter.text;
    });
    node.replaceWith(...parts);
  }

  /* Replaces the marks of the elements with those of the new words. Other markup inside them stays. */
  function mark(elements, words) {
    elements.forEach(element => {
      element.querySelectorAll('.t-mark').forEach(old => old.replaceWith(...old.childNodes));
      element.normalize();
      const texts = document.createTreeWalker(element, NodeFilter.SHOW_TEXT);
      const list = [];
      while (texts.nextNode()) list.push(texts.currentNode);
      if (words.length) list.forEach(text => markText(text, words));
    });
  }

  window.TemplateHighlight = { fold, wordsOf, mark };
})();
