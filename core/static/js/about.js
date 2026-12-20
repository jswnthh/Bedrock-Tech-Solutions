import { relay } from '../vendor/hairline/relay.js?v=3';

// Hairline suspends playback off screen and respects reduced motion.
relay(document.querySelector('.company-network'), {
  theme: 'dark',
  intensity: 0.1,
  play: true,
});
