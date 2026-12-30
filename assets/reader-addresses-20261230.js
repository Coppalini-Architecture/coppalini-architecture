(() => {
  'use strict';
  const hash = () => {
    let id;
    try { id = decodeURIComponent(location.hash.slice(1)); } catch (_) { return; }
    if (!id) return;
    const target = document.getElementById(id);
    if (!target) return;
    const legacy = target.closest('.reader-legacy');
    if (legacy) {
      const link = target.querySelector('a[href^="/equations/#"]');
      if (link) location.replace(link.getAttribute('href'));
      return;
    }
    let opened = false;
    for (let parent = target.parentElement; parent; parent = parent.parentElement) {
      if (parent.tagName === 'DETAILS' && !parent.open) {
        parent.open = true;
        opened = true;
      }
    }
    if (opened) requestAnimationFrame(() => target.scrollIntoView({block:'start'}));
  };
  window.addEventListener('hashchange',hash);
  hash();
})();
