// The tile carousel on the home page, and the page colour that follows the app you are looking at. Without this script every tile is still a link to its app.
{
  const stage = document.querySelector('.stage'), cards = [...stage.querySelectorAll('.card')];
  const infos = document.querySelectorAll('.info'), tabs = document.querySelectorAll('.tabs button'), n = cards.length;
  let now = cards.findIndex(c => c.dataset.off === '0');

  // The section crossing the middle of the screen gives the page its colour. At the top, that is the chosen tile.
  const spots = [...document.querySelectorAll('.console, .panel, #tools')];
  let spot = spots[0];
  const paint = () => {
    const from = spot === spots[0] ? cards[now] : spot;
    document.body.style.setProperty('--tint', `color-mix(in oklab, ${from.style.getPropertyValue('--a')} 50%, white)`);
  };
  const watch = new IntersectionObserver(seen => {
    const hit = seen.find(s => s.isIntersecting);
    if (hit) { spot = hit.target; paint(); }
  }, { rootMargin: '-50% 0px -50% 0px' });
  spots.forEach(s => watch.observe(s));

  const pick = k => {
    now = (k + n) % n;
    cards.forEach((c, i) => {
      const off = (i - now + n + 2) % n - 2;
      if (Math.abs(off - c.dataset.off) > 2) { // it wraps round the back, so fade it in on the other side
        c.classList.add('jump');
        setTimeout(() => c.classList.remove('jump'), 60);
      }
      c.dataset.off = off;
      off ? c.removeAttribute('aria-current') : c.setAttribute('aria-current', 'true');
      infos[i].classList.toggle('show', !off);
    });
    tabs.forEach(t => t.setAttribute('aria-pressed', t.dataset.group === cards[now].dataset.group));
    paint();
  };

  let startX = null, swiped = false;
  stage.addEventListener('pointerdown', e => { startX = e.clientX; swiped = false; });
  addEventListener('pointerup', e => {
    if (startX === null) return;
    const dx = e.clientX - startX;
    startX = null;
    if (Math.abs(dx) > 40) { swiped = true; pick(now + (dx < 0 ? 1 : -1)); }
  });
  addEventListener('pointercancel', () => { startX = null; });

  cards.forEach((c, i) => {
    c.draggable = false;
    c.addEventListener('click', e => {
      if (swiped) { e.preventDefault(); swiped = false; }
      else if (i !== now && !e.metaKey && !e.ctrlKey) { e.preventDefault(); pick(i); }
    });
  });
  stage.addEventListener('keydown', e => {
    const step = { ArrowLeft: -1, ArrowRight: 1 }[e.key];
    if (!step) return;
    e.preventDefault();
    pick(now + step);
    if (e.target.matches('.card')) cards[now].focus({ preventScroll: true });
  });
  stage.querySelector('.prev').addEventListener('click', () => pick(now - 1));
  stage.querySelector('.next').addEventListener('click', () => pick(now + 1));
  tabs.forEach(t => t.addEventListener('click', () => pick(cards.findIndex(c => c.dataset.id === t.dataset.go))));
}
