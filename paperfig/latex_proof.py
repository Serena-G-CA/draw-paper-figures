"""Compile trusted standalone figure TeX and audit its actual PDF fonts.

The source contract requires every visible TikZ node label to be explicitly
wrapped as prose (\PaperFigText{...}) or LaTeX math/number
(\PaperFigMath{...}). This is a static guardrail, not a full TeX parser.
"""
import argparse
import json
from pathlib import Path
import re
import shutil
import subprocess

from .quality import pdf_fonts


TIMES_POSTSCRIPT_NAMES = {
    "timesnewroman",
    "timesnewromanps",
    "timesnewromanpsmt",
    "timesnewromanpsboldmt",
    "timesnewromanpsitalicmt",
    "timesnewromanpsbolditalicmt",
}
MATH_UNICODE = re.compile(
    r"[\u0370-\u03ff\u1f00-\u1fff\u2070-\u209f\u2100-\u214f"
    r"\u2190-\u22ff\u27c0-\u27ef\u2a00-\u2aff]"
    r"|[₀₁₂₃₄₅₆₇₈₉⁰¹²³⁴⁵⁶⁷⁸⁹]"
)
TEXT_MATH_MARKERS = re.compile(
    r"[0-9_^=<>%±×÷∑∏√∞∂∇∫∈∉≤≥≈≠→←↔∝]"
    r"|\\(?:alpha|beta|gamma|delta|epsilon|theta|lambda|mu|nu|"
    r"pi|rho|sigma|tau|phi|omega|Gamma|Delta|Theta|Lambda|Sigma|Omega|"
    r"sum|prod|int|arg|min|max|log|sin|cos|tan|sqrt|frac|mathbb|mathcal|"
    r"mathrm|mathbf|mathsf|mathtt|boldsymbol|bm|overline|underline|widehat|"
    r"widetilde|bar|hat|vec|dot|ddot|prime|lim|sup|inf|det|Pr|Var|Cov|"
    r"diag|rank|trace|sgn|Re|Im|forall|exists|in|notin|subseteq|cup|cap|"
    r"ell|varepsilon|vartheta|varphi|kappa|xi|zeta|eta|chi|psi|upsilon|"
    r"partial|nabla|infty|leq|geq|neq|approx|cdot|times|to|rightarrow|"
    r"leftarrow|leftrightarrow|ldots)\b"
)


def _normalise_font_name(name):
    return re.sub(r"[^a-z]", "", name.lower())


def font_issues(inventory, allowed_math_fonts=()):
    """Require exact Times New Roman PostScript names and embedded fonts."""
    if inventory.get("status") != "inspected" or not inventory.get("all_embedded"):
        return ["PDF font inventory unavailable, empty or not fully embedded"]
    names = [
        re.sub(r"^[A-Z]{6}\+", "", row["name"])
        for row in inventory.get("fonts", [])
    ]
    normalised = [_normalise_font_name(name) for name in names]
    is_times = lambda name: _normalise_font_name(name) in TIMES_POSTSCRIPT_NAMES
    issues = [] if any(map(is_times, names)) else ["Times New Roman not embedded"]
    allowed = set(allowed_math_fonts)
    issues.extend(
        "Unexpected font: " + name
        for name, key in zip(names, normalised)
        if key not in TIMES_POSTSCRIPT_NAMES and name not in allowed
    )
    return issues


def _strip_tex_comments(source):
    """Remove unescaped TeX comments while preserving line boundaries."""
    result = []
    for line in source.splitlines():
        out = []
        slashes = 0
        for char in line:
            if char == "%" and slashes % 2 == 0:
                break
            out.append(char)
            slashes = slashes + 1 if char == "\\" else 0
        result.append("".join(out))
    return "\n".join(result)


def _read_group(source, start):
    """Read a balanced TeX brace group; return (content, next_position)."""
    if start >= len(source) or source[start] != "{":
        return None, start
    depth, pos = 1, start + 1
    while pos < len(source):
        char = source[pos]
        if char == "\\":
            pos += 2
            continue
        if char == "{":
            depth += 1
        elif char == "}":
            depth -= 1
            if depth == 0:
                return source[start + 1:pos], pos + 1
        pos += 1
    return None, start


def _node_groups(source):
    """Extract simple \\node {...}; bodies without interpreting TeX execution."""
    groups, issues = [], []
    for match in re.finditer(r"\\node\b", source):
        pos = match.end()
        while pos < len(source) and source[pos].isspace():
            pos += 1
        if pos < len(source) and source[pos] == "[":
            depth, pos = 1, pos + 1
            while pos < len(source) and depth:
                if source[pos] == "\\":
                    pos += 2
                    continue
                if source[pos] == "[":
                    depth += 1
                elif source[pos] == "]":
                    depth -= 1
                pos += 1
            if depth:
                issues.append("unclosed TikZ node option list")
                continue
        opening = source.find("{", pos)
        semicolon = source.find(";", pos)
        if opening < 0 or (semicolon >= 0 and semicolon < opening):
            issues.append("could not identify a braced TikZ node label")
            continue
        body, end = _read_group(source, opening)
        if body is None:
            issues.append("unclosed TikZ node label")
            continue
        groups.append(body)
    return groups, issues


def _validate_node_body(body, node_index):
    issues, pos = [], 0
    while pos < len(body):
        if body[pos].isspace():
            pos += 1
            continue
        if body.startswith(r"\\", pos):
            pos += 2
            continue
        macro = None
        for candidate in (r"\PaperFigText", r"\PaperFigMath"):
            if body.startswith(candidate, pos):
                macro = candidate
                break
        if macro is None:
            excerpt = body[pos:pos + 32].replace("\n", " ")
            issues.append(
                f"node {node_index}: unwrapped visible label content near {excerpt!r}"
            )
            break
        opening = pos + len(macro)
        while opening < len(body) and body[opening].isspace():
            opening += 1
        content, next_pos = _read_group(body, opening)
        if content is None:
            issues.append(f"node {node_index}: {macro} must have one balanced argument")
            break
        if not content.strip():
            issues.append(f"node {node_index}: empty {macro} label")
        if macro == r"\PaperFigText" and TEXT_MATH_MARKERS.search(content):
            issues.append(
                f"node {node_index}: digits or mathematical notation must use "
                r"\PaperFigMath{...}, not \PaperFigText{...}"
            )
        pos = next_pos
    return issues


def validate_tex_source(source):
    """Validate font declarations and explicit LaTeX wrappers for every \\node label."""
    clean = _strip_tex_comments(source)
    issues = []
    if not re.search(r"\\setmainfont\s*\{\s*Times\s+New\s+Roman\s*\}", clean):
        issues.append(r"source must declare \setmainfont{Times New Roman}")
    if not re.search(
        r"\\setmathsfont\s*\(\s*Digits\s*,\s*Latin\s*\)\s*\{\s*Times\s+New\s+Roman\s*\}",
        clean,
    ):
        issues.append(
            r"source must map math digits and Latin letters with "
            r"\setmathsfont(Digits,Latin){Times New Roman}"
        )
    if not re.search(
        r"\\newcommand\s*\{\s*\\PaperFigText\s*\}\s*\[1\]\s*\{\s*#1\s*\}",
        clean,
    ):
        issues.append(r"define \PaperFigText[1] as a prose-only label wrapper")
    if not re.search(
        r"\\newcommand\s*\{\s*\\PaperFigMath\s*\}\s*\[1\]\s*"
        r"\{\s*\\ensuremath\s*\{\s*#1\s*\}\s*\}",
        clean,
    ):
        issues.append(r"define \PaperFigMath[1] using \ensuremath{#1}")
    if MATH_UNICODE.search(clean):
        issues.append(
            "Unicode mathematical alphabets/symbols are forbidden; author them as LaTeX"
        )
    if re.search(r"(?<!\\)\bnode\s*(?:\[[^\]]*\]\s*)?\{", clean):
        issues.append(
            "inline TikZ node labels are unsupported; use explicit \\node labels "
            "with PaperFigText/PaperFigMath wrappers"
        )
    nodes, node_issues = _node_groups(clean)
    issues.extend(node_issues)
    if not nodes:
        issues.append(r"no \node labels found; use explicit TikZ nodes for visible labels")
    for index, body in enumerate(nodes, 1):
        issues.extend(_validate_node_body(body, index))
    return sorted(set(issues))


def compile_figure(source, output, *, trusted=False, allowed_math_fonts=()):
    """Only run author-reviewed standalone TeX; no shell escape is not a sandbox."""
    if not trusted:
        raise ValueError("Explicit --trusted is required; never compile untrusted TeX")
    source, output = Path(source), Path(output)
    if source.suffix.lower() != ".tex" or not source.is_file():
        raise ValueError("Expected a standalone .tex file")
    output.mkdir(parents=True, exist_ok=False)
    shutil.copyfile(source, output / "figure.tex")
    report = {
        "status": "blocked",
        "issues": validate_tex_source(source.read_text(encoding="utf-8")),
        "manual_review_required": True,
        "allowed_math_fonts": list(allowed_math_fonts),
        "scope": (
            "Static TikZ-node label wrapper check, standalone compile and PDF font "
            "inventory; inspect glyph roles, layout and final manuscript manually."
        ),
    }
    engine = None if report["issues"] else shutil.which("xelatex")
    if report["issues"]:
        report["issues"].append("LaTeX source contract failed; compilation was not attempted")
    elif engine is None:
        report["issues"].append("XeLaTeX unavailable")
    else:
        try:
            for _ in range(2):
                run = subprocess.run(
                    [engine, "-no-shell-escape", "-halt-on-error", "-file-line-error",
                     "-interaction=nonstopmode", "figure.tex"],
                    cwd=output, capture_output=True, text=True,
                    errors="replace", timeout=60,
                )
                (output / "compile.txt").write_text(
                    run.stdout + run.stderr, encoding="utf-8"
                )
                if run.returncode:
                    raise ValueError("XeLaTeX failed; inspect compile.txt and figure.log")
            log = (output / "figure.log").read_text(encoding="utf-8", errors="replace")
            if re.search(
                r"Missing character:|LaTeX Font Warning:|Package fontspec Warning:|"
                r"Overfull \\[hv]box",
                log,
            ):
                report["issues"].append(
                    "Missing glyph, font warning or overfull box in TeX log"
                )
            report["pdf_fonts"] = pdf_fonts(output / "figure.pdf")
            report["issues"].extend(
                font_issues(report["pdf_fonts"], allowed_math_fonts)
            )
            report["status"] = "issues" if report["issues"] else "checks_clear"
        except (ValueError, OSError, subprocess.SubprocessError) as exc:
            report["issues"].append(str(exc))
    (output / "audit.json").write_text(
        json.dumps(report, indent=2) + "\n", encoding="utf-8"
    )
    return report


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("--out", required=True, type=Path)
    parser.add_argument("--trusted", action="store_true")
    parser.add_argument(
        "--allow-math-font", action="append", default=[],
        help="Explicit PostScript name of a needed non-Latin math-symbol font",
    )
    args = parser.parse_args(argv)
    try:
        report = compile_figure(
            args.source, args.out, trusted=args.trusted,
            allowed_math_fonts=args.allow_math_font,
        )
    except (ValueError, OSError) as exc:
        parser.exit(2, f"paperfig: {exc}\n")
    print(json.dumps(report, indent=2))
    return 0 if report["status"] == "checks_clear" else 2


if __name__ == "__main__":
    raise SystemExit(main())
