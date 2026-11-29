(() => {
  const FULL = '/models/view/clear-onyx-gauge-laboratory-v0.5.7#signal-frame';
  // The embedded lab keeps only the Signal Frame heading; link it to the full Signal Frame.
  const linkSignalFrame = (frame) => {
    try {
      const doc = frame.contentDocument;
      const heading = doc && doc.getElementById('signal-frame-title');
      if (!heading || heading.querySelector('a')) return;
      const link = doc.createElement('a');
      link.href = FULL;
      link.target = '_top';
      link.textContent = heading.textContent.replace(/\.\s*$/, '') + ' \u2192';
      link.style.cssText = 'color:inherit;text-decoration:underline;text-underline-offset:.22em';
      heading.textContent = '';
      heading.appendChild(link);
    } catch (error) { /* cross-origin or not yet parsed: leave the heading as is */ }
  };
  const bind = (frame) => {
    frame.addEventListener('load', () => linkSignalFrame(frame));
    if (frame.contentDocument && frame.contentDocument.readyState === 'complete') linkSignalFrame(frame);
  };

  const fixed = document.querySelector('.architecture-lab-landing iframe');
  if (fixed) bind(fixed);

  const host = document.querySelector('[data-lab-src]');
  if (!host) return;
  const still = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  if (still) { host.classList.add('is-still'); return; }
  let started = false;
  const start = () => {
    if (started) return;
    started = true;
    const frame = document.createElement('iframe');
    frame.title = host.dataset.labTitle || 'Gauge & Matter Laboratory';
    frame.loading = 'eager';
    frame.addEventListener('load', () => host.classList.add('is-running'));
    bind(frame);
    frame.src = host.dataset.labSrc;
    host.appendChild(frame);
  };
  if (!('IntersectionObserver' in window)) { start(); return; }
  const watch = new IntersectionObserver((entries) => {
    if (entries.some((entry) => entry.isIntersecting)) { start(); watch.disconnect(); }
  }, { rootMargin: '400px 0px' });
  watch.observe(host);
})();
