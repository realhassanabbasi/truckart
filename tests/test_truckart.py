"""TruckArt quality gate — run: python3 -m unittest discover -s tests

Keeps every surface honest: tokens.json, truckart.css, README palette,
DESIGN.md contrast table and the motif SVGs must agree with each other.
Zero dependencies, standard library only.
"""

import json
import re
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CSS = (ROOT / "truckart.css").read_text(encoding="utf-8")
README = (ROOT / "README.md").read_text(encoding="utf-8")
DESIGN = (ROOT / "DESIGN.md").read_text(encoding="utf-8")
SKILL = (ROOT / "SKILL.md").read_text(encoding="utf-8")
TOKENS = json.loads((ROOT / "tokens.json").read_text(encoding="utf-8"))


def css_vars():
    return dict(re.findall(r"(--ta-[a-z-]+):\s*([^;]+);", CSS))


def luminance(hex_color):
    rgb = [int(hex_color[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    rgb = [c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4
           for c in rgb]
    return 0.2126 * rgb[0] + 0.7152 * rgb[1] + 0.0722 * rgb[2]


def contrast(a, b):
    hi, lo = sorted((luminance(a), luminance(b)), reverse=True)
    return (hi + 0.05) / (lo + 0.05)


class TestTokensSync(unittest.TestCase):
    def test_every_color_token_matches_css(self):
        variables = css_vars()
        for name, token in TOKENS["color"].items():
            self.assertEqual(token["$type"], "color")
            self.assertEqual(variables[f"--ta-{name}"].strip().upper(),
                             token["$value"].upper(), name)

    def test_no_css_color_missing_from_tokens(self):
        css_colors = {k[5:] for k, v in css_vars().items()
                      if v.strip().startswith("#")}
        self.assertEqual(css_colors, set(TOKENS["color"]))

    def test_frame_tokens_match_css(self):
        variables = css_vars()
        self.assertEqual(TOKENS["frame"]["width"]["$value"],
                         variables["--ta-frame"].strip())
        self.assertEqual(TOKENS["frame"]["width-thin"]["$value"],
                         variables["--ta-frame-thin"].strip())
        self.assertEqual(TOKENS["frame"]["radius"]["$value"],
                         variables["--ta-radius"].strip())
        self.assertEqual(TOKENS["frame"]["space"]["$value"],
                         variables["--ta-space"].strip())

    def test_readme_palette_matches_tokens(self):
        for name, token in TOKENS["color"].items():
            self.assertIn(token["$value"].upper(), README.upper(), name)


class TestContrast(unittest.TestCase):
    # (text, ground, DESIGN.md section 4 ratio) — recomputed, never trusted.
    PAIRS = [
        ("ink", "ivory", 16.08), ("ink", "cream", 15.15),
        ("ink", "marigold", 8.64), ("emerald-deep", "ivory", 11.51),
        ("cobalt-deep", "ivory", 12.43), ("ivory", "emerald", 6.25),
        ("ivory", "emerald-deep", 11.51), ("ivory", "cobalt", 8.61),
        ("ivory", "cobalt-deep", 12.43), ("ivory", "crimson", 5.43),
        ("ivory", "turquoise", 4.60), ("marigold-soft", "emerald-deep", 8.09),
        ("marigold-soft", "cobalt-deep", 8.74), ("marigold", "cobalt", 4.63),
    ]

    def test_design_ratios_are_real(self):
        for text, ground, claimed in self.PAIRS:
            real = contrast(TOKENS["color"][text]["$value"],
                            TOKENS["color"][ground]["$value"])
            self.assertAlmostEqual(real, claimed, delta=0.02,
                                   msg=f"{text} on {ground}")
            self.assertGreaterEqual(real, 4.5, f"{text} on {ground}")

    def test_ground_classes_use_checked_pairs(self):
        checked = {(t, g) for t, g, _ in self.PAIRS}
        grounds = re.findall(
            r"\.ta-ground-[a-z-]+\s*\{\s*background:\s*var\(--ta-([a-z-]+)\);"
            r"\s*color:\s*var\(--ta-([a-z-]+)\)", CSS)
        self.assertGreaterEqual(len(grounds), 9)
        for ground, text in grounds:
            self.assertIn((text, ground), checked,
                          f".ta-ground pair {text} on {ground} unchecked")

    def test_banned_pair_stays_banned(self):
        # Marigold text on ivory is the classic slop pair: ~1.86:1.
        ratio = contrast(TOKENS["color"]["marigold"]["$value"],
                         TOKENS["color"]["ivory"]["$value"])
        self.assertLess(ratio, 2.0)
        self.assertIn("Banned pairs", DESIGN)


class TestMotifs(unittest.TestCase):
    def test_six_motifs_valid_svg_palette_only(self):
        motifs = sorted((ROOT / "motifs").glob("*.svg"))
        self.assertEqual(len(motifs), 6)
        palette = {t["$value"].upper() for t in TOKENS["color"].values()}
        for motif in motifs:
            ET.parse(motif)  # raises on malformed XML
            used = {c.upper() for c in re.findall(
                r'#[0-9A-Fa-f]{6}', motif.read_text(encoding="utf-8"))}
            self.assertLessEqual(used, palette, motif.name)


class TestDocs(unittest.TestCase):
    def test_levels_and_guardrail_everywhere(self):
        for doc in (README, DESIGN, SKILL):
            for level in ("accent-only", "modern-desi", "full-truck"):
                self.assertIn(level, doc)
        self.assertIn("never behind body text", README)
        self.assertIn("tokens.json", README)
        self.assertIn("tokens.json", SKILL)

    def test_version_consistent(self):
        for doc in (CSS, README, DESIGN):
            self.assertIn("0.2.0", doc)
            self.assertNotIn("0.1.0", doc)

    def test_focus_visible_present(self):
        self.assertIn(":focus-visible", CSS)


if __name__ == "__main__":
    unittest.main()
