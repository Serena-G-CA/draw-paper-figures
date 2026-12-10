# Round 16 — MaxViT transfer (ECCV 2022)

Reference: [Tu et al., arXiv v4, Fig. 3, PDF page 6](https://arxiv.org/pdf/2204.01697v4#page=6), §3.2. Paper not in previous corpus. Frozen skill: 06fa2abbeba90ca99d853979f474784d705bbc46. [Frozen baseline source](https://github.com/Serena-G-CA/draw-paper-figures/commit/eb33b24cfaa8a2305a89159df49f6a478fbc3671) preceded PDF opening and screenshot. Search results included abstract and third-party method summaries, including textual visual cues. Possible pretraining exposure; no pre-reveal raster or model-matched control. Sequential development transfer, not independent held-out evidence.

## Compare

- [Baseline](maxvit-transfer/baseline.svg): retained coordinates and two matched panels rather than generic flow boxes, a qualitative transfer of Swin's geometry-first rule. But labels require scanning letters, group sizes are mismatched (local 9 cells, global 4), because stride was incorrectly equated to window size.
- Actual Fig. 3 shows two equal 8×8 lattices with contiguous vs interleaved membership, pastel group colors, explicit window/grid partition and inverse operators, MBConv and FFN. Its visual grammar makes local vs global grouping immediately visible. Color encodes interaction membership, not attention magnitude or feature identity between panels.
- [Revision](maxvit-transfer/revised.svg): illustrative 6×6 lattice, P=G=3; four groups of nine in each panel. Grid stride n/G=2, not 3. Color plus group number for accessibility, with IDs local to each panel. Annotated transition reverse partition → FFN → repartition; entry and final inverse operation and other full-block details intentionally omitted. Original artwork not copied.

## Generalized rule

Before choosing a glyph, identify the relation algebra: contiguous partition, disjoint noncontiguous membership, overlap, or directed weighted edge. Keep coordinates fixed if the data lattice is unchanged; encode membership with redundant cues, and state whether identities persist across panels. Derive grouping and cardinality from the manuscript, not an illustration. Distinguish rearrangement and attention from measured weights.

Reuse window_geometry.py; no new renderer module or dependency. `python -m paperfig.window_geometry output.svg --compare block-grid --grid 6 --window 3`. Tests check membership coverage, cardinality, stride, stable cell coordinates and rejection of unsupported density. Baseline and revised source retained at 480×238 units. No independent judgment, actual insertion-width or grayscale proof, and no measured aesthetic gain. This is a development transfer case, not a held-out benchmark.
