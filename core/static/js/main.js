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
  const wheelAnimations = new Map();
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

  function animateIn(element, offset, opacity) {
    const animation = element.animate(
      [
        { transform: `translateY(${offset}px)`, opacity },
        { transform: 'translateY(0)', opacity: 1 },
      ],
      { duration: 320, easing: 'cubic-bezier(0.2, 0.65, 0.3, 1)' },
    );
    wheelAnimations.set(element, animation);
    animation.onfinish = () => {
      if (wheelAnimations.get(element) === animation) wheelAnimations.delete(element);
    };
  }

  function selectService(position, animate = true) {
    const next = (position + services.length) % services.length;
    const shouldAnimate = animate && next !== active && !index.hidden && !reducedMotion.matches;
    const previousRows = new Map();
    if (shouldAnimate) {
      choices.filter(choice => !choice.hidden).forEach(choice => {
        previousRows.set(choice, choice.getBoundingClientRect().top);
      });
    }
    if (next !== active) {
      wheelAnimations.forEach(animation => animation.cancel());
      wheelAnimations.clear();
    }

    const forwardSteps = (next - active + services.length) % services.length;
    const direction = forwardSteps <= services.length / 2 ? 1 : -1;
    const visibleRadius = compact.matches ? 1 : 2;
    active = next;
    services.forEach((service, i) => {
      service.hidden = i !== active;
      const choice = choices[i];
      const slot = (i - active + services.length + visibleRadius) % services.length;
      choice.hidden = slot > visibleRadius * 2;
      choice.tabIndex = i === active ? 0 : -1;
      choice.setAttribute('aria-pressed', String(i === active));
      choice.style.order = slot;
    });
    count.textContent = `${active + 1} / ${services.length}`;

    if (shouldAnimate) {
      const visibleChoices = choices.filter(choice => !choice.hidden);
      const rowPositions = visibleChoices.map(choice => choice.getBoundingClientRect().top);
      visibleChoices.forEach((choice, i) => {
        const previousTop = previousRows.get(choice);
        const entering = previousTop === undefined;
        const offset = entering ? direction * 20 : previousTop - rowPositions[i];
        animateIn(choice, offset, entering ? 0 : 1);
      });
      animateIn(count, direction * 6, 0.4);
      animateIn(services[active].querySelector('p'), direction * 8, 0.4);
    }
  }

  function selectFromHash() {
    const position = services.findIndex(service => '#' + service.id === location.hash);
    if (position === -1) return;
    const focusWasInIndex = index.contains(document.activeElement);
    selectService(position);
    if (focusWasInIndex) choices[active].focus();
  }

  controls.querySelectorAll('[data-step]').forEach(button => {
    button.addEventListener('click', () => selectService(active + Number(button.dataset.step)));
  });

  index.addEventListener('keydown', event => {
    const step = { ArrowUp: -1, ArrowLeft: -1, ArrowDown: 1, ArrowRight: 1 }[event.key];
    if (!step) return;
    event.preventDefault();
    selectService(active + step);
    choices[active].focus();
  });

  compact.addEventListener('change', () => selectService(active, false));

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

  quoteForm.addEventListener('submit', event => {
    if (submit.disabled) {
      event.preventDefault();
      return;
    }
    submit.disabled = true;
    submit.textContent = 'Sending…';
    quoteForm.setAttribute('aria-busy', 'true');
  });

  window.addEventListener('pageshow', () => {
    submit.disabled = false;
    submit.textContent = label;
    quoteForm.removeAttribute('aria-busy');
  });
}
