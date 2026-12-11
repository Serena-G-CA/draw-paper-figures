"""Advisory SVG source screening; no rendered or aesthetic judgment."""
import argparse
from collections import Counter
import json
import math
from xml.etree import ElementTree as ET

from .typography import SVG

SHAPES = {"rect", "circle", "ellipse", "line", "polyline", "polygon", "path"}
SKIP = {"defs", "metadata", "title", "desc", "clipPath", "mask", "marker", "pattern", "symbol"}
INDIRECT = {"style", "use", "image", "foreignObject", "switch"}


def screen(path):
    root = ET.parse(path).getroot()
    if root.tag != SVG + "svg":
        raise ValueError("expected an SVG root")
    marks, sizes, fills = Counter(), Counter(), Counter()
    limitations = set()

    def visit(el):
        tag = el.tag.split("}")[-1]
        if tag in SKIP:
            if tag not in {"metadata", "title", "desc"}:
                limitations.add("definitions and indirect content are not expanded")
            return
        if tag in INDIRECT or any(k in el.attrib for k in (
                "style", "class", "transform", "display", "visibility",
                "opacity", "clip-path", "mask", "filter", "fill-opacity")):
            limitations.add("complex styling, visibility or geometry is not resolved")
        if tag in INDIRECT:
            return
        if el.get("display") == "none" or el.get("visibility") == "hidden":
            return
        if tag in SHAPES:
            marks[tag] += 1
            fill = el.get("fill", "").strip().lower()
            if fill.startswith("#") and len(fill) in (4, 7):
                if len(fill) == 4:
                    fill = "#" + "".join(c * 2 for c in fill[1:])
                fills[fill] += 1
            if tag == "rect":
                try:
                    size = tuple(float(el.get(k, "")) for k in ("width", "height"))
                    if all(math.isfinite(x) and x > 0 for x in size):
                        sizes[size] += 1
                    else:
                        limitations.add("some rectangle dimensions are not positive finite numbers")
                except ValueError:
                    limitations.add("some rectangle dimensions are not plain numbers")
        elif tag == "text":
            marks[tag] += 1
        for child in el:
            visit(child)

    visit(root)
    count = sum(marks[k] for k in SHAPES)
    rects = marks["rect"]
    repeated = max(sizes.values(), default=0)
    prompts = []
    if count >= 6 and rects / count >= .6:
        prompts.append("box_dominance: review whether rectangles encode genuine boundaries or operators")
    if repeated >= 4:
        prompts.append("repeated_rectangles: retain scientifically required regularity; compare a relation-first sketch")
    if len(fills) >= 6:
        prompts.append("many_explicit_fills: review semantic identity, quantitative scales and focal hierarchy")
    return {"primitive_counts": dict(sorted(marks.items())),
            "largest_equal_rectangle_group": repeated,
            "explicit_shape_fills": dict(sorted(fills.items())),
            "review_prompts": prompts,
            "limitations": sorted(limitations),
            "manual_review_required": True,
            "scope": "Source counts only; no actual visibility, rendered geometry, scientific fidelity or aesthetic score."}


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("svg")
    args = parser.parse_args(argv)
    try:
        print(json.dumps(screen(args.svg), indent=2))
        return 0
    except (OSError, ValueError, ET.ParseError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    raise SystemExit(main())
