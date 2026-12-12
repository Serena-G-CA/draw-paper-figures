"""Aligned additive scalar-field panels; schematic values are not model outputs."""
import math
from ._svg import document, finish, text, run_cli

def fields(n=9):
    if type(n) is not int or not 3 <= n <= 21 or n % 2 == 0:
        raise ValueError("odd grid size 3–21 required")
    q = n // 3
    result = []
    for y in range(n):
        for x in range(n):
            dx, dy = (x-q)/n, (y-q)/n
            distance = -2*(dx*dx+dy*dy)
            direction = .8*(dx+dy)
            semantics = .35*math.cos(3*math.pi*dx)*math.cos(2*math.pi*dy)
            result.append((distance+direction+semantics, distance, direction, semantics))
    return result, q

def color(value, limit):
    t = min(1., abs(value)/limit)
    end = (172, 54, 61) if value >= 0 else (53, 91, 166)
    return "#" + "".join(f"{round(247+(c-247)*t):02x}" for c in end)

def render(n=9):
    values, q = fields(n)
    limit = max(abs(v) for row in values for v in row)
    parts = document(164, width=480)
    size = 100
    cell = size/n
    for j, name in enumerate(("Combined", "Distance", "Direction", "Semantics")):
        left = 8+121*j
        text(parts, left+50, 12, name, size=10)
        for i, row in enumerate(values):
            x, y = i % n, i // n
            parts.append(f'<rect x="{left+x*cell:.6f}" y="{20+y*cell:.6f}" width="{cell:.6f}" height="{cell:.6f}" fill="{color(row[j],limit)}"/>')
        parts.append(f'<rect x="{left+q*cell:.6f}" y="{20+q*cell:.6f}" width="{cell:.6f}" height="{cell:.6f}" fill="none" stroke="#25282B" stroke-width="1.2"/>')
        if j < 3:
            text(parts, left+110, 73, "=" if j == 0 else "+", size=13)
    for i in range(40):
        parts.append(f'<rect x="{180+3*i}" y="128" width="3" height="6" fill="{color(limit*(2*i/39-1),limit)}"/>')
    text(parts, 175, 134, "−", anchor="end")
    text(parts, 305, 134, "+", anchor="start")
    text(parts, 240, 154, "Illustrative fields · shared zero-centered scale · outlined query", size=9)
    return finish(parts)

if __name__ == "__main__":
    run_cli(render, "Render schematic additive fields", n=9)
