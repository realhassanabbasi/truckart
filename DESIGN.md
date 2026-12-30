# TruckArt — Design System

> Pakistani truck art (phool-patti), as a design system your AI agent can read.
> Drop this file into your project and tell your agent: *"Follow DESIGN.md."*

Truck art is Pakistan's finest vernacular art — hand-painted trucks carrying
phool-patti (floral) panels, peacocks, mirror mosaic, scalloped jhalar fringe,
and painted poetry across the country. It is not a "vibe." It has a palette, a
motif vocabulary, a panel hierarchy, and rules. This file encodes those rules
for web interfaces.

**Default intensity: `accent-only`.** Escalate only when the brand earns it.

---

## 1. Visual theme

- **Panels, not whitespace.** A truck side is divided into framed panels, each
  with its own ground color and border. Pages are panel grids: framed sections
  with colored grounds, separated by ornamental borders — not floating cards on
  endless white.
- **Painted, not printed.** Flat saturated color, hard edges, visible frame
  lines. No soft gradients, no glassmorphism, no drop-shadow blur. Depth comes
  from layered frames and mirror-mosaic sparkle, not elevation.
- **Ornament has an address.** Decoration lives in borders, dividers,
  medallions, and panel frames. It never sits behind body text.
- **One hero motif per view.** A peacock, a sun medallion, a rose spray —
  chosen once, given room. Motifs repeat only as small border rhythm.

## 2. Intensity levels

| Level | When | What it looks like |
|---|---|---|
| `accent-only` *(default)* | SaaS, dashboards, portfolios, any modern product wanting identity | Ivory/cream ground, ink text, one jhalar border, one medallion, palette accents on buttons/links |
| `modern-desi` | Desi brands, restaurants, creators, events | Colored panel sections (emerald/cobalt), painted-sign headings, motif dividers, mirror-mosaic cards |
| `full-truck` | Dhaba, mehndi, truck/transport, festivals, playful landing pages | Every section a painted panel, scalloped fringe top and bottom, multiple motifs, marigold/crimson grounds |

Never mix levels inside one page. Pick one; the level is the discipline that
keeps maximalism from becoming clownish.

## 3. Color palette

| Token | Hex | Role |
|---|---|---|
| `--ta-emerald` | `#046A38` | Primary panel ground, headers, primary buttons |
| `--ta-emerald-deep` | `#033D22` | Text on light grounds, footer ground |
| `--ta-cobalt` | `#1B3FA0` | Secondary panel ground, links on light |
| `--ta-cobalt-deep` | `#122A6B` | Text on light grounds, dark section ground |
| `--ta-marigold` | `#F5A800` | Accent ground, badges, highlights — ink text only |
| `--ta-marigold-soft` | `#FFC94D` | Display text on deep grounds only |
| `--ta-crimson` | `#C1272D` | Alert/price/CTA accent, border stripes |
| `--ta-turquoise` | `#0E7C86` | Tertiary panel ground, tags |
| `--ta-rose` | `#D6336C` | Floral accent, small motifs — never body text |
| `--ta-ivory` | `#FFF6E0` | Page ground (accent level), text on deep grounds |
| `--ta-cream` | `#FBEFD2` | Panel ground on ivory pages |
| `--ta-ink` | `#1E1A14` | Body text on light grounds |
| `--ta-mirror` | `#D9E2EC` | Mirror-mosaic tile fill, hairline frames |

Rules:

- Saturated grounds always carry a frame border (2–4px) in a contrasting
  token — panels on a truck are never borderless.
- Marigold is a ground or a display accent, never body text on light.
- Rose and turquoise are seasoning. If a screenshot is mostly rose, it is wrong.

## 4. Accessibility — pre-checked contrast pairs

Computed WCAG 2.x ratios. Use **only** these pairs for text:

| Text | Ground | Ratio | Use |
|---|---|---|---|
| Ink `#1E1A14` | Ivory `#FFF6E0` | 16.08 : 1 | Body text, default |
| Ink | Cream `#FBEFD2` | 15.15 : 1 | Body text on panels |
| Ink | Marigold `#F5A800` | 8.64 : 1 | Badges, buttons |
| Emerald-deep `#033D22` | Ivory | 11.51 : 1 | Headings on light |
| Cobalt-deep `#122A6B` | Ivory | 12.43 : 1 | Headings/links on light |
| Ivory | Emerald `#046A38` | 6.25 : 1 | Text on emerald panels |
| Ivory | Emerald-deep | 11.51 : 1 | Text on deep panels |
| Ivory | Cobalt `#1B3FA0` | 8.61 : 1 | Text on cobalt panels |
| Ivory | Cobalt-deep | 12.43 : 1 | Text on deep panels |
| Ivory | Crimson `#C1272D` | 5.43 : 1 | Large/bold text on crimson |
| Ivory | Turquoise `#0E7C86` | 4.60 : 1 | Large/bold text on turquoise |
| Marigold-soft `#FFC94D` | Emerald-deep | 8.09 : 1 | Display headings |
| Marigold-soft | Cobalt-deep | 8.74 : 1 | Display headings |
| Marigold `#F5A800` | Cobalt | 4.63 : 1 | Large display only |

Banned pairs: marigold/marigold-soft text on ivory or cream (1.86 / 1.42),
ivory text on marigold (1.86), ink text on emerald/cobalt/crimson.
Ornament, motifs, and mosaic texture are **never** placed behind body text —
text sits on flat panel grounds only.

## 5. Typography

- **Display (painted-sign):** a bold, slightly condensed display face with
  tight letter-spacing — e.g. `Archivo Black`, `Bebas Neue`, or system
  fallback `Arial Narrow Bold`. Headings may carry a 2px offset "paint shadow"
  in crimson or cobalt-deep (`text-shadow: 2px 2px 0 var(--ta-crimson)`),
  display sizes only.
- **Body:** clean humanist sans — `Inter`, `Public Sans`, or system sans.
  16px minimum, line-height 1.6. Body text is never decorative.
- **Urdu display accent:** short Urdu words/phrases (e.g. چائے, خوش آمدید)
  may appear as display accents in a Nastaliq face (`Noto Nastaliq Urdu`),
  large sizes only, never as body copy, never machine-translated decoration.
  If you cannot read it, do not ship it.
- **Numbers/prices:** tabular, bold, often inside a medallion or marigold badge
  — like a painted rate board.

## 6. Components

- **Panel** — framed section: flat ground, 3px border in contrasting token,
  inner hairline frame (mirror token) offset 6px. The truck-side unit.
- **Jhalar border** — scalloped fringe strip along a panel's top or bottom
  edge (see `motifs/jhalar-fringe.svg`, `.ta-jhalar`). One per panel edge,
  never on all four sides.
- **Motif divider** — centered motif (rose, paisley, sun) flanked by rules,
  between sections. Replaces the plain `<hr>`.
- **Medallion badge** — circular sun-medallion frame holding a price, rating,
  or "since 1998" stamp. One per view.
- **Mirror-mosaic card** — cream card with a mosaic diamond strip on one edge;
  content area stays flat and readable.
- **Painted-sign heading** — display face, uppercase, paint shadow, often on
  an emerald or cobalt band with ivory text.
- **Buttons** — flat marigold (ink text) or emerald (ivory text), 2px ink or
  deep border, square or 4px radius. No pill buttons, no gradients.

## 7. Layout

- Panel grid: sections stack as full-width framed panels; inside, a strict
  column grid (truck sides are symmetrical — center the hero, mirror the
  flanks).
- Symmetry is the default; asymmetry is a deliberate accent, used once.
- Spacing rhythm: 8px base; panel padding 24–48px; borders carry the visual
  weight, so margins can be tighter than minimal design.
- Mobile: panels stack, jhalar fringe stays, motifs shrink — never remove the
  frame system to "clean up" mobile. Single-column grids use
  `minmax(0, 1fr)`; no horizontal overflow at 320px.

## 8. Motifs

Original SVG pack in `motifs/`: peacock, rose (phool), paisley, sun medallion,
mirror-mosaic diamond, jhalar fringe. Rules:

- Motifs are flat, 2–4 palette colors, hard edges. No gradients inside motifs.
- A motif is either large-and-alone or small-and-repeating (border rhythm).
  Never medium-and-scattered.
- Do not stretch, recolor outside the palette, or place text over a motif.

## 9. Do / Don't

**Do**

- Credit the tradition: "Design language inspired by Pakistan's truck-art
  painters (phool-patti)." Name motifs correctly: jhalar, mirror mosaic,
  peacock, paisley.
- Keep one intensity level per page; default to accent-only.
- Let borders and frames do the decorating; keep text grounds flat.

**Don't**

- No costume kitsch: no fake "exotic" copy, no random Urdu/Arabic calligraphy
  as texture, no mixing in unrelated "oriental" clip-art (lanterns, camels,
  generic mandalas). This is a specific Pakistani art form, not a theme park.
- No ornament behind body text; no banned contrast pairs (Section 4).
- No gradients, glass, blur shadows, or pill buttons — they break the painted
  surface.
- No religious iconography as decoration. Truck art carries poetry and
  blessings painted by owners for their own vehicles; a website borrowing the
  style does not borrow that.

## 10. Agent prompt guide

Ready prompts for your coding/design agent:

```text
Read DESIGN.md. Build a landing page for a chai dhaba at modern-desi
intensity: emerald hero panel with painted-sign heading, jhalar border,
marigold price medallion, motif dividers, ivory body panels. Use only the
pre-checked contrast pairs. Ornament never behind body text.
```

```text
Read DESIGN.md. Restyle this SaaS landing page at accent-only intensity:
keep the layout, switch grounds to ivory/cream, ink text, emerald primary
buttons, one jhalar border under the header, one sun medallion in the hero.
Nothing else changes.
```

---

*TruckArt v0.2.0 — MIT. Built with respect for the truck painters of Pakistan,
whose moving galleries taught a whole country what color can do.*
