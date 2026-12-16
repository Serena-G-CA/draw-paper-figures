"""Static quality checks for the installable Agent Skill document."""
import re
from pathlib import Path
from urllib.parse import unquote, urlsplit


REQUIRED_HEADINGS = (
    "scope-and-routing",
    "evidence-contract",
    "claim-first-composition",
    "rendering-and-publication-proof",
    "visual-critic-and-privacy",
    "delivery",
    "evaluation-integrity",
)
REQUIRED_PHRASES = (
    "scientific claim",
    "evidence",
    "insertion width",
    "times new roman",
    "xelatex",
    "forbidden",
    "explicit consent",
    "held-out",
    "manual review",
    "never invent",
    "paperfigmath",
    "latex math mode",
    "no font fallback",
)
LINK = re.compile(r"(?<!!)\[[^\]]+\]\(([^)]+)\)")
HEADING = re.compile(r"^#{1,6}\s+(.+?)\s*#*\s*$", re.MULTILINE)


def _slug(value):
    value = value.strip().lower()
    value = re.sub(r"[^\w\- ]", "", value)
    return re.sub(r"\s+", "-", value)


def _front_matter(lines):
    if not lines or lines[0].strip() != "---":
        return {}, ["missing YAML front matter"]
    try:
        end = next(i for i in range(1, len(lines)) if lines[i].strip() == "---")
    except StopIteration:
        return {}, ["unterminated YAML front matter"]
    fields, errors = {}, []
    for number, line in enumerate(lines[1:end], 2):
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        match = re.fullmatch(r"([a-z][a-z0-9_-]*):\s*(.*?)\s*", line)
        if not match:
            errors.append("invalid front-matter line %d" % number)
            continue
        key, value = match.groups()
        if key in fields:
            errors.append("duplicate front-matter key: " + key)
        fields[key] = value.strip().strip('"').strip("'")
    return fields, errors


def check_skill_contract(path, root=None):
    """Return deterministic errors for metadata, workflow coverage and local links."""
    path = Path(path).resolve()
    root = Path(root).resolve() if root is not None else path.parent
    text = path.read_text(encoding="utf-8")
    lines = text.splitlines()
    fields, errors = _front_matter(lines)
    if fields.get("name") != "draw-paper-figures":
        errors.append("front-matter name must be draw-paper-figures")
    description = fields.get("description", "")
    if not description or len(description) > 1024:
        errors.append("front-matter description must contain 1..1024 characters")

    headings = {_slug(value) for value in HEADING.findall(text)}
    for required in REQUIRED_HEADINGS:
        if not any(required in heading for heading in headings):
            errors.append("missing required section: " + required)

    lowered = text.casefold()
    for phrase in REQUIRED_PHRASES:
        if phrase not in lowered:
            errors.append("missing required instruction: " + phrase)

    checked_links = 0
    for match in LINK.finditer(text):
        destination = match.group(1).strip().split()[0].strip("<>")
        parsed = urlsplit(destination)
        if parsed.scheme or parsed.netloc or destination.startswith("mailto:"):
            continue
        target_text = unquote(parsed.path)
        target = (root / target_text).resolve() if target_text else path
        try:
            target.relative_to(root)
        except ValueError:
            errors.append("local link escapes repository: " + destination)
            continue
        checked_links += 1
        if not target.is_file():
            errors.append("broken local link: " + destination)
            continue
        if parsed.fragment and target.suffix.lower() in {".md", ".markdown"}:
            target_text_content = target.read_text(encoding="utf-8")
            target_anchors = {_slug(value) for value in HEADING.findall(target_text_content)}
            if unquote(parsed.fragment).lower() not in target_anchors:
                errors.append("broken local heading anchor: " + destination)

    body = text.split("---", 2)[-1]
    paragraphs = []
    for block in re.split(r"\n\s*\n", body):
        value = " ".join(block.split())
        if not value or value.startswith("#") or value.startswith("|") or value.startswith("~~~"):
            continue
        if value.startswith(("-", "*", "1.", "2.", "3.")):
            continue
        paragraphs.append(value.casefold())
    seen = set()
    duplicates = set()
    for paragraph in paragraphs:
        if len(paragraph) >= 100:
            if paragraph in seen:
                duplicates.add(paragraph[:72])
            seen.add(paragraph)
    for excerpt in sorted(duplicates):
        errors.append("duplicate prose paragraph: " + excerpt)

    return {
        "status": "pass" if not errors else "fail",
        "errors": errors,
        "checked_links": checked_links,
        "checked_prose_paragraphs": len(paragraphs),
        "skill_path": str(path.relative_to(root)) if path.is_relative_to(root) else path.name,
    }
