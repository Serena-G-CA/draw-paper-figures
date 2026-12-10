# Round 17 — DETR: narrative hierarchy and scientific objects

Reference: Carion et al., ECCV 2020, arXiv:2005.12872v3, [Figure 1, page 2](https://arxiv.org/pdf/2005.12872#page=2). Abstract only was opened before committing [baseline source](https://github.com/Serena-G-CA/draw-paper-figures/commit/1f768302d022f130b955eb41ee32a3726e051a1b); the PDF was opened and page 2 screenshot inspected afterward. Possible prior knowledge of this famous paper; no pre-reveal rendered preview, no independent model isolation.

## Claim and observed gap

DETR predicts a set in parallel; training assigns predictions to ground truth uniquely. The initial flow used equal-sized boxes for features, encoder, decoder, predictions and matching, despite the unequal narrative roles. It did mention training in a footer but portrayed matching as a downstream data-flow operation. The actual Figure 1 uses a real bird image, small CNN and a single encoder-decoder block, a thin feature glyph, multiple colored prediction slots and a relatively large matching region with concrete boxes and unmatched labels. The authors spend space on the relation the reader needs to understand, not the internal complexity of routine components. The original shows a concrete example; it does not require a box for every processing step.

## Revision and decisions

[Baseline](detr-narrative/baseline.svg) · [Revision](detr-narrative/revised.svg).

Same 720×196 nominal SVG canvas. The revision is original illustrative shape data, not a measured or reproduced bird image. Collapse routine architecture, preserve a small input context, expose prediction slots, and explicitly separate training-only matching from inference with a dashed boundary and a label. Show crossed assignments to emphasize set permutation rather than serial position, and an unmatched label. IDs and redundant shapes distinguish identities. Omit layer internals and actual matching cost equation; refer to method for details. The simplified matching has two matched predictions and one unmatched slot; neither slot count nor assignment is an experimental result. No source pixels copied.

The reusable [grammar](../../../docs/visual-grammar.md) covers claim-first selection, visual abstraction, asymmetry, semantic whitespace and foreground hierarchy. Existing Swin/MaxViT and SAM cases are conceptual transfer checks with different composition requirements; no fresh generated transfer experiment. Tests verify the declared one-to-one assignment and phase label, not aesthetic quality or text collisions. No independent aesthetic evaluation, grayscale proof or actual insertion-width proof.
