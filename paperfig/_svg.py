"""Shared SVG serialization for the fixed-width scientific schematics."""

import argparse
import json
from pathlib import Path
from xml.sax.saxutils import escape

WIDTH = 480
FONT = "Times New Roman, Liberation Serif, serif"


def arrow_marker(size=6):
    return (f'<defs><marker id="arrow" viewBox="0 0 8 8" refX="7" refY="4" '
            f'markerWidth="{size}" markerHeight="{size}" orient="auto">'
            '<path d="M0 0 L8 4 L0 8Z" fill="#676D70"/></marker></defs>')


def document(height, marker, *, marker_first=False):
    root = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{WIDTH}pt" '
            f'height="{height}pt" viewBox="0 0 {WIDTH} {height}" '
            f'font-family="{FONT}" font-size="9" fill="#25282B">')
    background = f'<rect width="{WIDTH}" height="{height}" fill="white"/>'
    return [root, marker, background] if marker_first else [root, background, marker]


def finish(parts):
    return "\n".join([*parts, "</svg>", ""])

def text(parts, x, y, value, size=9, anchor="middle", weight="normal"):
    extra = f' font-weight="{weight}"' if weight else ''
    parts.append(f'<text x="{x}" y="{y}" font-size="{size}" text-anchor="{anchor}"{extra}>{escape(value)}</text>')


def rect(parts, x, y, w, h, fill="#F7F7F5", stroke="#676D70", attrs="", *, radius=1.5):
    parts.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{radius}" fill="{fill}" stroke="{stroke}" stroke-width="0.7" {attrs}/>')


def path(parts, d, arrow=True, dash=False, *, width=0.8, marker="arrow", color="#676D70"):
    extra = (f' marker-end="url(#{marker})"' if arrow else '') + (' stroke-dasharray="3 2"' if dash else '')
    parts.append(f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{width}"{extra}/>')


def write_json(path, data):
    Path(path).write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def run_cli(render, description, *, spec=False, tokens=False):
    """Keep independent schematic command-line contracts in one place."""
    parser = argparse.ArgumentParser(description=description)
    if spec:
        parser.add_argument("spec", type=Path)
    parser.add_argument("output", type=Path)
    if tokens:
        parser.add_argument("--tokens", type=int, default=5)
    args = parser.parse_args()
    kwargs = json.loads(args.spec.read_text(encoding="utf-8")) if spec else ({"n": args.tokens} if tokens else {})
    args.output.write_text(render(**kwargs), encoding="utf-8")
