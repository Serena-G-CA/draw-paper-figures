# Scientific art direction

Design a scientific argument, not a decorative workflow. This guide applies to every new or revised figure; it complements the visual grammar, typography and geometric checks. A clean quality audit is not an aesthetic assessment. Use the actual manuscript, not assumptions based on the field.

## Before rendering: the editorial brief

Record the claim, source, target insertion width, audience, figure role, protected facts (including failure paths, uncertainty, boundaries, axes, identities and access restrictions), focal relation, context, and what can safely move to the caption. Distinguish schematic geometry from measured data. Decide which objects must be seen and which only need to be named.

Make two materially different sketches at the same width, not two colorways:
- A conventional aligned/grid or flow layout as a baseline.
- A relation-first alternative: an actual set, trajectory, time grid, graph, matrix, physical scene, equation geometry, or an annotated focal view with supporting insets. If the science requires symmetry or a regular graph, compare two faithful layouts rather than forcing asymmetry.

Choose the candidate that communicates the claim and its qualifications most directly. Explain what is gained and what must not be lost. Never infer physical coordinates, collision clearance, protocol timing, measured evidence or causal dependencies to make a drawing attractive. Use symbolic coordinates only for explicitly schematic relations. If evidence is missing, request it or mark the missing panel.

## Diagnostic and repair repertoire

| Observed symptom | Why it feels mechanical | Bounded alternative | When to retain the original |
| --- | --- | --- | --- |
| Equal-size panels | Contributions are given equal attention by default | Allocate space by argumentative role; use a focal panel and support views | Matched comparisons, identical scales |
| Repeated rounded rectangles | Objects and operators lose their identity | Draw the actual object (set, graph, tensor, interval, footprint); keep boxes for operators | Real repeated stages or cells |
| Excess outer cards and inner boxes | Visual nesting overwhelms scientific grouping | Remove nonsemantic borders; group by proximity and headings | Trust, access, containment or phase boundary |
| Uniform line widths | All edges compete | Use stronger primary paths and quieter auxiliary lines, with labels or patterns | Equal relationships or measured widths |
| Uniform arrowheads and routing | Every relation looks like a software dependency | Use arrows for directed transfer; connectors for adjacency; brackets for intervals; leaders for annotations | Direction and message semantics are essential |
| Orthogonal detours everywhere | Empty space becomes wiring | Align ports; prefer short straight or meaningful curved paths; route around other marks | Shared time axes or orthogonal coordinate geometry |
| Repeated color per module | Palette replaces semantic identity | Use neutral context and restrained semantic accents; reuse identity colors | Categories really differ; preserve accessible distinctions |
| Too many saturated accents | No focal relation stands out | Reduce nonessential chroma and contrast; keep adequate readability | Categorical or quantitative scales demand multiple values |
| Identical typography everywhere | Reading order is unclear | Use a small, consistent type hierarchy; keep Times New Roman default and insertion-size minimum | Matched labels and venue requirements |
| Verbose boxed prose | The reader must decode a diagram as paragraphs | Use short phrases and nearby labels; move redundant explanations to caption | A qualification cannot be conveyed by the marks alone |
| Repetitive whitespace | Padding is constant regardless of relationship | Use proximity for local groups and larger gutters for distinct phases | Aligned matched plots and strict grids |
| Overpacked center, unused periphery | Layout optimizes shape count, not reading | Rebalance gutters, align baselines, split or reflow instead of shrinking text | Scale or fixed extent encodes science |
| Every object centered in a card | Optical alignment is lost | Align labels to the relevant baseline, edge or anchor; center only when useful | Labels inside bounded nodes |
| Inconsistent mark sizes | Shape sizes imply nonexistent magnitudes | Keep comparable marks equal; vary panel allocation rather than scientific object scale | Source-supported quantities |
| Decorative icons or faux 3D | Appearance replaces explanation | Use native, editable schematic glyphs or sourced imagery | Spatial projection is itself relevant and sourced |
| Detached annotations | Caption-like floating text interrupts scanning | Place short labels next to the relevant boundary, arrow or state | Shared legend avoids duplication |
| Same shape across distinct object types | Scientific relationships become generic | Map each object type to a stable glyph family | Shared representation is scientifically valid |
| Same object changes style across panels | Identity continuity is lost | Reuse glyph, symbol and semantic color; indicate changed state explicitly | The change itself is the claim |
| No dominant claim | All implementation detail is foregrounded | Quiet routine context, emphasize the decisive relation | Symmetric comparison may have a shared focal relation |
| Redundant arrows and legends | Repeated encodings add noise | Remove only redundant marks; preserve redundant accessibility cues | Arrow payload, direction or legend is essential |
| Random asymmetry or curves | Artificial variation introduces noise | Use a grid of anchors and purposeful variation only | Exact regularity is required by the source |
| Crowded labels and lines | Legibility competes with density | Reroute, enlarge, split, or shorten without losing meaning; never relax proof thresholds | None: readable spacing is mandatory |
| Oversized headers and empty cards | Figure looks like a dashboard | Integrate compact panel letters and local titles, reduce decorative framing | Venue mandates distinct labels |
| Inconsistent narrative across figures | Every figure looks like a different template | Use a manuscript-wide symbol, type, stroke and semantic-color contract | A different scientific encoding or venue rule requires deviation |

### Choose the form by relation

- Robotics: show workspace, robot identity, actual footprints or symbolic paths and required dependencies; distinguish schematic, simulation and physical evidence. Never replace a certified discrete region with an unsupported continuous tube.
- Asynchronous protocols: aligned event positions and state bands, explicit concurrency/uncertainty intervals, message direction and lock/release conditions. Do not invent times or reorder events.
- Mathematical proofs: coordinate geometry, quantified domain, boundaries, witnesses, and distinguish sufficient guarantees from failures.
- ML architectures: actual token/tensor identities and shapes, information access and stage-specific flow. Use operator boxes only where they carry meaning.
- Statistical mechanisms: samples, thresholds, uncertainty and provenance. Never invent data to populate plots.
- Biological/spatial science: source-supported projection and relationships; no fabricated structure or photo.

## After rendering: matched-width visual review

Render both candidates at the same physical insertion width. Inspect the actual pixels, grayscale and a zoomed detail; check font embedding, color vision, typography, text clearance, arrow continuity and all protected claims with the existing proof tools. A reviewer (agent with image access or human) must answer:
1. What is the first scientific relation you notice, and is it the intended one?
2. Can you identify object types and state transitions without reading every label?
3. Are repetition, symmetry, area, line weight and color justified by the science?
4. Are the reading order, grouping and whitespace natural at insertion size?
5. What specific mark or region still looks like a generic template, and why?
6. Did any proposed change delete a qualification, invent a relationship, or introduce ambiguity?

Record locations, visible evidence, repair actions and protected facts for each issue. Use one bounded revision per review; if the representation itself is wrong, restart from the editorial brief. Rerender and compare. Keep the rejected candidate and its review. Do not ship a claim of improved aesthetics from an automated proxy or without actually inspecting the image. If no image reviewer is available, label the visual review pending.

## Lightweight SVG screening

```sh
python -m paperfig.art_direction FIGURE.svg
```

This optional advisory reports source-level counts of visible-candidate primitives, repeated rectangle dimensions, and explicit fills. It flags box-dominant geometry, repeated rectangles, and many fills for human review, not as errors. It recognizes only simple SVG markup; CSS, transforms, definitions, visibility and indirect content are noted as limitations, not interpreted. Counts do not measure actual rendered bounds, saliency, scientific meaning or aesthetics. A regular matrix or a matched panel can trigger a valid warning. Do not optimize against these counts or replace the actual image review. No API, new dependency or auto-recoloring.

## Evidence-based development

For a reference-driven iteration, freeze the prompt and manuscript evidence; generate before seeing the reference image; then compare at matched width. Record specific differences in relation form, focal hierarchy, marks, labels and negative space, not vague AI-vs-human judgments. Transfer only the lesson, not the original layout. Use separate development and independent papers, blinded paired review, report ties and failures, and avoid claiming improvement before independent review. See the existing benchmark protocol.

## Explicit semantic glyph alternatives

The editorial compiler accepts an optional author-approved JSON mapping from node ID to glyph: document (input/output), dataset (input/store), operation (process/contribution), interface (input/output). These map to Graphviz note, cylinder, ellipse and parallelogram respectively. Role compatibility is checked, and a node cannot simultaneously be unboxed and assigned a glyph. Use python -m paperfig.editorial SPEC.json --out build/glyph --glyphs glyphs.json. The original baseline remains unchanged; alternatives retain the same graph identity and quality gates. The role check is a limited presentation guard, not automatic scientific object recognition. Authors must decide whether a glyph is semantically truthful. No new schema fields or dependencies.

### Glyph ablation search

With --reference reference.json --glyphs glyphs.json --glyph-ablation, render one additional candidate per approved glyph (1–8). Each candidate removes exactly one override at the same spacing as the best eligible full-glyph candidate, or the normal spacing if none was eligible. All alternatives pass the same existing review gates and reference ranking. Each candidate records its active glyph mapping and spacing. This is a bounded leave-one-out comparison, not automatic object recognition or exhaustive combinatorial optimization. Geometry preference is not an aesthetic certification.
