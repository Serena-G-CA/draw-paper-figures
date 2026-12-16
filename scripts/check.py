"""Repository checks: templates, task inventory, palette contrast and SVG typography."""
import argparse
import json
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path
from xml.etree import ElementTree

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from paperfig.publication import PALETTE_REGISTRY, contrast
from paperfig.typography import check_svg
from paperfig.skill_contract import check_skill_contract

ASSETS = ROOT / "assets"

LABELS = {
    "horizon": ("Observed", "Planned", "Executed", "Replan at t+2"),
    "comparison": ("Observation", "Nominal policy", "Pass through", "Project action"),
    "message-age": ("Sample + send", "Receive", "Use", "Age at use", "Action at 5"),
    "train-inference": ("Training data", "Fit parameters", "New input", "Frozen model"),
    "dual-encoder": ("Image encoder", "Text encoder", "Similarity matrix"),
    "residual": ("Input", "Transform", "Identity", "Output"),
    "zoom": ("Overview", "Module detail", "Operation"),
    "overview": ("Evidence", "Semantic graph", "Layout", "Print proof", "Editable source"),
    "audit": ("Development data", "Independent audit data", "Risk test", "Withhold candidate"),
}


def run(*args):
    return subprocess.run(args, check=True, capture_output=True, text=True).stdout


def graph_signature(source):
    root = ElementTree.parse(source).getroot()
    namespace = {"s": "http://www.w3.org/2000/svg"}
    entries = []
    for group in root.findall(".//s:g", namespace):
        kind = group.get("class")
        if kind in ("node", "edge"):
            title = group.find("s:title", namespace)
            labels = tuple(" ".join("".join(t.itertext()).split())
                           for t in group.findall(".//s:text", namespace))
            entries.append((kind, title.text if title is not None else "", labels))
    if not entries:
        raise ValueError("No Graphviz nodes or edges found")
    return sorted(entries)


def check(name, labels, folder):
    source = ASSETS / f"{name}.svg"
    root = ElementTree.parse(source).getroot()
    width, height = (float(root.attrib[key].removesuffix("pt")) for key in ("width", "height"))
    pdf = folder / f"{name}.pdf"
    if name == "audit":
        run("dot", "-Tpdf", ASSETS / "audit.dot", "-o", pdf)
        rebuilt = folder / "audit.svg"
        run("dot", "-Tsvg", ASSETS / "audit.dot", "-o", rebuilt)
        if graph_signature(source) != graph_signature(rebuilt):
            raise ValueError("audit: committed SVG graph differs from DOT source")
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

def check_templates():
    for command in ("dot", "inkscape", "pdfinfo", "pdftotext"):
        if not shutil.which(command):
            raise SystemExit(f"Missing required executable: {command}")
    with tempfile.TemporaryDirectory() as temporary:
        for template, required in LABELS.items():
            check(template, required, Path(temporary))


def check_benchmark():
    tasks = json.loads((ROOT / "benchmark/tasks.json").read_text(encoding="utf-8"))
    assert isinstance(tasks, list) and tasks, "empty task inventory"
    ids = set()
    for task in tasks:
        assert set(task) == {"id", "title", "prompt", "required", "forbidden"}, task
        for key in ("id", "title", "prompt"):
            assert isinstance(task[key], str) and task[key].strip(), (task, key)
        assert task["id"] not in ids, task["id"]
        ids.add(task["id"])
        for key in ("required", "forbidden"):
            values = task[key]
            assert isinstance(values, list) and values
            assert all(isinstance(v, str) and v.strip() for v in values)
            assert len(values) == len(set(values))
    print(f"PASS {len(tasks)} evaluation tasks (schema only)")

    corpus = json.loads((ROOT / "benchmark/real_papers/corpus.json").read_text(encoding="utf-8"))
    assert isinstance(corpus, list) and corpus, "empty real-paper development corpus"
    required = {"id", "paper", "url", "figure", "focus", "split", "status", "round"}
    corpus_ids = set()
    allowed_status = {"pilot_compared", "partial_pilot_compared", "sequential_pilot_compared", "text_first_pass_compared", "pending"}
    for item in corpus:
        assert isinstance(item, dict) and required <= set(item), item
        assert all(isinstance(item[k], str) and item[k].strip()
                   for k in ("id", "paper", "url", "figure", "focus", "round")), item
        assert item["id"] not in corpus_ids, item["id"]
        corpus_ids.add(item["id"])
        assert item["split"] == "development", (item["id"], item["split"])
        assert item["status"] in allowed_status, (item["id"], item["status"])
    pending = sum(item["status"] == "pending" for item in corpus)
    print(f"PASS {len(corpus)} real-paper figure records / "
          f"{len({item['paper'] for item in corpus})} paper-title labels / "
          f"{pending} pending; development split only")


def check_palettes():
    data = PALETTE_REGISTRY
    families = data["families"]
    for name, c in families.items():
        t = contrast(c["text"], c["fill"])
        s = contrast(c["stroke"], c["fill"])
        w = contrast(c["stroke"], data["background"])
        if t < 4.5 or min(s,w) < 3:
            raise ValueError(f"{name}: contrast failed: {t:.2f}, {s:.2f}, {w:.2f}")
        print(f"PASS {name}: text/fill {t:.2f}, stroke/fill {s:.2f}, stroke/background {w:.2f}")
    for profile, roles in data["profiles"].items():
        if not roles or any(c not in families for c in roles.values()):
            raise ValueError(f"{profile}: undefined family")
    for name, roles in data["compiler_palettes"].items():
        if any(family not in families for family in roles.values()):
            raise ValueError(f"{name}: undefined compiler family")
    print(f"PASS {len(data['profiles'])} design profiles / {len(data['compiler_palettes'])} compiler palettes")

def check_skill():
    report = check_skill_contract(ROOT / "SKILL.md", ROOT)
    if report["errors"]:
        raise ValueError("Skill contract failed: " + "; ".join(report["errors"]))
    print("PASS SKILL.md: %d local links / %d prose paragraphs" %
          (report["checked_links"], report["checked_prose_paragraphs"]))


def check_typography(paths=(), width_pt=None, min_pt=8):
    for path in paths or sorted(ASSETS.glob("*.svg")):
        report = check_svg(path, width_pt, min_pt)
        print(json.dumps({"file": str(path), **report}, ensure_ascii=False))
        if report["errors"] or report["warnings"]:
            raise ValueError(f"Typography check failed: {path}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("check", nargs="?", default="all",
                        choices=("all", "templates", "benchmark", "palettes", "typography", "skill"))
    parser.add_argument("svg", nargs="*", type=Path)
    parser.add_argument("--width-pt", type=float)
    parser.add_argument("--min-pt", type=float, default=8)
    args = parser.parse_args()
    if args.svg and args.check != "typography":
        parser.error("SVG paths require the typography check")
    checks = {
        "templates": check_templates,
        "benchmark": check_benchmark,
        "palettes": check_palettes,
        "typography": lambda: check_typography(args.svg, args.width_pt, args.min_pt),
        "skill": check_skill,
    }
    for name in checks if args.check == "all" else (args.check,):
        checks[name]()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
