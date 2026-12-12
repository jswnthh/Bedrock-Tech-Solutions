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

## Design-first MVP | 12 December 2026

The design-first request reopened P2 and P3. Technical remediation remains paused. The earlier verification record describes the pre-P2 appearance.

## P2 | Visual consistency

- [x] Give the hero a bright reflective rim and deeper shadow. Use quieter reading surfaces and recessed inputs. Keep grain off the text layer.
- [x] Share responsive spacing, display type sizes, warm light, edge and shadow values across pages.
- [x] Present hardware categories as keyboard-operable disclosures alongside an engraved equipment illustration.
- [x] Give unpublished project lists a valley backdrop and a next action. Alternate image placement on the populated Projects page. Keep the home stack below the measured header and disable pinning when entries cannot fit.
- [ ] Add footer contact details once verified business information is available.

## P3 | Art direction and motion

- [x] Frame the mesa opposite the headline on wide screens and below it on small screens. Pair About and the enquiry form on desktop.
- [x] Compare static and animated states. Limit highlights to brief button sweeps, small arrow movement and disclosure transitions. Preserve reduced motion and transparency options.
- [ ] Review real project photography when available. Current layouts contain images at their original ratio. The generated mesa, valley and equipment artwork is decorative.

### Design review notes

The desktop composition follows the illustrated concept. The service orbit retains the existing service names, description and controls beside the count so longer labels have room. Product rows use text and chevrons with one shared illustration. Form labels remain visible above the fields. The About section uses a faded landscape to keep the quote form prominent.

## Verification record | 12 December 2026

- Django regression suite (`python -B manage.py test`) passed all six tests. The project query reserves the case-insensitive title prefix `Sample:` for examples and leaves database records unchanged. Both public lists showed the empty state locally. Tests exercised the published, scheduled and draft branches.
- Headless Chrome on localhost verified page titles, both About links, removal of newsletter content and valid empty states. The existing favicon request returned 404. No application exceptions appeared on the final runs.
- A real vertical wheel event over the desktop index scrolled the document without changing the count. ArrowDown selected the second service with a 320ms animation. Hash navigation, resize from five to three rows, all 12 direct choices at 320px and previous-button wraparound passed. Escape returned focus to Menu. Reduced preferences suppressed movement and backdrop filtering.
- The hero copy, desert artwork, gold actions, header and desktop layout matched the baseline. At 1440px the H2 fell from 83.52px to 64px. At 390px hero and H2 measured 52.65px and 37.05px. At 320px the hero uses 44px to keep both lines inside the glass. The homepage showed no horizontal overflow at 320, 390, 768, 1024 and 1440px.
- The quote form used a solid Muted border and visible keyboard outline. Empty submission focused Name, Tab reached Email, a valid submit showed pending state and blocked repeat submission. Simulated delivery failure retained input and retry succeeded with in-memory mail.
- Remaining checks include real devices, other browser engines, production mail configuration and a complete contrast and accessibility audit. No external email was sent.

## P2 and P3 verification | 12 December 2026

- Headless Chrome checked Home, Products and Projects at 320, 390, 768, 769, 820, 1024, 1440 and 1920 CSS pixels. All 24 combinations fit horizontally. The hero headline stayed on two lines. Inspection caught and corrected an initial header gap, repeating valley artwork and an isolated word at the tablet breakpoint.
- Verified skip navigation, mobile menu dismissal, required-field focus, keyboard product expansion, wheel scrolling, arrow selection, hash links, five-to-three row resizing and reduced preferences. No external mail was sent.
- Inspected empty project states and rendered temporary three-entry fixtures outside the database. The stack cleared the sticky header at 1440 × 850 and switched to ordinary flow at 320 × 490.
- All nine Django tests passed. JavaScript syntax and Git whitespace checks passed. Physical devices, other browser engines and a full accessibility audit remain unverified.

### Viewport follow-up

- [x] Size the hero, Services, Projects, shared About and Contact section, and standalone showcase pages to at least the visible viewport below the sticky header. Allow taller content to scroll naturally.
- Chrome verified minimum height and horizontal fit at 1853 × 961, 1440 × 850, 768 × 1024, 390 × 844 and 320 × 568. Desktop section links aligned below the header. All nine Django tests passed.

### Services dial refinement

- [x] Keep the glass fixed and rotate the 12 existing titles through it with a 360ms transition. Pair Previous and Next with the count and reserve space for descriptions.
- Compared the 1672 × 941 concept and Chrome render. Removed the orbit outline and separate description panel, widened the selector, corrected the stacking order so glass no longer blurs the text, and retained the warm lighting and editorial type. Long outer titles can wrap for readability. The existing header and hero copy remain unchanged.
- Checked all 12 selections at 320, 390, 768, 769, 1024, 1440, 1672 and 1853px. Tested direct selection, rapid reversal, keyboard wraparound, horizontal touch swipe, vertical wheel scrolling, hash selection and reduced preferences. Ten Django tests passed.

### Minimal service wheel

- [x] Replace the perspective dial with equal-sized, evenly spaced titles, vertical translation, a fixed translucent selection band and compact arrow controls.
- Chrome measured a 30% smaller selector area at 1440px (778 × 717 to 715 × 544) and 29% at 390px. All 12 titles stayed centred when selected across eight widths. Keyboard wraparound, touch swipe, directional controls, normal scrolling and reduced preferences passed.
- [x] Restore vertical wheel input over the fully visible selector. Fade desktop labels to 76% and 58% away from the centre, with 66% on phone neighbours. Chrome verified wraparound, small accumulated deltas and ordinary page scrolling outside the selector.

### Testimonials

- [x] Place approved client feedback between Projects and About. Adapt the supplied React Bits InfiniteSpiral to native JavaScript. Show a labeled project-image preview only in debug mode when no testimonial is published.
- [x] Check desktop and phone layouts, single and multiple entries, reduced motion and wraparound. All 15 Django tests passed.
- [ ] Publish approved quotes, attribution and optional images through Django admin. The public section remains hidden until publication.
