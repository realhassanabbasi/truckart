# TruckArt

**Pakistani truck art, as a design system your AI agent can read.**

Every AI website looks the same: white, blue gradient, Inter. TruckArt encodes
Pakistan's finest vernacular art — hand-painted phool-patti panels, peacocks,
mirror mosaic, scalloped jhalar fringe, painted-sign lettering — as rules an
agent can follow: a palette, a panel/frame system, a motif pack, typography,
and hard accessibility guardrails.

**Preview:** `docs/index.html` — single file, zero external requests. Hero,
before/after, intensity switcher, palette with copy-on-click, and three demo
businesses (chai dhaba, mehndi portfolio, truck booking).

## Before / after

Same prompt — *"build a landing page for a chai dhaba"*:

- **Default AI:** white card, gray text, blue-to-purple gradient pill button.
  Could be any SaaS on Earth.
- **With TruckArt:** emerald painted panel, scalloped jhalar fringe,
  painted-sign heading with a crimson paint shadow, marigold price medallion
  ("Chai Rs. 80"). Could only be Pakistan.

## Use it

**With an AI agent (the point):** copy `DESIGN.md` into your project and say:

```text
Read DESIGN.md. Build a landing page for a chai dhaba at modern-desi
intensity. Use only the pre-checked contrast pairs. Ornament never
behind body text.
```

Or install `SKILL.md` as an agent skill — it carries the levels, component
recipes, and anti-slop rules.

**Without an agent:** link the CSS and use the classes:

```html
<link rel="stylesheet" href="truckart.css">
<section class="ta-panel ta-ground-emerald">
  <h2 class="ta-display ta-sign">Chai Dhaba</h2>
  <a class="ta-btn" href="#">Menu dekho</a>
</section>
```

**Machine-readable tokens:** `tokens.json` carries the same palette, type
and frame values in W3C Design Tokens format for Style Dictionary, Figma
variables, or your own build. `tests/test_truckart.py` (stdlib only) keeps
`tokens.json`, `truckart.css`, this palette and the DESIGN.md contrast
table in sync — run `python3 -m unittest discover -s tests`.

Motifs are original hand-coded SVG in `motifs/` — peacock, rose (phool),
paisley, sun medallion, mirror mosaic, jhalar fringe. Flat palette colors,
hard edges, no copied art.

## Intensity levels

| Level | For | Look |
|---|---|---|
| `accent-only` *(default)* | SaaS, dashboards, portfolios | Ivory ground, ink text, one jhalar border, one medallion |
| `modern-desi` | Desi brands, restaurants, creators | Colored panels, painted-sign headings, motif dividers |
| `full-truck` | Dhaba, mehndi, transport, festivals | Every section a painted panel, fringe, multiple motifs |

One level per page. The level is the discipline that keeps maximalism from
becoming clownish.

## Palette

| Token | Hex | Role |
|---|---|---|
| Emerald | `#046A38` | Primary panel ground |
| Emerald deep | `#033D22` | Text on light, deep ground |
| Cobalt | `#1B3FA0` | Secondary panel ground |
| Cobalt deep | `#122A6B` | Text on light, dark ground |
| Marigold | `#F5A800` | Accent ground, badges (ink text) |
| Marigold soft | `#FFC94D` | Display on deep grounds |
| Crimson | `#C1272D` | CTA/price accent, border stripes |
| Turquoise | `#0E7C86` | Tertiary panel ground |
| Rose | `#D6336C` | Floral accent |
| Ivory | `#FFF6E0` | Page ground, text on deep |
| Cream | `#FBEFD2` | Panel ground |
| Ink | `#1E1A14` | Body text on light |
| Mirror | `#D9E2EC` | Mosaic tile, hairline frames |

Contrast pairs are pre-computed in `DESIGN.md` §4 (ink on ivory 16.08:1,
ivory on cobalt 8.61:1, ink on marigold 8.64:1, …). Banned pairs and the
"ornament never behind body text" rule are part of the system, not advice.

## What's inside

```text
DESIGN.md        the design system an agent reads (palette, type, panels,
                 motifs, do/don't, misuse rules, agent prompts)
SKILL.md         installable agent skill (levels, recipes, guardrails)
truckart.css     tokens + utility classes, zero dependencies (v0.2.0)
tokens.json      same tokens, W3C Design Tokens format
tests/           sync + contrast + motif quality gate (stdlib unittest)
motifs/          6 original SVG motifs
docs/index.html  single-file preview (before/after, switcher, demos)
```

## Credit

Design language inspired by **Pakistan's truck-art painters (phool-patti)** —
the sign-writers and panel painters of Karachi, Rawalpindi, and everywhere
the trucks roll — whose moving galleries taught a whole country what color
can do. Motifs are named correctly (jhalar, mirror mosaic, peacock, paisley)
and drawn originally for this repo. This is a specific Pakistani art form,
not generic "exotic" decoration; `DESIGN.md` §9 lists the misuse rules.

## License

MIT — see `LICENSE`. Apna motif add karo: contributions of original motifs
in the palette are welcome.
