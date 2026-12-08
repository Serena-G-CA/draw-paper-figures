---
name: draw-paper-figures
description: Design, redraw, or critique editable paper figures from a manuscript, including Figure 1, method overviews, model architectures, experimental protocols, and 论文流程图. Use when a researcher needs a figure, caption, or publication-scale layout.
---

# Draw paper figures

1. Read the relevant method, equations, caption and existing figure together. Write the one sentence a reader must recover. Inventory inputs, transformations, intermediate objects, outputs and their manuscript locations. For each arrow specify what travels, in which direction and during which phase. Omit unsupported connections. If a missing fact changes the scientific claim, flag it explicitly.
2. Choose geometry by the question the reader must answer. Consult [the figure atlas](references/atlas.md). For a comparison, keep the shared backbone and align the point of divergence. For repeated control, separate measured time from internal iteration. For an audit, draw data availability before decisions and expose exclusion branches. For a zoom, identify the parent module and preserve its input/output ports.
3. Sketch in monochrome at the intended column width. Establish one reading direction. Route conditions into the side of the operator they affect. Label merges as sum, concatenation, selection or another operation from the text. Distinguish recurrence from residual bypass by showing the next state or an explicit addition.
4. Build a role key for the whole manuscript. Start with neutral backbone, one accent for the contribution, another only when readers must track a second object. Pair color with shape, label or line style. Keep example photos or traces within their measured context. Use relative block sizes qualitatively unless numerical scale and units are supplied.
5. Produce editable vector source and render PDF or SVG. Use [the editable example](assets/audit.dot) for branching protocols. For aligned equations or time grids, use TikZ or native SVG. Read actual template column width when available. Measure effective type after scaling. Split details into a second panel when labels collide.
6. Verify the rendered figure at insertion size and in grayscale. Trace every arrow against the method, especially access to held-out data and train-only signals. Check glyphs, cropping, shared symbols and arrowheads. Confirm examples are labelled as illustrative. Deliver source, render and a caption stating the conclusion, reading order and meaning of unusual marks. For critique requests, give specific changes tied to panels instead.
