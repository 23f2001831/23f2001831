"""Shared helpers: the two themes, and text drawn as shapes.

GitHub shows SVGs as plain images, so web fonts don't load inside them.
glyphs.json holds the letter outlines, which keeps the lettering the same for everyone.
"""
import json
from pathlib import Path

HERE = Path(__file__).parent
ASSETS = HERE.parent / "assets"
GLYPHS = json.loads((HERE / "glyphs.json").read_text(encoding="utf-8"))  # 1000 units per em

THEMES = {
    "dark": dict(
        dark=True, bg="#0b0d10", surface="#12161c", line="#2f3743", text="#eceef2", muted="#a3acba",
        accent="#f5b544", accent2="#5ad1c4", green="#3ddc84", display="syne", tight=-0.03),
    "light": dict(
        dark=False, bg="#f4efe4", surface="#fbf8f1", line="#cfc6b4", text="#1d1a16", muted="#5a5248",
        accent="#b23a0e", accent2="#1f3fa8", green="#1f7a4d", display="serif", tight=-0.01),
}


def text_width(text, font, size, spacing=0):
    return sum(GLYPHS[font][ch][0] / 1000 + spacing for ch in text) * size


def text(content, font, size, x, y, fill, spacing=0, anchor="start"):
    """Draw text with its baseline at y. anchor: start, middle or end."""
    width = text_width(content, font, size, spacing)
    x -= {"start": 0, "middle": width / 2, "end": width}[anchor]
    scale, cursor, shapes = size / 1000, 0, []
    for ch in content:
        advance, outline = GLYPHS[font][ch]
        if outline:
            shapes.append(f'<path transform="translate({cursor:.0f})" d="{outline}"/>')
        cursor += advance + spacing * 1000
    return (f'<g fill="{fill}" transform="translate({x:.1f} {y:.1f}) '
            f'scale({scale:.4f} {-scale:.4f})">{"".join(shapes)}</g>')


def wrap(content, font, size, max_width):
    """Split a sentence into lines that fit max_width."""
    lines = [""]
    for word in content.split():
        longer = f"{lines[-1]} {word}".strip()
        if text_width(longer, font, size) <= max_width:
            lines[-1] = longer
        else:
            lines.append(word)
    return lines


def save(name, theme, width, height, parts, style=""):
    ASSETS.mkdir(exist_ok=True)
    (ASSETS / f"{name}-{theme}.svg").write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
        f'viewBox="0 0 {width} {height}"><style>{style}'
        f'@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}}}</style>'
        f'{"".join(parts)}</svg>', encoding="utf-8")
