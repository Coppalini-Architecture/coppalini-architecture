(() => {
  const host = document.querySelector('[data-lab-src]');
  if (!host) return;
  const still = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  if (still) { host.classList.add('is-still'); return; }
  let started = false;
  const start = () => {
    if (started) return;
    started = true;
    const frame = document.createElement('iframe');
    frame.src = host.dataset.labSrc;
    frame.title = host.dataset.labTitle || 'Gauge & Matter Laboratory';
    frame.loading = 'eager';
    frame.addEventListener('load', () => host.classList.add('is-running'));
    host.appendChild(frame);
  };
  if (!('IntersectionObserver' in window)) { start(); return; }
  const watch = new IntersectionObserver((entries) => {
    if (entries.some((entry) => entry.isIntersecting)) { start(); watch.disconnect(); }
  }, { rootMargin: '400px 0px' });
  watch.observe(host);
})();
