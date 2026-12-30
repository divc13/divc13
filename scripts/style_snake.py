#!/usr/bin/env python3
"""Recolour a snake-evolution SVG to the divc13 acorn-and-forest palette.

Usage:
    python3 scripts/style_snake.py raw.svg output.svg forest
    python3 scripts/style_snake.py raw.svg output.svg cream
"""

from __future__ import annotations

import sys
from pathlib import Path

# snake-evolution "sunset" palette -> warm acorn / forest palettes.
PALETTES = {
    "forest": {
        "#1a1a2e": "#0c1712",  # background
        "#16213e": "#173026",  # empty cells
        "#e94560": "#c97832",  # contribution level 1
        "#f27d85": "#e8a24a",  # contribution level 2
        "#f8cdd0": "#f6c56b",  # contribution level 3
        "#f5a5ab": "#f9d79b",  # contribution level 4
        "#ffb700": "#f6b94a",  # snake body
        "#ff9700": "#e58a34",  # snake body / tail
        "#ffd700": "#ffe9b8",  # snake head
    },
    "cream": {
        "#1a1a2e": "#fbf3e4",  # background
        "#16213e": "#eadcc5",  # empty cells
        "#e94560": "#b86224",  # contribution level 1
        "#f27d85": "#d9822b",  # contribution level 2
        "#f8cdd0": "#e8a24a",  # contribution level 3
        "#f5a5ab": "#c97832",  # contribution level 4
        "#ffb700": "#a85a1c",  # snake body
        "#ff9700": "#8a4a18",  # snake body / tail
        "#ffd700": "#5c3213",  # snake head
    },
}

DEFS = {
    "forest": (
        '<defs>'
        '<linearGradient id="snakeBg" x1="0" y1="0" x2="1" y2="1">'
        '<stop offset="0" stop-color="#0a1410"/>'
        '<stop offset="0.55" stop-color="#0c1712"/>'
        '<stop offset="1" stop-color="#13261c"/>'
        '</linearGradient>'
        '<radialGradient id="snakeGlow" cx="0.78" cy="0.5" r="0.65">'
        '<stop offset="0" stop-color="#f6b94a" stop-opacity="0.10"/>'
        '<stop offset="1" stop-color="#f6b94a" stop-opacity="0"/>'
        '</radialGradient>'
        '</defs>'
    ),
    "cream": (
        '<defs>'
        '<linearGradient id="snakeBg" x1="0" y1="0" x2="1" y2="1">'
        '<stop offset="0" stop-color="#fffaf0"/>'
        '<stop offset="0.55" stop-color="#fbf3e4"/>'
        '<stop offset="1" stop-color="#f4e5cc"/>'
        '</linearGradient>'
        '<radialGradient id="snakeGlow" cx="0.78" cy="0.5" r="0.65">'
        '<stop offset="0" stop-color="#e8a24a" stop-opacity="0.12"/>'
        '<stop offset="1" stop-color="#e8a24a" stop-opacity="0"/>'
        '</radialGradient>'
        '</defs>'
    ),
}


def style(src: Path, dst: Path, mode: str) -> None:
    if mode not in PALETTES:
        raise SystemExit(f"unknown palette: {mode}")

    svg = src.read_text()
    for old, new in PALETTES[mode].items():
        svg = svg.replace(old, new)

    # Inject the gradient definitions right after the opening <svg> tag.
    start = svg.index(">", svg.index("<svg")) + 1
    svg = svg[:start] + DEFS[mode] + svg[start:]

    # Point the solid sunset background at the gradient and layer a soft glow.
    bg = f'<rect width="745" height="101" fill="{PALETTES[mode]["#1a1a2e"]}" rx="6"/>'
    bg_shape = "M10 0H735A10 10 0 0 1 745 10V91A10 10 0 0 1 735 101H10A10 10 0 0 1 0 91V10A10 10 0 0 1 10 0Z"
    replacement = (
        f'<path d="{bg_shape}" fill="url(#snakeBg)"/>'
        f'<path d="{bg_shape}" fill="url(#snakeGlow)" pointer-events="none"/>'
    )
    if bg not in svg:
        raise SystemExit("could not find the snake background rect")
    svg = svg.replace(bg, replacement, 1)

    dst.write_text(svg)


def main() -> None:
    if len(sys.argv) != 4:
        raise SystemExit("usage: style_snake.py INPUT OUTPUT {forest|cream}")
    style(Path(sys.argv[1]), Path(sys.argv[2]), sys.argv[3])


if __name__ == "__main__":
    main()
