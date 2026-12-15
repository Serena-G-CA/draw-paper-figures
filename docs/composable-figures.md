# Composable scientific figures

The native renderer adds an optional route alongside the existing Graphviz compiler and Studio. The original version-1 evidence graph is unchanged. Attach a small glyph map keyed by node ID and a manuscript-wide design file. No model, website or extra dependency is required.

```sh
python -m paperfig.compose examples/composable-aggregation.json examples/composition/composable-grammar.json examples/composition/manuscript-design.json --out build/native
```

- Glyphs: block, tensor, matrix, tokens, vector, operator (add, multiply, concat, sum, mean). Counts and dimensions are schematic; do not interpret them as measured values. Decision and storage nodes retain distinct shapes. Choose glyphs only when the manuscript supports their scientific meaning.
- Composition: six deterministic candidates, two orientations and three gaps. Fixed insertion width, aligned phase lanes, obstacle-aware routing and local edge-label placement. Every node and edge is retained. Too-dense candidates fail explicitly. Candidate ranking prioritizes estimated defects over crossings, path length and height.
- Critic: audit.json records rejected candidates, estimated geometry findings and selected candidate. This is a geometry critic, not a vision model or independent aesthetic reviewer. Inspect the figure at insertion width and repair remaining warnings manually; no certification.
- Manuscript design: share one profile, palette and concept registry across figures; the same registered node ID must retain its exact label and role. Unknown concepts are allowed. Change the palette string using the existing color registry. Rendering is deterministic; palette-dependent contrast findings can influence selection. Preserve the selected geometry for color-only changes using the existing palette proof when compatible.
- Export: SVG with editable text and role-tagged groups, original JSON specification, grammar, design and audit. For PDF, use Inkscape and inspect embedded fonts. The native path is not yet integrated into Studio or automatic manuscript planning.

## Independent assessment

Follow the real-paper development protocol. A curator who is not developing the skill must reserve a private paper-family list, deduplicate related versions against the development set, and freeze source, baseline, skill revision, outputs, failures and budget before target images are disclosed. Use two independent randomized reviewers. Keep reviewer identities pseudonymous. Do not store third-party artwork without permission.

```sh
python -m paperfig.paired_eval records.json development-families.json
```

Records are a JSON list: each contains paper_family (canonical curator ID), split ("held-out"), frozen_before_reveal (true), budget (model, tokens, seconds, tools), and reviewers (two objects with distinct id and baseline/skill arms). Each arm contains hard_failure (boolean) and ratings for accuracy, narrative, layout, color, density, representation, typography, deliverable (integers 0–5). Record all failures, even if an arm cannot be rendered; use the rubric to rate unusable artifacts, and do not treat missing ratings as zero. The aggregator reports paired complete-case deltas, reviewer scores and hard-failure counts separately. It checks declared metadata, not actual independence or leakage. No held-out results are shipped: the included tests use synthetic fixtures only.

This is a first reusable composition layer, not a general tensor engine, automatic visual critic, or proven improvement over earlier figures. The reference-driven development rounds remain the source of design hypotheses.
