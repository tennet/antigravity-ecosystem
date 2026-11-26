#!/usr/bin/env python3
"""
scripts/test_taste_checker.py — Test Suite per Taste & Anti-Slop Linter
Standard QA John Carmack: TDD Rigoroso, Boundary Testing Estremo, Zero Dipendenze Esterne.
"""

from __future__ import annotations

import json
import math
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO_ROOT / "scripts"))

import taste_checker  # noqa: E402


class TestWCAGContrastMath(unittest.TestCase):
    """Verifica matematica deterministica dell'algoritmo di contrasto WCAG 2.1."""

    def test_pure_black_and_white_contrast_is_21_to_1(self) -> None:
        c_black = (0.0, 0.0, 0.0)
        c_white = (1.0, 1.0, 1.0)
        ratio = taste_checker.contrast_ratio(c_black, c_white)
        self.assertEqual(ratio, 21.0)

    def test_identical_colors_contrast_is_1_to_1(self) -> None:
        c_white = (1.0, 1.0, 1.0)
        ratio = taste_checker.contrast_ratio(c_white, c_white)
        self.assertEqual(ratio, 1.0)

    def test_wcag_aa_thresholds(self) -> None:
        c_white = taste_checker.parse_color("#ffffff")
        # #595959 su bianco ha contrasto 7.07:1 (passa AAA)
        c_dark_gray = taste_checker.parse_color("#595959")
        self.assertIsNotNone(c_white)
        self.assertIsNotNone(c_dark_gray)
        self.assertGreaterEqual(taste_checker.contrast_ratio(c_white, c_dark_gray), 4.5)

        # #767676 su bianco ha contrasto circa 4.54:1 (passa AA)
        c_mid_gray = taste_checker.parse_color("#767676")
        self.assertIsNotNone(c_mid_gray)
        self.assertGreaterEqual(taste_checker.contrast_ratio(c_white, c_mid_gray), 4.5)

        # #cccccc su bianco ha contrasto circa 1.6:1 (fallisce categoricamente AA)
        c_light_gray = taste_checker.parse_color("#cccccc")
        self.assertIsNotNone(c_light_gray)
        self.assertLess(taste_checker.contrast_ratio(c_white, c_light_gray), 3.0)

    def test_hex_parsing_variations(self) -> None:
        self.assertEqual(taste_checker.parse_hex_color("#000"), (0.0, 0.0, 0.0))
        self.assertEqual(taste_checker.parse_hex_color("#fff"), (1.0, 1.0, 1.0))
        self.assertEqual(taste_checker.parse_hex_color("#000000"), (0.0, 0.0, 0.0))
        self.assertEqual(taste_checker.parse_hex_color("#ffffff"), (1.0, 1.0, 1.0))
        self.assertEqual(taste_checker.parse_hex_color("#ffffff00"), (1.0, 1.0, 1.0))

    def test_rgb_and_rgba_parsing(self) -> None:
        self.assertEqual(taste_checker.parse_color("rgb(0, 0, 0)"), (0.0, 0.0, 0.0))
        self.assertEqual(taste_checker.parse_color("rgba(0, 0, 0, 1.0)"), (0.0, 0.0, 0.0))
        self.assertEqual(taste_checker.parse_color("rgb(100%, 100%, 100%)"), (1.0, 1.0, 1.0))

    def test_color_math_resilience_to_nan_and_inf(self) -> None:
        self.assertEqual(taste_checker.srgb_to_linear(float("nan")), 0.0)
        self.assertEqual(taste_checker.srgb_to_linear(float("inf")), 0.0)
        self.assertEqual(taste_checker.srgb_to_linear(float("-inf")), 0.0)
        self.assertIsNone(taste_checker.parse_color("invalid_garbage_value"))
        self.assertIsNone(taste_checker.parse_color(""))


class TestTier1AntiSlopHeuristics(unittest.TestCase):
    """Verifica Tier 1: Intercettazione di cliché AI, gradienti non intenzionali e glow."""

    def test_detects_ai_buzzwords(self) -> None:
        slop_texts = [
            "Empower your workflow with intelligent agents",
            "Unleash your potential and revolutionize your business",
            "Welcome to our Next-gen AI platform",
            "Supercharge your productivity in today's fast-paced digital landscape",
            "Let us delve into the architecture",
        ]
        for txt in slop_texts:
            html = f"<div><h1>{txt}</h1></div>"
            rep = taste_checker.analyze_source(html, "test.html")
            codes = [v.code for v in rep.violations]
            self.assertIn("TIER1_AI_BUZZWORD", codes, f"Mancata rilevazione buzzword in: {txt}")

    def test_detects_purple_blue_cliche_gradients(self) -> None:
        tw_html = '<div class="bg-gradient-to-r from-purple-600 to-blue-500 p-8">Hero</div>'
        rep = taste_checker.analyze_source(tw_html, "test.html")
        self.assertIn("TIER1_PURPLE_GRADIENT_CLICHE", [v.code for v in rep.violations])

        css_html = '<div style="background: linear-gradient(90deg, #8b5cf6, #3b82f6)">Hero</div>'
        rep = taste_checker.analyze_source(css_html, "test.html")
        self.assertIn("TIER1_PURPLE_GRADIENT_CLICHE", [v.code for v in rep.violations])

    def test_detects_diffuse_purple_neon_glow(self) -> None:
        glow_html = '<div style="box-shadow: 0 0 50px rgba(139, 92, 246, 0.6)">Card</div>'
        rep = taste_checker.analyze_source(glow_html, "test.html")
        self.assertIn("TIER1_DIFFUSE_PURPLE_GLOW", [v.code for v in rep.violations])


class TestTier2ErgonomicsAndAccessibility(unittest.TestCase):
    """Verifica Tier 2: Contrasto WCAG, touch targets e bottoni icon-only accessibili."""

    def test_flags_low_contrast_inline_style(self) -> None:
        low_contrast_html = '<div style="color: #dddddd; background-color: #ffffff;">Testo illeggibile</div>'
        rep = taste_checker.analyze_source(low_contrast_html, "test.html")
        self.assertIn("TIER2_LOW_CONTRAST", [v.code for v in rep.violations])

    def test_flags_icon_only_button_without_accessible_label(self) -> None:
        bad_btn_html = '<button class="p-2"><svg viewBox="0 0 24 24"><path d="M0 0h24v24H0z"/></svg></button>'
        rep = taste_checker.analyze_source(bad_btn_html, "test.html")
        self.assertIn("TIER2_ICON_BUTTON_NO_LABEL", [v.code for v in rep.violations])

        good_btn_html = '<button class="p-2" aria-label="Chiudi menu"><svg viewBox="0 0 24 24"></svg></button>'
        rep_good = taste_checker.analyze_source(good_btn_html, "test.html")
        self.assertNotIn("TIER2_ICON_BUTTON_NO_LABEL", [v.code for v in rep_good.violations])

    def test_flags_small_touch_targets(self) -> None:
        tiny_btn_html = '<button class="h-6 w-6">x</button>'
        rep = taste_checker.analyze_source(tiny_btn_html, "test.html")
        self.assertIn("TIER2_TOUCH_TARGET_SMALL", [v.code for v in rep.violations])


class TestTier3PolishAndLayout(unittest.TestCase):
    """Verifica Tier 3: Viewport meta tag, numeri tabulari e layout elastico."""

    def test_flags_missing_viewport_in_html_document(self) -> None:
        doc = "<!DOCTYPE html><html><head><title>Test</title></head><body><h1>Hi</h1></body></html>"
        rep = taste_checker.analyze_source(doc, "doc.html")
        self.assertIn("TIER3_MISSING_VIEWPORT", [v.code for v in rep.violations])

        doc_with_vp = "<!DOCTYPE html><html><head><meta name='viewport' content='width=device-width, initial-scale=1.0'></head><body><h1>Hi</h1></body></html>"
        rep_vp = taste_checker.analyze_source(doc_with_vp, "doc.html")
        self.assertNotIn("TIER3_MISSING_VIEWPORT", [v.code for v in rep_vp.violations])

    def test_flags_numeric_metrics_missing_tabular_nums(self) -> None:
        bad_metric = '<div class="stat-card"><span>Prezzo:</span><span class="text-3xl">$12,450.00</span></div>'
        rep = taste_checker.analyze_source(bad_metric, "test.html")
        self.assertIn("TIER3_MISSING_TABULAR_NUMS", [v.code for v in rep.violations])

        good_metric = '<div class="stat-card"><span>Prezzo:</span><span class="text-3xl tabular-nums font-mono">$12,450.00</span></div>'
        rep_good = taste_checker.analyze_source(good_metric, "test.html")
        self.assertNotIn("TIER3_MISSING_TABULAR_NUMS", [v.code for v in rep_good.violations])


class TestEndToEndSlopVsCrafted(unittest.TestCase):
    """Collaudo E2E su campioni realistici 'Slop' vs 'Crafted (Steve Jobs Standard)'."""

    def test_ai_slop_document_fails_all_gates(self) -> None:
        slop_document = """<!DOCTYPE html>
<html>
<head>
    <title>AI Startup Next Gen</title>
</head>
<body class="bg-black text-white">
    <header class="p-6 bg-gradient-to-r from-purple-600 to-blue-500">
        <h1>Empower your workflow with our Next-gen AI platform</h1>
        <p style="color: #555555; background-color: #000000;">Unleash your potential today</p>
    </header>
    <main style="box-shadow: 0 0 60px rgba(139, 92, 246, 0.5)">
        <button class="h-6 w-6"><svg></svg></button>
        <div class="stat-metric"><span>$99,999.00</span></div>
    </main>
</body>
</html>
"""
        rep = taste_checker.analyze_source(slop_document, "slop.html")
        self.assertEqual(rep.status, "FAIL")
        self.assertLess(rep.score, 60)
        codes = [v.code for v in rep.violations]
        self.assertIn("TIER1_AI_BUZZWORD", codes)
        self.assertIn("TIER1_PURPLE_GRADIENT_CLICHE", codes)
        self.assertIn("TIER1_DIFFUSE_PURPLE_GLOW", codes)
        self.assertIn("TIER2_ICON_BUTTON_NO_LABEL", codes)
        self.assertIn("TIER3_MISSING_VIEWPORT", codes)

    def test_crafted_obsidian_document_passes_with_100_score(self) -> None:
        crafted_document = """<!DOCTYPE html>
<html lang="it">
<head>
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Obsidian Telemetry Engine</title>
</head>
<body style="background-color: #09090b; color: #f4f4f5; font-family: system-ui, sans-serif;">
    <header style="border-bottom: 1px solid #27272a; padding: 1.5rem; display: flex; justify-content: space-between; align-items: center;">
        <h1 style="font-size: 1.25rem; font-weight: 600; letter-spacing: -0.025em;">Telemetry Stage</h1>
        <button aria-label="Ricarica telemetria" style="min-height: 44px; min-width: 44px; padding: 0.5rem 1rem; background-color: #18181b; color: #fafafa; border: 1px solid #3f3f46; border-radius: 6px;">
            Aggiorna
        </button>
    </header>
    <main style="max-width: 1200px; margin: 0 auto; padding: 2rem;">
        <div class="stat-card" style="background-color: #111216; border: 1px solid #22242e; padding: 1.5rem; border-radius: 8px;">
            <p style="color: #a1a1aa; font-size: 0.875rem;">Throughput Globale</p>
            <p class="tabular-nums font-mono" style="font-size: 2rem; font-weight: 700; color: #38bdf8;">14,820 ops/s</p>
        </div>
    </main>
</body>
</html>
"""
        rep = taste_checker.analyze_source(crafted_document, "crafted.html")
        self.assertEqual(rep.status, "PASS")
        self.assertEqual(rep.score, 100)
        self.assertEqual(len(rep.violations), 0)


class TestCarmackBoundaryConditions(unittest.TestCase):
    """Stress test estremi: payload 10MB, file 0-byte, caratteri malformati."""

    def test_empty_payload_does_not_crash(self) -> None:
        rep = taste_checker.analyze_source("", "empty.html")
        self.assertEqual(rep.status, "PASS")
        self.assertEqual(rep.score, 100)

    def test_whitespace_payload_does_not_crash(self) -> None:
        rep = taste_checker.analyze_source("   \n\t\r\n   ", "whitespace.html")
        self.assertEqual(rep.status, "PASS")
        self.assertEqual(rep.score, 100)

    def test_10mb_giant_payload_stress_test(self) -> None:
        chunk = "<div class='card p-4'><p>Standard clean text without buzzwords.</p></div>\n"
        repetitions = 100_000
        giant_payload = chunk * repetitions
        rep = taste_checker.analyze_source(giant_payload, "giant.html")
        self.assertEqual(rep.status, "PASS")
        self.assertEqual(rep.score, 100)

    def test_malformed_html_tags_do_not_throw(self) -> None:
        broken_html = "<<<<button class='p-2'>>>><<<///div>>><a href=<<>>non chiuso"
        rep = taste_checker.analyze_source(broken_html, "broken.html")
        self.assertIsInstance(rep.score, int)


class TestCLIExecution(unittest.TestCase):
    """Verifica l'interfaccia a riga di comando (exit code 0/1, --json flag)."""

    def test_cli_slop_exits_with_code_1_and_valid_json(self) -> None:
        with tempfile.NamedTemporaryFile(suffix=".html", mode="w", encoding="utf-8") as tmp:
            tmp.write("<h1>Empower your workflow</h1>")
            tmp.flush()

            cmd = [sys.executable, str(REPO_ROOT / "scripts" / "taste_checker.py"), tmp.name, "--json"]
            proc = subprocess.run(cmd, capture_output=True, text=True)
            self.assertEqual(proc.returncode, 1)
            data = json.loads(proc.stdout)
            self.assertEqual(data["status"], "FAIL")
            self.assertEqual(data["summary"]["failed_files"], 1)

    def test_cli_crafted_exits_with_code_0(self) -> None:
        with tempfile.NamedTemporaryFile(suffix=".html", mode="w", encoding="utf-8") as tmp:
            tmp.write("<!DOCTYPE html><html><head><meta name='viewport' content='width=device-width'></head><body><p>Clean</p></body></html>")
            tmp.flush()

            cmd = [sys.executable, str(REPO_ROOT / "scripts" / "taste_checker.py"), tmp.name]
            proc = subprocess.run(cmd, capture_output=True, text=True)
            self.assertEqual(proc.returncode, 0)


if __name__ == "__main__":
    unittest.main()
