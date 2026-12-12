# Round 31 — PaPE, NeurIPS 2026 Spotlight

Source: https://arxiv.org/pdf/2602.01418v3#page=4 (Figure 2). Original PDF page visually inspected before implementation; this is a post-reveal development case, not a blind benchmark.

The original aligns four image-backed attention maps, repeats the same query location, and inserts equality/addition signs to communicate score decomposition. The existing generic graph approach would communicate dependencies but not preserve spatial registration or the visual algebra. The new native field renderer samples a negative quadratic distance term, linear directional term and illustrative semantic field on an identical grid. It computes the total by summation before coloring and uses one zero-centered scale.

Run: python -m paperfig.field_decomposition build/pape.svg --n 9 (create build first).

Remaining gaps: no source photograph or actual learned attention values, no original colormap calibration, no compiled LaTeX math labels, no rendered baseline or measured visual comparison in this iteration. The output is an original schematic, not a reproduction or experimental result. Review generated SVG at insertion size and compare against source before claiming improvement. Tests verify arithmetic and SVG query alignment, not aesthetic quality.
