"""Render shipped templates to temporary PDFs and verify page size and text labels."""
import re
import shutil
import subprocess
import tempfile
from pathlib import Path
from xml.etree import ElementTree

ASSETS = Path(__file__).resolve().parents[1] / "assets"
LABELS = {
    "horizon": ("Observed", "Planned", "Executed", "Replan at t+2"),
    "comparison": ("Observation", "Nominal policy", "Pass through", "Project action"),
    "message-age": ("Sample + send", "Receive", "Use", "Age at use", "Action at 5"),
    "audit": ("Development data", "Independent audit data", "Risk test", "Withhold candidate"),
}


def run(*args):
    return subprocess.run(args, check=True, capture_output=True, text=True).stdout


def check(name, labels, folder):
    source = ASSETS / f"{name}.svg"
    root = ElementTree.parse(source).getroot()
    width, height = (float(root.attrib[key].removesuffix("pt")) for key in ("width", "height"))
    pdf = folder / f"{name}.pdf"
    if name == "audit":
        run("dot", "-Tpdf", ASSETS / "audit.dot", "-o", pdf)
    else:
        run("inkscape", source, f"--export-filename={pdf}")
        size = re.search(r"Page size:\s+([\d.]+) x ([\d.]+) pts", run("pdfinfo", pdf))
        if not size or any(abs(float(actual) - expected) > .1
                           for actual, expected in zip(size.groups(), (width, height))):
            raise ValueError(f"{name}: exported dimensions differ from SVG")
    extracted = " ".join(run("pdftotext", "-layout", pdf, "-").split())
    for label in labels:
        if label not in extracted:
            raise ValueError(f"{name}: missing PDF label {label!r}")
    print(f"PASS {name}")


if __name__ == "__main__":
    for command in ("dot", "inkscape", "pdfinfo", "pdftotext"):
        if not shutil.which(command):
            raise SystemExit(f"Missing required executable: {command}")
    with tempfile.TemporaryDirectory() as temporary:
        for template, required in LABELS.items():
            check(template, required, Path(temporary))
