---
name: truckart
description: Apply Pakistani truck art (phool-patti) as a web design system — palette, panel frames, jhalar borders, motifs, painted-sign type — at three intensity levels. Use when the user wants a desi/Pakistani identity design, an anti-generic-AI-look page, a dhaba/mehndi/transport/festival site, or asks for truck art style. Default intensity accent-only; accessibility pairs pre-checked.
---

# TruckArt — Pakistani truck art, as a design system your AI agent can read

Every AI website looks the same: white, blue gradient, Inter. TruckArt encodes
Pakistan's finest vernacular art — hand-painted phool-patti panels, peacocks,
mirror mosaic, scalloped jhalar fringe — as rules an agent can follow:
palette, frames, motifs, typography, and hard accessibility guardrails.

Full system: `DESIGN.md` in this repo. Tokens/utilities: `truckart.css`,
and the same tokens machine-readable in `tokens.json` (W3C format).
Motifs: `motifs/*.svg` (original, hand-coded).

## When to use

- The brand is Pakistani/desi and wants identity, not generic minimalism.
- Dhaba, restaurant, mehndi, transport, festival, creator, or event pages.
- A modern product that wants one memorable accent (border + medallion +
  palette) without a costume.
- The user says "make it look desi / truck art / not AI-generated."

Do **not** use for: medical/legal/finance trust surfaces at full-truck,
religious decoration, or as generic "exotic/oriental" flavor. This is a
specific art form with named motifs — keep it accurate.

## Intensity levels (pick one per page, default accent-only)

1. **accent-only** — ivory/cream ground, ink text, emerald primary buttons,
   one jhalar border, one medallion. For SaaS, dashboards, portfolios.
2. **modern-desi** — colored panel sections (emerald/cobalt), painted-sign
   headings, motif dividers, mirror-mosaic cards. For desi brands/creators.
3. **full-truck** — every section a painted panel, fringe top and bottom,
   multiple motifs, marigold/crimson grounds. For dhaba/mehndi/transport.

Never mix levels on one page. Escalate only when the brand earns it.

## Palette (tokens in truckart.css)

Emerald `#046A38` · emerald-deep `#033D22` · cobalt `#1B3FA0` ·
cobalt-deep `#122A6B` · marigold `#F5A800` · marigold-soft `#FFC94D` ·
crimson `#C1272D` · turquoise `#0E7C86` · rose `#D6336C` · ivory `#FFF6E0` ·
cream `#FBEFD2` · ink `#1E1A14` · mirror `#D9E2EC`.

## Accessibility guardrails (non-negotiable)

- Text only in pre-checked pairs (DESIGN.md §4): ink on ivory 16.08:1,
  ivory on emerald 6.25:1, ivory on cobalt 8.61:1, ink on marigold 8.64:1,
  marigold-soft display on deep grounds 8.09–8.74:1.
- Banned: marigold text on light grounds, ivory text on marigold, ink text
  on emerald/cobalt/crimson.
- Ornament never behind body text. Text sits on flat panel grounds only.
- Body 16px+, line-height 1.6, clean sans. Display face for headings only.

## Component recipes

- **Hero panel** — emerald or cobalt-deep ground, 3px contrasting frame +
  inner mirror hairline, painted-sign heading (uppercase display, ivory,
  2px crimson paint shadow), one motif large at a flank, marigold CTA
  (ink text). Jhalar fringe along the bottom edge.
- **Scalloped jhalar border** — `.ta-jhalar` strip or `motifs/jhalar-fringe.svg`
  repeated horizontally on ONE edge of a panel. Never all four sides.
- **Motif divider** — rose/paisley/sun centered between two rules; replaces
  `<hr>` between sections.
- **Painted sign heading** — display face, uppercase, tight tracking, on a
  colored band or with paint shadow on ivory. Short words only.
- **Mirror-mosaic card** — cream card, mosaic diamond strip on one edge
  (`motifs/mirror-mosaic.svg`), flat content area, 2px deep border.
- **Medallion badge** — sun medallion frame holding price/rating/"since".
  One per view.
- **Buttons** — flat marigold/ink or emerald/ivory, 2px border, radius ≤4px.
  No pills, no gradients, no glass, no blur shadows anywhere.

## Anti-slop rules

- Panels and frames carry the design; whitespace is seasoning, not the meal.
- Symmetry by default (truck sides are symmetrical); one deliberate
  asymmetry maximum.
- One hero motif per view; motifs are large-and-alone or small-and-repeating.
- Flat color, hard edges. If it looks printed by a SaaS template, it is wrong;
  if it looks painted by a sign-writer, it is right.
- Credit the tradition in the footer/README: "Design language inspired by
  Pakistan's truck-art painters (phool-patti)." Name motifs correctly.
- No fake Urdu/Arabic calligraphy texture, no unrelated clip-art, no
  religious iconography as decoration. If you cannot read it, do not ship it.

## Workflow

1. Ask/confirm intensity level (default accent-only).
2. Apply tokens from `truckart.css`; build panels, borders, dividers from
   the recipes above; place motifs from `motifs/`.
3. Check every text pair against DESIGN.md §4; check 320px overflow
   (`minmax(0, 1fr)` single-column grids).
4. Screenshot test: could this page be mistaken for a default AI template?
   If yes, the frame system is too weak — strengthen borders/panels, not
   decoration behind text.
