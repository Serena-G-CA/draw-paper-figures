"""Generate restrained, evidence-preserving graph compositions for visual review."""
import argparse
import hashlib
import json
from pathlib import Path
import shutil
import subprocess
from collections import Counter

from .core import compile_dot, read_spec, validate
from .critic import preview
from .label_feedback import measure, no_new_overlaps
from .layout import graphviz_json
from .publication import options
from .quality import graphviz_geometry
from .typography import check_svg
from ._svg import write_json
from .reference_geometry import geometry, graph_landmarks, rank, compare
from .art_direction import composition_feedback


PRESET_POINTS = {"editorial-normal": (30,44), "editorial-compact": (20,30),
                 "editorial-spacious": (45,65)}


def adaptive_proposals(anchor, tried, step):
    """Deterministic axial neighbors; clamp to the compiler's safe domain."""
    a,b = anchor
    points = [(a-step,b),(a+step,b),(a,b-step),(a,b+step)]
    return list(dict.fromkeys((x,y) for x,y in points
                              if 10 <= x <= 90 and 10 <= y <= 90 and (x,y) not in tried))


def best_spacing(observations):
    """Only quality-eligible, measured candidates may guide the next round."""
    return min(observations, key=lambda p:(observations[p],p)) if observations else None


def spacing_grid():
    """Bounded independent node/rank spacing grid, excluding existing presets."""
    presets = {(30,44), (20,30), (45,65)}
    return [(a,b) for a in (20,30,45) for b in (30,44,65) if (a,b) not in presets]


def fingerprint(graph):
    """Compare graph identities, cluster memberships, labels and edge semantics, not positions."""
    objects = graph.get("objects", [])
    names = {obj["_gvid"]: obj["name"] for obj in objects}
    nodes = sorted((obj["name"], obj.get("label", "")) for obj in objects
                   if "pos" in obj and "width" in obj and "height" in obj)
    clusters = sorted((obj["name"], obj.get("label", ""),
                       tuple(sorted(names[i] for i in obj["nodes"])))
                      for obj in objects if "nodes" in obj)
    edges = Counter((names[e["tail"]], names[e["head"]], e.get("label", ""),
                     e.get("style", ""), e.get("constraint", ""))
                    for e in graph.get("edges", []))
    return nodes, clusters, edges


def concerns(typ, geom):
    return (int(geom.get("status") != "estimated"),
            len(geom.get("possible_outside", [])),
            len(geom.get("possible_overlaps", [])),
            len(geom.get("possible_label_node_overlaps", [])),
            len(typ["errors"]), typ["size_violation_pt"], len(typ["warnings"]),
            int(geom.get("edge_crossings", {}).get("status") != "estimated"),
            len(geom.get("edge_crossings", {}).get("pairs", [])))


def compose(spec, out, approved=(), profile="default", palette="conference", *, reference=None, optimize=False, adaptive_budget=0):
    """Retain all candidates and raster previews; no automatic aesthetic winner."""
    validate(spec)
    if type(adaptive_budget) is not int or not 0 <= adaptive_budget <= 12:
        raise ValueError("adaptive budget must be an integer in [0,12]")
    if optimize and adaptive_budget:
        raise ValueError("choose grid or adaptive search, not both")
    if (optimize or adaptive_budget) and reference is None:
        raise ValueError("optimization requires reference geometry")
    if reference is not None:
        geometry(**reference)
        if not set(reference["landmarks"]) <= {node["id"] for node in spec["nodes"]}:
            raise ValueError("reference landmarks must match scientific node IDs")
    cfg = options(profile, palette)
    approved = tuple(approved)
    if not approved:
        raise ValueError("explicitly approve at least one nonsemantic process border")
    if len(set(approved)) != len(approved):
        raise ValueError("duplicate approved process ID")
    baseline = compile_dot(spec, profile, palette)
    variants = [("baseline", baseline)]
    for spacing in ("normal", "compact", "spacious"):
        variants.append(("editorial-"+spacing,
                         compile_dot(spec, profile, palette, spacing, open_context=approved)))
    if optimize:
        for a,b in spacing_grid():
            variants.append((f"grid-{a}-{b}", compile_dot(spec, profile, palette,
                             open_context=approved, spacing_points=(a,b))))
    dot = shutil.which("dot")
    if not dot:
        raise ValueError("Graphviz dot is required")
    inkscape = shutil.which("inkscape")
    out = Path(out)
    out.mkdir(parents=True, exist_ok=False)
    write_json(out/"spec.json", spec)
    rows, original, base_checks, base_labels = [], None, None, None
    matched = []
    points = dict(PRESET_POINTS)
    tried = set(points.values())
    observations = {}
    trace = []
    pending = []
    remaining, step, anchor = adaptive_budget, 12, None
    index = 0
    while index < len(variants) or remaining:
        if index == len(variants):
            best = best_spacing(observations)
            if best is None:
                break
            if not pending:
                if anchor == best:
                    step //= 2
                anchor = best
                while step >= 2 and not pending:
                    pending = adaptive_proposals(anchor, tried, step)
                    if not pending:
                        step //= 2
                if not pending:
                    break
            a,b = pending.pop(0)
            name = f"adaptive-{a}-{b}"
            points[name] = (a,b)
            tried.add((a,b))
            variants.append((name, compile_dot(spec, profile, palette,
                             open_context=approved, spacing_points=(a,b))))
            trace.append({"id":name,"anchor":list(anchor),"step":step})
            remaining -= 1
        name, source = variants[index]
        index += 1
        folder = out/name
        folder.mkdir()
        src, svg = folder/"figure.dot", folder/"figure.svg"
        src.write_text(source, encoding="utf-8")
        row = {"id": name}
        try:
            for kind in ("svg", "pdf"):
                subprocess.run([dot, "-T"+kind, str(src), "-o", str(folder/("figure."+kind))],
                               check=True, capture_output=True, timeout=30)
            graph = graphviz_json(dot, src)
            identity = fingerprint(graph)
            typ = check_svg(svg, spec["width_pt"], cfg["minimum_pt"], cfg["font"], cfg["maximum_pt"])
            geom = graphviz_geometry(graph)
            checks = concerns(typ, geom)
            labels = measure(svg, spec["width_pt"], inkscape)
            if name == "baseline":
                original, base_checks, base_labels = identity, checks, labels
            same = original is not None and identity == original
            raster = preview(svg, spec["width_pt"], inkscape)
            row.update(status="rendered", graph_identity_matches_baseline=same,
                       typography=typ, geometry=geom, proxy_vector=list(checks),
                       no_proxy_regression=base_checks is not None and all(
                           a <= b for a,b in zip(checks,base_checks)),
                       rendered_labels=labels,
                       no_new_rendered_overlaps=no_new_overlaps(base_labels, labels),
                       preview=raster, svg_sha256=hashlib.sha256(svg.read_bytes()).hexdigest())
            row["eligible_for_review"] = (same and row["no_proxy_regression"]
                                          and row["no_new_rendered_overlaps"]
                                          and raster["status"] == "rendered")
        except (OSError, ValueError, KeyError, TypeError, subprocess.SubprocessError) as exc:
            row.update(status="failed", reason=str(exc), eligible_for_review=False)
        rows.append(row)
        if reference is not None:
            item = {"id": name, "eligible_for_review": row.get("eligible_for_review", False)}
            if row["status"] == "rendered":
                try:
                    item["geometry"] = graph_landmarks(graph, reference["landmarks"])
                    row["composition_feedback"] = composition_feedback(reference, item["geometry"])
                except (ValueError, KeyError, TypeError) as exc:
                    row["reference_geometry_error"] = str(exc)
            matched.append(item)
            if name in points and item["eligible_for_review"] and "geometry" in item:
                observations[points[name]] = compare(reference, item["geometry"])["loss"]
    report = {"insertion_width_pt": spec["width_pt"], "profile": cfg,
              "approved_open_context": list(approved), "candidates": rows,
              "spacing_search": "adaptive" if adaptive_budget else "grid" if optimize else "presets",
              "adaptive_search": {"budget": adaptive_budget, "evaluated": len(trace),
                                  "trace": trace, "best_spacing": best_spacing(observations)} if adaptive_budget else None,
              "manual_review_required": True, "selected": None,
              "scope": "Graph identities, labels, phase membership and edge styles are compared to baseline; source, approximate geometry, and actual rendered label-pair checks are not visual quality or manuscript truth. Review equal-width previews and reject if ports, grouping, readability or claim emphasis suffer."}
    if reference is not None:
        write_json(out/"reference.json", reference)
        report["reference_ranking"] = rank(reference, matched)
    write_json(out/"composition.json", report)
    return report


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("spec", type=Path)
    p.add_argument("--out", type=Path, required=True)
    p.add_argument("--open-context", nargs="+", required=True, metavar="PROCESS_ID")
    p.add_argument("--profile", default="default")
    p.add_argument("--palette", default="conference")
    p.add_argument("--reference", type=Path, help="Matched node geometry in graph-content crop")
    p.add_argument("--optimize", action="store_true", help="Evaluate six additional spacing pairs")
    p.add_argument("--adaptive-budget", type=int, default=0, help="At most 12 additional adaptive renders")
    a = p.parse_args(argv)
    try:
        reference = json.loads(a.reference.read_text(encoding="utf-8")) if a.reference else None
        result = compose(read_spec(a.spec), a.out, a.open_context, a.profile, a.palette, reference=reference, optimize=a.optimize, adaptive_budget=a.adaptive_budget)
        print(json.dumps(result, indent=2))
        return 0 if any(r["eligible_for_review"] for r in result["candidates"][1:]) else 2
    except (OSError, ValueError) as exc:
        p.error(str(exc))


if __name__ == "__main__":
    raise SystemExit(main())
