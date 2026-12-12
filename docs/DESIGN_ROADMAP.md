# Design implementation roadmap

[Audit baseline](DESIGN_AUDIT.md) | [Design system](DESIGN_SYSTEM.md)

Each group is a separate suggested commit. Keep the existing Django routes, palette, landscape, glass surfaces, type families and wheel. Check off work after regression and rendered verification.

## P0 | Publication and navigation

- [x] Restore both About links with an existing company description.
- [x] Remove the unrelated newsletter testimonials from public output.
- [x] Exclude sample projects from both listings while preserving genuine entries and empty states.
- [x] Verify validation, delivery and recoverable failures with isolated email.

## P1 | Service interaction

- [x] Allow normal wheel scrolling without changing selection.
- [x] Shorten selection movement and keep keyboard, buttons and hash selection working.
- [x] Bring mobile detail and controls closer to the selected service.

## P1 | Typography and accessibility

- [x] Restore responsive heading hierarchy across the three pages.
- [x] Strengthen quote field boundaries and verify focus.
- [x] Show pending feedback and block repeated submissions.
- [x] Check menu, keyboard navigation, reduced motion and reduced transparency.

## Review gate

- [ ] Review P0 and P1 before starting either later phase.

## P2 | Visual consistency, deferred

- [ ] Differentiate glass elevations and reduce grain behind dense text.
- [ ] Align panel padding and section spacing with the shared scale.
- [ ] Consolidate remaining hardcoded colours and effects.
- [ ] Reassess project stack and catalogue differences using verified content.
- [ ] Add verified business contact details to the footer.

## P3 | Optional exploration, deferred

- [ ] Compare hero framing and asymmetry at desktop and mobile widths.
- [ ] Evaluate subtle lighting, reflections and motion against a static baseline.
- [ ] Review authentic project photography and crops.

## Verification record | 12 December 2026

- Django regression suite (`python -B manage.py test`) passed all six tests. The project query reserves the case-insensitive title prefix `Sample:` for examples and leaves database records unchanged. Both public lists showed the empty state locally. Tests exercised the published, scheduled and draft branches.
- Headless Chrome on localhost verified page titles, both About links, removal of newsletter content and valid empty states. The existing favicon request returned 404. No application exceptions appeared on the final runs.
- A real vertical wheel event over the desktop index scrolled the document without changing the count. ArrowDown selected the second service with a 320ms animation. Hash navigation, resize from five to three rows, all 12 direct choices at 320px and previous-button wraparound passed. Escape returned focus to Menu. Reduced preferences suppressed movement and backdrop filtering.
- The hero copy, desert artwork, gold actions, header and desktop layout matched the baseline. At 1440px the H2 fell from 83.52px to 64px. At 390px hero and H2 measured 52.65px and 37.05px. At 320px the hero uses 44px to keep both lines inside the glass. The homepage showed no horizontal overflow at 320, 390, 768, 1024 and 1440px.
- The quote form used a solid Muted border and visible keyboard outline. Empty submission focused Name, Tab reached Email, a valid submit showed pending state and blocked repeat submission. Simulated delivery failure retained input and retry succeeded with in-memory mail.
- Remaining checks include real devices, other browser engines, production mail configuration and a complete contrast and accessibility audit. No external email was sent.
