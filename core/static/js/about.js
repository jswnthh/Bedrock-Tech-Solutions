import { relay } from '../vendor/hairline/relay.js';

const stage = document.querySelector('.company-network');
const toggle = document.querySelector('.network-toggle');
const network = relay(stage, { theme: 'dark', intensity: 0.35, play: true });

// Hairline pauses its tour off screen and respects reduced motion.
toggle.hidden = false;
toggle.addEventListener('click', () => {
  const paused = toggle.classList.toggle('is-paused');
  network.update({ play: !paused });
  toggle.setAttribute('aria-label', paused ? 'Play network animation' : 'Pause network animation');
});
