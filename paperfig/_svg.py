"""Shared SVG serialization for the fixed-width scientific schematics."""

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
