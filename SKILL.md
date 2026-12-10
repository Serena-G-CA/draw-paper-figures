---
name: draw-paper-figures
description: Create, redraw, improve or critique editable scientific paper figures, Figure 1, method overviews, architecture diagrams, framework diagrams, pipelines, teasers, schematics, mathematical mechanisms, research workflows, SVG and TikZ. Use for 论文配图、框架图、方法图、架构图、流程图、示意图. Not for standalone numerical plots or statistical charts; use data-driven plotting for those.
---

# PaperFig

Produce a scientifically faithful, editable vector figure. Read only the linked guides needed for the request.

**Mandatory final typography:** follow the [LaTeX-first font contract](docs/latex-typography.md). Use actual Times New Roman (not a silent fallback) for English text, numbers and Latin math letters unless the official venue explicitly requires another family. Author final labels in English LaTeX/TikZ, compile the standalone source with XeLaTeX, inspect the log and actual embedded PDF fonts using `python -m paperfig.latex_proof`, and block final delivery on failures or unavailable checks. SVG/DOT previews do not satisfy this gate.

## 1. Understand the scientific claim

Read the relevant manuscript, equations, caption and existing figure (if revising). State one claim the figure must communicate. List inputs, operators, states, outputs, evidence and phase boundaries. Preserve arrow direction, payload, units, training-only information and forbidden paths. Flag missing evidence; do not invent measurements, images, timing or dependencies.

## 2. Pick the visual structure

Choose the representation before drawing. Consult the [visual grammar](docs/visual-grammar.md), [atlas](docs/atlas.md) and [composition guide](docs/panel-composition.md).

| Scientific relation | Preferred representation |
| --- | --- |
| Information or control flow | Directed graph, stage groups, explicit feedback |
| Time, actions or rollout | Aligned time grid, shared coordinates |
| Parallel comparison | Matched branches, shared inputs only when warranted |
| Tensor, token or feature identity | Aligned grids, shape labels and provenance |
| Mathematical mechanism or proof | Actual constraints, boundaries, witnesses |
| Spatial or robot scene | Sourced coordinates, labeled schematic when illustrative |
| Multi-panel scientific narrative | One focal claim, matched views, clear reading order |

Sketch at the intended insertion width. Keep one visual focal point, concise labels and meaningful whitespace; use native SVG/TikZ for non-graph geometry.

## 3. Apply the design system

- Select restrained semantic colors; keep entity identity consistent across figures. Use the [29-family palette](docs/color-library.md), e.g. `input=sky, contribution=paper_ochre, output=mint`. [Offline live palette](assets/palette-preview.html).
- Use Times New Roman by default; select the [publication profile](docs/publication-quality.md) and verify specific venue/year instructions. Pair color with shapes, labels or line styles; do not encode quantities with arbitrary sizes.
- Align comparable objects, center labels, keep text away from borders, route arrows to explicit endpoints and keep edge labels outside unrelated groups.

## 4. Render, inspect, repair

For graph-shaped diagrams, create a [JSON specification](docs/compiler.md) with evidence per node/edge and forbidden paths.

```sh
paperfig validate SPEC.json
paperfig render SPEC.json --out build/figure --layout auto --palette conference
```

Use fixed direction when direction carries scientific meaning. Inspect audit.json and the rendered SVG/PDF at actual insertion size; repair geometry or shorten labels rather than relaxing thresholds. For a native SVG, tag each boxed text label with `data-label-for="container-id"`, give the text and its rectangle unique IDs, then run:

```sh
paperfig lint FIGURE.svg --width-pt 240
paperfig proof FIGURE.svg --width-pt 240
```

Proof measures rendered bounding boxes using Inkscape. Inspect actual pixels: check text centering, padding, arrow continuity, collisions, grayscale, color vision and PDF font embedding. Report unavailable checks. See [design guide](docs/style-system.md). The [bounded critic](docs/publication-quality.md#bounded-visual-critic) repairs tagged style attributes while preserving content.

## 5. Deliver

Return editable SVG or TikZ/DOT, vector PDF where possible, standalone caption, and a compact record of evidence, insertion width, fonts and remaining review items. Use [Studio](docs/studio.md) for optional editing or local manuscript import; external model planning requires explicit consent. Check publisher policy.

## Further references

- [Executable scientific figure recipes](docs/reference-driven.md)
- [Publication profiles and manuscript design contract](docs/publication-quality.md)
- [Maintainer and evaluation protocols](CONTRIBUTING.md)
