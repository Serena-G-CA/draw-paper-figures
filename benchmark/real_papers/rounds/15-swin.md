# Round 15 — Swin Transformer: partition geometry

Reference: Liu et al., ICCV 2021, [arXiv v2 Figure 2, PDF page 2](https://arxiv.org/pdf/2103.14030v2#page=2). The actual arXiv page image was inspected after baseline commit [a464b2a](https://github.com/Serena-G-CA/draw-paper-figures/commit/a464b2af1c9a4d43d9d269c32ac06d228f7670a1). The CVF PDF endpoint was unavailable. This is a sequential development pilot, not independent blindness: search snippets exposed target caption/layout cues before freeze; pretraining exposure is possible. Baseline source frozen, but no raster preview frozen before reveal. Initial source was an intentionally simple agent-authored flow schematic, not a representative benchmark of all skill capabilities.

## Observed gap

- Baseline names four abstract stages but never shows which spatial cells interact.
- Original retains an image/patch lattice across both panels, changes only the partition, and uses thin window outlines and a small legend. The shifted configuration includes clipped edge windows; the central window crosses previous boundaries.
- The original therefore communicates the mechanism by spatial relations rather than repeated operator labels. It uses genuine image context; our revision uses neutral illustrative cells, not substituted or invented measurements.
- The transferable design rule is **freeze the scientific object, vary its relation**: keep spatial coordinates and cell identities fixed; depict partition membership by outlines rather than a box per step. Use stable neutral fills and explicit boundary patterns. A change in partition does not imply movement of the underlying data.

## Revision

[Baseline](swin-window/baseline.svg) · [Revised editable SVG](swin-window/revised.svg)

Original new 6×6 illustrative lattice; 3×3 regular windows; shift of one cell; cropped geometric edge windows; prior boundaries shown dashed in the second panel. Amber highlights windows intersecting multiple prior groups, not measured attention. No cyclic batching or mask implementation is depicted (see paper Fig. 4 for that distinct mechanism).

`python -m paperfig.window_geometry revised.svg --grid 6 --window 3 --shift 1`

`python -m unittest discover -s tests -p test_window_geometry.py -v`

Tests cover full disjoint partition membership, stable coordinates and fills across panels, overlap with prior groups and invalid input. Proposed width 480 SVG units, not certified print size. Fixture and renderer use equivalent geometry; no independent aesthetic ratings, actual insertion-width proof, grayscale proof, or real-paper transfer yet. A follow-up on a distinct partition/receptive-field method should freeze a full baseline and compare same-size previews before claiming transfer.
