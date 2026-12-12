"""Compile trusted standalone figure TeX and audit its actual PDF fonts."""
import argparse
import json
from pathlib import Path
import re
import shutil
import subprocess

from .quality import pdf_fonts


def font_issues(inventory, allowed_math_fonts=()):
    if inventory.get("status") != "inspected" or not inventory.get("all_embedded"):
        return ["PDF font inventory unavailable, empty or not fully embedded"]
    names = [re.sub(r"^[A-Z]{6}\+", "", row["name"]) for row in inventory["fonts"]]
    is_times = lambda name: re.sub(r"[^a-z]", "", name.lower()).startswith("timesnewroman")
    issues = [] if any(map(is_times, names)) else ["Times New Roman not embedded"]
    allowed = set(allowed_math_fonts)
    issues.extend("Unexpected font: " + name for name in names
                  if not is_times(name) and name not in allowed)
    return issues


def compile_figure(source, output, *, trusted=False, allowed_math_fonts=()):
    """Only run author-reviewed standalone TeX; no shell escape is not a sandbox."""
    if not trusted:
        raise ValueError("Explicit --trusted is required; never compile untrusted TeX")
    source, output = Path(source), Path(output)
    if source.suffix.lower() != ".tex" or not source.is_file():
        raise ValueError("Expected a standalone .tex file")
    output.mkdir(parents=True, exist_ok=False)
    shutil.copyfile(source, output / "figure.tex")
    report = {"status": "blocked", "issues": [], "manual_review_required": True,
              "allowed_math_fonts": list(allowed_math_fonts),
              "scope": "Standalone compile and PDF font inventory; inspect glyph roles, layout and final manuscript manually."}
    engine = shutil.which("xelatex")
    if engine is None:
        report["issues"].append("XeLaTeX unavailable")
    else:
        try:
            for _ in range(2):
                run = subprocess.run([engine, "-no-shell-escape", "-halt-on-error",
                                      "-file-line-error", "-interaction=nonstopmode", "figure.tex"],
                                     cwd=output, capture_output=True, text=True,
                                     errors="replace", timeout=60)
                (output / "compile.txt").write_text(run.stdout + run.stderr, encoding="utf-8")
                if run.returncode:
                    raise ValueError("XeLaTeX failed; inspect compile.txt and figure.log")
            log = (output / "figure.log").read_text(encoding="utf-8", errors="replace")
            if re.search(r"Missing character:|LaTeX Font Warning:|Package fontspec Warning:|Overfull \\[hv]box", log):
                report["issues"].append("Missing glyph, font warning or overfull box in TeX log")
            report["pdf_fonts"] = pdf_fonts(output / "figure.pdf")
            report["issues"].extend(font_issues(report["pdf_fonts"], allowed_math_fonts))
            report["status"] = "issues" if report["issues"] else "checks_clear"
        except (ValueError, OSError, subprocess.SubprocessError) as exc:
            report["issues"].append(str(exc))
    (output / "audit.json").write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    return report


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("--out", required=True, type=Path)
    parser.add_argument("--trusted", action="store_true")
    parser.add_argument("--allow-math-font", action="append", default=[],
                        help="Explicit PostScript name of a needed non-Latin math-symbol font")
    args = parser.parse_args(argv)
    try:
        report = compile_figure(args.source, args.out, trusted=args.trusted,
                                allowed_math_fonts=args.allow_math_font)
    except (ValueError, OSError) as exc:
        parser.exit(2, f"paperfig: {exc}\n")
    print(json.dumps(report, indent=2))
    return 0 if report["status"] == "checks_clear" else 2


if __name__ == "__main__":
    raise SystemExit(main())
