const menuButton = document.querySelector('.menu-button');
const navigation = document.querySelector('.site-nav');

if (menuButton && navigation) {
  function setMenuOpen(open) {
    menuButton.setAttribute('aria-expanded', String(open));
  }

  menuButton.hidden = false;
  menuButton.addEventListener('click', () => {
    setMenuOpen(menuButton.getAttribute('aria-expanded') !== 'true');
  });

  navigation.addEventListener('click', (event) => {
    if (event.target.closest('a')) setMenuOpen(false);
  });

  document.addEventListener('keydown', (event) => {
    if (event.key === 'Escape' && menuButton.getAttribute('aria-expanded') === 'true') {
      setMenuOpen(false);
      menuButton.focus();
    }
  });
}

const projectStack = document.querySelector('.project-stack--scroll');

if (projectStack && 'ResizeObserver' in window) {
  const items = [...projectStack.querySelectorAll('.project-stack-item')];
  const motion = window.matchMedia('(prefers-reduced-motion: reduce)');
  const header = document.querySelector('.site-header');
  const offset = 24;
  let frame = 0;

  function updateStack() {
    frame = 0;
    const inset = header.offsetHeight + 16;
    const pin = index => inset + index * offset;
    items.forEach((item, index) => item.style.setProperty('--stack-top', `${pin(index)}px`));
    const viewportHeight = document.documentElement.clientHeight;
    const heights = items.map(item => item.offsetHeight);
    const active = !motion.matches && items.every(
      (_, index) => heights[index] + pin(index) <= viewportHeight
    );
    const last = items.length - 1;
    projectStack.toggleAttribute('data-stacked', active);
    const tail = active ? Math.min(96, viewportHeight - pin(last) - heights[last]) : 0;
    projectStack.style.setProperty('--stack-end-space', `${tail}px`);
  }

  function scheduleStack() {
    if (!frame) frame = requestAnimationFrame(updateStack);
  }

  const observer = new ResizeObserver(scheduleStack);
  observer.observe(header);
  items.forEach(item => observer.observe(item));
  window.addEventListener('resize', scheduleStack);
  motion.addEventListener('change', scheduleStack);
  scheduleStack();
}

const serviceWheel = document.querySelector('.service-wheel');

if (serviceWheel) {
  const details = serviceWheel.querySelector('.service-list');
  const services = [...details.querySelectorAll('article')];
  const index = serviceWheel.querySelector('.service-wheel-index');
  const controls = serviceWheel.querySelector('.service-wheel-controls');
  const count = controls.querySelector('.service-wheel-count');
  const compact = window.matchMedia('(max-width: 48rem)');
  const reducedMotion = window.matchMedia('(prefers-reduced-motion: reduce)');
  const total = services.length;
  let active = 0;

  const choices = services.map((service, position) => {
    const button = document.createElement('button');
    button.type = 'button';
    button.textContent = service.querySelector('h3').textContent;
    button.setAttribute('aria-controls', service.id);
    button.addEventListener('click', () => selectService(position));
    index.append(button);
    return button;
  });

  function selectService(position) {
    const next = (position + total) % total;
    const delta = (next - active + total) % total;
    const radius = compact.matches ? 1 : 2;
    active = next;

    choices.forEach((choice, i) => {
      // Use the shortest signed distance so the last and first titles are neighbours.
      const distance = (i - active + total) % total;
      const slot = distance > total / 2 ? distance - total : distance;
      choice.style.setProperty('--slot', Math.max(-3, Math.min(3, slot)));
      choice.classList.toggle('is-edge', Math.abs(slot) === radius);
      choice.inert = Math.abs(slot) > radius;
      choice.tabIndex = slot === 0 ? 0 : -1;
      choice.setAttribute('aria-pressed', String(slot === 0));
      services[i].setAttribute('aria-hidden', String(slot !== 0));
    });
    count.textContent = `${active + 1} / ${total}`;

    if (delta && !index.hidden && !reducedMotion.matches) {
      const direction = delta <= total / 2 ? 1 : -1;
      services[active].querySelector('p').animate([
        { opacity: 0, transform: `translateY(${direction * 12}px)` },
        { opacity: 1, transform: 'translateY(0)' },
      ], { duration: 360, easing: 'cubic-bezier(.22,.65,.25,1)' });
    }
  }

  // // Leave passing page scrolls alone. A fully visible dial accepts wheel input.
  // let wheelDelta = 0;
  // let lastWheel = -Infinity;
  // let lastStep = -Infinity;
  // index.addEventListener('wheel', event => {
  //   if (event.ctrlKey || event.metaKey || event.shiftKey ||
  //       Math.abs(event.deltaY) <= Math.abs(event.deltaX)) return;

  //   const bounds = index.getBoundingClientRect();
  //   if (bounds.top < document.querySelector('.site-header').getBoundingClientRect().bottom ||
  //       bounds.bottom > window.innerHeight || !event.cancelable) return;

  //   event.preventDefault();
  //   const now = event.timeStamp;
  //   const direction = Math.sign(event.deltaY);
  //   if (now - lastWheel > 150 || Math.sign(wheelDelta) !== direction) wheelDelta = 0;
  //   lastWheel = now;

  //   // Accumulate small trackpad deltas and limit repeats during a long gesture.
  //   if (now - lastStep < 240) return;
  //   const unit = event.deltaMode === 1 ? 16 : event.deltaMode === 2 ? bounds.height : 1;
  //   wheelDelta += event.deltaY * unit;
  //   if (Math.abs(wheelDelta) < 32) return;
  //   wheelDelta = 0;
  //   lastStep = now;
  //   const focused = index.contains(document.activeElement);
  //   selectService(active + direction);
  //   if (focused) choices[active].focus({ preventScroll: true });
  // }, { passive: false });

  // Horizontal swipes leave vertical scrolling and pinch zoom to the browser.
  let start;
  let swiped = false;
  index.addEventListener('pointerdown', event => {
    swiped = false;
    if (event.pointerType === 'touch' && event.isPrimary) start = event;
  });
  index.addEventListener('pointercancel', () => { start = null; });
  index.addEventListener('pointerup', event => {
    if (event.pointerId !== start?.pointerId) return;
    const dx = event.clientX - start.clientX;
    const dy = event.clientY - start.clientY;
    start = null;
    if (Math.abs(dx) < 36 || Math.abs(dx) < Math.abs(dy) * 1.5) return;
    swiped = true;
    selectService(active + (dx < 0 ? 1 : -1));
  });
  index.addEventListener('click', event => {
    // A swipe can generate a click on its starting row. Keep keyboard clicks.
    if (swiped && event.detail) event.stopPropagation();
  }, true);

  function selectFromHash() {
    const position = services.findIndex(service => '#' + service.id === location.hash);
    if (position === -1) return;
    const focusWasInIndex = index.contains(document.activeElement);
    selectService(position);
    if (focusWasInIndex) choices[active].focus({ preventScroll: true });
  }

  controls.querySelectorAll('[data-step]').forEach(button => {
    button.addEventListener('click', () => selectService(active + Number(button.dataset.step)));
  });

  index.addEventListener('keydown', event => {
    const step = { ArrowUp: -1, ArrowLeft: -1, ArrowDown: 1, ArrowRight: 1 }[event.key];
    if (!step) return;
    event.preventDefault();
    selectService(active + step);
    choices[active].focus({ preventScroll: true });
  });

  compact.addEventListener('change', () => selectService(active));

  details.setAttribute('aria-live', 'polite');
  details.setAttribute('aria-atomic', 'true');
  selectService(0);
  selectFromHash();
  window.addEventListener('hashchange', selectFromHash);
  serviceWheel.classList.add('is-enhanced');
  index.hidden = false;
  controls.hidden = false;
}

const quoteForm = document.querySelector('.quote-form');

if (quoteForm) {
    const submit = quoteForm.querySelector('[type="submit"]');
    const label = submit.textContent;

    quoteForm.addEventListener('submit', async (event) => {
        event.preventDefault();

        if (submit.disabled) return;

        submit.disabled = true;
        submit.textContent = 'Sending…';

        try {
            const response = await fetch(quoteForm.action, {
                method: 'POST',
                body: new FormData(quoteForm)
            });

            if (!response.ok) throw new Error('Request failed');

            const html = await response.text();
            const doc = new DOMParser().parseFromString(html, 'text/html');
            const toast = doc.querySelector('.enquiry-toast');

            if (toast) {
                document.querySelector('.enquiry-toast')?.remove();
                document.body.appendChild(toast);

                setTimeout(() => toast.remove(), 6000);
            }
        } catch (error) {
            alert('Unable to process your request. Please try again.');
        } finally {
            submit.disabled = false;
            submit.textContent = label;
        }
    });
}

const toast = document.querySelector('.enquiry-toast');

if (toast) {
    setTimeout(() => {
        toast.remove();
    }, 6000);
}
