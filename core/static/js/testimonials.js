// Adapted from the supplied React Bits InfiniteSpiral for Django-rendered content.
const section = document.querySelector('#testimonials');
const stage = section.querySelector('.testimonial-spiral');
const originals = [...stage.children];

if (originals.length > 1) {
  const quotes = [...section.querySelectorAll('figure')];
  const controls = section.querySelector('.testimonial-controls');
  const toggle = controls.querySelector('.spiral-toggle');
  const motion = matchMedia('(prefers-reduced-motion: reduce)');
  const wrap = (value, length) => ((value % length) + length) % length;

  // Repeat complete sets so the photo and quote agree across the loop boundary.
  while (stage.childElementCount < 11) {
    originals.forEach(card => stage.append(card.cloneNode(true)));
  }
  stage.classList.add('is-moving');
  controls.hidden = false;
  const cards = [...stage.children];
  let position = 0;
  let target = 0;
  let selected = -1;
  let visible = false;
  let paused = false;
  let hovered = false;
  let drag;
  let frame;
  let timer;
  let lastTime = 0;
  let auto = false;
  let previousScroll = window.scrollY;

  function draw() {
    const fit = Math.min(1, stage.clientHeight / 600, stage.clientWidth / 540);
    const radius = 170 * fit;
    const half = cards.length / 2;
    cards.forEach((card, i) => {
      const offset = wrap(i - position + half, cards.length) - half;
      const edge = Math.abs(offset) / 5;
      card.hidden = edge >= 1;
      if (card.hidden) return;
      const angle = offset * 2 * Math.PI / 7;
      const x = Math.sin(angle) * radius;
      const depth = Math.cos(angle);
      const scale = (1.2 - .2 * edge) * 1000 / (1000 - depth * radius);
      card.style.transform = `translate(-50%, -50%) translate3d(${x}px, ${offset * 60 * fit}px, 0) scale(${scale})`;
      card.style.opacity = Math.min(1, (1 - edge) * 3);
      card.style.filter = edge > .4 ? `blur(${(edge - .4) * 8}px)` : 'none';
      card.style.zIndex = Math.round(10 + depth * 10);
    });
    const current = wrap(Math.round(position), originals.length);
    if (current !== selected) {
      selected = current;
      quotes.forEach((quote, i) => { quote.setAttribute('aria-hidden', String(i !== selected)); });
    }
  }

  function animate(time) {
    const elapsed = Math.min(50, time - lastTime);
    lastTime = time;
    if (auto && !quotes.length) {
      // The visual preview follows the page without consuming scroll events.
      const travel = Math.max(-1.5, Math.min(1.5, (window.scrollY - previousScroll) / 220));
      previousScroll = window.scrollY;
      target += elapsed * .00055 + travel;
    }
    position += (target - position) * (1 - Math.exp(-elapsed / 110));
    if (Math.abs(target - position) < .002) position = target;
    draw();
    frame = position === target && !(auto && !quotes.length) ? null : requestAnimationFrame(animate);
  }

  function schedule() {
    clearTimeout(timer);
    section.querySelector('.testimonial-quotes').setAttribute('aria-live', paused || motion.matches ? 'polite' : 'off');
    toggle.hidden = motion.matches;
    toggle.textContent = paused ? 'Play' : 'Pause';
    auto = visible && !paused && !hovered && !drag && !motion.matches;
    if (auto && !quotes.length) {
      previousScroll = window.scrollY;
      if (!frame) {
        lastTime = performance.now();
        frame = requestAnimationFrame(animate);
      }
    } else if (auto) {
      // Give longer quotes enough reading time before advancing.
      const words = quotes[wrap(Math.round(target), quotes.length)].textContent.trim().split(/\s+/).length || 0;
      timer = setTimeout(() => move(target + 1), Math.max(6000, words * 350));
    }
  }

  function move(next) {
    target = next;
    if (motion.matches) {
      cancelAnimationFrame(frame);
      frame = null;
      position = target;
      draw();
    } else if (!frame) {
      lastTime = performance.now();
      frame = requestAnimationFrame(animate);
    }
    schedule();
  }

  controls.querySelectorAll('[data-step]').forEach(button => {
    button.addEventListener('click', () => {
      paused = true;
      move(Math.round(target) + Number(button.dataset.step));
    });
  });
  toggle.addEventListener('click', () => { paused = !paused; schedule(); });
  stage.addEventListener('mouseenter', () => { hovered = true; schedule(); });
  stage.addEventListener('mouseleave', () => { hovered = false; schedule(); });

  stage.addEventListener('pointerdown', event => {
    if (!event.isPrimary || event.button !== 0) return;
    stage.setPointerCapture(event.pointerId);
    drag = { x: event.clientX, y: event.clientY, position };
    schedule();
  });
  stage.addEventListener('pointermove', event => {
    if (!drag || !event.isPrimary) return;
    const dx = drag.x - event.clientX;
    const dy = drag.y - event.clientY;
    const distance = Math.abs(dx) > Math.abs(dy) ? dx : dy;
    const next = drag.position + distance / 95;
    move(motion.matches ? Math.round(next) : next);
  });
  stage.addEventListener('lostpointercapture', () => {
    drag = null;
    move(Math.round(target));
  });

  motion.addEventListener('change', () => move(Math.round(target)));
  new ResizeObserver(draw).observe(stage);
  new IntersectionObserver(([entry]) => {
    visible = entry.isIntersecting;
    schedule();
  }).observe(section);
  draw();
}
