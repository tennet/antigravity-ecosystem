#!/usr/bin/env python3
"""
scripts/taste_checker.py — Automated Visual Taste & Anti-Slop Linter
Antigravity Engineering Ecosystem (v5.0.0 / Steve Jobs Standard & Carmack QA)
Zero external dependencies (Python 3.10+ standard library).

Analyzes HTML, Blade, and CSS files across 3 Tiers:
- Tier 1: Cliché & Lazy Defaults (Generic purple/blue glow & gradients, lazy rounded-corners, AI buzzwords)
- Tier 2: Ergonomics & Accessibility (WCAG 2.1 AA/AAA contrast ratios, icon-only button labels, touch targets)
- Tier 3: Typographic Polish & Layout (Tabular numbers for metrics/timestamps, viewport meta tag, elastic/fluid layout)
"""

from __future__ import annotations

import argparse
import bisect
import html
import json
import math
import os
import re
import sys
from dataclasses import asdict, dataclass, field
from html.parser import HTMLParser
from pathlib import Path
from typing import Any

# ==============================================================================
# 1. COLOR & WCAG 2.1 CONTRAST ENGINE (Zero External Deps)
# ==============================================================================

NAMED_COLORS: dict[str, tuple[float, float, float]] = {
    "black": (0.0, 0.0, 0.0),
    "white": (1.0, 1.0, 1.0),
    "red": (1.0, 0.0, 0.0),
    "green": (0.0, 0.502, 0.0),
    "blue": (0.0, 0.0, 1.0),
    "yellow": (1.0, 1.0, 0.0),
    "cyan": (0.0, 1.0, 1.0),
    "magenta": (1.0, 0.0, 1.0),
    "gray": (0.502, 0.502, 0.502),
    "grey": (0.502, 0.502, 0.502),
    "lightgray": (0.827, 0.827, 0.827),
    "darkgray": (0.663, 0.663, 0.663),
    "transparent": (1.0, 1.0, 1.0),  # default light background assumption
}

# Tailwind common text/bg color mappings for heuristics
TAILWIND_COLORS: dict[str, tuple[float, float, float]] = {
    "white": (1.0, 1.0, 1.0),
    "black": (0.0, 0.0, 0.0),
    "slate-50": (0.973, 0.980, 0.988),
    "slate-100": (0.945, 0.961, 0.976),
    "slate-200": (0.886, 0.910, 0.941),
    "slate-300": (0.796, 0.835, 0.882),
    "slate-400": (0.580, 0.639, 0.722),
    "slate-500": (0.392, 0.455, 0.545),
    "slate-600": (0.278, 0.333, 0.412),
    "slate-700": (0.200, 0.255, 0.333),
    "slate-800": (0.118, 0.161, 0.231),
    "slate-900": (0.059, 0.090, 0.165),
    "slate-950": (0.008, 0.024, 0.055),
    "gray-50": (0.976, 0.980, 0.984),
    "gray-100": (0.953, 0.957, 0.965),
    "gray-200": (0.898, 0.906, 0.922),
    "gray-300": (0.820, 0.835, 0.855),
    "gray-400": (0.612, 0.639, 0.686),
    "gray-500": (0.424, 0.447, 0.494),
    "gray-600": (0.294, 0.314, 0.349),
    "gray-700": (0.216, 0.231, 0.259),
    "gray-800": (0.122, 0.133, 0.153),
    "gray-900": (0.067, 0.075, 0.090),
    "zinc-900": (0.094, 0.094, 0.106),
    "zinc-950": (0.035, 0.035, 0.043),
}

HEX_RE = re.compile(r"^#([0-9a-fA-F]{3,8})$")
RGB_RE = re.compile(
    r"rgba?\(\s*([0-9]+(?:\.[0-9]+)?%?)\s*[, ]\s*([0-9]+(?:\.[0-9]+)?%?)\s*[, ]\s*([0-9]+(?:\.[0-9]+)?%?)(?:\s*[,/]\s*([0-9]+(?:\.[0-9]+)?%?))?\s*\)",
    re.IGNORECASE,
)


def parse_hex_color(hex_str: str) -> tuple[float, float, float] | None:
    match = HEX_RE.match(hex_str.strip())
    if not match:
        return None
    raw = match.group(1)
    try:
        if len(raw) == 3:  # #RGB
            r = int(raw[0] * 2, 16) / 255.0
            g = int(raw[1] * 2, 16) / 255.0
            b = int(raw[2] * 2, 16) / 255.0
            return (r, g, b)
        elif len(raw) == 4:  # #RGBA
            r = int(raw[0] * 2, 16) / 255.0
            g = int(raw[1] * 2, 16) / 255.0
            b = int(raw[2] * 2, 16) / 255.0
            a = int(raw[3] * 2, 16) / 255.0
            return (r * a + 1.0 * (1.0 - a), g * a + 1.0 * (1.0 - a), b * a + 1.0 * (1.0 - a))
        elif len(raw) == 6:  # #RRGGBB
            r = int(raw[0:2], 16) / 255.0
            g = int(raw[2:4], 16) / 255.0
            b = int(raw[4:6], 16) / 255.0
            return (r, g, b)
        elif len(raw) == 8:  # #RRGGBBAA
            r = int(raw[0:2], 16) / 255.0
            g = int(raw[2:4], 16) / 255.0
            b = int(raw[4:6], 16) / 255.0
            a = int(raw[6:8], 16) / 255.0
            return (r * a + 1.0 * (1.0 - a), g * a + 1.0 * (1.0 - a), b * a + 1.0 * (1.0 - a))
    except (ValueError, IndexError):
        return None
    return None


def parse_color(val: str) -> tuple[float, float, float] | None:
    """Parsa una stringa colore (hex, rgb, rgba, nome) in componenti sRGB [0.0, 1.0]."""
    if not val or not isinstance(val, str):
        return None
    val = val.strip().lower()
    if val in NAMED_COLORS:
        return NAMED_COLORS[val]
    if val in TAILWIND_COLORS:
        return TAILWIND_COLORS[val]
    if val.startswith("#"):
        return parse_hex_color(val)
    rgb_m = RGB_RE.match(val)
    if rgb_m:
        try:
            r_s, g_s, b_s, a_s = rgb_m.groups()
            r = float(r_s.rstrip("%")) / (100.0 if r_s.endswith("%") else 255.0)
            g = float(g_s.rstrip("%")) / (100.0 if g_s.endswith("%") else 255.0)
            b = float(b_s.rstrip("%")) / (100.0 if b_s.endswith("%") else 255.0)
            a = 1.0
            if a_s:
                a = float(a_s.rstrip("%")) / (100.0 if a_s.endswith("%") else 1.0)
            r = max(0.0, min(1.0, r))
            g = max(0.0, min(1.0, g))
            b = max(0.0, min(1.0, b))
            a = max(0.0, min(1.0, a))
            return (r * a + 1.0 * (1.0 - a), g * a + 1.0 * (1.0 - a), b * a + 1.0 * (1.0 - a))
        except (ValueError, TypeError):
            return None
    return None


def srgb_to_linear(c: float) -> float:
    """Linearizzazione canale sRGB conforme W3C WCAG 2.1."""
    if math.isnan(c) or math.isinf(c):
        return 0.0
    c = max(0.0, min(1.0, c))
    return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4


def relative_luminance(rgb: tuple[float, float, float]) -> float:
    """Calcola la luminanza relativa W3C WCAG 2.1."""
    r_lin = srgb_to_linear(rgb[0])
    g_lin = srgb_to_linear(rgb[1])
    b_lin = srgb_to_linear(rgb[2])
    return 0.2126 * r_lin + 0.7152 * g_lin + 0.0722 * b_lin


def contrast_ratio(color1: tuple[float, float, float], color2: tuple[float, float, float]) -> float:
    """Calcola il contrast ratio WCAG: (L_max + 0.05) / (L_min + 0.05). Range: [1.0, 21.0]."""
    l1 = relative_luminance(color1)
    l2 = relative_luminance(color2)
    l_max = max(l1, l2)
    l_min = min(l1, l2)
    return round((l_max + 0.05) / (l_min + 0.05), 2)


# ==============================================================================
# 2. DATA MODELS & HEURISTIC PATTERNS
# ==============================================================================

@dataclass
class Violation:
    tier: int
    severity: str  # "ERROR" | "WARNING"
    code: str
    message: str
    line: int = 1
    snippet: str = ""
    recommendation: str = ""


@dataclass
class FileReport:
    path: str
    status: str  # "PASS" | "FAIL"
    score: int
    violations: list[Violation] = field(default_factory=list)


# Pattern Tier 1: Cliché AI Buzzwords
TIER1_AI_BUZZWORDS = [
    (re.compile(r"\bempower\s+(?:your\s+)?workflow\b", re.I), "Claim 'Empower your workflow' generico da template AI"),
    (re.compile(r"\bunleash\s+(?:your\s+)?(?:potential|creativity|productivity)\b", re.I), "Cliché 'Unleash your potential/productivity'"),
    (re.compile(r"\bnext-gen(?:eration)?\s+ai(?:\s+platform)?\b", re.I), "Placeholder 'Next-gen AI platform' privo di specificità"),
    (re.compile(r"\bsupercharge\s+(?:your\s+)?(?:productivity|workflow|experience)\b", re.I), "Buzzword 'Supercharge your productivity'"),
    (re.compile(r"\btransform\s+(?:the\s+way\s+you\s+work|your\s+(?:experience|workflow|business))\b", re.I), "Cliché 'Transform the way you work'"),
    (re.compile(r"\bharness\s+the\s+power\s+of\s+(?:ai|data|machine\s+learning)\b", re.I), "Formula trita 'Harness the power of AI'"),
    (re.compile(r"\belevate\s+your\s+(?:workflow|business|productivity|game)\b", re.I), "Cliché 'Elevate your workflow'"),
    (re.compile(r"\bseamless\s+integration\b", re.I), "Cliché vacante 'Seamless integration'"),
    (re.compile(r"\bdelve\s+into\b", re.I), "Marker tipico di testo generato da LLM ('delve into')"),
    (re.compile(r"\bin\s+today's\s+fast-paced\s+(?:world|digital\s+landscape)\b", re.I), "Apertura slop 'In today's fast-paced world'"),
]

# Pattern Tier 1: Gradienti Viola/Blu Cliché
TIER1_GRADIENTS = [
    (re.compile(r"\bfrom-(?:purple|violet|indigo)-[0-9]+\s+(?:via-[a-z]+-[0-9]+\s+)?to-(?:blue|cyan|sky)-[0-9]+\b", re.I), "Gradiente Tailwind cliché viola/bluastro"),
    (re.compile(r"\bfrom-(?:blue|cyan|sky)-[0-9]+\s+(?:via-[a-z]+-[0-9]+\s+)?to-(?:purple|violet|indigo)-[0-9]+\b", re.I), "Gradiente Tailwind cliché bluastro/viola"),
    (re.compile(r"linear-gradient\([^)]*(?:purple|indigo|violet|#8b5cf6|#a855f7|#6366f1)[^)]*(?:blue|cyan|sky|#3b82f6|#06b6d4)[^)]*\)", re.I), "CSS linear-gradient cliché viola/bluastro"),
    (re.compile(r"linear-gradient\([^)]*(?:blue|cyan|sky|#3b82f6|#06b6d4)[^)]*(?:purple|indigo|violet|#8b5cf6|#a855f7|#6366f1)[^)]*\)", re.I), "CSS linear-gradient cliché bluastro/viola"),
]

# Pattern Tier 1: Glow diffuso viola/bluastro senza gerarchia
TIER1_GLOWS = [
    (re.compile(r"box-shadow:[^;]*(?:0\s+[0-9]+px\s+[3-9][0-9]px|0\s+0\s+[3-9][0-9]px)[^;]*(?:purple|indigo|violet|rgba\(\s*(?:139|168|99|124)\s*,|#[8a67][0-9a-f]{5})", re.I), "Box-shadow neon glow diffuso viola/indigo (>30px blur)"),
    (re.compile(r"\bshadow-(?:purple|indigo|violet)-(?:500|600)\/(?:40|50|60|70|80)\b", re.I), "Tailwind diffuse glow viola/indigo privo di profondità naturale"),
]

# Pattern Tier 3: Metriche numeriche o timestamp
NUMERIC_METRIC_RE = re.compile(r"(?:\$|€|£)?\b[0-9]{1,3}(?:[,.][0-9]{3})*(?:\.[0-9]{1,2})?%?\b")


# ==============================================================================
# 3. HTML PARSER ROBUSTO & ISPEZIONE STRUTTURALE
# ==============================================================================

IGNORED_TEXT_TAGS = {"style", "script", "noscript", "template"}

class TasteHTMLParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.has_html_tag = False
        self.has_viewport = False
        self.buttons: list[dict[str, Any]] = []
        self._current_button: dict[str, Any] | None = None
        self.metrics: list[dict[str, Any]] = []
        self._current_tag_stack: list[str] = []
        self.inline_styles: list[dict[str, Any]] = []
        self.classes: list[dict[str, Any]] = []
        self.has_clamp = False
        self.has_elastic_layout = False
        self.raw_texts: list[tuple[int, str]] = []
        self._ignore_tag_stack: list[int] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        attr_dict = {k.lower(): (v or "") for k, v in attrs}
        line = self.getpos()[0]
        tag_lower = tag.lower()
        self._current_tag_stack.append(tag_lower)

        if tag_lower in IGNORED_TEXT_TAGS or "data-anti-slop-sample" in attr_dict or attr_dict.get("id") == "slopView":
            self._ignore_tag_stack.append(len(self._current_tag_stack))

        if tag_lower == "html":
            self.has_html_tag = True

        if tag_lower == "meta" and attr_dict.get("name", "").lower() == "viewport":
            content = attr_dict.get("content", "").lower()
            if "width=device-width" in content:
                self.has_viewport = True

        if self._ignore_tag_stack and tag_lower not in {"html", "meta"}:
            return

        cls = attr_dict.get("class", "")
        if cls:
            self.classes.append({"tag": tag, "class": cls, "line": line})
            if "clamp(" in cls:
                self.has_clamp = True
            if any(k in cls for k in ["grid-cols-", "flex-wrap", "md:grid", "lg:grid", "sm:flex"]):
                self.has_elastic_layout = True

        style = attr_dict.get("style", "")
        if style:
            self.inline_styles.append({"tag": tag, "style": style, "line": line})
            if "clamp(" in style:
                self.has_clamp = True
            if any(k in style for k in ["display: flex", "display: grid", "repeat(auto-", "max-width"]):
                self.has_elastic_layout = True

        # Rilevamento bottoni (tag button o role=button)
        is_btn = tag_lower == "button" or attr_dict.get("role") == "button"
        if is_btn:
            self._current_button = {
                "tag": tag,
                "line": line,
                "attrs": attr_dict,
                "text": "",
                "child_tags": [],
            }

        # Tag metriche e numeri: tracciamo nodi rilevanti
        if tag_lower in {"span", "div", "p", "td", "h1", "h2", "h3", "h4", "strong"}:
            self.metrics.append({
                "tag": tag,
                "class": cls,
                "style": style,
                "line": line,
                "text": "",
                "parent_classes": [c["class"] for c in self.classes[-4:]],
                "parent_styles": [s["style"] for s in self.inline_styles[-4:]],
            })

    def handle_endtag(self, tag: str) -> None:
        tag_lower = tag.lower()
        if self._current_tag_stack and self._current_tag_stack[-1] == tag_lower:
            depth = len(self._current_tag_stack)
            if self._ignore_tag_stack and self._ignore_tag_stack[-1] == depth:
                self._ignore_tag_stack.pop()
            self._current_tag_stack.pop()
        if self._current_button and tag_lower == self._current_button["tag"].lower():
            self.buttons.append(self._current_button)
            self._current_button = None

    def handle_data(self, data: str) -> None:
        if self._ignore_tag_stack:
            return
        clean = data.strip()
        line = self.getpos()[0]
        if clean:
            self.raw_texts.append((line, clean))
        if self._current_button and clean:
            self._current_button["text"] += clean
        if self.metrics and clean:
            self.metrics[-1]["text"] = clean


# ==============================================================================
# 4. HEURISTIC ENGINE (3 TIERS)
# ==============================================================================

def check_tier1_cliches(content: str, parser: TasteHTMLParser) -> list[Violation]:
    """Verifica Tier 1: Cliché, AI Buzzwords e gradienti/glow non intenzionali."""
    violations: list[Violation] = []

    # 1. AI Buzzwords nei testi visibili renderizzati
    for line, snippet in parser.raw_texts:
        for pattern, label in TIER1_AI_BUZZWORDS:
            m = pattern.search(snippet)
            if m:
                matched_snippet = m.group(0)
                violations.append(
                    Violation(
                        tier=1,
                        severity="ERROR",
                        code="TIER1_AI_BUZZWORD",
                        message=f"{label}: '{matched_snippet}'",
                        line=line,
                        snippet=snippet[:60],
                        recommendation="Sostituisci il placeholder con una proposta di valore concreta, tecnica o editoriale d'autore.",
                    )
                )

    # 2. Gradienti viola/bluastro cliché nei fogli di stile o classi visibili
    for pattern, label in TIER1_GRADIENTS:
        for item in parser.classes + parser.inline_styles:
            text_to_check = item.get("class", "") or item.get("style", "")
            match = pattern.search(text_to_check)
            if match:
                snippet = match.group(0)
                violations.append(
                    Violation(
                        tier=1,
                        severity="ERROR",
                        code="TIER1_PURPLE_GRADIENT_CLICHE",
                        message=f"{label}: '{snippet}'",
                        line=item.get("line", 1),
                        snippet=snippet,
                        recommendation="Usa un singolo colore firma d'accento nitido (60/30/10) o adotta uno dei 6 Archetipi (es. Obsidian Precision, Swiss Paper).",
                    )
                )

    # 3. Glow diffuso viola/bluastro
    for pattern, label in TIER1_GLOWS:
        for item in parser.classes + parser.inline_styles:
            text_to_check = item.get("class", "") or item.get("style", "")
            match = pattern.search(text_to_check)
            if match:
                snippet = match.group(0)
                violations.append(
                    Violation(
                        tier=1,
                        severity="ERROR",
                        code="TIER1_DIFFUSE_PURPLE_GLOW",
                        message=f"{label}: '{snippet}'",
                        line=item.get("line", 1),
                        snippet=snippet,
                        recommendation="Elimina i bagliori sfocati 'neon'. Usa hairline border nitidi (1px con opacità controllata) e micro-depth sottile.",
                    )
                )

    return violations


def check_tier2_ergonomics(content: str, parser: TasteHTMLParser) -> list[Violation]:
    """Verifica Tier 2: Ergonomia, contrasto colore WCAG 2.1 e accessibilità bottoni/touch."""
    violations: list[Violation] = []

    color_pair_re = re.compile(
        r"(?:color\s*:\s*([^;]+);.*?background(?:-color)?\s*:\s*([^;]+)|background(?:-color)?\s*:\s*([^;]+);.*?color\s*:\s*([^;]+))",
        re.I | re.DOTALL,
    )

    line_starts = [0] + [m.end() for m in re.finditer("\n", content)]

    # 1. Contrasto inline styles e blocchi CSS locali { ... }
    blocks_re = re.compile(r"\{([^}]+)\}|style=\"([^\"]+)\"", re.I)
    for b_match in blocks_re.finditer(content):
        block = b_match.group(1) or b_match.group(2)
        for match in color_pair_re.finditer(block):
            g = match.groups()
            fg_str = g[0] or g[3]
            bg_str = g[1] or g[2]
            c_fg = parse_color(fg_str)
            c_bg = parse_color(bg_str)
            if c_fg and c_bg:
                ratio = contrast_ratio(c_fg, c_bg)
                if ratio < 4.5:
                    line = bisect.bisect_right(line_starts, b_match.start())
                    violations.append(
                        Violation(
                            tier=2,
                            severity="ERROR",
                            code="TIER2_LOW_CONTRAST",
                            message=f"Contrasto cromatico insufficiente WCAG 2.1 AA ({ratio}:1 < 4.5:1) tra '{fg_str.strip()}' e '{bg_str.strip()}'",
                            line=line,
                            snippet=block[:60].strip(),
                            recommendation="Aumenta il contrasto tra testo e superficie ad almeno 4.5:1 per testo normale o 3:1 per titoli/componenti grafici.",
                        )
                    )

    # 2. Contrasto Tailwind pairings (es. class="text-gray-400 bg-white" o class="bg-white text-gray-400")
    # Cerca all'interno di attributi class o definizioni di elementi HTML
    tw_pair_patterns = [
        re.compile(r'class=["\'][^"\']*?\btext-([a-z]+-[0-9]{2,3})\b[^"\']*?\bbg-([a-z]+-[0-9]{2,3}|white|black)\b', re.I),
        re.compile(r'class=["\'][^"\']*?\bbg-([a-z]+-[0-9]{2,3}|white|black)\b[^"\']*?\btext-([a-z]+-[0-9]{2,3})\b', re.I),
    ]
    seen_matches: set[tuple[int, str, str]] = set()
    for pattern in tw_pair_patterns:
        for match in pattern.finditer(content):
            if pattern == tw_pair_patterns[0]:
                fg_tw, bg_tw = match.group(1), match.group(2)
            else:
                bg_tw, fg_tw = match.group(1), match.group(2)
            match_key = (match.start(), fg_tw, bg_tw)
            if match_key in seen_matches:
                continue
            seen_matches.add(match_key)

            c_fg = TAILWIND_COLORS.get(fg_tw)
            c_bg = TAILWIND_COLORS.get(bg_tw)
            if c_fg and c_bg:
                ratio = contrast_ratio(c_fg, c_bg)
                if ratio < 4.5:
                    line = bisect.bisect_right(line_starts, match.start())
                    violations.append(
                        Violation(
                            tier=2,
                            severity="ERROR",
                            code="TIER2_LOW_CONTRAST",
                            message=f"Contrasto Tailwind insufficiente WCAG 2.1 AA ({ratio}:1 < 4.5:1) per 'text-{fg_tw}' su 'bg-{bg_tw}'",
                            line=line,
                            snippet=match.group(0)[:80],
                            recommendation=f"Sostituisci text-{fg_tw} con un peso cromatico più leggibile su bg-{bg_tw} (rapporto target >= 4.5:1).",
                        )
                    )

    # 3. Bottoni con sole icone privi di etichetta accessibile (aria-label o title)
    for btn in parser.buttons:
        attrs = btn["attrs"]
        text = btn["text"].strip()
        has_aria = bool(attrs.get("aria-label") or attrs.get("aria-labelledby") or attrs.get("title"))
        if not text and not has_aria:
            violations.append(
                Violation(
                    tier=2,
                    severity="ERROR",
                    code="TIER2_ICON_BUTTON_NO_LABEL",
                    message="Bottone interattivo icon-only privo di etichetta accessibile (aria-label, aria-labelledby o title)",
                    line=btn["line"],
                    snippet=f"<{btn['tag']} class=\"{attrs.get('class', '')}\">",
                    recommendation="Aggiungi sempre un attributo `aria-label=\"Descrizione azione\"` a tutti i bottoni privi di testo visibile.",
                )
            )

    # 4. Touch target minimi per bottoni (< 40px)
    touch_small_re = re.compile(r"\b(?:h-[4-7]|size-[4-7]|w-[4-7]\s+h-[4-7])\b")
    for btn in parser.buttons:
        cls = btn["attrs"].get("class", "")
        style = btn["attrs"].get("style", "")
        is_too_small = False
        if touch_small_re.search(cls) and not any(p in cls for p in ["p-2.5", "p-3", "p-4", "min-h-[44px]", "min-h-[40px]"]):
            is_too_small = True
        h_match = re.search(r"height\s*:\s*([0-9]+)px", style)
        if h_match and int(h_match.group(1)) < 40:
            is_too_small = True
        if is_too_small:
            violations.append(
                Violation(
                    tier=2,
                    severity="WARNING",
                    code="TIER2_TOUCH_TARGET_SMALL",
                    message="Touch target interattivo inferiore a 40px/44px senza padding compensativo",
                    line=btn["line"],
                    snippet=f"<{btn['tag']} class=\"{cls}\">",
                    recommendation="Garantisci un'area cliccabile minima di 44×44px su dispositivi touch (usa min-h-[44px] o padding p-2.5/p-3).",
                )
            )

    return violations


def check_tier3_polish(content: str, parser: TasteHTMLParser, is_html_document: bool) -> list[Violation]:
    """Verifica Tier 3: Raffinatezza tipografica, tabular-nums e layout elastico."""
    violations: list[Violation] = []

    # 1. Documento HTML completo privo di viewport meta tag
    is_full_document = parser.has_html_tag or "<!doctype" in content.lower()
    if is_full_document and not parser.has_viewport:
        violations.append(
            Violation(
                tier=3,
                severity="ERROR",
                code="TIER3_MISSING_VIEWPORT",
                message="Documento HTML privo di responsive meta tag viewport (<meta name='viewport' content='width=device-width, initial-scale=1.0'>)",
                line=1,
                snippet="<head>...</head>",
                recommendation="Aggiungi <meta name='viewport' content='width=device-width, initial-scale=1.0'> nel tag <head>.",
            )
        )

    # 2. Metriche numeriche o timestamp privi di tabular-nums
    for metric in parser.metrics:
        txt = metric["text"]
        cls = metric["class"]
        style = metric["style"]
        parent_classes = " ".join(metric.get("parent_classes", []))
        parent_styles = " ".join(metric.get("parent_styles", []))
        
        all_cls = f"{cls} {parent_classes}".lower()
        all_styles = f"{style} {parent_styles}".lower()
        
        # Se c'è una cifra o metrica numerica in un contesto metrico/statistico
        is_metric_context = any(k in all_cls for k in ["stat", "metric", "count", "price", "val", "badge", "timestamp", "kpi", "delta"])
        if NUMERIC_METRIC_RE.search(txt) and (is_metric_context or any(k in txt for k in ["$", "€", "£", "%"])):
            has_tabular = "tabular-nums" in all_cls or "font-mono" in all_cls or "tabular-nums" in all_styles or "font-family: mono" in all_styles or "monospace" in all_styles
            if not has_tabular:
                violations.append(
                    Violation(
                        tier=3,
                        severity="WARNING",
                        code="TIER3_MISSING_TABULAR_NUMS",
                        message=f"Metrica numerica/timestamp '{txt[:20]}' priva di numeri tabulari (tabular-nums o font mono)",
                        line=metric["line"],
                        snippet=f"<{metric['tag']} class=\"{cls}\">{txt}</{metric['tag']}>",
                        recommendation="Usa `font-variant-numeric: tabular-nums` o classe `tabular-nums` / `font-mono` per evitare saltelli visivi negli aggiornamenti.",
                    )
                )

    # 3. Layout rigido non elastico (es. width: 1200px rigida senza max-width o clamp)
    fixed_width_re = re.compile(r"width\s*:\s*[8-9][0-9]{2}px|width\s*:\s*1[0-9]{3}px", re.I)
    for item in parser.inline_styles:
        st = item["style"]
        if fixed_width_re.search(st) and not any(k in st for k in ["max-width", "min-width", "clamp", "@media"]):
            violations.append(
                Violation(
                    tier=3,
                    severity="WARNING",
                    code="TIER3_FIXED_LAYOUT",
                    message=f"Larghezza statica rigida non elastica rilevata: '{st[:40]}'",
                    line=item["line"],
                    snippet=st[:60],
                    recommendation="Sostituisci width fissa con `max-width: 100%`, `clamp()` o un contenitore responsive elastico.",
                )
            )

    return violations


# ==============================================================================
# 5. CORE AUDIT RUNNER & SCORING
# ==============================================================================

def analyze_source(content: str, filename: str = "<memory>") -> FileReport:
    """Esegue l'audit completo anti-slop sul contenuto specificato."""
    if not content or not content.strip():
        return FileReport(path=filename, status="PASS", score=100, violations=[])

    parser = TasteHTMLParser()
    is_html = filename.endswith((".html", ".blade.php", ".htm")) or "<html" in content.lower() or "<!doctype" in content.lower()
    
    if is_html:
        try:
            parser.feed(content)
        except Exception:
            pass

    violations: list[Violation] = []
    violations.extend(check_tier1_cliches(content, parser))
    violations.extend(check_tier2_ergonomics(content, parser))
    violations.extend(check_tier3_polish(content, parser, is_html))

    # Calcolo punteggio deterministico
    score = 100
    for v in violations:
        if v.tier == 1:
            score -= 15  # Fallimento critico di gusto/cliché
        elif v.tier == 2:
            score -= 20 if v.severity == "ERROR" else 10  # Fallimento accessibilità
        elif v.tier == 3:
            score -= 10 if v.severity == "ERROR" else 5   # Rifinitura tipografica

    score = max(0, min(100, score))

    has_tier1_error = any(v.tier == 1 and v.severity == "ERROR" for v in violations)
    has_tier2_error = any(v.tier == 2 and v.severity == "ERROR" for v in violations)
    status = "FAIL" if (has_tier1_error or has_tier2_error or score < 80) else "PASS"

    return FileReport(
        path=filename,
        status=status,
        score=score,
        violations=violations,
    )


def audit_file(path: Path) -> FileReport:
    if not path.is_file():
        return FileReport(
            path=str(path),
            status="FAIL",
            score=0,
            violations=[
                Violation(
                    tier=1,
                    severity="ERROR",
                    code="FILE_NOT_FOUND",
                    message=f"Il file '{path}' non esiste o non è accessibile.",
                )
            ],
        )
    try:
        content = path.read_text(encoding="utf-8", errors="replace")
    except Exception as ex:
        return FileReport(
            path=str(path),
            status="FAIL",
            score=0,
            violations=[
                Violation(
                    tier=1,
                    severity="ERROR",
                    code="READ_ERROR",
                    message=f"Impossibile leggere il file: {ex}",
                )
            ],
        )
    return analyze_source(content, str(path))


# ==============================================================================
# 6. CLI FORMATTER & OUTPUT
# ==============================================================================

def format_console_report(reports: list[FileReport], use_color: bool = True) -> str:
    lines: list[str] = []
    c_red = "\033[31m" if use_color else ""
    c_green = "\033[32m" if use_color else ""
    c_yellow = "\033[33m" if use_color else ""
    c_blue = "\033[34m" if use_color else ""
    c_reset = "\033[0m" if use_color else ""
    c_bold = "\033[1m" if use_color else ""

    lines.append(f"{c_bold}======================================================================{c_reset}")
    lines.append(f" {c_bold}🎨 Antigravity Taste & Anti-Slop Checker (@steve & @carmack){c_reset}")
    lines.append(f"{c_bold}======================================================================{c_reset}")

    total_violations = 0
    failed_files = 0

    for rep in reports:
        status_color = c_green if rep.status == "PASS" else c_red
        mark = "✔ PASS" if rep.status == "PASS" else "✖ FAIL"
        lines.append(f"\n[{status_color}{mark}{c_reset}] {c_bold}{rep.path}{c_reset} — Punteggio Gusto: {rep.score}/100")

        if rep.status == "FAIL":
            failed_files += 1

        if not rep.violations:
            lines.append(f"  {c_green}✔ Nessuna violazione rilevata. Artigianato visivo e accessibilità eccellenti.{c_reset}")
            continue

        for v in rep.violations:
            total_violations += 1
            v_color = c_red if v.severity == "ERROR" else c_yellow
            lines.append(f"  • [{v_color}Tier {v.tier} {v.severity}{c_reset}] [{v.code}] Riga {v.line}: {v.message}")
            if v.snippet:
                lines.append(f"    Snippet: {c_blue}`{v.snippet.strip()}`{c_reset}")
            if v.recommendation:
                lines.append(f"    💡 Fix: {v.recommendation}")

    lines.append(f"\n{c_bold}----------------------------------------------------------------------{c_reset}")
    overall_status = f"{c_green}PASS{c_reset}" if failed_files == 0 else f"{c_red}FAIL{c_reset}"
    lines.append(f"Esito Complessivo: {overall_status} | File analizzati: {len(reports)} | File non conformi: {failed_files} | Rilievi totali: {total_violations}")
    lines.append(f"{c_bold}======================================================================{c_reset}")
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Verifica automatizzata del gusto visivo, anti-slop e accessibilità WCAG 2.1 per il team Antigravity."
    )
    parser.add_argument("target", help="Percorso del file o della directory HTML/CSS da analizzare.")
    parser.add_argument("--json", action="store_true", help="Emetti il report in formato JSON strutturato.")
    parser.add_argument("--strict", action="store_true", help="Modalità rigorosa: fallisce anche in presenza di warning Tier 3.")
    parser.add_argument("--min-score", type=int, default=80, help="Soglia minima di punteggio per il superamento (default: 80).")
    parser.add_argument("--no-color", action="store_true", help="Disattiva i colori ANSI nei log.")
    args = parser.parse_args()

    use_color = not args.no_color and hasattr(sys.stdout, "isatty") and sys.stdout.isatty() and not os.environ.get("NO_COLOR")

    target_path = Path(args.target)
    reports: list[FileReport] = []

    if target_path.is_file():
        reports.append(audit_file(target_path))
    elif target_path.is_dir():
        for ext in [".html", ".blade.php", ".htm", ".css"]:
            for f in sorted(target_path.glob(f"**/*{ext}")):
                if "node_modules" not in f.parts and "vendor" not in f.parts and ".git" not in f.parts:
                    reports.append(audit_file(f))
        if not reports:
            if not args.json:
                print(f"Nessun file HTML/CSS trovato in '{target_path}'.")
            return 0
    else:
        print(f"Errore: Percorso '{target_path}' non trovato.", file=sys.stderr)
        return 2

    overall_fail = False
    for r in reports:
        if args.strict and any(v.severity == "WARNING" for v in r.violations):
            r.status = "FAIL"
        if r.score < args.min_score:
            r.status = "FAIL"
        if r.status == "FAIL":
            overall_fail = True

    if args.json:
        payload = {
            "status": "FAIL" if overall_fail else "PASS",
            "min_score": args.min_score,
            "strict": args.strict,
            "summary": {
                "total_files": len(reports),
                "passed_files": sum(1 for r in reports if r.status == "PASS"),
                "failed_files": sum(1 for r in reports if r.status == "FAIL"),
                "total_violations": sum(len(r.violations) for r in reports),
            },
            "reports": [
                {
                    "path": r.path,
                    "status": r.status,
                    "score": r.score,
                    "violations": [asdict(v) for v in r.violations],
                }
                for r in reports
            ],
        }
        print(json.dumps(payload, indent=2, ensure_ascii=False))
    else:
        print(format_console_report(reports, use_color=use_color))

    return 1 if overall_fail else 0


if __name__ == "__main__":
    sys.exit(main())
