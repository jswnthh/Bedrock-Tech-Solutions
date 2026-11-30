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

const serviceWheel = document.querySelector('.service-wheel');

if (serviceWheel) {
  const details = serviceWheel.querySelector('.service-list');
  const services = [...details.querySelectorAll('article')];
  const index = serviceWheel.querySelector('.service-wheel-index');
  const controls = serviceWheel.querySelector('.service-wheel-controls');
  const count = controls.querySelector('.service-wheel-count');
  const visibleRadius = 2;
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
    active = (position + services.length) % services.length;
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
    const step = {ArrowUp: -1, ArrowLeft: -1, ArrowDown: 1, ArrowRight: 1}[event.key];
    if (!step) return;
    event.preventDefault();
    selectService(active + step);
    choices[active].focus();
  });

  let wheelDistance = 0;
  let lastWheelEvent = -Infinity;

  index.addEventListener('wheel', event => {
    if (!event.cancelable || event.defaultPrevented || event.ctrlKey || event.metaKey ||
        event.shiftKey || Math.abs(event.deltaY) <= Math.abs(event.deltaX)) return;

    event.preventDefault();
    const unit = event.deltaMode === WheelEvent.DOM_DELTA_LINE ? 16 :
      event.deltaMode === WheelEvent.DOM_DELTA_PAGE ? index.clientHeight : 1;
    const distance = event.deltaY * unit;
    if (event.timeStamp - lastWheelEvent > 150 || Math.sign(wheelDistance) !== Math.sign(distance)) {
      wheelDistance = 0;
    }
    lastWheelEvent = event.timeStamp;
    wheelDistance += distance;
    if (Math.abs(wheelDistance) < 40) return;

    const focusWasInIndex = index.contains(document.activeElement);
    selectService(active + Math.sign(wheelDistance));
    if (focusWasInIndex) choices[active].focus({preventScroll: true});
    wheelDistance = 0;
  }, {passive: false});

  details.setAttribute('aria-live', 'polite');
  details.setAttribute('aria-atomic', 'true');
  selectService(0);
  selectFromHash();
  window.addEventListener('hashchange', selectFromHash);
  serviceWheel.classList.add('is-enhanced');
  index.hidden = false;
  controls.hidden = false;
}
