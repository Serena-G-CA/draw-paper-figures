"""Aligned additive scalar-field panels; schematic values are not model outputs."""
import argparse
import json
import math
from pathlib import Path
from ._svg import document, finish, text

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

def registered_fields(distance, direction, semantics, query):
    """Validate equally shaped square matrices of finite additive scores."""
    if not isinstance(distance, list) or not 3 <= len(distance) <= 64:
        raise ValueError("grid size must be 3–64")
    n = len(distance)
    matrices = (distance, direction, semantics)
    for matrix in matrices:
        if not isinstance(matrix, list) or len(matrix) != n:
            raise ValueError("matrix shapes differ")
        for row in matrix:
            if not isinstance(row, list) or len(row) != n:
                raise ValueError("matrix shapes differ")
            for v in row:
                if type(v) not in (int, float) or not math.isfinite(v):
                    raise ValueError("finite numeric scores required")
    if (not isinstance(query, (list, tuple)) or len(query) != 2
            or any(type(v) is not int or not 0 <= v < n for v in query)):
        raise ValueError("query must be [column, row] within grid")
    values = []
    for y in range(n):
        for x in range(n):
            components = tuple(m[y][x] for m in matrices)
            total = sum(components)
            if not math.isfinite(total):
                raise ValueError("nonfinite combined score")
            values.append((total, *components))
    return n, values, tuple(query)


def render(n=9, *, data=None):
    if data is None:
        values, q = fields(n)
        qx = qy = q
    else:
        n, values, (qx, qy) = registered_fields(**data)
    limit = max(abs(v) for row in values for v in row) or 1.0
    parts = document(164, width=480)
    size = 100
    cell = size/n
    for j, name in enumerate(("Combined", "Distance", "Direction", "Semantics")):
        left = 8+121*j
        text(parts, left+50, 12, name, size=10)
        for i, row in enumerate(values):
            x, y = i % n, i // n
            parts.append(f'<rect x="{left+x*cell:.6f}" y="{20+y*cell:.6f}" width="{cell:.6f}" height="{cell:.6f}" fill="{color(row[j],limit)}"/>')
        parts.append(f'<rect x="{left+qx*cell:.6f}" y="{20+qy*cell:.6f}" width="{cell:.6f}" height="{cell:.6f}" fill="none" stroke="#25282B" stroke-width="1.2"/>')
        if j < 3:
            text(parts, left+110, 73, "=" if j == 0 else "+", size=13)
    for i in range(40):
        parts.append(f'<rect x="{180+3*i}" y="128" width="3" height="6" fill="{color(limit*(2*i/39-1),limit)}"/>')
    text(parts, 175, 134, f"{-limit:.3g}", anchor="end")
    text(parts, 305, 134, f"{limit:.3g}", anchor="start")
    text(parts, 240, 154, ("Illustrative fields" if data is None else "Supplied scores (unverified)") + " · shared scale · outlined query", size=9)
    return finish(parts)

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Render registered additive fields")
    parser.add_argument("output", type=Path)
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--n", type=int, default=9)
    group.add_argument("--data", type=Path)
    args = parser.parse_args()
    data = json.loads(args.data.read_text(encoding="utf-8")) if args.data else None
    args.output.write_text(render(args.n, data=data), encoding="utf-8")
