# Figure specification v1

The compiler turns an explicit, author- or agent-written JSON specification into Graphviz DOT and vector SVG/PDF. It does not extract facts from a manuscript on its own.

## Contract

See the [versioned JSON Schema](../schema/figure-v1.schema.json) for editor/agent integration. The Python validator adds graph-level rules beyond the structural schema.

| Field | Meaning |
|---|---|
| version | Integer 1 |
| title, caption | Nonempty title and self-contained caption |
| width_pt | Intended insertion width (72–1200 pt) |
| direction | LR or TB |
| phases | Ordered, unique ASCII identifiers |
| nodes | id, label, role, phase, evidence |
| edges | source, target, label, kind, evidence |
| forbidden_paths | source, target, reason |
| notes | Optional array of strings |

Node roles: input, process, contribution, decision, output, store.
Edge kinds: data (solid), control (dashed), parameter (dotted), feedback (dashed, unconstrained by Graphviz rank assignment).
All evidence fields are required, but the compiler cannot verify their factual accuracy.
Identifiers must start with an ASCII letter and contain only ASCII letters, digits and underscores, up to 64 characters.
Labels are single-line text; complex equations should use the editable source or a specialized renderer.

Validation rejects undeclared endpoints, duplicate identifiers/edges, undocumented backward phase edges and any reachable forbidden pair, including paths through intermediate nodes. Reachability includes every edge kind and is deliberately conservative; time-index recurrent processes explicitly if a static graph would conflate different events.

## Commands

    python -m paperfig validate examples/independent-audit.json
    python -m paperfig compile examples/independent-audit.json > figure.dot
    python -m paperfig render examples/independent-audit.json --out build/audit

The render command requires Graphviz on PATH. The destination must not exist; no existing bundle is overwritten. The bundle contains the source specification, editable DOT and SVG, vector PDF, caption and audit JSON, including node/edge evidence pointers and all checked forbidden-path constraints. Use `--strict` to exit 2 when automated checks find issues or require review; the output bundle is retained. See [quality gate](publication-quality.md#automated-quality-gate). The estimated minimum font size assumes uniform scaling to the requested insertion width. Inspect the final PDF manually for overlaps, arrow semantics, font embedding, clipping and grayscale. Complex timeline or multi-panel figures may be better served by the hand-authored templates.

## Limits

Graphviz performs layout; this is not a novel graph layout algorithm. The compiler checks declared structure, not manuscript truth. A valid specification is necessary but not sufficient for a valid scientific figure. No benchmark improvement is claimed.

The compiler requests Times New Roman and includes source typography checks in audit.json. Undersized text is reported, not silently enlarged. Verify installed and embedded fonts separately.
