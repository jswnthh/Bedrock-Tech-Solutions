# Design System

- **Project:** IT Infrastructure & Solutions
- **Version:** 0.2.0
- **Status:** Draft
- **Design Language:** Warm desert landscapes, luminous glassmorphism and editorial typography

## 1. Design Philosophy

Bedrock’s visual identity draws on sunlit desert terrain. The landscape gives the brand a sense of place. Diffused ambient lighting, fine grain and reflective glass edges give the interface subtle three-dimensional depth.

Use expressive headlines and asymmetrical compositions to guide the eye. Keep navigation, service information and forms simple enough to scan at a glance. Each surface should help visitors understand what Bedrock does, assess its work or request a quote.

## 2. Color Palette

| Token | Value | Role |
|---|---|---|
| `--paper` | `#FFF9ED` | Warm page base |
| `--parchment` | `#F9EBD1` | Sand-toned supporting surfaces |
| `--sky` | `#F8E7CC` | Light atmospheric backdrop |
| `--ink` | `#261F18` | Headlines, body text and primary action labels |
| `--muted` | `#57483B` | Supporting text |
| `--ochre` | `#815014` | Editorial emphasis and technical labels |
| `--gold` | `#F6BD43` | Primary actions and selected accents |
| `--gold-hover` | `#FFD577` | Gold highlights and interaction feedback |
| `--rule` | `#C8B69D` | Subtle separators |
| `--field` | `#FFFDF7` | Opaque fallback for glass and controls |
| `--error` | `#8A3325` | Validation errors |

Let pale desert tones occupy most of the page. Reserve saturated gold for actions and selective emphasis. Use Ink on gold and Ochre for accent text on light surfaces. Keep functional status colors distinct and pair them with text or icons.

Define all colors through centralized design tokens, including translucent fills, gradient stops and shadows. Check contrast against the final composite wherever backgrounds vary.

## 3. Typography

| Role | Font |
|---|---|
| Display and headlines | Redaction 10 |
| Body and interface | Cabin |
| Technical labels | IBM Plex Mono |

### Typography Scale

| Element | Desktop | Mobile |
|---|---|---|
| Hero heading | 96–144px | 48–64px |
| H1 | 64–96px | 40–48px |
| H2 | 48–64px | 32–40px |
| H3 | 28–36px | 24–28px |
| Body | 16–18px | 16px |
| Technical labels | 12–14px | 12–14px |

### Typography Rules

- Set major headlines in Redaction 10. Use its italic cut and Ochre selectively to emphasize a phrase. Allow clearance for descenders.
- Use sans-serif typography for readable content.
- Use monospace typography for numbering, captions and technical labels.
- Maintain a clear visual hierarchy.
- Allow oversized typography where appropriate.
- Avoid excessive font weights and styles.
- Use responsive typography to prevent overflow.

## 4. Layout

### Grid

- Desktop: 12 columns
- Tablet: 8 columns
- Mobile: 4 columns
- Suggested maximum content width: 1440px

### Spacing Scale

Use a consistent spacing scale:

`4, 8, 12, 16, 24, 32, 48, 64, 96, 128px`

### Layout Principles

- Use generous whitespace.
- Favor asymmetrical editorial compositions.
- Maintain consistent alignment.
- Alternate open layouts and focused glass panels within the same warm palette.
- Use full-width imagery for expressive sections.
- Avoid excessive card-based layouts.
- Use whitespace to separate sections. Reserve thin rules for grouping related content.
- Maintain a predictable reading order.

## 5. Imagery and Art Direction

Use a panoramic desert landscape to connect the Bedrock name to solid ground. Preserve the horizon, warm light and recognizable terrain when cropping the hero. Position the strongest landscape detail outside the reading area.

For service introductions and project covers, use recognizable infrastructure such as racks, network equipment, workstations and installations. Let an offset image balance a headline or service index. Keep actual project photographs accurate and retain details that demonstrate the work.

## 6. Light, Grain and Glass

Build depth in three layers.

1. **Atmosphere.** Blend broad radial gradients of gold, peach and sand over Paper. Diffuse their edges into one continuous field of light. Keep the brightest areas away from dense text.
2. **Texture.** Apply fine, stationary grain to the gradients using `--glass-grain`. Keep decorative layers separate from content and use `pointer-events: none`. Reduce texture behind navigation, forms and long passages.
3. **Glass.** Use `--glass-surface` for a translucent warm fill with an upper-left highlight. Soften the backdrop with `--glass-blur`. Use `--glass-edge` for a narrow reflective rim and `--glass-shadow` for soft contact shadows and diffused warmth beneath the surface.

Use glass to group content that belongs together. Keep surrounding areas open so the light and landscape remain visible. Avoid nested glass panels, heavy bevels and bright reflections crossing text.

## 7. Components

### Buttons

- Pill-shaped primary actions with a luminous gold gradient, Ink labels and a fine reflective edge
- Quieter translucent secondary controls with distinct boundaries and dark labels
- Clear hover, focus and disabled states

### Navigation

- Minimal and consistent
- Clearly labeled links
- Prominent Request a Quote action
- Simple mobile menu
- No unnecessary navigation effects

### Service Listings

- Use an editorial index paired with the selected description.
- Show the current position and total count. Distinguish selection through shape and type as well as color.
- Support direct selection, previous and next controls, and keyboard navigation.
- Keep the active title, description and controls close together on narrow screens.

### Project Cards

- Large editorial imagery
- Project title
- Category or industry
- Short description
- Minimal decoration

### Forms

- Clearly visible labels
- Softly rounded fields with a light inset surface and clear boundaries
- Consistent spacing
- Accessible validation messages
- Clear submission feedback

### Footer

- Warm translucent surface with a fine top edge
- Ink typography and selective Ochre accents
- Business contact information
- Essential navigation links

## 8. Borders, Corners and Shadows

| Element | Treatment |
|---|---|
| Glass panels | `--radius-glass` of 24px, reduced to 20px on small screens. The hero may retain 24px. |
| Form fields | 12px corners and subtle inset shading |
| Action and menu buttons | Pill ends, a fine highlight and a short warm shadow |
| Icon-only directional controls | Circular with minimal outline icons and accessible names |
| Dividers and edges | 1px by default. Use stronger contrast for functional boundaries. |

Keep the light source consistent across panels and controls. Reserve broad shadows for raised surfaces. Use smaller, tighter shadows for controls.

## 9. Motion and Interaction

Use restrained micro-interactions to acknowledge input and clarify state changes.

| Interaction | Suggested duration | Example |
|---|---|---|
| Micro-interaction | 150-250ms | Link underline, button highlight or slight press |
| Component transition | 250-400ms | Service selection or menu state change |
| Section reveal | 400-700ms | Subtle text or image entrance |

Keep essential information visible without animation. Allow a slow ambient gradient drift only when motion preferences permit it. Keep grain stationary and avoid scroll hijacking, custom cursors, exaggerated parallax and unnecessary 3D effects.

Honor `prefers-reduced-motion: reduce` in CSS and JavaScript. Stop ambient drift and replace animated movement with immediate state changes. Preserve visible hover, focus, pressed and selected feedback.

## 10. Responsive Design

- Preserve the visual identity across devices.
- Simplify complex compositions on smaller screens.
- Scale typography appropriately.
- Stack content vertically where necessary.
- Maintain readable text and accessible touch targets.
- Avoid horizontal overflow.
- Keep essential functionality available on mobile.
- Reduce decorative effects when they affect performance.
- At 600px and below, the current glass treatment reduces blur from 22px to 14px. Use a solid surface when blur becomes costly or reduces clarity.

## 11. Accessibility

- Maintain sufficient text contrast.
- Support keyboard navigation.
- Provide visible focus indicators.
- Use semantic HTML.
- Provide alternative text for meaningful images.
- Do not communicate information through color alone.
- Keep decorative textures separate from functional content.
- Target WCAG AA accessibility standards.

Check normal text at 4.5:1 or higher and large text at 3:1 or higher. Maintain at least 3:1 contrast for essential control boundaries and state indicators. Test over the lightest and darkest areas behind each translucent surface, including hover and focus states.

Provide a readable solid fallback when backdrop filtering is unavailable. For `prefers-reduced-transparency: reduce`, use opaque surfaces, remove backdrop blur and suppress decorative grain and reflective overlays. Keep focus indicators distinct from decorative edges.

## 12. Implementation Principles

- Maintain centralized design tokens.
- Build reusable components.
- Prefer CSS-based visual effects where practical.
- Avoid unnecessary animation libraries.
- Optimize images and fonts.
- Maintain consistent styles across pages.
- Do not introduce new visual patterns without a clear purpose.
- Do not directly copy proprietary assets from reference websites.
- Prioritize functionality and coherence over perfection.

The public-facing website may use expressive editorial layouts. The administrative dashboard should remain simple, conventional and functional while sharing the same core design tokens.

## 13. Revision History

| Version | Date | Description |
|---|---|---|
| 0.1.0 | 2026-11-24 | Initial Analog Industrial design system |
| 0.2.0 | 2026-12-12 | Documented the warm desert palette, luminous glass, editorial composition and restrained interactions. |
