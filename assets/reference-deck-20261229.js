(() => {
  'use strict';
  const tools = document.getElementById('deck-tools');
  if (!tools) return;
  const search = document.getElementById('deck-search');
  const filter = document.getElementById('deck-row-filter');
  const reset = document.getElementById('deck-reset');
  const count = document.getElementById('deck-count');
  const cards = Array.from(document.querySelectorAll('[data-reference-card]'));
  const normalize = value => value.normalize('NFKD').replace(/\p{M}/gu, '').toLowerCase().trim();
  const records = cards.map(el => ({ el, text: normalize(el.textContent), rows: el.dataset.rows.split(' ') }));
  function read() {
    const terms = normalize(search.value).split(/\s+/).filter(Boolean);
    let visible = 0;
    for (const record of records) {
      const match = terms.every(term => record.text.includes(term)) && (!filter.value || record.rows.includes(filter.value));
      record.el.hidden = !match;
      if (match) visible++;
    }
    count.textContent = visible + ' / ' + records.length + ' references';
  }
  function clear() { search.value = ''; filter.value = ''; read(); }
  function revealHash() {
    const match = location.hash.match(/^#d(\d+)$/);
    if (!match) return;
    const target = document.getElementById('d' + match[1]);
    if (target && target.hidden) {
      clear();
      target.scrollIntoView({block: 'start'});
    }
  }
  search.addEventListener('input', read);
  filter.addEventListener('change', read);
  reset.addEventListener('click', clear);
  document.addEventListener('click', event => {
    const link = event.target.closest('a[href^="#d"]');
    if (!link) return;
    const target = document.getElementById(link.getAttribute('href').slice(1));
    if (target && target.matches('[data-reference-card]') && target.hidden) clear();
  });
  window.addEventListener('hashchange', revealHash);
  tools.hidden = false;
  read();
  revealHash();
})();
