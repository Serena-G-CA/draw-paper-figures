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

Apply [Scientific Art Direction](docs/art-direction.md) before selecting a renderer: record a claim-first editorial brief, sketch two materially different faithful compositions at the intended width, and choose by scientific readability. Preserve required symmetry, scales and topology; never add arbitrary asymmetry or decorative marks to simulate human design.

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

For a supplied or lawfully accessed reference figure, use the [screenshot-guided Studio workflow](docs/studio.md#screenshot-guided-refinement-local-reference-overlay): freeze baseline, compare actual figure bounds at equal width, use the landmark ruler for concrete spacing and proportion measurements, identify transferable shape/spacing/typography rules and reconstruct with original editable marks. Keep reference images private; preserve scientific semantics over pixel similarity.

Sketch at the intended insertion width. Keep one visual focal point, concise labels and meaningful whitespace; use native SVG/TikZ for non-graph geometry.

## 3. Apply the design system

- Select restrained semantic colors; keep entity identity consistent across figures. Use the [29-family palette](docs/color-library.md), e.g. `input=sky, contribution=paper_ochre, output=mint`. [Offline live palette](assets/palette-preview.html).
- Use Times New Roman by default; select the [publication profile](docs/publication-quality.md) and verify specific venue/year instructions. Pair color with shapes, labels or line styles; do not encode quantities with arbitrary sizes.
- Align comparable objects and center labels. At final insertion width, require at least 3 pt inner padding and 2 pt separation from unrelated text, shapes, arrows and borders. Keep labels short; wrap or enlarge boxes, reroute lines and split panels rather than shrinking type.

## 4. Render, inspect, repair

For graph-shaped diagrams, create a [JSON specification](docs/compiler.md) with evidence per node/edge and forbidden paths.

```sh
paperfig validate SPEC.json
paperfig render SPEC.json --out build/figure --layout auto --palette conference --strict
```

Use fixed direction when direction carries scientific meaning. Inspect audit.json and the rendered SVG/PDF at actual insertion size; repair geometry or shorten labels rather than relaxing thresholds. For a native SVG, tag each boxed text label with `data-label-for="container-id"`, give the text and its rectangle unique IDs, then run:

```sh
paperfig lint FIGURE.svg --width-pt 240
paperfig proof FIGURE.svg --width-pt 240 --strict-clearance
```

Proof measures rendered bounding boxes using Inkscape. Apply the art-direction matched-width visual review after rendering, record localized defects and repairs, and restart composition if the relation form is wrong. Optional source screening: `python -m paperfig.art_direction FIGURE.svg` (advisory only; no aesthetic score). Inspect actual pixels: check text centering, padding, arrow continuity, collisions, grayscale, color vision and PDF font embedding. Report unavailable checks. See [design guide](docs/style-system.md). The [bounded critic](docs/publication-quality.md#bounded-visual-critic) repairs tagged style attributes while preserving content.

For graph diagrams, explicitly identify process borders that carry no scientific meaning. With author/agent evidence for that choice, generate and inspect four matched-width reflow candidates: `python -m paperfig.editorial SPEC.json --open-context PROCESS_ID --out build/editorial`. Reject new rendered label-pair overlaps (Inkscape measurement); inspect near-contact warnings. Compare actual PNGs, not proxy counts alone; retain baseline and failures. Do not remove boundaries, phase groups, decisions, stores or contribution marks. No eligible candidate is an instruction to recompose manually, not to weaken the checks.

Optional [image-guided redraw](docs/vision-redraw.md) uses actual PNGs with a configured vision provider, bounded actions and paired review. Obtain explicit consent before sending images; keep orientation locked unless it is scientifically nonsemantic. Retain all failures and manually inspect the preferred candidate. No model preference certifies aesthetics or scientific truth.
Install the optional proof extra with `python -m pip install -e ".[proof]"` and Inkscape. Strict proof measures rendered text bounds and tests nearby painted strokes/shapes. Treat all detected collisions, tight gaps and incomplete checks as blockers: revise, re-render and repeat before delivery. Inspect actual pixels: check text centering, padding, arrow continuity, collisions, grayscale, color vision and PDF font embedding. Report unavailable checks. See [design guide](docs/style-system.md). The [bounded critic](docs/publication-quality.md#bounded-visual-critic) repairs tagged style attributes while preserving content.

## 5. Deliver

Return editable SVG or TikZ/DOT, vector PDF where possible, standalone caption, and a compact record of evidence, insertion width, fonts, selected composition, visual review and remaining review items. Use [Studio](docs/studio.md) for optional editing or local manuscript import; external model planning requires explicit consent. Check publisher policy.

## Further references

- [Executable scientific figure recipes](docs/reference-driven.md)
- [Publication profiles and manuscript design contract](docs/publication-quality.md)
- [Maintainer and evaluation protocols](CONTRIBUTING.md)
