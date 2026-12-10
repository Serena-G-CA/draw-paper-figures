"""Audit a two-lane verified key/value memory schematic in editable SVG.

The contract checks declared roles and typed edges, not actual embedding,
retrieval, verification, or rendered geometry.
"""
import argparse
import json
from pathlib import Path
from xml.etree import ElementTree as ET

ROLES = frozenset({
    "program", "description", "key_encoder", "store", "task", "plan",
    "feedback", "context", "query_encoder", "results",
})
LINKS = frozenset({
    ("program", "description", "describe"),
    ("description", "key_encoder", "encode"),
    ("key_encoder", "store", "key"),
    ("program", "store", "verified_value"),
    ("task", "plan", "suggest"),
    ("plan", "context", "plan"),
    ("feedback", "context", "observation"),
    ("context", "query_encoder", "encode"),
    ("query_encoder", "store", "query"),
    ("store", "results", "retrieve_values"),
})


def audit(svg):
    root = ET.fromstring(svg)
    nodes, edges = {}, set()
    for element in root.iter():
        attrs = element.attrib
        if "data-memory-role" in attrs:
            ident, role = attrs.get("id"), attrs["data-memory-role"]
            if not ident or ident in nodes or role not in ROLES or role in nodes.values():
                raise ValueError("invalid or duplicate memory node/role")
            nodes[ident] = role
        keys = ("data-source", "data-target", "data-payload")
        if any(k in attrs for k in keys):
            if not all(attrs.get(k) for k in keys):
                raise ValueError("incomplete memory edge")
            edge = tuple(attrs[k] for k in keys)
            if edge in edges:
                raise ValueError("duplicate memory edge")
            edges.add(edge)
    if set(nodes.values()) != ROLES:
        raise ValueError("missing memory roles")
    if any(a not in nodes or b not in nodes for a, b, _ in edges):
        raise ValueError("unknown memory endpoint")
    actual = {(nodes[a], nodes[b], payload) for a, b, payload in edges}
    if actual != LINKS:
        raise ValueError(f"memory payload mismatch: missing={sorted(LINKS-actual)}, extra={sorted(actual-LINKS)}")
    return {
        "status": "pass", "roles": len(nodes), "edges": len(edges),
        "scope": "declared two-lane key/value topology only; verify geometry and source semantics separately",
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("svg", type=Path)
    args = parser.parse_args()
    print(json.dumps(audit(args.svg.read_text(encoding="utf-8")), indent=2))


if __name__ == "__main__":
    main()
