"""Command-line validation, compilation and publication bundle export."""
import argparse
import json
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
from xml.etree import ElementTree as ET

from . import __version__
from .core import SpecError, compile_dot, read_spec, validate
from .typography import check_svg

def write_json(path, data):
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

def render(spec, destination):
    report = validate(spec)
    destination = Path(destination)
    if destination.exists():
        raise SpecError("output directory already exists; choose a new directory")
    dot = shutil.which("dot")
    if dot is None:
        raise SpecError("Graphviz dot is required for rendering")
    destination.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=destination.parent) as tmp:
        work = Path(tmp) / "bundle"
        work.mkdir()
        (work / "figure.dot").write_text(compile_dot(spec), encoding="utf-8")
        for fmt in ("svg", "pdf"):
            subprocess.run([dot, "-T" + fmt, str(work / "figure.dot"), "-o", str(work / ("figure." + fmt))], check=True, capture_output=True, timeout=30)
        root = ET.parse(work / "figure.svg").getroot()
        match = re.fullmatch(r"(\d+(?:\.\d+)?)pt", root.attrib.get("width", ""))
        if not match or float(match[1]) <= 0:
            raise SpecError("cannot determine SVG width")
        actual = float(match[1])
        scale = spec["width_pt"] / actual
        font_sizes = [float(t.attrib["font-size"]) for t in root.iter() if t.tag.endswith("}text") and re.fullmatch(r"\d+(?:\.\d+)?", t.attrib.get("font-size", ""))]
        minimum = min(font_sizes) * scale if font_sizes else None
        report.update({"rendered_width_pt": actual, "insertion_width_pt": spec["width_pt"],
                       "scale": round(scale, 3),
                       "estimated_minimum_text_pt": round(minimum, 2) if minimum is not None else None,
                       "warnings": ["Estimated effective text size below 8 pt; inspect or split the figure."] if minimum is not None and minimum < 8 else [],
                       "manual_review_required": True})
        report["typography"] = check_svg(work / "figure.svg", spec["width_pt"])
        report["limitations"].append("Check final PDF, actual embedded fonts and collisions manually.")
        write_json(work / "spec.json", spec)
        write_json(work / "audit.json", report)
        (work / "caption.txt").write_text(spec["caption"] + "\n", encoding="utf-8")
        work.rename(destination)
    return report

def main(argv=None):
    parser = argparse.ArgumentParser(prog="paperfig", description=__doc__)
    parser.add_argument("--version", action="version", version=__version__)
    sub = parser.add_subparsers(dest="command", required=True)
    for cmd in ("validate", "compile", "render"):
        p = sub.add_parser(cmd)
        p.add_argument("spec", type=Path)
        if cmd == "render":
            p.add_argument("--out", type=Path, required=True)
    args = parser.parse_args(argv)
    try:
        spec = read_spec(args.spec)
        if args.command == "validate":
            print(json.dumps(validate(spec), indent=2))
        elif args.command == "compile":
            print(compile_dot(spec), end="")
        else:
            print(json.dumps(render(spec, args.out), indent=2))
        return 0
    except (ValueError, OSError, subprocess.SubprocessError, ET.ParseError, UnicodeError) as exc:
        print(f"paperfig: {exc}", file=sys.stderr)
        return 2
