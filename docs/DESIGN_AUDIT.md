# Bedrock Tech Solutions design reassessment

12 December 2026 | Baseline before P0 and P1 | [Implementation checklist](DESIGN_ROADMAP.md)

## Scope and direction

The [design system v0.2.0](DESIGN_SYSTEM.md) defines the reference for the homepage, Products and Projects. This review applies frontend-app-builder and design-taste-frontend to the local Django templates, CSS, interactions and Chrome renders at 1440, 390 and 320px widths. Findings describe the original state. The roadmap records subsequent fixes.

Preserve the warm desert landscape, centered glass hero, wordmark and “IT infrastructure on solid ground.” The landscape connects the company name to the message. The desktop action fits in the opening view. The compact sticky navigation, gold pill controls and asymmetrical service and contact layouts support the intended identity. Changing the hero alignment or adding a dark theme is a preference.

Keep Redaction 10 for expressive headlines, Cabin for reading and controls, and IBM Plex Mono for technical labels. Ink against base Gold measures about 9.5:1. Gradients and glass require checks against their actual backdrop. Keep visual density at 4/10, aim for motion intensity 4/10 instead of 5 and consider increasing compositional variation from 5 to 6 only after review. These are design judgments.

## Confirmed defects and publication risks

| Surface | Evidence and impact | Recommendation |
|---|---|---|
| Navigation | Both About links target a missing #company section. | Restore the destination with existing business information. |
| Services | The wheel cancels vertical scrolling and cycles indefinitely under the pointer. | Leave scrolling to the browser. Retain the wheel, arrows, direct selection, keyboard, count and deep links. |
| Testimonials | The quotes describe a freelance newsletter unrelated to Bedrock. | Withhold until genuine feedback is available. |
| Projects | Three local entries marked as samples appear under completed work. | Exclude marked examples on both routes. Keep published completed work and the empty state. |
| Enquiries | Native validation, labels and server feedback exist. No pending state prevents repeat activation. | Show progress and test validation, successful handoff and recoverable failure in isolation. |

## Measured design-system deviations

| Element | Baseline | Target |
|---|---|---|
| Desktop hero at 1440px | 106.56px | Preserve within 96-144px |
| Homepage H2 at 1440px | 83.52px | 48-64px |
| Mobile hero and H2 | 40px and 44px | 48-64px and 32-40px, with narrow-screen fit checked |
| Catalogue title and entry at 1440px | 96px and 40px | Preserve page title, use 28-36px entry scale |
| Service movement | 1000ms | 250-400ms with immediate reduced-motion changes |

## Usability and accessibility risks

- Five mobile service rows separate the active choice from its explanation and controls. Test three rows with long titles, wrapping, last-to-first navigation and keyboard focus.
- The 26% field border estimates near 1.5:1 over light Paper. This estimate excludes shadows and grain. Check essential boundaries and focus at 3:1, and normal text at 4.5:1. Retain inset depth and explicit labels.
- The original pages had no horizontal document overflow at tested widths. Check short screens, intermediate widths, zoom, touch, Escape, focus order and reduced motion and transparency before release.
- The project stack occupied about 2321px at 1440 × 850 with text-only samples. Reassess with verified photographs and realistic descriptions before changing sticky behaviour. Preserve its small-viewport and reduced-motion fallback.

## Visual refinements and preferences

The warm gradient, 40-second ambient drift, fine grain, directional highlights and tinted shadows work together. Similar elevation across the hero, service panel, catalogue and form weakens hierarchy. After review, consider quieter functional surfaces and more consistent internal space, especially where fields approach the glass edge. Use the documented spacing scale and keep generous open areas. Profile filtering on mobile before reducing effects. No slowdown was established.

Products supports equipment discovery. Projects should demonstrate actual installations. Retain shared navigation and typography while considering more photography for verified work. Add footer contact information only when verified. Hero positioning, reflections, landscape crops and extra reveals are optional experiments. Compare them against the existing rendering before adoption.

This audit does not establish production email delivery, user behaviour, hardware performance or full accessibility compliance.
