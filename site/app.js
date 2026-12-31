// The sliding panels on the home page, and the page colour that follows the app you are looking at.
// Without this script the first panel is open and every other panel is a link to its app.
{
  const panes = [...document.querySelectorAll('.pane')], tabs = document.querySelectorAll('.bar button'), n = panes.length;
  const small = matchMedia('(max-width:860px)');
  let now = panes.findIndex(p => p.classList.contains('on'));

  // The section crossing the middle of the screen gives the page its colour. At the top, that is the open panel.
  const first = document.querySelector('.first');
  let spot = first;
  const paint = () => {
    const from = spot === first ? panes[now] : spot;
    document.body.style.setProperty('--bg', from.dataset.bg);
  };
  const watch = new IntersectionObserver(seen => {
    const hit = seen.find(s => s.isIntersecting);
    if (hit) { spot = hit.target; paint(); }
  }, { rootMargin: '-50% 0px -50% 0px' });
  [first, ...document.querySelectorAll('main [data-bg]')].forEach(s => watch.observe(s));

  const pick = (k, focus) => {
    now = (k + n) % n;
    panes.forEach((p, i) => p.classList.toggle('on', i === now));
    tabs.forEach(t => t.setAttribute('aria-pressed', t.dataset.group === panes[now].dataset.group));
    paint();
    if (focus) setTimeout(() => panes[now].querySelector('.play').focus({ preventScroll: true }), 420);
    if (small.matches) setTimeout(() => panes[now].scrollIntoView({ block: 'nearest', behavior: 'smooth' }), 720);
  };

  panes.forEach((p, i) => p.querySelector('.open').addEventListener('click', e => {
    if (e.metaKey || e.ctrlKey || e.shiftKey) return;
    e.preventDefault();
    pick(i, true);
  }));
  document.querySelector('.panes').addEventListener('keydown', e => {
    const step = { ArrowLeft: -1, ArrowUp: -1, ArrowRight: 1, ArrowDown: 1 }[e.key];
    if (!step) return;
    e.preventDefault();
    pick(now + step, true);
  });
  tabs.forEach(t => t.addEventListener('click', () => pick(panes.findIndex(p => p.id === 'pane-' + t.dataset.go))));
}
